"""Screen whole path searches for advance notice. No match here authorizes a cached path."""
import argparse
from collections import Counter
import json
from pathlib import Path
from statistics import median

from chronos_compare import measured_work
from chronos_trials import environment, pooled


def multi_target_report(searches, tick_count):
    """Screen partial searches for repeated inputs, ignoring target order and mob identity."""
    history = set()
    groups = {}
    for search in searches:
        size = len(search['targets'])
        if size < 2:
            continue
        group = groups.setdefault(size, Counter())
        group[search['outcome']] += 1
        if search['outcome'] != 'partial':
            continue
        group['cpu'] += search['cpu']
        key = (search['revision'], search['origin'], tuple(sorted(search['targets'])), search['range'],
               search['tolerance'], search['multiplier'], search['limit'])
        if key in history:
            group['repeated'] += 1
        history.add(key)
    return {size: dict(reached=group['reached'], missing=group['missing'], partial=group['partial'],
                       repeatedPartial=group['repeated'], partialCpuMsPerTick=group['cpu'] / tick_count / 1e6)
            for size, group in groups.items()}


def floor_report(searches, tick_count):
    """Count ordered neighbor comparisons, not paths or ticks avoided."""
    counts = ('calls', 'context', 'edge', 'conflict', 'clear', 'mismatch', 'closed', 'crossChunk')
    times = ('screenNanos', 'clearNanos', 'otherNanos', 'compareNanos')
    totals = Counter()
    first = None
    for search in searches:
        expected = search['ground'] and len(search['targets']) == 5
        if expected != ('floor' in search):
            raise ValueError('Incomplete or misplaced floor probe')
        if not expected:
            continue
        row = search['floor']
        if (any(type(row.get(key)) is not int or row[key] < 0 for key in counts + times)
                or row['calls'] != row['context'] + row['edge'] + row['conflict'] + row['clear']
                or max(row['mismatch'], row['crossChunk']) > row['clear'] or row['closed'] > 8 * row['clear']
                or bool(row['mismatch']) != bool(row.get('firstDifference'))
                or sum(row[key] for key in times) > search['elapsed']
                or not row['clear'] and (row['clearNanos'] or row['compareNanos'])
                or row['calls'] == row['clear'] and row['otherNanos']):
            raise ValueError('Invalid floor comparison or overlapping expansion timers')
        if row['mismatch'] and first is None:
            first = dict(tick=search['tick'], subject=search['subject'], reason=row['firstDifference'])
        totals.update({key: row[key] for key in counts + times})
        totals['searches'] += 1
        totals['mixed'] += int(0 < row['clear'] < row['calls'])
    return dict(searches=totals['searches'], mixed=totals['mixed'], firstDifference=first,
                expansions={key: totals[key] for key in counts},
                elapsedMsPerTick={key.removesuffix('Nanos'): totals[key] / tick_count / 1e6 for key in times})


def deadline_report(capture, ticks):
    """Match a forecast once, to the next scan of the same AcquirePoi behavior."""
    searches, deadlines = capture['searches'], capture['deadlines']
    notices = deadlines['notices']
    uses = {}
    seen = set()
    for use in deadlines['uses']:
        index, search = use['notice'], use['search']
        if not 0 <= index < len(notices) or not 0 <= search < len(searches) or index in uses or search in seen:
            raise ValueError('Invalid or reused POI notice')
        uses[index] = search
        seen.add(search)
    reasons, leads, candidates = Counter(), [], []
    matched_cpu = 0
    last_source = -1
    for index, notice in enumerate(notices):
        source = notice['source']
        if not last_source < source < len(searches):
            raise ValueError('Missing or reordered POI source')
        last_source = source
        before = searches[source]
        if (before['outcome'] != 'partial' or len(before['targets']) != 5 or len(set(notice['targets'])) != 5
                or len(notice['targets']) != 5 or notice['captured'] < before['started'] + before['elapsed']
                or not 20 <= notice['due'] - before['tick'] <= 39):
            raise ValueError('Invalid POI forecast')
        if index not in uses:
            reasons['pastWindow' if notice['due'] + 1 > ticks[-1]['serverTick'] else 'unused'] += 1
            continue
        actual = searches[uses[index]]
        if (uses[index] <= source or actual['subject'] != before['subject']
                or notice['captured'] >= actual['started']):
            raise ValueError('POI notice must precede the same villager’s search')
        if notice['due'] != actual['tick']:
            reasons['differentTick'] += 1
        elif before['revision'] != actual['revision']:
            reasons['gateEdit'] += 1
        elif before['origin'] != actual['origin']:
            reasons['moved'] += 1
        elif sorted(notice['targets']) != sorted(actual['targets']):
            reasons['differentTargets'] += 1
        elif (any(before[key] != actual[key] for key in ('range', 'tolerance', 'multiplier', 'limit'))
              or any(not row['ground'] or not row['onGround'] or row['nodes'][:1] != [row['origin']]
                     for row in (before, actual))):
            reasons['differentContext'] += 1
        else:
            reasons['candidate'] += 1
            matched_cpu += actual['cpu']
            leads.append(actual['tick'] - before['tick'])
            candidates.append(actual)
    result = dict(scans=deadlines['scans'], overflow=deadlines['overflow'], offered=len(notices), outcomes=reasons,
                  medianLeadTicks=median(leads) if leads else None, candidateCpuMsPerTick=matched_cpu / len(ticks) / 1e6)
    if any('floor' in search for search in searches):
        result['candidateFloor'] = floor_report(candidates, len(ticks))
    return result


def route_report(trace, workers, tick_count):
    """Separate a prospective comparison from a replacement of the native search."""
    lane, routes, stats = trace['lane'], trace['routes'], trace['stats']['ROUTES']
    if (trace['modes']['ROUTES'] != 'SHADOW' or trace['modes']['POI'] != 'APPLY'
            or trace['modes']['GROUND'] != 'APPLY' or not trace['terrain']['lazy'] or lane['workers'] != workers):
        raise ValueError('Expected shadow searches with indexed POI and inline ground')
    outcomes = stats['outcomes']
    matched = outcomes.get('matched', 0)
    names = routes['workers']
    permitted = {f'Chronos-{index + 1}' for index in range(workers)} if workers else {'Server thread'}
    if (sum(outcomes.values()) != stats['calls'] or not names.keys() <= permitted or sum(names.values()) != matched
            or not matched <= lane['completed'] <= lane['submitted'] or lane.get('kernelCpu') != lane.get('unusedCpu')):
        raise ValueError('Inconsistent shadow route receipts')
    costs = dict(forecast=routes['forecastNanos'], prepare=routes['prepareNanos'] + lane.get('arbitrationNanos', 0), check=stats['nanos'],
                 matchedNative=routes['matchedNativeNanos'], kernel=lane['kernelNanos'], queue=lane['queueNanos'])
    return dict(outcomes=outcomes, workers=names, compared=matched + sum(count for reason, count in outcomes.items()
                                                                       if reason.startswith('mismatch-')),
                scheduled=routes['scheduled'], pending=routes['pending'], expired=routes['expired'],
                invalidated=routes['invalidated'], declined=routes['declined'], submitted=lane['submitted'],
                completed=lane['completed'], batches=routes['batches'], highWater=lane['highWater'],
                elapsedMsPerTick={key: value / tick_count / 1e6 for key, value in costs.items()},
                kernelCpuMsPerTick=None if 'kernelCpu' not in lane else lane['kernelCpu'] / tick_count / 1e6)


def stage_report(ticks, requests, search_cpu):
    """Partition the lab interval. POI and search timers overlap the partition."""
    rows = []
    for index, (tick, request) in enumerate(zip(ticks, requests, strict=True)):
        stages = tick.get('stages', {})
        if not {'CHUNKS', 'ENTITIES', 'MACHINES'} <= stages.keys():
            raise ValueError(f'Missing server stage at tick {tick["serverTick"]}')
        if any(cost['calls'] <= 0 or min(cost['nanos'], cost['cpu']) < 0 for cost in stages.values()):
            raise ValueError('Invalid stage measurement')

        def partition(field, total):
            chunks = stages['CHUNKS'][field]
            entities = stages['ENTITIES'][field]
            machines = stages['MACHINES'][field]
            brains = stages.get('VILLAGER_BRAINS', {}).get(field, 0)
            values = dict(chunks=chunks, machines=machines, villagerBrains=brains, otherEntities=entities - brains,
                          outside=total - chunks - machines - entities)
            if min(values.values()) < 0:
                raise ValueError(f'Overlapping {field} stages at tick {tick["serverTick"]}')
            return {name: value / 1e6 for name, value in values.items()}

        rows.append(dict(serverTick=tick['serverTick'], reset=index == 0, fullMs=tick['vanillaTickNanos'] / 1e6,
                         gcMs=tick['gcMillis'], travel=tick['travel'], generation=tick['generation'],
                         cpuMs=partition('cpu', tick['ownerCpu']), elapsedMs=partition('nanos', tick['nanos']),
                         searchCpuMs=search_cpu[tick['serverTick']] / 1e6, poiCpuMs=request['poiCpu'] / 1e6,
                         brainCalls=stages.get('VILLAGER_BRAINS', {}).get('calls', 0)))

    def aggregate(group):
        result = dict(ticks=len(group), brainCalls=sum(row['brainCalls'] for row in group))
        if not group:
            return result
        for field in ('cpuMs', 'elapsedMs'):
            result[field] = {name: sum(row[field][name] for row in group) / len(group) for name in group[0][field]}
        for field in ('searchCpuMs', 'poiCpuMs'):
            result[field] = sum(row[field] for row in group) / len(group)
        return result

    ranked = sorted(rows, key=lambda row: row['fullMs'], reverse=True)
    return dict(all=aggregate(rows), over25=aggregate([row for row in rows if row['fullMs'] > 25]),
                slowest=[row for rank, row in enumerate(ranked) if rank < 5 or row['fullMs'] > 50])


def screen(capture, ticks, requests):
    timeline = {row['serverTick']: row for row in ticks}
    if not ticks or list(timeline) != list(range(ticks[0]['serverTick'], ticks[0]['serverTick'] + len(ticks))):
        raise ValueError('Missing or reordered ticks')
    if len(requests) != len(ticks):
        raise ValueError('Missing navigation request counts')
    remaining = {tick: row['calls'] for tick, row in zip(timeline, requests)}
    groups = ('all', 'partial', 'duringSetup', 'flatStart', 'previousWalk', 'previousNavigation',
              'invalidatedWalk', 'currentWalk', 'currentWalk1ms', 'changedWalk', 'changedWalk1ms',
              'repeated', 'differentRoute')
    calls, cpu, by_tick = Counter(), Counter(), Counter()
    closures = {tick: Counter() for tick, row in timeline.items() if row['closing']}
    history = {}
    last_end = None
    last_tick = ticks[0]['serverTick']
    for search in capture['searches']:
        forge_start = search['tick']
        tick, started = forge_start + 1, search['started']
        if (tick not in timeline or tick < last_tick or last_end is not None and started < last_end
                or search['elapsed'] < 0 or search['cpu'] < 0):
            raise ValueError('Search timing does not follow the owner timeline')
        last_end, last_tick = started + search['elapsed'], tick
        remaining[tick] -= 1
        if remaining[tick] < 0:
            raise ValueError(f'More searches than navigation requests on server tick {tick}')
        by_tick[tick] += search['cpu']
        previous, current = search.get('previous'), search.get('current')
        for signal in (previous, current):
            if signal and (signal['captured'] > started or signal['revision'] > search['revision']):
                raise ValueError('Signal postdates the request')
        if previous and current and previous['captured'] > current['captured']:
            raise ValueError('Reversed signal times')

        def count(group):
            calls[group] += 1
            cpu[group] += search['cpu']
            if tick in closures:
                closures[tick][group] += 1
                closures[tick][group + 'Cpu'] += search['cpu']

        count('all')
        if search['outcome'] == 'partial':
            count('partial')
        if not current:
            count('duringSetup')
        if (not search['ground'] or not search['onGround'] or len(search['targets']) != 1
                or search['nodes'][:1] != [search['origin']]):
            continue
        count('flatStart')
        target = search['targets'][0]
        key = (search['revision'], search['origin'], target, search['range'], search['tolerance'],
               search['multiplier'], search['limit'])
        route = search['outcome'], search['nodes']
        if key in history:
            count('repeated')
            if history[key] != route:
                count('differentRoute')
        history[key] = route
        if previous and previous['origin'] == search['origin']:
            if previous.get('walk') == target:
                count('previousWalk' if previous['revision'] == search['revision'] else 'invalidatedWalk')
            if previous['revision'] == search['revision'] and previous.get('navigation') == target:
                count('previousNavigation')
        if (not current or current['origin'] != search['origin'] or current.get('walk') != target
                or current['revision'] != search['revision']):
            continue
        count('currentWalk')
        lead = started - current['captured']
        if lead >= 1_000_000:
            count('currentWalk1ms')
        if previous and previous.get('walk') != target:
            count('changedWalk')
            if lead >= 1_000_000:
                count('changedWalk1ms')
    busiest = max(by_tick, key=by_tick.get, default=None)
    result = dict(ticks=len(ticks), startSignals=capture['startSignals'], endSignals=capture['endSignals'],
                  busiestTick=busiest, busiestCpuMs=by_tick[busiest] / 1e6,
                  closures=[dict(serverTick=tick, calls=row['all'], cpuMs=row['allCpu'] / 1e6,
                                 previousWalk=row['previousWalk'], changedWalk=row['changedWalk'],
                                 changedWalk1ms=row['changedWalk1ms'], changedCpuMs=row['changedWalkCpu'] / 1e6)
                            for tick, row in closures.items()],
                  groups={name: dict(calls=calls[name], cpuMs=cpu[name] / 1e6,
                                     cpuMsPerTick=cpu[name] / len(ticks) / 1e6) for name in groups})
    if any('stages' in tick for tick in ticks):
        result['stages'] = stage_report(ticks, requests, by_tick)
    return result


def windows(directory):
    paths = sorted(directory.glob('*-ticks.json'), key=lambda path: int(path.name.split('-')[0]))
    modes = [path.name.split('-')[1] for path in paths]
    loaded, _, options = environment(directory, modes)
    if not modes or options.get('searchDemand') != 'true':
        raise ValueError('Run a village fixture with lab.searchDemand=true')
    selected = {int(value) for value in options['stageWindows'].split(',')} if 'stageWindows' in options else set()
    scores = {}
    for phase, (path, mode) in enumerate(zip(paths, modes)):
        prefix = f'{phase}-{mode}'
        ticks = json.loads(path.read_text())
        if path.name != f'{prefix}-ticks.json' or len(ticks) != int(options.get('ticks', 240)):
            raise ValueError(f'Incomplete window {prefix}')
        capture = json.loads((directory / f'{prefix}-searches.json').read_text())
        requests = json.loads((directory / f'{prefix}-requests.json').read_text())
        score = dict(screen(capture, ticks, requests), timing=pooled([ticks]))
        if options.get('floorProbe') == 'true':
            score['floor'] = floor_report(capture['searches'], len(ticks))
            if not score['floor']['expansions']['calls']:
                raise ValueError(f'No five-target walk expansions recorded for {prefix}')
        elif any('floor' in search for search in capture['searches']):
            raise ValueError(f'Unexpected floor comparison for {prefix}')
        if (options.get('poiDeadlines') == 'true') != ('deadlines' in capture):
            raise ValueError(f'Unexpected POI deadline coverage for {prefix}')
        if 'deadlines' in capture:
            score['deadlines'] = deadline_report(capture, ticks)
        if mode.startswith('routeshadow'):
            trace = json.loads((directory / f'{prefix}-trace.json').read_text())
            score['routeShadow'] = route_report(trace, int(mode.removeprefix('routeshadow') or 0), len(ticks))
        if (phase in selected) != ('stages' in score):
            raise ValueError(f'Unexpected stage coverage for {prefix}')
        if selected:
            score['multiTarget'] = multi_target_report(capture['searches'], len(ticks))
            villages = json.loads((directory / f'{prefix}-village.json').read_text())
            score['village'] = Counter()
            for base in villages:
                score['village'].update(base)
            if phase in selected and not score['stages']['all']['brainCalls']:
                raise ValueError(f'No villager brains recorded for {prefix}')
            if int(options.get('workshop', 0)):
                shop = json.loads((directory / f'{prefix}-workshop.json').read_text())
                score['workshop'] = measured_work(shop)
        scores[prefix] = score
    return dict(loaded=loaded, windows=scores)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', type=Path)
    print(json.dumps(windows(parser.parse_args().directory), indent=2))
