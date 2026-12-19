"""Measure native player-distance propagation or loaded machines outside ticking range."""
import argparse
from collections import Counter, defaultdict
import json
from math import floor
from pathlib import Path
from statistics import mean, median

from chronos_trials import environment, pooled


def screen(capture, ticks, order):
    positions, waves = capture['positions'], capture['waves']
    if (capture['order'] is not order or capture['dropped'] or not waves or len(positions) != len(ticks)
            or len(ticks) < 2 or len({floor(pos['east'] / 16) for pos in positions}) < 2):
        raise ValueError('Expected complete flight across chunk boundaries')
    frames = {}
    for index, (pos, row) in enumerate(zip(positions, ticks)):
        if (pos['tick'] + 1 != row['serverTick'] or pos['tick'] != positions[0]['tick'] + index
                or index and pos['nanos'] <= positions[index - 1]['nanos']):
            raise ValueError('Flight positions must align with consecutive Forge START and END ticks')
        frames[pos['tick']] = index

    comparisons, directions = Counter(), Counter()
    leads, costs, inside = [], [], Counter()
    templates = {}
    previous_end = 0
    for wave in waves:
        index = frames.get(wave['tick'])
        start = wave['startNanos']
        end = start + wave['wallNanos']
        changes = wave['changes']
        if (index is None or not changes or wave['remaining'] or wave['cpuNanos'] <= 0 or end <= start
                or start < positions[index]['nanos'] or index + 1 < len(ticks) and end > positions[index + 1]['nanos']
                or not isinstance(wave['inside'], bool)):
            raise ValueError('Incomplete or misplaced distance sweep')
        for change in changes:
            if not previous_end <= change['nanos'] <= start:
                raise ValueError('Source change must precede its sweep')
            previous_end = change['nanos']
        previous_end = end
        label = wave['comparison']
        if len(changes) == 2 and not changes[0]['adding'] and changes[1]['adding']:
            before, after = changes
            shift = after['chunkX'] - before['chunkX'], after['chunkZ'] - before['chunkZ']
            directions[str(shift)] += 1
        else:
            shift = None
        if order:
            comparisons[label] += 1
            if label == 'other':
                continue
            if (not shift or shift == (0, 0) or wave['queued'] != 2 or wave['writes'] <= 0
                    or before['level'] != 2147483647 or after['level'] != 0):
                raise ValueError('Missing source pair or ordered writes')
            if shift not in templates:
                if label != 'cold':
                    raise ValueError('Missing first transcript for direction')
                templates[shift] = wave['writes']
            elif label != 'different' and (label != 'exact' or templates[shift] != wave['writes']):
                raise ValueError('Invalid transcript comparison')
        else:
            if label != 'unobserved' or wave['writes']:
                raise ValueError('Do not measure with per-write recording')
            leads.append(start - changes[-1]['nanos'])
            costs.append(wave['cpuNanos'])
            if wave['inside']:
                inside[index] += costs[-1]

    result = dict(ticks=len(ticks), sweeps=len(waves), directions=directions)
    if order:
        return dict(result, comparisons=comparisons, firstWrites={str(key): size for key, size in templates.items()})
    return dict(result, inside=sum(wave['inside'] for wave in waves), medianCpuMs=median(costs) / 1e6,
                medianLeadMs=median(leads) / 1e6, leadAtLeastCpu=sum(lead >= cpu for lead, cpu in zip(leads, costs)),
                allCpuMsPerTick=sum(costs) / len(ticks) / 1e6, insideCpuMsPerTick=sum(inside.values()) / len(ticks) / 1e6,
                insideTicksOver25=sum(ticks[index]['vanillaTickNanos'] > 25_000_000 for index in inside),
                timing=pooled([ticks]))


def range_window(samples, ticks, per_chunk, probe, mode='off', active_control=False, changes=False, totals=None,
                 require_runs=False, require_bypass=False):
    count = 9 * per_chunk
    if (len(samples) != len(ticks) or len(ticks) < 2 or probe and (not count or len(ticks) <= 110 or active_control)
            or changes and not probe or mode not in ('off', 'shadow', 'apply0')):
        raise ValueError('Incomplete range replay')
    adjacent = native_passes = 0
    previous_active = False
    for step, (row, tick) in enumerate(zip(samples, ticks)):
        active = active_control or probe and (20 <= step < 50 or 80 <= step < 110)
        expected = 9 if active and count else 0
        if (row['step'] != step or tick['serverTick'] != ticks[0]['serverTick'] + step or row['installed'] != count
                or row.get('retired', 0) != (2 if changes and step in (10, 35, 65, 90) else 0)
                or row['ticking'] != expected or row['advanced'] != expected):
            raise ValueError(f'Range or hopper clock mismatch at step {step}')
        runs = row['nativeRuns'] if mode != 'off' else row.get('nativeRuns', row['runs'])
        valid_runs = 9 <= runs <= count if probe else runs == 0
        native = row.get('nativeVisits', 0)
        if require_bypass:
            expected_native = mode == 'off' or mode == 'apply0' and previous_active
            if not probe or row.get('nativeVisits') != (count if expected_native else 0):
                raise ValueError(f'Unexpected iterator at step {step}')
        if native:
            if (not probe or native != count or mode == 'shadow'
                    or mode == 'apply0' and not previous_active):
                raise ValueError(f'Unexpected native visits at step {step}')
            native_passes += 1
        previous_active = active
        if probe and not active and not native:
            adjacent += count - runs
        visits = runs if mode == 'apply0' and not active and not native else count
        if (not valid_runs or row['runs'] != runs or row['visits'] != (visits if probe else 0)
                or row['calls'] != (count if probe and active else 0)):
            raise ValueError(f'Unexpected range visits or dispatch at step {step}')
    if mode != 'off':
        if (not totals or totals['adjacent'] < adjacent or totals['skipped'] != (totals['adjacent'] if mode == 'apply0' else 0)
                or count > 1 and not active_control and not totals['adjacent']):
            raise ValueError('Missing or inconsistent range decisions')
        built, reused = totals.get('built', 0), totals.get('reused', 0)
        if (not 0 <= reused <= totals['skipped'] or not 0 <= built <= totals['denied']
                or reused and not built or mode == 'shadow' and built):
            raise ValueError('Inconsistent range membership counters')
        if totals.get('nativePasses', 0) < native_passes:
            raise ValueError('Missing native range passes')
        if (require_runs or require_bypass) and mode == 'apply0' and (
                not probe or not changes or per_chunk < 16 or not adjacent or reused * 2 < adjacent):
            raise ValueError('Expected repeated group jumps during the inactive replacement replay')
    if probe:
        score = dict(machines=count, visits=sum(row['visits'] for row in samples),
                     calls=sum(row['calls'] for row in samples), maxRuns=max(row['runs'] for row in samples))
        if 'nativeVisits' in samples[0]:
            score['nativePasses'] = native_passes
        return score
    costs = [tick.get('stages', {}).get('MACHINES', {}) for tick in ticks]
    if any(cost.get('calls', 0) <= 0 or cost['cpu'] < 0 for cost in costs):
        raise ValueError('Missing machine stage timing')
    return dict(machines=count, machineCpuMsPerTick=mean(cost['cpu'] for cost in costs) / 1e6,
                timing=pooled([ticks]))


def range_costs(groups):
    result = {}
    for size, arms in sorted(groups.items()):
        if set(arms) != {'off', 'apply0'} or len(arms['off']) < 2 or len(arms['off']) != len(arms['apply0']):
            raise ValueError('Range timing needs repeated balanced off and apply windows per size')
        report = {}
        for mode, batches in arms.items():
            owner = [mean(row['ownerCpu'] for row in batch) / 1e6 for batch in batches]
            machines = [mean(row['stages']['MACHINES']['cpu'] for row in batch) / 1e6 for batch in batches]
            report[mode] = dict(machine=mean(machines), machineWindows=machines, ownerWindows=owner, **pooled(batches))
        controls = report['off']['ownerWindows']
        report['ownerSavedMs'] = report['off']['owner'] - report['apply0']['owner']
        report['ownerControlSpreadMs'] = max(controls) - min(controls)
        report['machineSavedMs'] = report['off']['machine'] - report['apply0']['machine']
        result[size] = report
    return result


def windows(directory, require_runs=False, pool_range=False, require_bypass=False):
    paths = sorted(directory.glob('*-ticks.json'), key=lambda path: int(path.name.split('-')[0]))
    modes = [path.name.split('-')[1] for path in paths]
    count = len(modes)
    loaded, _, options = environment(directory, modes)
    flight = options.get('distanceFlight') == 'true'
    if not count or sum((flight, 'range' in options)) != 1:
        raise ValueError('Choose either lab.distanceFlight or lab.range')
    if any(mode != 'off' for mode in modes) and (flight or options.get('site') != 'range'):
        raise ValueError('Only the range replay supports live controls')
    if (require_runs or require_bypass or pool_range) and (flight or options.get('site') != 'range' or 'apply0' not in modes):
        raise ValueError('Expected a live range replay')
    if pool_range and options.get('rangeProbe') == 'true':
        raise ValueError('Do not pool instrumented range probes as timings')
    if not flight:
        sizes = [int(size) for size in options['range'].split(',')]
        if len(sizes) != count:
            raise ValueError('Expected one machine count per window')
    scores = []
    groups = defaultdict(lambda: defaultdict(list))
    for phase, mode in enumerate(modes):
        prefix = f'{phase}-{mode}'
        ticks = json.loads((directory / f'{prefix}-ticks.json').read_text())
        if len(ticks) != int(options.get('ticks', 240)):
            raise ValueError(f'Incomplete window {phase}')
        if flight:
            capture = json.loads((directory / f'{phase}-off-distance.json').read_text())
            scores.append(screen(capture, ticks, options.get('distanceOrder') == 'true'))
        else:
            samples = json.loads((directory / f'{prefix}-range.json').read_text())
            totals = None
            if mode != 'off':
                trace = json.loads((directory / f'{prefix}-trace.json').read_text())
                enabled = {site: value for site, value in trace['modes'].items() if value != 'OFF'}
                if enabled != {'RANGE': mode.rstrip('0').upper()}:
                    raise ValueError('Expected isolated range site')
                totals = trace['range']
            score = range_window(samples, ticks, sizes[phase], options.get('rangeProbe') == 'true', mode,
                                 options.get('rangeActive') == 'true', options.get('rangeChanges') == 'true', totals,
                                 require_runs, require_bypass)
            if options.get('site') == 'range':
                score.update(mode=mode, decisions=totals)
            if pool_range:
                groups[score['machines']][mode].append(ticks)
            scores.append(score)
    result = dict(loaded=loaded, windows=scores)
    if pool_range:
        result.update(active=options.get('rangeActive') == 'true', bySize=range_costs(groups))
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', type=Path)
    flags = parser.add_mutually_exclusive_group()
    flags.add_argument('--require-runs', action='store_true', help='Require cached jumps in the range replacement audit')
    flags.add_argument('--require-bypass', action='store_true', help='Require cached jumps and native passes after active ticks')
    flags.add_argument('--pool-range', action='store_true', help='Compare repeated off/apply timings by machine count')
    args = parser.parse_args()
    print(json.dumps(windows(args.directory, args.require_runs, args.pool_range, args.require_bypass), indent=2))
