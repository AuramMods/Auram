"""Join the isolated five-save observer to the existing Chronos trial clocks."""
import argparse
import csv
import json
from collections import defaultdict
from pathlib import Path
from statistics import mean
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from chronos import verify_loaded
from chronos_compare import measured_work
from chronos_trials import pooled

OUTPUTS = dict(OPEN=32, LOCKED=64, BLOCKED=32, FEEDING=1024, BOTTLES=0, BREW=16, SMOKE=144, CAMPFIRE=0, RACK=128)


def read(path):
    return json.loads(path.read_text())


def check_workshop(shop):
    totals = measured_work(shop)
    if shop['stations'] != 144 or shop['costs'] or shop['events'] or totals != OUTPUTS:
        raise ValueError(f'Unexpected workshop activity: {totals}')


def check_save(tick, stages):
    for label in ('tick', 'save', 'players', 'worlds', 'metadata', 'forge', 'snapshot', 'handoff'):
        if stages[label]['calls'] != 1:
            raise ValueError(f'{tick}: missing or repeated {label}')
    quests = stages['quests']
    if not stages['encode']['calls'] or not quests['calls'] or quests['calls'] != stages['level']['calls']:
        raise ValueError(f'{tick}: incomplete level, quest or encoding hooks')
    flags = quests['flags']
    if flags not in ('00' * quests['calls'], '10' + '00' * (quests['calls'] - 1)):
        raise ValueError(f'{tick}: unexpected quest transitions: {flags}')
    dirty = flags.startswith('10')
    if tick > 6000 and dirty != (tick >= 24000):
        raise ValueError(f'{tick}: wrong quest state for control')
    if stages['full']['calls'] != int(dirty) or bool(stages['snbt']['calls']) != dirty:
        raise ValueError(f'{tick}: quest write disagrees with dirty flag')


def control(first, second):
    wall = [record['save']['wallNs'] for record in (first, second)]
    return dict(meanSaveMs=mean(wall) / 1e6, driftMs=abs(wall[0] - wall[1]) / 1e6,
                minimumWinMs=max(10, mean(wall) * .2 / 1e6))


def score(root):
    integrated = (root / 'client.args').exists()
    game = root / 'minecraft' if integrated else root
    manifest = read(root / ('run.json' if integrated else 'lab.json'))
    loaded = read(game / 'chronos-loaded.json')
    verify_loaded(game, loaded, manifest['jars'])
    if not integrated and '-Dlab.workshop=0' not in manifest['command']:
        raise ValueError('Expected the sparse dedicated fixture')
    if (game / 'chronos-pass.txt').read_text().strip() != 'Completed 30 phases on 2 bases':
        raise ValueError('Incomplete replay')
    windows, by_tick = [], {}
    for index in range(30):
        prefix = game / f'{index}-off'
        rows = read(Path(f'{prefix}-ticks.json'))
        work = read(Path(f'{prefix}-work.json'))
        if len(rows) != 900 or work['areas'] != 2 or work['stationary'] != integrated or work['requestedGc']:
            raise ValueError(f'{prefix}: wrong workload')
        if windows and rows[0]['serverTick'] != windows[-1][-1]['serverTick'] + 101:
            raise ValueError(f'{prefix}: missing window boundary')
        for offset, row in enumerate(rows):
            if (row['step'] != 100 + offset or row['serverTick'] != rows[0]['serverTick'] + offset
                    or row['generation'] or row['travel'] or row['nearbyPlayers'] != int(integrated)):
                raise ValueError(f'{prefix}: unexpected tick {row["serverTick"]}')
            by_tick[row['serverTick']] = row
        if integrated:
            check_workshop(read(Path(f'{prefix}-workshop.json')))
        elif Path(f'{prefix}-workshop.json').exists() or any(work[key] for key in ('smelts', 'combats', 'journeys', 'sensorCalls')):
            raise ValueError(f'{prefix}: unexpected gameplay in sparse control')
        windows.append(rows)
    events = defaultdict(dict)
    with (game / 'tail-observer/events.csv').open() as source:
        for record in csv.DictReader(source):
            tick, stage = int(record['tick']), record['stage']
            if stage in events[tick]:
                raise ValueError(f'{tick}: duplicate {stage}')
            events[tick][stage] = {key: int(value) if key != 'flags' else value for key, value in record.items()
                                   if key not in ('tick', 'stage') and value}
    saves = {tick: stages for tick, stages in events.items() if 'save' in stages}
    if list(saves) != list(range(6000, 30001, 6000)) or [tick for tick in events if 'edit' in events[tick]] != [23800, 29800]:
        raise ValueError('Expected five natural saves and two edits')
    for tick, stages in saves.items():
        check_save(tick, stages)
        stages['lab'] = {key: by_tick[tick][key] for key in ('vanillaTickNanos', 'ownerCpu', 'ownerBytes', 'gcMillis', 'step')}
    spikes = {tick: [row['vanillaTickNanos'], row['ownerCpu'], row['gcMillis'], row['step']]
              for tick, row in by_tick.items() if row['vanillaTickNanos'] > 50_000_000}
    outer = {tick: stages['tick'] for tick, stages in events.items() if 'tick' in stages
             and stages['tick']['wallNs'] > 50_000_000 and tick not in spikes}
    return dict(pack=manifest['pack'], loaded=loaded, firstTick=min(by_tick), lastTick=max(by_tick),
                firstNearby=next((tick for tick, row in by_tick.items() if row['nearbyPlayers']), None),
                cold=pooled(windows[:1]), warm=pooled(windows[1:]), all=pooled(windows),
                outputsPerWindow=OUTPUTS if integrated else None,
                clean=control(saves[12000], saves[18000]), dirty=control(saves[24000], saves[30000]),
                saves=saves, spikes=spikes, additionalOuterSpikes=outer)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', type=Path)
    args = parser.parse_args()
    print(json.dumps(score(args.root), indent=2))
