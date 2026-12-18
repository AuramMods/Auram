"""Validate explorer preview replays and compare mirrored, capture-free launches."""
import argparse
from base64 import b64decode
from collections import Counter, defaultdict
import json
from pathlib import Path
from statistics import mean, median

from chronos_compare import measured_work, overlaps
from chronos_trials import environment, pooled


def mirror(modes):
    first = modes[3:8]
    if (set(first) != {'off', 'apply0', 'apply1', 'apply2', 'apply4'} or
            modes != ['off', 'apply0', 'apply1'] + first + ['apply0', 'apply0'] + first[::-1]):
        raise ValueError('Expected three warm windows, five arms, two inline controls and reversed arms')


def pixels(actions, steps, replay):
    if [action['step'] for action in actions] != list(steps) or not actions:
        raise ValueError('Incomplete map cadence')
    result = [(action['centerX'], action['centerZ'], action['manager'], b64decode(action['pixels'], validate=True))
              for action in actions]
    if any(len(row[-1]) != 16384 for row in result):
        raise ValueError('Incomplete map raster')
    if replay and (len(result) < 4 or result[0][:3] != result[1][:3] or result[0][-1] == result[1][-1]):
        raise ValueError('Missing same-grid coastline transition')
    return result


def bands(trace, mode, ticks, actions, replay, capture, combined=False):
    workers = int(mode[-1])
    state = mode[:-1].upper()
    lane, stats = trace['lane'], trace['stats']['EXPLORER']
    outcomes = stats['outcomes']
    count = 8 * (len(actions) - int(replay))
    fresh = count // 8 - int(replay)
    used = 'accepted' if state == 'APPLY' else 'shadow-worker'
    active = {site: value for site, value in trace['modes'].items() if value != 'OFF'}
    expected = {'EXPLORER': state}
    if combined:
        expected.update(PICKUP='APPLY', BOTTLES='APPLY')
    if (active != expected or lane['workers'] != workers or trace['dropped'] or
            (not capture and trace['spans']) or outcomes.get(used, 0) > lane['completed'] or
            any(lane[field] for field in ('held', 'bytes', 'queue', 'running')) or
            stats['calls'] != count or stats['units'] != count * 2048 or sum(outcomes.values()) != count or
            outcomes.get('reused', 0) != 8 * int(replay) or
            outcomes.get('inline', 0) != fresh * (1 if workers else 8) or
            set(outcomes) - {'inline', 'late', 'reused', 'declined', used} or
            (not workers and (lane['submitted'] or set(outcomes) - {'inline', 'reused'}))):
        raise ValueError('Unexpected preview coverage, mode, fallback or outstanding jobs')
    spans = [span for span in trace['spans'] if span['site'] == 'EXPLORER']
    concurrent = 0
    if capture:
        if Counter(span['reason'] for span in spans) != outcomes:
            raise ValueError('Incomplete band trace')
        lifetimes = set()
        stream = iter(spans)
        for index, action in enumerate(actions):
            if replay and index == 2:
                continue
            tick = ticks[action['step']]['serverTick'] - 1
            for slot in range(1, 9):
                span = next(stream)
                if slot == 1:
                    lifetime = span['lifetime']
                    first = span['start']
                    if lifetime in lifetimes:
                        raise ValueError('Repeated map lifetime')
                    lifetimes.add(lifetime)
                if (span['tick'] != tick or span['lifetime'] != lifetime or span['slot'] != slot or
                        span['mode'] != state or span['size'] != 2048 or span['dimension'] != 'minecraft:overworld' or
                        span['chunkX'] != (action['centerX'] - 256) >> 4 or
                        span['chunkZ'] != (action['centerZ'] - 256 + 64 * (slot - 1)) >> 4 or
                        (span['reason'] == 'inline') != (not (replay and index == 1) and (not workers or slot == 1)) or
                        (span['reason'] == 'reused') != (replay and index == 1)):
                    raise ValueError('Band consumed at the wrong observation point')
                job = span.get('prediction')
                if (span['reason'] == used) != bool(job) or job and not (
                        workers and slot > 1 and job['worker'].startswith('Chronos-') and
                        job['submitted'] == tick == job['deadline'] and
                        job['queued'] <= job['start'] <= job['end'] <= span['end']):
                    raise ValueError('Invalid worker provenance')
                if job and job['end'] > first and job['start'] < span['start']:
                    concurrent += 1
    return dict(outcomes=outcomes, pairs=sum(1 for _ in overlaps(spans)), concurrent=concurrent,
                selectionMs=stats['nanos'] / 1e6, lane=lane)


def band_costs(details, action_count):
    outcomes = Counter()
    for window in details:
        outcomes.update(window['outcomes'])
    result = dict(outcomes=dict(outcomes), selectionMs=sum(window['selectionMs'] for window in details) / action_count)
    for field in ('kernelCpu', 'unusedCpu', 'queueNanos', 'copiedNanos'):
        values = [window['lane'].get(field) for window in details]
        result[field.removesuffix('Nanos') + 'Ms'] = None if None in values else sum(values) / (action_count * 1e6)
    return result


def score(directories, timing, cold_first=False):
    if len({directory.resolve() for directory in directories}) != len(directories):
        raise ValueError('Repeated launch')
    expected = reference = workload = None
    launches = []
    windows, previews, selections = defaultdict(list), defaultdict(list), defaultdict(list)
    for directory in directories:
        paths = sorted(directory.glob('*-ticks.json'), key=lambda path: int(path.name.split('-')[0]))
        modes = [path.name.split('-')[1] for path in paths]
        if modes[:1] != ['off'] or any(path.name != f'{index}-{modes[index]}-ticks.json' for index, path in enumerate(paths)):
            raise ValueError('Missing native reference or window')
        loaded, installed, options = environment(directory, modes)
        if expected is None:
            expected = loaded, installed, options
        if expected != (loaded, installed, options) or options['site'] != 'explorer':
            raise ValueError('Unmatched fixture or installation')
        if isinstance(installed, dict):
            jars, production, smoke = installed, 'AuramCore-memory-fixture.jar', 'auram-memory-smoke.jar'
        else:
            jars, production, smoke = installed[2], 'Auram.jar', 'chronos-lab.jar'
        for name, jar in [('auram', production), ('auram_patch_smoke', smoke)]:
            if loaded[name]['sha256'] != jars.get(jar):
                raise ValueError('Loaded jar differs from launch manifest')
        replay = options.get('mapReplay') == 'true'
        combined = options.get('combined') == 'true'
        capture = int(options['capture'])
        if cold_first and (timing or not combined or modes[:2] != ['off', 'off']):
            raise ValueError('A cold workshop needs a second native window before comparison')
        if timing:
            mirror(modes)
            if capture or replay or options.get('mapCensus') == 'true':
                raise ValueError('Diagnostic run is not a timing trial')
        details = []
        for index, (path, mode) in enumerate(zip(paths, modes)):
            ticks = json.loads(path.read_text())
            prefix = f'{index}-{mode}'
            work = json.loads((directory / f'{prefix}-work.json').read_text())
            trace_path = directory / f'{prefix}-trace.json'
            if mode == 'off' and trace_path.exists():
                raise ValueError(f'{prefix}: unexpected active session')
            if work['sensorCalls'] or work['requestedGc'] or any(row['generation'] or row['travel'] for row in ticks):
                raise ValueError(f'{prefix}: unexpected activity')
            signature = [work['processors'], work['areas']]
            cold = cold_first and index == 0
            if combined:
                shop = json.loads((directory / f'{prefix}-workshop.json').read_text())
                if shop['costs'] or shop['events'] or not any(measured_work(shop).values()):
                    raise ValueError(f'{prefix}: missing or instrumented workshop activity')
                signature.append(shop['stations'])
            if index == 0:
                fixture = signature
            if fixture != signature:
                raise ValueError(f'{prefix}: changed fixture')
            if not cold:
                observed = (signature, shop['initial'], shop['completed']) if combined else signature
                if workload is None:
                    workload = observed
                if observed != workload:
                    raise ValueError(f'{prefix}: changed fixture or work')
            if len(ticks) < 2 or len(ticks) != int(options['ticks']) or any(
                    row['step'] != int(options['warmup']) + offset or row['serverTick'] != ticks[0]['serverTick'] + offset
                    for offset, row in enumerate(ticks)):
                raise ValueError(f'{prefix}: incomplete tick window')
            actions = json.loads((directory / f'{prefix}-maps.json').read_text())
            raster = pixels(actions, range(0, len(ticks), int(options['mapInterval'])), replay)
            if reference is None:
                reference = raster
            if reference != raster:
                raise ValueError(f'{prefix}: changed map coordinates, manager or pixels')
            detail = dict(mode=mode, ownerMs=mean(action['ownerCpu'] for action in actions) / 1e6)
            if combined:
                detail.update(initial=shop['initial'], measured=measured_work(shop))
            if cold:
                detail['cold'] = pooled([ticks])
            if mode != 'off':
                trace = json.loads(trace_path.read_text())
                detail.update(bands(trace, mode, ticks, actions, replay, capture, combined))
            details.append(detail)
            if not cold and (not timing or 3 <= index < 8 or index >= 10):
                windows[mode].append(ticks)
                previews[mode].extend(actions)
                if mode != 'off':
                    selections[mode].append(detail)
        launch = dict(directory=str(directory), windows=details)
        if timing:
            means = {left['mode']: (left['ownerMs'] + right['ownerMs']) / 2
                     for left, right in zip(details[3:8], reversed(details[10:]))}
            launch['driftMs'] = abs(details[8]['ownerMs'] - details[9]['ownerMs'])
            launch['savedMs'] = {mode: means['apply0'] - value for mode, value in means.items()}
        launches.append(launch)
    summary = {}
    for mode, actions in previews.items():
        full = pooled(windows[mode])
        summary[mode] = dict(actions=len(actions), perSecond=len(actions) * full['tps'] / full['ticks'],
                             ownerMs=mean(row['ownerCpu'] for row in actions) / 1e6,
                             elapsedMs=mean(row['nanos'] for row in actions) / 1e6,
                             ownerKiB=mean(row['ownerBytes'] for row in actions) / 1024, full=full)
        if selections[mode]:
            summary[mode]['bands'] = band_costs(selections[mode], len(actions))
        if timing:
            deltas = [run['savedMs'][mode] for run in launches]
            summary[mode].update(medianSavedMs=median(deltas), consistent=len(deltas) >= 3 and min(deltas) > 0)
    result = dict(launches=launches, summary=summary)
    if timing:
        result['driftMs'] = median(run['driftMs'] for run in launches)
        result['thresholdMs'] = max(.1, result['driftMs'])
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('launches', nargs='+', type=Path)
    comparison = parser.add_mutually_exclusive_group()
    comparison.add_argument('--timing', action='store_true')
    comparison.add_argument('--cold-first', action='store_true', help='Report the first off workshop separately; require another off reference')
    args = parser.parse_args()
    print(json.dumps(score(args.launches, args.timing, args.cold_first), indent=2))
