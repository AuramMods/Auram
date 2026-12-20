"""Score mirrored Chronos workshop, player visit and sensor trials from their original windows."""
import argparse
from collections import Counter, defaultdict
import hashlib
import json
from math import ceil
from pathlib import Path
from statistics import mean, median

from chronos_compare import lab_options, measured_work, menu_timings, visit_samples
from chronos import ARTIFACTS, STANDALONE, verify_loaded


def mirrored(modes):
    if modes[:1] != ['off']:
        raise ValueError('Expected a cold off window')
    start = 1
    if 'legacy0' in modes:
        baseline, center = 'apply0', ['off', 'apply0', 'apply0']
        arms = {'legacy0', 'apply0', 'apply1', 'apply2', 'apply4'}
    elif 'prior' in modes:
        if modes[:3] != ['off', 'prior', 'apply0']:
            raise ValueError('Expected warm-up for each machine arm')
        start = 3
        baseline, center = 'off', ['off', 'off']
        arms = {'off', 'prior', 'apply0'}
    else:
        baseline, center = 'off', ['off', 'off']
        arms = {'off', 'apply0', 'pickup', 'bottles'}
    first = modes[start:start + len(arms)]
    if set(first) != arms or modes[start:] != first + center + first[::-1]:
        raise ValueError(f'Incomplete or unbalanced trial: {modes}')
    return baseline, range(start, start + len(first)), start + len(first) + len(center) - 1


def pooled(windows):
    rows = [row for window in windows for row in window]
    intervals = [row for window in windows for row in window[1:]]
    millis = sorted(row['vanillaTickNanos'] / 1e6 for row in rows)
    probes = sorted(row['interactionNanos'] / 1000 for row in rows)
    return dict(ticks=len(rows), owner=mean(row['ownerCpu'] for row in rows) / 1e6,
                elapsed=mean(row['nanos'] for row in rows) / 1e6,
                process=mean(row['intervalCpu'] for row in intervals) / 1e6,
                ownerKiB=mean(row['ownerBytes'] for row in rows) / 1024,
                peakMiB=max(row['usedHeap'] for row in rows) / 2**20, gcMs=sum(row['gcMillis'] for row in rows),
                fullMs=[mean(millis)] + [millis[ceil(len(rows) * quantile) - 1] for quantile in (.5, .95, .99, .999, 1)],
                over50=sum(value > 50 for value in millis), over100=sum(value > 100 for value in millis),
                tps=1e9 / mean(row['wallNanos'] for row in intervals), readP95us=probes[ceil(len(rows) * .95) - 1])


def environment(directory, modes):
    loaded = json.loads((directory / 'chronos-loaded.json').read_text())
    manifest = directory / 'lab.json'
    if manifest.exists():
        lab = json.loads(manifest.read_text())
        jars = lab['jars']
        installed = lab['minimal'], lab['seed'], jars, lab.get('generator')
        production, smoke = 'Auram.jar', 'chronos-lab.jar'
    else:
        installed = {}
        for jar in (directory / 'mods').glob('*.jar'):
            with jar.open('rb') as stream:
                installed[jar.name] = hashlib.file_digest(stream, 'sha256').hexdigest()
        jars = installed
        production, smoke = 'AuramCore-memory-fixture.jar', 'auram-memory-smoke.jar'
    if ARTIFACTS['auramchronos'] in jars or 'auramchronos' in loaded or 'auramchronos_smoke' in loaded:
        standalone = manifest.exists() and lab['minimal'] and '-Dlab.standalone=true' in lab['command']
        verify_loaded(directory, loaded, jars, STANDALONE if standalone else ARTIFACTS)
    else:
        verify_loaded(directory, loaded, jars, {'auram': production, 'auram_patch_smoke': smoke})
    options = lab_options(directory, modes)
    if options.get('saveCensus', 'false').lower() == 'true':
        raise ValueError(f'{directory}: save census is not a timing trial')
    return loaded, installed, options


def owner_savings(means, baseline):
    saved = {mode: means[baseline] - value for mode, value in means.items() if mode != baseline}
    if 'prior' in means:
        saved['apply0VsPrior'] = means['prior'] - means['apply0']
        saved['apply0VsBest'] = min(saved['apply0'], saved['apply0VsPrior'])
    return saved


def reliability(rows):
    full = sorted(row['vanillaTickNanos'] for row in rows)
    spikes = [row for row in rows if row['vanillaTickNanos'] > 100_000_000]
    return dict(p95=full[ceil(len(full) * .95) - 1] / 1e6, maximum=full[-1] / 1e6,
                over50=sum(value > 50_000_000 for value in full), over100=len(spikes),
                withGC=sum(row['gcMillis'] > 0 for row in spikes),
                withGeneration=sum(row['generation'] for row in spikes))


def moving_visits(directory, options, modes):
    required = dict(site='workshop', interact='true', stagger='true', settled='true', capture='0',
                    areas='2', machines='2', villagers='0', drops='0')
    if ('prior' not in modes or any(options.get(key) != value for key, value in required.items())
            or int(options['ticks']) <= 240 or int(options.get('workshop', 0)) < 1
            or options.get('rows', 'all') != 'all' or any(options.get(key, '0') != '0' for key in ('walkers', 'mapInterval'))
            or any(options.get(key, 'false') != 'false' for key in
                   ('local', 'stationary', 'parity', 'machineReplay', 'workshopReplay', 'census', 'controls', 'reload'))):
        raise ValueError(f'{directory}: expected a moving workshop with two bases and warmed machine arms')
    return visit_samples(directory)


def moving_metrics(windows, menus):
    return {arm: dict(pooled(rows), menus=menu_timings(menus[arm])) for arm, rows in windows.items()}


def moving_actions(prefix, work, shop, travel, opened):
    actions = measured_work(shop)
    productive = {'OPEN', 'LOCKED', 'BLOCKED', 'FEEDING', 'BREW', 'SMOKE'}
    if (work['areas'] != 2 or work['stationary'] or work['combats'] or work['journeys'] or work['smelts'] <= 0
            or not actions or actions.keys() != productive | {'CAMPFIRE', 'EMPTY_STAND', 'BOTTLES'}
            or not all(actions[row] > 0 for row in productive)):
        raise ValueError(f'{prefix}: missing moving workshop activity')
    return dict(actions, baseSmelts=work['smelts'], travel=travel, menus=len(opened))


def check_machine_mode(prefix, mode, trace):
    enabled = {'prior': {'HOPPER'}, 'apply0': {'PICKUP', 'BOTTLES'}}.get(mode, {mode.upper()})
    active = {key: value for key, value in trace['modes'].items() if value != 'OFF'}
    if active != dict.fromkeys(enabled, 'APPLY') or trace['lane']['workers']:
        raise ValueError(f'{prefix}: wrong machine site')


def trials(directories, *, sparse_control=False, moving_player=False):
    if len({path.resolve() for path in directories}) != len(directories):
        raise ValueError('Repeated launch directory')
    by_mode, savings, activity = defaultdict(list), defaultdict(list), defaultdict(Counter)
    menus = defaultdict(list)
    launches, noise = [], []
    expected = None
    for directory in directories:
        paths = sorted(directory.glob('*-ticks.json'), key=lambda path: int(path.name.split('-')[0]))
        labels = [path.name.split('-') for path in paths]
        if [int(label[0]) for label in labels] != list(range(len(paths))):
            raise ValueError(f'{directory}: missing or duplicate window')
        modes = [label[1] for label in labels]
        baseline, first, control = mirrored(modes)
        loaded, installed, options = environment(directory, modes)
        visits = moving_visits(directory, options, modes) if moving_player else None
        local_ticks, local_menus = defaultdict(list), defaultdict(list)
        if sparse_control and (baseline != 'off' or options.get('site') != 'workshop'
                or any(options.get(key) != '0' for key in ('workshop', 'machines', 'drops', 'villagers'))
                or options.get('walkers', '0') != '0' or options.get('mapInterval', '0') != '0'
                or any(directory.glob('*-workshop.json'))):
            raise ValueError(f'{directory}: expected a sparse workshop control')
        owner, windows, last_tick = {}, {}, None
        actions = None
        for index, path in enumerate(paths):
            prefix = path.name.removesuffix('-ticks.json')
            rows = json.loads(path.read_text())
            if not rows:
                raise ValueError(f'{prefix}: empty tick sequence')
            windows[prefix] = reliability(rows)
            if visits:
                if last_tick is not None and rows[0]['serverTick'] != last_tick + int(options['warmup']) + 1:
                    raise ValueError(f'{prefix}: discontinuous moving trial')
                last_tick = rows[-1]['serverTick']
                travel, opened = visits[prefix]
                windows[prefix].update(travel=travel, menus=menu_timings(opened))
            elif index < first.start:
                continue
            work = json.loads((directory / f'{prefix}-work.json').read_text())
            mode = modes[index]
            if not visits and (len(rows) < 2 or len(rows) != int(options['ticks']) or any(
                    row['step'] != int(options['warmup']) + offset or row['serverTick'] != rows[0]['serverTick'] + offset
                    for offset, row in enumerate(rows))):
                raise ValueError(f'{prefix}: incomplete tick sequence')
            if mode == 'off' and (directory / f'{prefix}-trace.json').exists():
                raise ValueError(f'{prefix}: unexpected active session')
            if mode != 'off':
                trace = json.loads((directory / f'{prefix}-trace.json').read_text())
                if trace['spans'] or trace['dropped']:
                    raise ValueError(f'{prefix}: tracing enabled')
                if baseline == 'off':
                    check_machine_mode(prefix, mode, trace)
            if (work['sensorCalls'] or work['requestedGc'] or any(row['generation'] for row in rows)
                    or (not visits and any(row['travel'] for row in rows))):
                raise ValueError(f'{prefix}: unexpected probes, GC requests or travel')
            if sparse_control:
                if work['smelts'] or work['combats'] or work['journeys'] or any(row['nearbyPlayers'] for row in rows):
                    raise ValueError(f'{prefix}: unexpected sparse control activity')
                fixture = None
            elif baseline == 'off':
                shop = json.loads((directory / f'{prefix}-workshop.json').read_text())
                if shop['costs'] or shop['events']:
                    raise ValueError(f'{prefix}: instrumented workshop')
                fixture = shop['stations'], shop['completed'], shop.get('initial')
                if not fixture[0] or not any((measured_work(shop) or shop['completed']).values()):
                    raise ValueError(f'{prefix}: inactive workshop')
                if 'workshop' in options and fixture[0] != int(options['workshop']) * work['areas'] * len(fixture[1]):
                    raise ValueError(f'{prefix}: wrong station count')
                if visits:
                    actions = moving_actions(prefix, work, shop, travel, opened)
                    fixture += (actions,)
            else:
                villages = json.loads((directory / f'{prefix}-village.json').read_text())
                if not work['stationary'] or not all(row['nearbyPlayers'] for row in rows) or not villages:
                    raise ValueError(f'{prefix}: missing active-player fixture')
                fixture = [tuple(area[key] for key in ('walkers', 'ticks', 'assigned', 'edits')) for area in villages]
            signature = loaded, installed, options, baseline, work['processors'], work['areas'], fixture
            if expected is None:
                expected = signature
            if signature != expected:
                raise ValueError(f'{directory}/{prefix}: loaded artifacts, conditions or completed work differ')
            if index < first.start:
                continue
            owner[index] = mean(row['ownerCpu'] for row in rows) / 1e6
            center = first.stop <= index <= control
            if center and not visits and (baseline == 'off' or mode != 'off'):
                continue
            arm = 'control' if center and visits else mode
            by_mode[arm].append(rows)
            if visits:
                local_ticks[arm].append(rows)
                local_menus[arm].extend(opened)
                menus[arm].extend(opened)
            if baseline != 'off':
                for area in villages:
                    activity[mode].update(area)
                if mode != 'off':
                    site = 'ITEMS' if mode == 'legacy0' else 'FORAGE'
                    active = {key: value for key, value in trace['modes'].items() if value != 'OFF'}
                    if active != {site: 'APPLY'} or trace['lane']['workers'] != int(mode[-1]):
                        raise ValueError(f'{prefix}: wrong sensor mode')
                    stats = trace['stats'][site]
                    if not stats['calls'] or not stats['units'] or stats['outcomes'].get('mismatch'):
                        raise ValueError(f'{prefix}: invalid sensor activity')
                    activity[mode].update(stats['outcomes'])
                    activity[mode].update(calls=stats['calls'], units=stats['units'], sortNanos=stats['nanos'])
                    activity[mode].update({key: value for key, value in (trace.get('forage') or {}).items()
                                           if key not in ('observers', 'points')})
                    activity[mode].update({key: trace['lane'][key] for key in ('completed', 'kernelCpu', 'unusedCpu', 'queueNanos', 'copiedNanos')})
        noise.append(abs(owner[control] - owner[control - 1]))
        means = {modes[index]: (owner[index] + owner[len(paths) - 1 - (index - first.start)]) / 2 for index in first}
        launch = dict(path=str(directory), owner=means, drift=noise[-1], windows=windows,
                      controls=[owner[index] for index in range(first.stop, control + 1)])
        if visits:
            launch.update(modes=moving_metrics(local_ticks, local_menus), actionsPerWindow=actions)
        if not sparse_control:
            launch['saved'] = owner_savings(means, baseline)
            for mode, value in launch['saved'].items():
                savings[mode].append(value)
        launches.append(launch)
    pooled_modes = moving_metrics(by_mode, menus) if moving_player else {key: pooled(rows) for key, rows in by_mode.items()}
    if sparse_control:
        return dict(control='sparse', launches=launches, drift=median(noise), modes=pooled_modes)
    return dict(launches=launches, drift=median(noise), threshold=max(.1, median(noise)),
                consistent={key: len(values) >= 3 and min(values) > 0 for key, values in savings.items()},
                saved={key: median(values) for key, values in savings.items()},
                modes=pooled_modes, activity=activity)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directories', nargs='+', type=Path)
    fixture = parser.add_mutually_exclusive_group()
    fixture.add_argument('--sparse-control', action='store_true', help='Score base fixtures without workshop stations, not savings')
    fixture.add_argument('--moving-player', action='store_true', help='Check travel, furnace menus and completions in mirrored workshop windows')
    args = parser.parse_args()
    print(json.dumps(trials(args.directories, sparse_control=args.sparse_control, moving_player=args.moving_player), indent=2))
