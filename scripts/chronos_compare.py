#!/usr/bin/env python3
"""Compare paired Chronos lab observations and summarize independent timing windows."""
import argparse
from collections import Counter, defaultdict
import csv
from itertools import zip_longest
import json
import re
from math import ceil, isfinite
from pathlib import Path
from statistics import mean, median
import sys


def overlaps(spans):
    jobs = sorted((span for span in spans if span.get('prediction') and span['reason'] == 'accepted'
                   and span['mode'] == 'APPLY'), key=lambda span: span['prediction']['start'])
    active = []
    for current in jobs:
        job = current['prediction']
        active = [entry for entry in active if entry['prediction']['end'] > job['start']]
        for other in active:
            prior = other['prediction']
            if job['worker'] == prior['worker'] or all(current[key] == other[key] for key in ('dimension', 'chunkX', 'chunkZ')):
                continue
            yield other, current, min(prior['end'], job['end']) - job['start']
        active.append(current)


SINK = 'net.minecraft.world.entity.ai.behavior.MoveToTargetSink'
WALK = ':net.minecraft.world.entity.npc.Villager:net.minecraft.world.level.pathfinder.WalkNodeEvaluator'


def ground_proof(trace):
    """Join jobs to real use slots, then intersect distinct execution intervals, never use counts."""
    terrain = trace.get('terrain', {})
    if terrain.get('mismatch') or terrain.get('outcomes', {}).get('mismatch'):
        raise ValueError('ground shadow mismatch')
    if not terrain or trace.get('modes', {}).get('GROUND') != 'APPLY' or not trace['lane']['workers']:
        return None
    if trace['dropped'] or terrain['droppedUses'] or terrain['droppedJobs'] or not trace['spans']:
        return None
    requests = {}
    for span in trace['spans']:
        if span['site'] != 'GROUND':
            continue
        values = dict(part.split('=', 1) for part in span['output'].split(','))
        request = int(values['request'])
        if request in requests:
            raise ValueError('duplicate request')
        requests[request] = span, int(values['hazards']), int(values['searches'])
    jobs, executions = {}, set()
    for job in terrain['jobs']:
        identity = job['job']
        if identity <= 0 or identity in jobs:
            raise ValueError('duplicate ground job')
        jobs[identity] = job
        timing = job.get('timing')
        if timing:
            execution = timing['worker'], timing['start']
            if execution in executions:
                raise ValueError('duplicate ground execution')
            executions.add(execution)
    consumers, all_requests = defaultdict(set), defaultdict(set)
    subjects, calls, last = {}, Counter(), Counter()
    same_tick = Counter()
    for use in terrain['uses']:
        if use['reason'] != 'applied':
            continue
        search, identity = use['search'], use['job']
        request, tick = search['request'], search['tick']
        if identity not in jobs or request not in requests:
            raise ValueError('orphan ground use')
        job = jobs[identity]
        span, hazards, searches = requests[request]
        timing = job.get('timing')
        submitted = requests.get(job['request'])
        end_slot = use['slot'] + use['calls'] - 1
        if (not timing or not submitted or not re.fullmatch(r'Chronos-\d+', timing['worker'])
                or job['tile'] != use['tile'] or job['source'] != use['source']
                or span['dimension'] != job['tile']['area']['dimension']
                or not submitted[0]['start'] <= timing['queued'] <= submitted[0]['end']
                or not submitted[0]['tick'] == job['tick'] == timing['submitted'] <= tick <= timing['deadline']
                or job['tick'] == tick and (not terrain.get('burst') or job['request'] >= request
                                              or submitted[0]['end'] > span['start'])
                or not timing['queued'] <= timing['start'] < timing['end'] <= use['time']
                or job['retired'] >= 0 and (job['retired'] < tick or job.get('retiredAt', -1) <= use['time'])
                or span['mode'] != 'APPLY' or span['tick'] != tick or not span['start'] <= use['time'] <= span['end']
                or span['input'] != search['caller'] + WALK or searches != 1
                or subjects.setdefault(search['subject'], span['lifetime']) != span['lifetime']
                or not last[request] < use['slot'] <= end_slot <= hazards):
            raise ValueError(f'invalid ground use job={identity} request={request}')
        last[request] = end_slot
        calls[identity] += use['calls']
        all_requests[identity].add(request)
        if search['caller'] == SINK:
            consumers[identity].add(request)
            if job['tick'] == tick:
                same_tick[identity] += use['calls']
    if (len(jobs) != terrain['submitted'] or sum(calls.values()) != terrain['outcomes'].get('applied', 0)
            or any(job['uses'] != calls[key] or job['requests'] != len(all_requests[key]) for key, job in jobs.items())):
        raise ValueError('inconsistent ground use totals')
    spans = [dict(**jobs[key]['tile']['area'], prediction=jobs[key]['timing'], job=key,
                  reason='accepted', mode='APPLY') for key in consumers]
    pairs = [(left['job'], right['job'], duration) for left, right, duration in overlaps(spans)]
    proof = dict(distinct=len(consumers), reused=sum(len(ids) > 1 for ids in consumers.values()),
                searches=len(set().union(*consumers.values())), pairs=len(pairs),
                best=max(pairs, key=lambda pair: pair[2], default=None))
    if terrain.get('burst'):
        proof.update(sameTickJobs=len(same_tick), sameTickCalls=sum(same_tick.values()))
    return proof


def poi_proof(trace, replay=False):
    mode = trace['modes']['POI']
    counters = trace['poi']
    calls = [span for span in trace['spans'] if span['site'] == 'POI']
    expected = {'APPLY': 'applied', 'SHADOW': 'matched'}[mode]
    if (trace['dropped'] or counters['unsafe'] or not calls or not 0 < counters['hits'] <= counters['columns']
            or len(calls) != counters['queries'] or counters['columns'] != 81 * len(calls)
            or not 0 <= counters['results'] <= 5 * len(calls) or sum(call['size'] for call in calls) != counters['hits']
            or sum(call['end'] - call['start'] for call in calls) != counters['nanos']
            or (replay and (len(calls) != 7 or not counters['invalidations'] or counters['results'] < 7))):
        raise ValueError('Incomplete or unsafe POI capture')
    slots = Counter()
    for call in calls:
        slots[call['lifetime']] += 1
        if (call['mode'] != mode or call['reason'] != (expected if call['size'] else 'miss')
                or not 0 <= call['size'] <= 81 or call.get('prediction') or call['input'] != 'acquire'
                or call['output'] != 'closest-five' or call['slot'] != slots[call['lifetime']]
                or call['dimension'] != 'minecraft:overworld' or call['end'] < call['start']):
            raise ValueError('Incorrect POI attribution')
    return mode, counters


def verify_poi(directory):
    for mode in ('shadow', 'apply'):
        path = directory / f'poi-{mode}.json'
        observed, counters = poi_proof(json.loads(path.read_text()), replay=True)
        if observed != mode.upper():
            raise ValueError('Incorrect POI replay mode')
        print(path.name, counters)
    observed = set()
    for path in sorted(directory.glob('*-trace.json')):
        trace = json.loads(path.read_text())
        if trace['modes'].get('POI') in ('APPLY', 'SHADOW'):
            mode, counters = poi_proof(trace)
            observed.add(mode)
            print(path.name, counters)
    if observed != {'APPLY', 'SHADOW'}:
        raise ValueError('Missing live POI shadow or apply')


def verify_ground(directory, burst=False):
    proved = False
    for path in sorted(directory.glob('*-trace.json')):
        result = ground_proof(json.loads(path.read_text()))
        print(path.name, result if result is not None else 'no complete ground worker apply capture')
        if result and result['pairs'] and result['reused'] and (not burst or result.get('sameTickCalls')):
            proved = True
    if not proved:
        raise ValueError('No accepted cross-chunk ground overlap and cross-search reuse')


def verify_routes(directory, burst=False):
    reference = directory / 'routes-off.csv'
    modes = [('shadow', ('matched', 'changed')), ('lazy', ('lazy', 'unsupported')),
             ('memo', ('applied', 'changed')), ('workers', ('applied', 'changed', 'pending'))]
    if burst or any(directory.glob('routes-burst*')):
        modes.extend([('burstshadow', ('matched',)), ('burst', ('seam', 'lazy', 'unsupported')),
                      ('burstworkers', ('applied', 'lazy', 'seam'))])
    for mode, required in modes:
        count = compare(reference, directory / f'routes-{mode}.csv')
        trace = json.loads((directory / f'routes-{mode}.json').read_text())
        terrain = trace['terrain']
        outcomes = terrain['outcomes']
        if (terrain.get('mismatch') or outcomes.get('mismatch') or not all(outcomes.get(key) for key in required)
                or bool(terrain.get('burst')) != mode.startswith('burst')
                or (trace['modes']['GROUND'] != ('SHADOW' if mode.endswith('shadow') else 'APPLY'))
                or bool(trace['lane']['workers']) != (mode in ('workers', 'shadow', 'burstworkers'))):
            raise ValueError(f'{mode}: incomplete route exercise or mismatch: {outcomes}')
        print(f'{mode}: {count} matching route rows, {outcomes}')


def compare(reference, candidate):
    with reference.open() as left, candidate.open() as right:
        count = 0
        for count, (expected, actual) in enumerate(zip_longest(left, right), 1):
            if expected == actual:
                continue
            if not expected or not actual:
                raise ValueError(f'row {count}: missing observation')
            fields = expected.strip().split(',')
            for column, (before, after) in enumerate(zip_longest(fields, actual.strip().split(','))):
                if before != after:
                    raise ValueError(f'{candidate.name} row {count}, {fields[:2]}, column {column}: {before} != {after}')
        if not count:
            raise ValueError('empty observations: run with --jvm=-Dlab.parity=true')
        return count


def goal_records(path, villages, ticks):
    bases = json.loads(path.read_text())
    if len(bases) != len(villages):
        raise ValueError(f'{path.name}: missing base')
    records = {}
    for area, (goals, totals) in enumerate(zip(bases, villages)):
        if len(goals) != totals['assigned'] or sum(goal['result'] == 'arrived' for goal in goals) != totals['arrivals']:
            raise ValueError(f'{path.name}: missing goal or arrival in area {area}')
        upcoming = {}
        for goal in sorted(goals, key=lambda entry: -entry['assigned']):
            walker, begin, end, result = (goal[key] for key in ('walker', 'assigned', 'ended', 'result'))
            deadline = upcoming.get(walker, ticks)
            if not (0 <= walker < totals['walkers'] and 0 <= begin < end <= deadline and (
                    result == 'arrived' and end < ticks or
                    result == 'timeout' and end == deadline < ticks or
                    result == 'unfinished' and end == deadline == ticks)):
                raise ValueError(f'{path.name}: invalid goal {goal}')
            records[area, walker, begin] = result, end - begin
            upcoming[walker] = begin
    return records


def verify_goals(directory):
    reference = None
    for path in sorted(directory.glob('*-ticks.json')):
        prefix = path.name.removesuffix('-ticks.json')
        villages = json.loads((directory / f'{prefix}-village.json').read_text())
        records = goal_records(directory / f'{prefix}-goals.json', villages, len(json.loads(path.read_text())))
        if not any(result == 'arrived' for result, _ in records.values()):
            raise ValueError(f'{prefix}: no completed goals')
        if reference is None:
            reference = records
        else:
            for key in sorted(reference.keys() | records.keys()):
                if reference.get(key) != records.get(key):
                    raise ValueError(f'{prefix}: goal {key} changed {reference.get(key)} -> {records.get(key)}')
    if not reference:
        raise ValueError('No goal windows')


def summary(path, *, include_trace=True):
    rows = json.loads(path.read_text())
    clock = 'vanillaTickNanos' if 'vanillaTickNanos' in rows[0] else 'nanos'
    times = sorted(row[clock] / 1e6 for row in rows)
    result = {'clock': clock, 'ticks': len(rows), 'mean_ms': mean(times), 'max_ms': max(times)}
    if 'nanos' in rows[0]:
        result['probe_ms'] = mean(row['nanos'] for row in rows) / 1e6
    if 'sensorNanos' in rows[0]:
        sensors = sorted(row['sensorNanos'] / 1e6 for row in rows)
        result['sensors_ms'] = mean(sensors)
        result['sensors_p95_ms'] = sensors[ceil(.95 * len(sensors)) - 1]
    if 'sensorCpu' in rows[0]:
        result['sensor_cpu_ms'] = mean(row['sensorCpu'] for row in rows) / 1e6
    result['heap_end_mib'] = rows[-1]['usedHeap'] / (1 << 20)
    result['heap_peak_mib'] = max(row['usedHeap'] for row in rows) / (1 << 20)
    interactions = path.parent / 'interactions.json'
    if interactions.exists():
        window = path.name.removesuffix('-ticks.json')
        requests = [request for request in json.loads(interactions.read_text())
                    if f"{request['phase']}-{request['mode']}" == window]
        result['menus'] = Counter(request['result'] for request in requests)
        opened = sorted(request['nanos'] for request in requests if request['result'] == 'opened')
        if opened:
            result['menu_p95_ms'] = opened[ceil(.95 * len(opened)) - 1] / 1e6
    for percentile in (50, 95, 99, 99.9):
        result[f'p{percentile}_ms'] = times[ceil(len(times) * percentile / 100) - 1]
    for threshold in (50, 100):
        result[f'over_{threshold}'] = sum(value > threshold for value in times)
    if 'generation' in rows[0]:
        normal = sorted(row[clock] / 1e6 for row in rows if not row['travel'] and not row['generation'])
        result['scheduled'] = len(rows) - len(normal)
        if normal:
            result['normal'] = dict(p95=normal[ceil(.95 * len(normal)) - 1], maximum=max(normal),
                                    over100=sum(value > 100 for value in normal))
    for field in ('ownerCpu', 'processCpu', 'ownerBytes', 'gcMillis'):
        result[field] = mean(row[field] for row in rows) / (1e6 if field.endswith('Cpu') else 1)
    if len(rows) > 1 and 'wallNanos' in rows[1]:
        intervals = rows[1:]
        result['tps'] = 1e9 / mean(row['wallNanos'] for row in intervals)
        result['process_interval_ms'] = mean(row['intervalCpu'] for row in intervals) / 1e6
        probes = sorted(row['interactionNanos'] for row in rows)
        result['lookup_p95_us'] = probes[ceil(len(rows) * .95) - 1] / 1000
    if len(rows) > 1 and 'intervalOwner' in rows[0]:
        result['interval_owner_ms'] = mean(row['intervalOwner'] for row in rows[1:]) / 1e6
        result['nearby_ticks'] = sum(row['nearbyPlayers'] > 0 for row in rows)
    work = path.with_name(path.name.replace('-ticks.json', '-work.json'))
    if work.exists():
        counts = json.loads(work.read_text())
        result['work'] = counts
        result['calls_per_tick'] = counts['sensorCalls'] / len(rows)
        if 'tps' in result:
            result['calls_per_second'] = result['calls_per_tick'] * result['tps']
            if 'smelts' in counts:
                result['smelts_per_second'] = counts['smelts'] / len(rows) * result['tps']
    village = path.with_name(path.name.replace('-ticks.json', '-village.json'))
    if village.exists():
        result['village'] = totals = Counter()
        villages = json.loads(village.read_text())
        for base in villages:
            totals.update(base)
        goals = village.with_name(village.name.replace('-village.json', '-goals.json'))
        if goals.exists():
            records = goal_records(goals, villages, len(rows))
            result['goals'] = Counter(status for status, _ in records.values())
            arrivals = sorted(latency for status, latency in records.values() if status == 'arrived')
            if arrivals:
                result['arrival_p95_ticks'] = arrivals[ceil(.95 * len(arrivals)) - 1]
                result['arrival_median_ticks'] = median(arrivals)
    requests = path.with_name(path.name.replace('-ticks.json', '-requests.json'))
    if requests.exists():
        samples = json.loads(requests.read_text())
        if len(samples) != len(rows):
            raise ValueError(f'{requests.name}: misaligned request samples')
        result['walks'] = walks = Counter()
        for sample in samples:
            if sample['calls'] != sample['reached'] + sample['partial'] + sample['missing']:
                raise ValueError(f'{requests.name}: missing result')
            if 'poiQueries' in samples[0] and (not 0 <= sample.get('poiResults', -1) <= 5 * sample.get('poiQueries', -1)
                                                or sample.get('poiCpu', -1) < 0):
                raise ValueError(f'{requests.name}: missing or invalid villager POI result')
            walks.update({key: value for key, value in sample.items() if key != 'longest'})
        if all('longest' in sample for sample in samples):
            walks['longest'] = max(sample['longest'] for sample in samples)
            walks['burst'] = max(sample['nanos'] for sample in samples)
            walks['burstCpu'] = max(sample['cpu'] for sample in samples)
        closures = [index for index, row in enumerate(rows) if row.get('closing')]
        if closures:
            calls = sum(samples[index]['calls'] for index in closures)
            cpu = sum(samples[index]['cpu'] for index in closures) / 1e6
            result['closure_samples'] = [[rows[index]['ownerCpu'], rows[index][clock], samples[index]['cpu']]
                                         for index in closures]
            result['closures'] = dict(count=len(closures), calls=calls,
                                      partial=sum(samples[index]['partial'] for index in closures),
                                      ms=median(rows[index][clock] for index in closures) / 1e6,
                                      owner=median(rows[index]['ownerCpu'] for index in closures) / 1e6,
                                      mean=mean(rows[index]['ownerCpu'] for index in closures) / 1e6,
                                      walker=cpu / len(closures), perCall=cpu / calls if calls else None,
                                      over50=sum(rows[index][clock] > 50_000_000 for index in closures))
        for part, subset in [('cold', rows[:100]), ('steady', rows[100:])]:
            if not subset:
                continue
            durations = sorted(row[clock] / 1e6 for row in subset)
            result[part] = dict(ms=mean(durations), p95=durations[ceil(len(subset) * .95) - 1],
                                cpu=mean(row['ownerCpu'] for row in subset) / 1e6)
    saves = path.with_name(path.name.replace('-ticks.json', '-saves.json'))
    if saves.exists():
        result['saveScreen'] = save_screen(json.loads(saves.read_text()), rows)
    workshop = path.with_name(path.name.replace('-ticks.json', '-workshop.json'))
    if workshop.exists():
        report = json.loads(workshop.read_text())
        result['workshop'] = {key: report[key] for key in ('stations', 'completed', 'costs')}
        result['workshop']['measured'] = measured_work(report)
        if screening := section_screen(report['costs'], len(rows)):
            result['workshop']['sectionScreen'] = screening
        if contacts := contact_screen(report['costs'], len(rows)):
            result['workshop']['contactScreen'] = contacts
        if inlet := inlet_screen(report['costs'], len(rows)):
            result['workshop']['inletScreen'] = inlet
    navigation = path.with_name(path.name.replace('-ticks.json', '-navigation.json'))
    if navigation.exists():
        routes = json.loads(navigation.read_text())
        result['navigation'] = costs = {'queries': len(routes)}
        for field in ('cells', 'nodes', 'terrainHash', 'routeHash'):
            costs[field] = sorted({route[field] for route in routes})
        for field in ('searchCpu', 'copyCpu'):
            values = [route[field] / 1000 for route in routes]
            if values:
                costs[field + '_us'] = {'mean': mean(values), 'median': median(values)}
    trace = path.with_name(path.name.replace('-ticks.json', '-trace.json'))
    if include_trace and trace.exists():
        data = json.loads(trace.read_text())
        result['dropped'] = data['dropped']
        result['poi'] = data.get('poi')
        result['forage'] = data.get('forage')
        result['operations'] = sorted(data['stats'].items(), key=lambda pair: -pair[1]['nanos'])
        result['captured'] = Counter(span['reason'] for span in data['spans'])
        result['lane'] = data.get('lane')
        result['ground'] = data.get('ground', {}).get('counts')
        result['terrain'] = {key: value for key, value in data.get('terrain', {}).items() if key not in ('jobs', 'uses')}
        result['ground_proof'] = ground_proof(data)
        result['order_validation'] = data.get('orderValidation')
        result['forecasts'] = data.get('forecasts')
        pairs = [duration for _, _, duration in overlaps(data['spans'])]
        result['accepted_overlaps'] = len(pairs)
        result['max_overlap_us'] = max(pairs, default=0) / 1000
        previous, runs, intervals = {}, Counter(), []
        for span in data['spans']:
            key = span['site'], span['lifetime']
            last = previous.get(key)
            previous[key] = span
            if not last:
                continue
            if span['site'] in ('ITEMS', 'LIVING', 'FORAGE'):
                intervals.append(span['tick'] - last['tick'])
            elif span['site'] in ('FURNACE', 'SMOKER') and last['output'] == span['input']:
                before = list(map(int, span['input'].split(':')))
                after = list(map(int, span['output'].split(':')))
                if before[0] - 1 == after[0] and before[1] + 1 == after[1] and before[2:] == after[2:]:
                    runs[key] += 1
                    result['longest_quiet'] = max(result.get('longest_quiet', 0), runs[key])
                    continue
                runs[key] = 0
            else:
                runs[key] = 0
        result['sensor_interval_ticks'] = Counter(intervals)
    return result


def forage_proof(trace, ticks):
    spans = [span for span in trace['spans'] if span['site'] == 'FORAGE']
    stats = trace['stats']['FORAGE']
    mode, lane = trace['modes']['FORAGE'], trace['lane']
    if (trace['dropped'] or not spans or len(spans) != stats['calls'] or mode not in ('SHADOW', 'APPLY')
            or Counter(span['reason'] for span in spans) != stats['outcomes'] or 'mismatch' in stats['outcomes']
            or sum(span['size'] for span in spans) != stats['units']):
        raise ValueError('Incomplete or divergent forage capture')
    seen, previous = set(), {}
    for span in spans:
        prior = previous.get(span['lifetime'])
        previous[span['lifetime']] = span
        if span['tick'] not in ticks or span['mode'] != mode or span['slot'] != (prior['slot'] + 1 if prior else 1):
            raise ValueError('Invalid forage use slot')
        job = span.get('prediction')
        if span['reason'] not in ('accepted', 'worker-matched'):
            if job:
                raise ValueError('Worker attributed to synchronous order')
            continue
        if (not job or not prior or span['tick'] - prior['tick'] != 20 or prior['dimension'] != span['dimension']
                or not 256 <= span['size'] <= 2048 or prior['size'] != span['size'] or prior['input'] != span['input']
                or (mode == 'APPLY') != (span['reason'] == 'accepted') or not re.fullmatch(r'Chronos-[1-9]\d*', job['worker'])
                or job['submitted'] != span['tick'] - 1 or job['deadline'] != span['tick']
                or not prior['end'] <= job['queued'] <= job['start'] < job['end'] <= span['start']
                or (job['worker'], job['start']) in seen):
            raise ValueError('Invalid forage prediction')
        seen.add((job['worker'], job['start']))
    if lane['workers'] and (not seen or len(seen) > lane['completed'] or not lane.get('kernelCpu')):
        raise ValueError('No measured worker result')
    if not lane['workers'] and (seen or lane['submitted'] or not trace['forage']['inlineNanos']):
        raise ValueError('Invalid inline baseline')
    return dict(orders=len(seen), pairs=sum(1 for _ in overlaps(spans)))


def replay_turns(group, waiting, distance_only):
    """Reconstruct a one-slot deadline from arrival order and earlier decisions."""
    deadline = group[0]['deadline']

    def area(job):
        return tuple(job['area'][key] for key in ('dimension', 'chunkX', 'chunkZ'))

    def shadow(job):
        return job['source']['purpose'] == 'SHADOW'

    def prior(history, job):
        last, losses = history.get(area(job), (deadline, 0))
        return losses if not shadow(job) and 0 < deadline - last <= 20 else 0

    def rank(job):
        losses = prior(waiting, job)
        if type(job.get('misses')) is not int or job['misses'] != losses:
            raise ValueError('Invalid area loss history')
        return shadow(job), -losses if losses >= 3 else 0, job['distance'], job['arrival']

    ranked = sorted(group, key=rank)
    rounds = Counter()
    for job in ranked:
        if job['round'] != rounds[area(job)]:
            raise ValueError('Invalid chunk turn')
        rounds[area(job)] += 1
    if sorted(ranked, key=lambda job: (shadow(job), job['round'])) != group:
        raise ValueError('Invalid priority order for admitted and declined requests')
    nearest = sorted(group, key=lambda job: (shadow(job), job['round'], job['distance'], job['arrival']))
    for history, order in ((waiting, group), (distance_only, nearest)):
        for job in order:
            if shadow(job) or job['round']:
                continue
            count = prior(history, job)
            history.pop(area(job), None)
            if job is not order[0]:
                if len(history) == 256:
                    history.pop(next(iter(history)))
                history[area(job)] = deadline, count + 1
    return nearest[0] is not group[0]


def admission_proof(trace, shared=False):
    lane, log = trace['lane'], trace['admissions']
    if lane['jobLimit'] != 1 or lane['highWater'] != 1 or log['dropped'] or not log['groups']:
        raise ValueError('Expected a complete one-slot admission trace')
    uses = {span['prediction']['queued']: span for span in trace['spans']
            if span['site'] == 'FORAGE' and span['reason'] in ('accepted', 'worker-matched')}
    deadlines, reservations = set(), set()
    denied = reordered = linked = cross_chunk = mixed = mixed_used = contested = 0
    aging = 'promoteAfter' in log
    if aging and (log['promoteAfter'] != 3 or len(log['groups']) != lane['submitted']):
        raise ValueError('Missing reservations or unexpected promotion threshold')
    waiting, distance_only, last = {}, {}, None
    promoted = promoted_uses = max_losses = max_distance_losses = 0
    live = trace['modes']['FORAGE'] == 'APPLY'
    sensor = dict(site='FORAGE', purpose='LIVE' if live else 'SHADOW')
    forecast = dict(site='COOKING', purpose='SHADOW')
    for group in log['groups']:
        if (not group or not aging and (len(group) < 2 or any('misses' in job for job in group))
                or sorted(job['arrival'] for job in group) != list(range(len(group)))
                or any(job['inherited'] or job.get('distance') is None or not isfinite(job['distance']) or job['distance'] < 0
                       or job['deadline'] != group[0]['deadline'] for job in group)):
            raise ValueError('Invalid competition for a single deadline')
        cooking = [job for job in group if job.get('source') == forecast]
        if (shared or aging) and (len(cooking) > 1 or any(job.get('source') not in (sensor, forecast) for job in group)):
            raise ValueError('Unexpected source or live/shadow classification')
        if not shared and cooking:
            raise ValueError('Use --verify-shared for cooking and sensor competition')
        winner = group[0]
        queued, deadline = winner.get('queued'), winner['deadline']
        promotion = False
        if aging:
            if last is not None and deadline <= last:
                raise ValueError('Out-of-order deadlines')
            last = deadline
            promotion = replay_turns(group, waiting, distance_only)
            promoted += promotion
            max_losses = max(max_losses, max((losses for _, losses in waiting.values()), default=0))
            max_distance_losses = max(max_distance_losses, max((losses for _, losses in distance_only.values()), default=0))
        elif winner != min(group, key=lambda job: (live and job.get('source') == forecast, job['distance'], job['arrival'])):
            raise ValueError('Highest priority request did not get the only slot')
        if (deadline in deadlines or queued is None or queued in reservations or any(job.get('queued') is not None for job in group[1:])
                or winner['round'] != 0):
            raise ValueError('Highest priority request did not get the only slot')
        deadlines.add(deadline)
        reservations.add(queued)
        contest = len(group) > 1
        contested += contest
        mixed += contest and bool(cooking)
        denied += len(group) - 1
        first = next(job for job in group if job['arrival'] == 0)
        overtook = first != winner
        reordered += overtook
        if queued in uses:
            span = uses[queued]
            if (shared and winner['source'] != sensor or span['tick'] != deadline
                    or any(span[key] != winner['area'][key] for key in ('dimension', 'chunkX', 'chunkZ'))):
                raise ValueError('Worker use does not match admitted chunk and deadline')
            linked += contest
            promoted_uses += promotion
            mixed_used += contest and bool(cooking)
            cross_chunk += overtook and first['area'] != winner['area']
    if lane['declined'] != {'jobs': denied} or not shared and not cross_chunk:
        raise ValueError('Missing cross-chunk use or unaccounted capacity declines')
    fallback = trace['stats']['FORAGE']['outcomes'].get('budget', 0)
    if live and not fallback:
        raise ValueError('No synchronous fallback after budget exhaustion')
    result = dict(contested=contested, reordered=reordered, linked=linked, overtookOtherChunkAndLinked=cross_chunk,
                  declined=denied, budgetFallbacks=fallback)
    if aging:
        if not uses.keys() <= reservations:
            raise ValueError('Worker use without a reservation')
        result.update(promoted=promoted, promotedUses=promoted_uses, maxLosses=max_losses, distanceOnlyMaxLosses=max_distance_losses)
    if shared:
        forecasts = trace['forecasts']
        if (not mixed or live and not mixed_used or not forecasts['verified']
                or forecasts['batches'] + trace['forage']['prepared'] != lane['submitted']):
            raise ValueError('Missing mixed competition, worker use or forecast accounting')
        result.update(mixed=mixed, mixedSensorUses=mixed_used, forecastBatches=forecasts['batches'])
    return result


def shared_control(directory):
    reference = next(directory.glob('[0-9]*-off.csv'))
    with reference.open() as stream:
        steps = [int(row[0]) for row in csv.reader(stream) if row and row[0].isdigit()]
    if not steps or steps != list(range(steps[0], steps[0] + len(steps))):
        raise ValueError('Expected consecutive machine observations')
    smelts = json.loads(reference.with_name(reference.stem + '-work.json').read_text())['smelts']
    if not smelts:
        raise ValueError('No completed cooking control')
    observe = next(directory.glob('[0-9]*-observe.csv'))
    compare(reference, observe)
    for candidate in (reference, observe):
        ticks = json.loads(candidate.with_name(candidate.stem + '-ticks.json').read_text())
        work = json.loads(candidate.with_name(candidate.stem + '-work.json').read_text())
        if steps != [row['step'] for row in ticks] or work['smelts'] != smelts:
            raise ValueError(f'{candidate.name}: incomplete cooking control')
    return reference, steps, smelts


def verify_forage(directory, pressure=False, shared=False):
    results = {}
    if shared:
        pressure = True
        reference, steps, smelts = shared_control(directory)
    for ticks_path in sorted(directory.glob('*-ticks.json')):
        prefix = ticks_path.name.removesuffix('-ticks.json')
        requested = re.fullmatch(r'\d+-(apply|shadow)(\d+)', prefix)
        if not requested:
            continue
        path = directory / f'{prefix}-trace.json'
        trace = json.loads(path.read_text())
        mode = trace['modes'].get('FORAGE')
        if mode != requested[1].upper() or trace['lane']['workers'] != int(requested[2]):
            raise ValueError(f'{prefix}: inactive or misconfigured forage site')
        work = json.loads((directory / f'{prefix}-work.json').read_text())
        villages = json.loads((directory / f'{prefix}-village.json').read_text())
        ticks = json.loads(ticks_path.read_text())
        if shared:
            compare(reference, directory / f'{prefix}.csv')
            if (steps != [row['step'] for row in ticks] or work['smelts'] != smelts or trace['lane']['jobLimit'] != 1
                    or any(trace['modes'][site] != 'SHADOW' for site in ('FURNACE', 'SMOKER'))
                    or not trace['stats']['SMOKER']['outcomes'].get('matched')
                    or any('mismatch' in reason for stats in trace['stats'].values() for reason in stats['outcomes'])):
                raise ValueError(f'{prefix}: missing or divergent shared cooking control')
        if work['sensorCalls'] or not villages or not all(row['navigating'] and row['assigned'] for row in villages):
            raise ValueError('Expected active AI without scripted sensor calls')
        proof = forage_proof(trace, {row['serverTick'] for row in ticks})
        if pressure and trace['lane']['workers']:
            proof.update(admission_proof(trace, shared))
        results[mode + str(trace['lane']['workers'])] = proof
    if pressure:
        if not {'SHADOW1', 'APPLY0', 'APPLY1'} <= results.keys():
            raise ValueError('Missing one-slot shadow, inline or worker control')
        return results
    if not {'SHADOW1', 'APPLY0', 'APPLY1', 'APPLY2', 'APPLY4'} <= results.keys() or not any(
            results[key]['pairs'] for key in ('APPLY2', 'APPLY4')):
        raise ValueError('Missing forage controls or accepted cross-chunk overlap')
    return results


def verify(directory):
    reference = next(directory.glob('[0-9]*-off.csv'))
    checked = pairs = 0
    for candidate in directory.glob('[0-9]*-*.csv'):
        if not candidate.name.endswith('-off.csv') and not candidate.with_name(candidate.stem + '-trace.json').is_file():
            raise ValueError(f'{candidate.name}: missing trace')
    for path in sorted(directory.glob('*-trace.json')):
        count = compare(reference, path.with_name(path.name.replace('-trace.json', '.csv')))
        capture = json.loads(path.read_text())
        for site, totals in capture['stats'].items():
            if any('mismatch' in reason for reason in totals['outcomes']):
                raise ValueError(f'{path.name}: {site} {totals["outcomes"]}')
        accepted = [span for span in capture['spans'] if span['reason'] == 'accepted']
        seen = set()
        for span in accepted:
            job = span['prediction']
            identity = job['worker'], job['start']
            if (identity in seen or span['mode'] != 'APPLY' or span['tick'] != job['deadline']
                    or not job['queued'] <= job['start'] <= job['end'] <= span['start']):
                raise ValueError(f'{path.name}: invalid acceptance {span}')
            seen.add(identity)
        concurrent = sum(1 for _ in overlaps(capture['spans']))
        print(f'{path.name}: {count} matched rows, {len(accepted)} worker orders used, {concurrent} overlapping pairs')
        pairs += concurrent
        checked += 1
    if not checked or not pairs:
        raise ValueError('No accepted cross-chunk overlap in this capture')


def machine_proof(trace, stations, ticks):
    sites = {'PICKUP', 'BOTTLES'}
    active = {site for site in sites if trace['modes'].get(site) in ('SHADOW', 'APPLY')}
    if not active:
        return {}
    if trace['dropped']:
        raise ValueError('Incomplete machine trace')
    for site in active:
        if sum(span['site'] == site for span in trace['spans']) != trace['stats'][site]['calls']:
            raise ValueError(f'Incomplete {site} observations')
    calls = Counter()
    outcomes = defaultdict(Counter)
    for span in trace['spans']:
        site, reason = span['site'], span['reason']
        position = str(span['position'])
        if position not in stations or span['dimension'] != 'minecraft:overworld':
            continue
        if (site in ('DISPATCH', 'STANDBY') and reason in ('dispatch-skipped', 'body-avoided')
                and stations[position] in ('EMPTY_STAND', 'BREW', 'BOTTLES') and 'BOTTLES' in active):
            if (any(trace['modes'].get(required) != 'APPLY' for required in ('BOTTLES', 'STANDBY', site))
                    or span['mode'] != 'APPLY' or span['tick'] not in ticks or span['input'] != 'standby'
                    or span['output'] != 'QUIET' or (site == 'DISPATCH') != (reason == 'dispatch-skipped')):
                raise ValueError(f'Invalid standby omission at {position}')
            calls['BOTTLES', position, span['tick']] += 1
            outcomes['BOTTLES']['standby-omitted'] += 1
            continue
        if site not in active:
            continue
        applying = trace['modes'][site] == 'APPLY'
        if site == 'PICKUP':
            allowed = ('reused-empty', 'reused-occupied') if applying else ('matched',)
        else:
            allowed = ('reused' if applying else 'native', 'changed')
        if span['mode'] != trace['modes'][site] or span['tick'] not in ticks or reason not in allowed:
            raise ValueError(f'Invalid {site} observation at {position}')
        calls[site, position, span['tick']] += 1
        outcomes[site][reason] += 1
    for position, row in stations.items():
        if row in ('EMPTY_STAND', 'BREW', 'BOTTLES') and 'BOTTLES' in active:
            if any(calls['BOTTLES', position, tick] != 1 for tick in ticks):
                raise ValueError(f'Missing or repeated bottle check at {position}')
    if 'BOTTLES' in active and 'BOTTLES' in stations.values() and len(ticks) > 65:
        expected = 'reused' if trace['modes']['BOTTLES'] == 'APPLY' else 'native'
        if not outcomes['BOTTLES'][expected] or not outcomes['BOTTLES']['changed']:
            raise ValueError('No stable or changed bottles')
    if 'PICKUP' in active and 'OPEN' in stations.values() and len(ticks) > 65:
        expected = ('reused-empty', 'reused-occupied') if trace['modes']['PICKUP'] == 'APPLY' else ('matched',)
        if not all(outcomes['PICKUP'][reason] for reason in expected):
            raise ValueError('Missing pickup proof')
    return dict(outcomes)


def save_screen(census, rows):
    """Attribute observed packing CPU by server counter, including time between ticks."""
    writes = census['writes']
    if census['dropped']:
        raise ValueError('incomplete chunk save census')
    by_tick = Counter()
    sections, later = [], []
    for write in writes:
        tick = write['tick']
        if not rows[0]['serverTick'] - 1 <= tick <= rows[-1]['serverTick'] or write['ownerNanos'] < 0:
            raise ValueError('invalid save clock')
        previous = lead = cpu = 0
        for section in write['local']:
            bits = section['bits']
            if not (previous < section['ordinal'] <= write['calls'] and 4 <= bits <= 8
                    and section['bytes'] == 8 * ceil(4096 / (64 // bits))
                    and lead <= section['leadNanos'] <= write['elapsedNanos'] and section['ownerNanos'] >= 0):
                raise ValueError('invalid packed section')
            previous, lead = section['ordinal'], section['leadNanos']
            cpu += section['ownerNanos']
        if cpu > write['ownerNanos']:
            raise ValueError('packing CPU exceeds write CPU')
        if write['full'] and write['local']:
            by_tick[tick] += cpu
            sections.extend(write['local'])
            later.extend(write['local'][1:])
    peak = by_tick.most_common(1)
    return dict(writes=len(writes), fullWrites=sum(write['full'] for write in writes),
                writeCpuMs=sum(write['ownerNanos'] for write in writes) / 1e6,
                blockCalls=sum(write['calls'] for write in writes), localSections=len(sections),
                wordsBytes=sum(section['bytes'] for section in sections),
                localCpuMsPerTick=sum(by_tick.values()) / len(rows) / 1e6,
                activeCounters=len(by_tick), peakCounter=peak[0][0] if peak else None,
                peakLocalCpuMs=peak[0][1] / 1e6 if peak else 0,
                laterSections=len(later), laterCpuMsPerTick=sum(section['ownerNanos'] for section in later) / len(rows) / 1e6,
                medianLaterLeadUs=median(section['leadNanos'] for section in later) / 1000 if later else None)


def section_screen(costs, ticks):
    estimates = {}
    for name, cost in costs.items():
        probe = cost.get('sections')
        if not probe or not probe['stripes']:
            continue
        narrow = probe['stripes'] - probe['wide']
        misses = probe['misses']
        if not (0 <= misses <= probe['samples'] <= narrow <= probe['stripes']
                and misses <= probe['empty'] <= narrow - (probe['samples'] - misses)):
            raise ValueError(f'{name}: inconsistent section sample counts')
        row = estimates[name] = dict(narrow=narrow, empty=probe['empty'], sampledEmpty=misses)
        if misses:
            row['scanNs'] = probe['nativeNanos'] / misses
            row['probeNs'] = probe['directNanos'] / misses
            row['emptyOnlyMsPerTick'] = (row['scanNs'] - row['probeNs']) * probe['empty'] / ticks / 1e6
    return estimates


def contact_screen(costs, ticks):
    result = {}
    for name, cost in costs.items():
        if 'joins' not in cost:
            continue
        locked, hits, nanos = cost['lockedJoins'], cost['lockedHits'], cost['lockedNanos']
        if not 0 <= hits <= locked <= cost['joins'] or nanos < 0 or (not locked and nanos):
            raise ValueError(f'{name}: inconsistent contact probe')
        if name == 'TRAPPED' or cost['joins']:
            result[name] = dict(joins=cost['joins'], locked=locked, lockedHits=hits,
                                lockedMsPerTick=nanos / ticks / 1e6, lockedNsPerJoin=nanos / locked if locked else None)
    return result


def inlet_screen(costs, ticks):
    if 'INLET' not in costs:
        return None
    hopper = costs['INLET']
    pulls = hopper['pulls']
    failed, moved = pulls['failed'], pulls['moved']
    missed_time, moved_time = pulls['failedNanos'], pulls['movedNanos']
    if pulls['otherHandler'] or min(failed, moved, missed_time, moved_time) < 0 or not 0 < failed + moved <= hopper['calls']:
        raise ValueError('Incomplete double-chest pull census or unexpected handler')
    if (not failed and missed_time) or (not moved and moved_time) or missed_time + moved_time > hopper['nanos']:
        raise ValueError('Inconsistent double-chest pull timing')
    return dict(failed=failed, moved=moved, failedMsPerTick=missed_time / ticks / 1e6,
                movedMsPerTick=moved_time / ticks / 1e6, hopperMsPerTick=hopper['nanos'] / ticks / 1e6)


def lab_options(directory, modes):
    manifest = directory / 'lab.json'
    arguments = (json.loads(manifest.read_text())['command'] if manifest.exists()
                 else (directory.parent / 'client.args').read_text().splitlines())
    options = {}
    for arg in arguments:
        key, _, value = arg.strip('"').partition('=')
        if key.startswith('-Dlab.'):
            options[key[6:]] = value
    if options.pop('modes', '').split(',') != modes:
        raise ValueError(f'{directory}: windows do not match launch arguments')
    return options


def menu_responses(responses, phase, mode, visits):
    opened = []
    for step in visits:
        response = next(responses, None)
        if (not response or (response['phase'], response['mode'], response['elapsed']) != (phase, mode, step)
                or response['result'] != 'opened' or response['nanos'] <= 0):
            raise ValueError(f'{phase}-{mode}: expected an opened menu at {step}, got {response}')
        opened.append(response['nanos'] / 1e6)
    return opened


def visit_samples(directory):
    paths = sorted(directory.glob('*-ticks.json'), key=lambda path: int(path.name.split('-')[0]))
    modes = [path.name.split('-')[1] for path in paths]
    options = lab_options(directory, modes)
    if options.get('interact') != 'true' or int(options.get('machines', 16)) < 1:
        raise ValueError('Expected an integrated furnace interaction replay')
    local = options.get('local') == 'true'
    ticks, warmup = int(options.get('ticks', 240)), int(options.get('warmup', 80))
    travel = {step for step in range(ticks) if step == 0 or not local and (step % 200 == 0 or step % 600 == 560)}
    visits = [step for step in range(0, ticks, 40) if step not in travel]
    if not visits:
        raise ValueError('No scheduled menu requests')
    responses = iter(json.loads((directory / 'interactions.json').read_text()))
    report = {}
    for phase, (path, mode) in enumerate(zip(paths, modes)):
        prefix = f'{phase}-{mode}'
        samples = json.loads(path.read_text())
        if path.name != f'{prefix}-ticks.json' or len(samples) != ticks:
            raise ValueError(f'{prefix}: incomplete visit window')
        for step, sample in enumerate(samples):
            nearby = local or step % 600 < 560
            if (sample['step'] != warmup + step or sample['serverTick'] != samples[0]['serverTick'] + step
                    or sample['travel'] != (step in travel) or sample['nearbyPlayers'] != int(nearby)):
                raise ValueError(f'{prefix}: unexpected travel or player presence at {step}')
        report[prefix] = len(travel), menu_responses(responses, phase, mode, visits)
    if list(responses):
        raise ValueError('Unexpected extra menu response')
    return report


def menu_timings(opened):
    ordered = sorted(opened)
    return dict(opened=len(ordered), medianMs=median(ordered), p95Ms=ordered[ceil(.95 * len(ordered)) - 1],
                maxMs=ordered[-1])


def verify_visits(directory):
    return {prefix: dict(travel=travel, **menu_timings(opened))
            for prefix, (travel, opened) in visit_samples(directory).items()}


def trapped_schedule(options, identities, samples, capture):
    stagger = options.get('stagger', 'false').lower() == 'true'
    wakes = {pos: 64 + (index % 32 if stagger else 0)
             for index, (row, pos) in enumerate(identities) if row == 'TRAPPED'}
    if len(samples) <= max(wakes.values()) + 8:
        raise ValueError('Need a first transfer after every locked hopper wakes')
    if capture and capture['modes'].get('PICKUP') in ('APPLY', 'SHADOW'):
        reason = 'reused-occupied' if capture['modes']['PICKUP'] == 'APPLY' else 'matched'
        expected = Counter((pos, samples[wake]['serverTick'], reason) for pos, wake in wakes.items())
        actual = Counter()
        for span in capture['spans']:
            if span['site'] != 'PICKUP' or span['dimension'] != 'minecraft:overworld':
                continue
            pos = str(span['position'])
            if pos in wakes and span['tick'] <= samples[wakes[pos]]['serverTick']:
                actual[pos, span['tick'], span['reason']] += 1
        if actual != expected:
            raise ValueError('Expected one pickup per trapped hopper at unlock and none before')
    return wakes


def trapped_wake(event, tick, station, wake):
    enabled = tick >= wake
    sent = min(64, (tick - wake) // 8) if enabled else 0
    carried = 64 - sent if enabled else 0
    cooldown = max(0, 8 - (tick - wake - 8 * sent)) if enabled else 0
    items = f'{{Count:{carried}b,Slot:0b,id:"minecraft:carrot"}}' if carried else ''
    state, _, data = event.split(':', 3)[3].partition(']:')
    if (f'[enabled={str(enabled).lower()},' not in state or f'Items:[{items}]' not in data
            or not re.search(fr'TransferCooldown:{cooldown}([,}}])', data)
            or not data.endswith(f':{sent}:drop={0 if enabled else 64}')):
        raise ValueError(f'Wrong locked drop, wake or transfer at station {station}, tick {tick}')


def measured_work(shop):
    if 'initial' not in shop:
        return None
    initial, final = shop['initial'], shop['completed']
    if initial.keys() != final.keys() or any(initial[key] > final[key] for key in final):
        raise ValueError('Missing or decreasing workshop counters')
    return {key: final[key] - initial[key] for key in final}


def barrel_window(shop, ticks, blocked, mode):
    """Forge handles each transfer, followed by seven cooldown ticks without a fullness test."""
    measured = measured_work(shop)
    if not blocked or not measured or measured.get('BLOCKED') != 2 * blocked:
        raise ValueError('Expected two successful transfers per blocked hopper')
    calls = blocked * ticks - 8 * measured['BLOCKED']
    receipt = shop.get('barrels', {})
    if calls <= 0 or receipt.get('calls') != calls or receipt.get('full') != calls:
        raise ValueError('Wrong number of full barrel checks after transfers and cooldowns')
    if not mode.startswith('switch') and receipt.get('direct') != (calls if mode == 'slots' else 0):
        raise ValueError(f'{mode}: wrong number of direct barrel checks')
    return receipt


def barrel_wake(event, tick, station, stagger):
    local = tick - (station % 32 if stagger else 0)
    transfers = [wake for wake in (24, 64) if wake <= local]
    cooldown = max(0, transfers[-1] + 8 - local) if transfers else 0
    item = f'{{Count:{64 - len(transfers)}b,Slot:0b,id:"minecraft:carrot"}}'
    if (f'Items:[{item}]' not in event or not event.endswith(':64')
            or not re.search(fr'TransferCooldown:{cooldown}([,}}])', event)):
        raise ValueError(f'Wrong barrel refill or cooldown at station {station}, tick {tick}')


def outer_visits(costs, stations, ticks, capture):
    active = capture and capture['modes'].get('SLEEP') == 'APPLY'
    missing = set()
    for row, cost in costs.items():
        outer = cost.get('outer', {})
        expected = {pos for pos, family in stations.items() if family == row}
        if set(outer) != expected or sum(map(len, outer.values())) != cost['visits']:
            raise ValueError(f'{row}: missing outer visits or wrong wrapper count')
        for pos, visits in outer.items():
            visited = set(visits)
            if visits != [tick for tick in ticks if tick in visited]:
                raise ValueError(f'{row}: invalid outer visit sequence')
            absent = ticks.keys() - visited
            if absent and (not active or row not in ('CAMPFIRE', 'RACK')):
                raise ValueError(f'{row}: unexpected list omission')
            missing.update((pos, ticks[tick]) for tick in absent)
    if active and (not missing or capture['sleep']['skipped'] < len(missing)):
        raise ValueError('Missing independent evidence of sleep')
    if active and 'sleepActivity' in capture:
        observed = Counter(pos for pos, _ in missing)
        reported = Counter()
        activity = sleep_activity(capture)
        for span, entry in activity:
            pos = str(span['position'])
            if pos not in stations or span['dimension'] != 'minecraft:overworld':
                continue
            if {'CAMPFIRE': 'cook', 'RACK': 'lid'}.get(stations[pos]) != span['input']:
                raise ValueError(f'{pos}: wrong sleeping machine')
            reported[pos] += entry['skipped']
        complete = sum(entry['skipped'] for _, entry in activity) == capture['sleep']['skipped']
        if reported - observed or complete and reported != observed:
            raise ValueError('Sleep activity disagrees with per-station visits')
    return missing


def sleep_activity(trace):
    if 'sleepActivity' not in trace:
        return None
    parks = [(index, span) for index, span in enumerate(trace['spans'])
             if span['site'] == 'SLEEP' and span['reason'] == 'parked']
    entries, totals = trace['sleepActivity'], trace['sleep']
    if len(parks) != len(entries):
        raise ValueError('Missing or extra sleep activity')
    events = Counter()
    for (index, span), entry in zip(parks, entries):
        if (type(entry.get('span')) is not int or entry['span'] != index or span['mode'] != 'APPLY'
                or entry.get('end') not in ('INPUT', 'LIFECYCLE', 'RESET', 'PARKED')
                or any(type(entry.get(key)) is not int or entry[key] < 0 for key in ('skipped', 'clockVisits'))
                or entry['clockVisits'] and span['input'] != 'cadence'):
            raise ValueError(f'Invalid sleep activity for span {index}')
        events[entry['end']] += 1
    skipped = sum(entry['skipped'] for entry in entries)
    missing = totals['parked'] - len(entries)
    writes = totals['writes'] - events['INPUT']
    lifecycle = totals['lifecycle'] - events['LIFECYCLE']
    if (not 0 <= missing <= trace['dropped'] or skipped > totals['skipped']
            or events['RESET'] and not totals['resets']
            or writes < 0 or lifecycle < 0 or writes + lifecycle > missing):
        raise ValueError('Sleep activity disagrees with server totals')
    return [(span, entry) for (_, span), entry in zip(parks, entries)]


def mixed_sleep(capture, costs, omissions, ticks, counts):
    mode = capture['modes']['PICKUP']
    if any(capture['modes'].get(site) != mode for site in ('SLEEP', 'DISPATCH', 'CAMPFIRE', 'SHULKER', 'STANDBY')):
        raise ValueError('Mixed workshop scheduler modes disagree')
    results = {}
    for row in ('CAMPFIRE', 'RACK'):
        cost = costs[row]
        due = counts[row] * ticks
        if mode == 'APPLY':
            if not 0 < cost['bodies'] <= cost['calls'] <= cost['visits'] < due or not omissions[row]:
                raise ValueError(f'{row}: need both sleeping and active calls')
        elif cost['bodies'] != due or omissions[row]:
            raise ValueError(f'{row}: shadow changed native calls')
        results[row] = dict(due=due, omitted=omissions[row], native=cost['bodies'])
    return results


def cadence_window(rows, samples, sensors, mode, capture):
    if sensors < 2 or len(samples) <= 104 or len(rows) != sensors * len(samples):
        raise ValueError('Incomplete detector replay')
    positions = [row['position'] for row in rows[:sensors]]
    if len(set(positions)) != sensors:
        raise ValueError('Repeated detector position')
    active = mode == 'APPLY'
    spans = {}
    if mode != 'OFF':
        if (not capture or capture['dropped'] or any(capture['modes'].get(site) != mode
                                                    for site in ('DETECTOR', 'SLEEP', 'DISPATCH'))):
            raise ValueError('Incomplete detector trace or wrong mode')
        for span in capture['spans']:
            if (span['dimension'] != 'minecraft:overworld' or span['position'] not in positions
                    or span['site'] not in ('DETECTOR', 'SLEEP')):
                continue
            key = span['tick'], span['position']
            if key in spans or span['mode'] != mode:
                raise ValueError(f'Duplicate or wrong-mode detector decision at {key}')
            spans[key] = span
    states = []
    lifetimes = {}
    updates = omitted = parks = 0
    for index, row in enumerate(rows):
        step, sensor = divmod(index, sensors)
        time = rows[0]['time'] + step
        key = samples[step]['serverTick'], positions[sensor]
        due = time % 20 == 0
        if (row['step'] != step or row['time'] != time or (row['tick'], row['position']) != key
                or row['updates'] != int(due) or row['visits'] not in (0, 1)):
            raise ValueError(f'Wrong detector time, slot or update at {key}')
        if row['inverted'] != (sensor == 0 and 31 <= step < 67) or row['power'] != row['signal']:
            raise ValueError(f'Wrong detector state or signal at {key}')
        states.append((row['position'], time % 20, row['inverted'], row['power']))
        updates += row['updates']
        if not row['visits']:
            if not active or due or step == 0 or sensor == 0 and step in (31, 67, 104):
                raise ValueError(f'Missed detector visit at {key}')
            omitted += 1
        elif mode != 'OFF':
            span = spans.pop(key, {})
            if active and not due:
                expected = ('SLEEP', 'parked', 'cadence')
                if span.get('output') != 'GAME_TIME_AT_CALL':
                    raise ValueError(f'Missing detector clock ticket at {key}')
                parks += 1
            else:
                expected = ('DETECTOR', 'wake' if due else 'native', str(time))
            if (span.get('site'), span.get('reason'), span.get('input')) != expected:
                raise ValueError(f'Wrong detector decision at {key}')
            replacement_due = sensor == 0 and step == 67
            replaced = sensor in lifetimes and span['lifetime'] != lifetimes[sensor]
            if replaced != replacement_due:
                raise ValueError(f'Wrong detector lifetime at {key}')
            lifetimes[sensor] = span['lifetime']
    if spans or len({row['power'] for row in rows[::sensors]}) < 2:
        raise ValueError('Extra detector decisions or no signal transition')
    if active and (not omitted or parks > capture['sleep']['clockParks'] or omitted > capture['sleep']['skipped']):
        raise ValueError('Missing detector sleep evidence')
    return states, dict(visits=len(rows) - omitted, omitted=omitted, updates=updates, parks=parks)


def verify_workshop(directory, require_proof=False):
    paths = sorted(directory.glob('*-ticks.json'), key=lambda path: int(path.name.split('-')[0]))
    if len(paths) < 2 or not paths[0].name.endswith('-off-ticks.json'):
        raise ValueError('Need a native workshop replay followed by at least one comparison')
    proofs = {}
    barrels = {}
    modes = [path.name.split('-')[1] for path in paths]
    scan = 'slots' in modes
    manifest = (directory / 'lab.json').exists() or (directory.parent / 'client.args').exists()
    options = lab_options(directory, modes) if scan or (require_proof and manifest) else None
    cadence = {}
    timed = require_proof and (any(directory.glob('*-cadence.json')) or (options or {}).get('cadenceReplay') == 'true')
    if timed and (not options or options.get('cadenceReplay') != 'true' or 'apply0' not in modes):
        raise ValueError('Expected a clocked detector replay with apply0')
    if scan and options.get('barrelScan') != 'true':
        raise ValueError('Missing barrel scan fixture')
    for path in paths:
        samples = json.loads(path.read_text())
        ticks = len(samples)
        workshop = json.loads(path.with_name(path.name.replace('-ticks', '-workshop')).read_text())
        events, stations = workshop['events'], workshop['stations']
        if not ticks or stations <= 0 or len(events) != ticks * stations:
            raise ValueError(f'{path.name}: incomplete workshop replay')
        identities = [event.split(':', 3)[1:3] for event in events[:stations]]
        if len({position for row, position in identities}) != stations:
            raise ValueError(f'{path.name}: duplicate station')
        trace = path.with_name(path.name.replace('-ticks', '-trace'))
        capture = None
        if trace.exists():
            observed = {sample['serverTick'] for sample in samples}
            if len(observed) != ticks:
                raise ValueError(f'{path.name}: duplicate server tick')
            capture = json.loads(trace.read_text())
            proofs[trace.name] = machine_proof(capture, {pos: row for row, pos in identities}, observed)
            if require_proof:
                mode = path.name.split('-')[1]
                expected = 'APPLY' if mode == 'slots' else re.sub(r'\d+$', '', mode).upper()
                if expected == 'SHADOW' and capture['modes'].get('EXPLORER') == 'SHADOW':
                    options = lab_options(directory, modes)
                    if options.get('site') == 'explorer' and options.get('combined') == 'true':
                        expected = 'APPLY'
                if any(capture['modes'].get(site) != expected for site in ('PICKUP', 'BOTTLES')):
                    raise ValueError(f'{path.name}: wrong machine mode')
        if require_proof and not path.name.endswith('-off-ticks.json'):
            if set(proofs.get(trace.name, {})) != {'PICKUP', 'BOTTLES'}:
                raise ValueError(f'{path.name}: missing mixed machine proof')
        if timed:
            detector_path = path.with_name(path.name.replace('-ticks', '-cadence'))
            if not detector_path.exists() or ticks != int(options.get('ticks', 240)):
                raise ValueError(f'{path.name}: missing detector observations')
            mode = re.sub(r'\d+$', '', path.name.split('-')[1]).upper()
            states, cadence[path.name] = cadence_window(json.loads(detector_path.read_text()), samples,
                                                       2 * int(options.get('areas', 3)), mode, capture)
            if path == paths[0]:
                native_states = states
            elif states != native_states:
                raise ValueError(f'{path.name}: detector timing or power differs from native')
        counts = Counter(row for row, position in identities)
        mixed = require_proof and 'RACK' in counts and 'CAMPFIRE' in counts and capture is not None
        if mixed and not workshop['costs']:
            raise ValueError('Missing mixed scheduler census')
        if scan:
            barrels[path.name] = barrel_window(workshop, ticks, counts['BLOCKED'], path.name.split('-')[1])
        if counts.keys() != workshop['completed'].keys():
            raise ValueError(f'{path.name}: missing completion rows')
        if workshop['costs']:
            skipped = Counter()
            omissions = Counter()
            rows = {pos: row for row, pos in identities}
            if (capture and capture['modes'].get('SLEEP') == 'APPLY'
                    or any('outer' in cost for cost in workshop['costs'].values())):
                timeline = {sample['serverTick']: step for step, sample in enumerate(samples)}
                omitted = outer_visits(workshop['costs'], rows, timeline, capture)
                omissions.update(rows[pos] for pos, step in omitted)
            if capture and capture['modes'].get('DISPATCH') == 'APPLY':
                bypassed = set()
                for span in capture['spans']:
                    position = str(span['position'])
                    if span['site'] != 'DISPATCH' or span['dimension'] != 'minecraft:overworld' or position not in rows:
                        continue
                    key = position, span['tick']
                    if (key in bypassed or span['tick'] not in observed or span['mode'] != 'APPLY'
                            or span['reason'] != 'dispatch-skipped' or span['output'] != 'QUIET'
                            or rows[position] not in ('CAMPFIRE', 'EMPTY_STAND', 'BOTTLES', 'BREW', 'RACK')):
                        raise ValueError(f'{path.name}: invalid bound skip at {key}')
                    bypassed.add(key)
                    skipped[rows[position]] += 1
            if set(workshop['costs']) != set(counts):
                raise ValueError(f'{path.name}: ticker count mismatch')
            for row, cost in workshop['costs'].items():
                expected = counts[row] * ticks - omissions[row]
                if cost['calls'] + skipped[row] != expected:
                    raise ValueError(f'{path.name}: ticker count mismatch')
                if skipped[row] or cost.get('visits'):
                    if cost.get('visits') != expected or cost.get('bound') != cost['calls']:
                        raise ValueError(f'{path.name}: bound dispatch count mismatch')
            if mixed:
                proofs[trace.name]['sleep'] = mixed_sleep(capture, workshop['costs'], omissions, ticks, counts)
        if 'TRAPPED' in counts:
            if options is None:
                options = lab_options(directory, [window.name.split('-')[1] for window in paths])
            if ticks != int(options.get('ticks', ticks)):
                raise ValueError(f'{path.name}: incomplete locked hopper trial')
            wakes = trapped_schedule(options, identities, samples, capture)
        for index, event in enumerate(events):
            tick, station = divmod(index, stations)
            row, position = identities[station]
            if not event.startswith(f'{tick}:{row}:{position}:'):
                raise ValueError(f'{path.name}: missing {row} at {position}, tick {tick}')
            if row == 'TRAPPED':
                trapped_wake(event, tick, station, wakes[position])
            if scan and row == 'BLOCKED':
                barrel_wake(event, tick, station, options.get('stagger') == 'true')
            if path != paths[0] and (index >= len(reference) or event != reference[index]):
                raise ValueError(f'{path.name}: diverged at {row} {position}, tick {tick}')
        if path == paths[0]:
            reference, completed, measured = events, workshop['completed'], measured_work(workshop)
        elif len(events) != len(reference) or workshop['completed'] != completed or measured_work(workshop) != measured:
            raise ValueError(f'{path.name}: different duration or completions')
    if require_proof and not any(proofs.values()):
        raise ValueError('No machine comparison')
    result = dict(windows=len(paths), observations=len(reference), completed=completed, measured=measured, proofs=proofs)
    if barrels:
        result['barrels'] = barrels
    if cadence:
        result['cadence'] = cadence
    replay = paths[0].with_name(paths[0].name.replace('-ticks.json', '.csv'))
    if replay.exists() and replay.stat().st_size:
        for path in paths[1:]:
            result['controlRows'] = compare(replay, path.with_name(path.name.replace('-ticks.json', '.csv')))
    return result


def windows(directory):
    reference = {}
    for path in sorted(directory.glob('*-ticks.json'), key=lambda entry: int(entry.name.split('-')[0])):
        row = summary(path)
        operations = dict(row.get('operations', []))
        item = operations.get('FORAGE') if operations.get('FORAGE', {}).get('calls') else operations.get('ITEMS')
        work = row.get('work', {})
        counts = {key: work[key] for key in ('areas', 'sensorCalls', 'smelts', 'combats', 'journeys') if key in work}
        counts.update(clock=row['clock'], ticks=row['ticks'])
        if shop := row.get('workshop'):
            counts.update(stations=shop['stations'], completed=shop['completed'], measured=shop['measured'])
        if item:
            counts.update(itemCalls=item['calls'], candidates=item['units'])
        for key, value in counts.items():
            expected = reference.setdefault(key, value)
            if value != expected:
                print(f'Unmatched {path.name}: {key}={value}, first measured {expected}', file=sys.stderr)
        if 'menus' in row and (not row['menus'] or set(row['menus']) != {'opened'}):
            print(f"Incomplete menu probes {path.name}: {dict(row['menus'])}", file=sys.stderr)
        yield path.stem.removesuffix('-ticks'), row, item


def metrics(name, row, item):
    work = row.get('work', {})
    return {'Window': name, 'Ticks': row['ticks'], 'p50': row['p50_ms'], 'p95': row['p95_ms'],
            'p99': row['p99_ms'], 'p99.9': row['p99.9_ms'], 'Max': row['max_ms'],
            '>50': row['over_50'], '>100': row['over_100'], 'TPS': row.get('tps'),
            'Owner CPU': row['ownerCpu'], 'Process CPU': row.get('process_interval_ms'),
            'Owner KiB': row['ownerBytes'] / 1024, 'GC ms': row['gcMillis'],
            'Lookup µs p95': row.get('lookup_p95_us'), 'Menu ms p95': row.get('menu_p95_ms'),
            'Sensor calls/s': row.get('calls_per_second'),
            'Item sort µs/call': item['nanos'] / item['calls'] / 1000 if item and item['calls'] else None,
            'Sensor ms/tick': row.get('sensors_ms'), 'Sensor CPU ms/tick': row.get('sensor_cpu_ms'),
            'Candidates': item and item['units'], 'Smelts': work.get('smelts')}


def table(directory):
    for index, window in enumerate(windows(directory)):
        values = metrics(*window)
        if not index:
            print('| ' + ' | '.join(values) + ' |')
            print('|---|' + '---:|' * (len(values) - 1))
        print('| ' + ' | '.join('—' if value is None else f'{value:.2f}' if isinstance(value, float) else str(value)
                              for value in values.values()) + ' |')


def export_csv(directory, output, label):
    writer = csv.writer(output, lineterminator='\n')
    for index, (name, row, item) in enumerate(windows(directory)):
        work, lane = row.get('work', {}), row.get('lane') or {}
        validation = row.get('order_validation') or {}
        village, terrain = row.get('village'), row.get('terrain') or {}
        ground = dict(row.get('operations', [])).get('GROUND')
        values = {'Run': label, **metrics(name, row, item), 'Areas': work.get('areas'),
                  'Mean ms': row['mean_ms'], 'Clock': row['clock'], 'Peak heap MiB': row['heap_peak_mib'],
                  'Processors': work.get('processors'), 'Workers': lane.get('workers'),
                  'Sensor calls': work.get('sensorCalls'), 'Smelts/s': row.get('smelts_per_second'),
                  'Item sorts': item and item['calls'], 'Visits': work.get('journeys'), 'Attacks': work.get('combats'),
                  'Menus opened': row['menus']['opened'] if 'menus' in row else None,
                  'Post-GC request MiB': work['afterBytes'] / (1 << 20) if work.get('requestedGc') else None,
                  'Submitted': lane.get('submitted'), 'Completed': lane.get('completed'),
                  'Lane admission and dispatch ms/window': lane['arbitrationNanos'] / 1e6 if 'arbitrationNanos' in lane else None,
                  'Mean queue ms': lane['queueNanos'] / lane['completed'] / 1e6 if lane.get('completed') else None,
                  'Held bytes': lane.get('bytes'), 'Peak jobs': lane.get('highWater'),
                  'Order checks': validation.get('calls'),
                  'Order checks ms/window': validation['nanos'] / 1e6 if validation else None}
        for field in ('accepted', 'cached', 'sync', 'stale', 'late', 'budget', 'cold', 'unexpected-slot', 'moved', 'comparator'):
            values[field] = item['outcomes'].get(field, 0) if item else None
        for field in ('captureNanos', 'dispatchNanos', 'validationNanos', 'inlineNanos', 'installNanos'):
            values['Forage ' + field + ' ms/window'] = row['forage'][field] / 1e6 if row.get('forage') else None
        for field in ('prepared', 'shared', 'batches'):
            values['Forage ' + field] = (row.get('forage') or {}).get(field)
        for field in ('copiedNanos', 'kernelCpu', 'unusedCpu'):
            values[field + ' ms/window'] = lane[field] / 1e6 if lane.get(field) is not None else None
        for field in ('walkers', 'ticks', 'assigned', 'removed', 'edits', 'navigating', 'arrivals'):
            values['Village ' + field] = village.get(field) if village else None
        for field in ('timeout', 'unfinished'):
            values['Village ' + field] = row['goals'][field] if 'goals' in row else None
        values['Arrival ticks p50'] = row.get('arrival_median_ticks')
        values['Arrival ticks p95'] = row.get('arrival_p95_ticks')
        for field in ('searches', 'visits', 'hazards', 'searchNanos'):
            values[field] = (row.get('ground') or {}).get(field)
        for field in ('distinct', 'reused', 'validations', 'validationNanos', 'heldBytes', 'peakBytes', 'droppedUses'):
            values[field] = terrain.get(field)
        for field in ('applied', 'matched', 'lazy', 'pending', 'unsupported', 'border', 'seam', 'changed', 'budget', 'late', 'failed'):
            values['Ground ' + field] = terrain['outcomes'].get(field, 0) if terrain else None
        values['Retired'] = sum(terrain['retired'].values()) if terrain else None
        values['Edit invalidations'] = terrain['retired'].get('edit', 0) if terrain else None
        values['Ground ms/tick'] = ground['nanos'] / row['ticks'] / 1e6 if ground else None
        values['Probe ms'] = row.get('probe_ms')
        values['Interval owner ms'] = row.get('interval_owner_ms')
        values['Nearby ticks'] = row.get('nearby_ticks')
        values['Stationary observer'] = work.get('stationary')
        for field in ('count', 'calls', 'partial', 'ms', 'owner', 'mean', 'walker', 'perCall', 'over50'):
            values['Closure ' + field] = row.get('closures', {}).get(field)
        values['Closure samples ns'] = json.dumps(row['closure_samples'], separators=(',', ':')) if 'closure_samples' in row else None
        values['Scheduled ticks'] = row.get('scheduled')
        for field in ('p95', 'maximum', 'over100'):
            values['Without scheduled travel/generation ' + field] = row.get('normal', {}).get(field)
        walks = row.get('walks')
        for field in ('calls', 'reached', 'partial', 'missing'):
            values['Walker ' + field] = walks[field] if walks else None
        values['Walker ms/tick'] = walks['nanos'] / row['ticks'] / 1e6 if walks else None
        values['Walker µs/call'] = walks['nanos'] / walks['calls'] / 1000 if walks and walks['calls'] else None
        values['Walker CPU ms/tick'] = walks['cpu'] / row['ticks'] / 1e6 if walks and 'cpu' in walks else None
        for field in ('longest', 'burst', 'burstCpu'):
            values['Walker ' + field + ' ms'] = walks[field] / 1e6 if walks and field in walks else None
        values['Walker CPU ms/arrival'] = (walks['cpu'] / village['arrivals'] / 1e6
                                           if walks and 'cpu' in walks and village and village['arrivals'] else None)
        for part in ('cold', 'steady'):
            for field in ('ms', 'p95', 'cpu'):
                values[part + ' ' + field] = row.get(part, {}).get(field)
        for name, count in [('Requests', ground and ground['calls']), ('Walker requests', walks and walks['calls']),
                            ('Arrivals', village and village['arrivals'])]:
            values[name + '/tick'] = count / row['ticks'] if count is not None else None
            values[name + '/s'] = count * row['tps'] / row['ticks'] if count is not None and 'tps' in row else None
        poi = row.get('poi') or {}
        for field in ('queries', 'results', 'columns', 'hits', 'invalidations', 'unsafe'):
            values['POI ' + field] = poi.get(field)
        for key, field in [('CPU', 'cpu'), ('elapsed', 'nanos')]:
            cost = poi.get(field, -1)
            values['POI ' + key + ' ms/tick'] = cost / row['ticks'] / 1e6 if cost >= 0 else None
            values['POI ' + key + ' µs/query'] = cost / poi['queries'] / 1000 if cost >= 0 and poi['queries'] else None
        queries = walks.get('poiQueries') if walks else None
        values['Walker POI queries'] = queries
        values['Walker POI results'] = walks.get('poiResults') if walks else None
        values['Walker POI CPU ms/tick'] = walks['poiCpu'] / row['ticks'] / 1e6 if queries is not None else None
        values['Walker POI CPU µs/query'] = walks['poiCpu'] / queries / 1000 if queries else None
        if shop := row.get('workshop'):
            values['Stations'] = shop['stations']
            values['Completions'] = json.dumps(shop['completed'], sort_keys=True, separators=(',', ':'))
            values['Census'] = bool(shop['costs'])
            for field, count in sorted((shop['measured'] or {}).items()):
                values[field + '/tick'] = count / row['ticks']
                values[field + '/s'] = count * row['tps'] / row['ticks'] if 'tps' in row else None
        if not index:
            writer.writerow(values)
        writer.writerow(round(value, 4) if isinstance(value, float) else value for value in values.values())


def matched_fixture(row, prior):
    settings = tuple(row[key] for key in ('Ticks', 'Clock', 'Processors', 'Areas', 'Village walkers',
                                          'Village ticks', 'Village assigned', 'Village edits', 'Closure count'))
    if (not all(settings) or row['Nearby ticks'] != row['Ticks'] or row['Scheduled ticks'] != '0'
            or prior is not None and settings != prior):
        raise ValueError(f"{row['Run']} {row['Window']}: unmatched fixture or player presence")
    return settings


def paired_owner(rows, reference, candidate):
    """Pair the two mirrored halves of the short or preconditioned POI protocol."""
    launches = defaultdict(dict)
    fixture = None
    for row in rows:
        run = row['Run']
        index, mode = row['Window'].split('-', 1)
        index = int(index)
        if index in launches[run]:
            raise ValueError(f'{run}: duplicate window {index}')
        launches[run][index] = mode, row
    if not launches or reference == candidate:
        raise ValueError('Need two distinct modes and at least one launch')
    for run, windows in launches.items():
        durations = {row['Ticks'] for _, row in windows.values()}
        prefix = ['off', 'off']
        populated = durations == {'400'}
        if populated:
            prefix += ['off', 'ground', 'indexed', 'indexed', 'ground', 'off']
        elif durations != {'300'}:
            raise ValueError(f'{run}: unexpected POI window lengths')
        first_timed = len(prefix)
        if set(windows) != set(range(first_timed + 12)) or [windows[index][0] for index in range(first_timed)] != prefix:
            raise ValueError(f'{run}: incomplete launch or cold controls')
        if populated and any(row.get('Stationary observer') != 'True' for _, row in windows.values()):
            raise ValueError(f'{run}: missing stationary observer')
        order = [windows[index][0] for index in range(first_timed, first_timed + 12)]
        expected = {'off', 'ground', 'indexed'}
        if not populated and 'lazy' in order:
            expected = {'off', 'lazy', 'indexed'}
        for start in (0, 6):
            first = order[start:start + 3]
            if set(first) != expected or first[::-1] != order[start + 3:start + 6]:
                raise ValueError(f'{run}: unmatched reversed controls')
        if not {reference, candidate, 'off'} <= set(order):
            raise ValueError(f'{run}: missing comparison mode')
        samples = defaultdict(list)
        tracked = any(row.get('Walker POI queries') for _, row in windows.values())
        for index in range(first_timed, first_timed + 12):
            mode, row = windows[index]
            fixture = matched_fixture(row, fixture)
            ticks = int(row['Ticks'])
            walkers = int(row['Village walkers'])
            if (row['Village removed'] != '0' or walkers <= 0 or row['Clock'] != 'vanillaTickNanos'
                    or int(row['Village ticks']) != walkers * (ticks - 1)
                    or int(row['Village assigned']) != walkers * (ticks // 50)
                    or int(row['Village edits']) != int(row['Areas']) * (ticks // 50 - 1)
                    or int(row['Closure count']) != ticks // 100):
                raise ValueError(f'{run} {index}: interrupted shuttle')
            if mode in ('indexed', 'lazy') and (row['POI unsafe'] != 'False' or int(row['POI queries']) <= 0):
                raise ValueError(f'{run} {index}: missing or unsafe POI measurements')
            if mode == 'indexed' and not 0 < int(row['POI hits']) <= int(row['POI columns']) == 81 * int(row['POI queries']):
                raise ValueError(f'{run} {index}: incomplete indexed columns')
            if tracked or populated:
                queries, results = int(row['Walker POI queries']), int(row['Walker POI results'])
                if queries <= 0 or not 0 <= results <= 5 * queries or populated and not results:
                    raise ValueError(f'{run} {index}: incomplete tracked demand')
            samples[mode].append(row)
        block = {}
        for mode in (reference, candidate):
            costs = [float(row['Owner CPU']) for row in samples[mode]]
            intervals = [float(row['Interval owner ms']) for row in samples[mode]]
            if not all(isfinite(cost) and cost > 0 for cost in costs + intervals):
                raise ValueError(f'{run}: invalid owner clock')
            block[mode] = dict(owner=mean(costs), drift=abs(mean(costs[:2]) - mean(costs[2:])),
                               interval=mean(intervals),
                               arrivals=sum(int(row['Village arrivals']) for row in samples[mode]),
                               calls=sum(int(row['Walker calls']) for row in samples[mode]))
            if tracked:
                block[mode]['queries'] = sum(int(row['Walker POI queries']) for row in samples[mode])
                block[mode]['results'] = sum(int(row['Walker POI results']) for row in samples[mode])
        yield dict(run=run, modes=block, excluded=first_timed, ownerSaved=block[reference]['owner'] - block[candidate]['owner'])


def paired_closures(rows, reference, candidate):
    """Pair launches, not individual ticks. Each launch starts with a cold window."""
    blocks = {}
    seen = set()
    fixture = None
    for row in rows:
        run = row['Run']
        index, mode = row['Window'].split('-', 1)
        if (run, index) in seen:
            raise ValueError(f'{run}: duplicate window {index}')
        seen.add((run, index))
        modes = blocks.setdefault(run, defaultdict(list))
        if index == '0' or mode not in (reference, candidate):
            continue
        fixture = matched_fixture(row, fixture)
        samples = json.loads(row['Closure samples ns'] or '[]')
        if not samples or len(samples) != int(row['Closure count']) or any(len(sample) != 3 for sample in samples):
            raise ValueError(f'{run} {index}: incomplete closure samples')
        modes[mode].append((row, samples))
    if not blocks or reference == candidate:
        raise ValueError('Need two distinct modes and at least one launch')
    for run, modes in blocks.items():
        block = {}
        for mode in (reference, candidate):
            windows = modes[mode]
            if not windows or (run, '0') not in seen:
                raise ValueError(f'{run}: missing cold or warmed {mode} window')
            samples = [sample for _, events in windows for sample in events]
            medians = [median(sample[0] for sample in events) for _, events in windows]
            calls = sum(int(row['Closure calls']) for row, _ in windows)
            block[mode] = dict(windows=len(windows), events=len(samples), calls=calls,
                               owner=median(sample[0] for sample in samples) / 1e6,
                               elapsed=median(sample[1] for sample in samples) / 1e6,
                               perCall=sum(sample[2] for sample in samples) / calls / 1e6 if calls else None,
                               drift=(max(medians) - min(medians)) / 1e6 if len(medians) > 1 else None)
        yield dict(run=run, modes=block, ownerSaved=block[reference]['owner'] - block[candidate]['owner'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', type=Path)
    pairs = parser.add_mutually_exclusive_group()
    pairs.add_argument('--paired', nargs=2, metavar=('BASE', 'CANDIDATE'),
                        help='Read a timing CSV instead of a directory; pair warmed closure samples by Run')
    pairs.add_argument('--paired-owner', nargs=2, metavar=('BASE', 'CANDIDATE'),
                       help='Pair whole-tick owner CPU in 14- or 20-window reversed POI launches')
    parser.add_argument('--compare', nargs=2, type=Path, metavar=('REFERENCE', 'CANDIDATE'))
    parser.add_argument('--verify', action='store_true', help='Check parity and accepted overlap in a paired lab run')
    parser.add_argument('--verify-forage', action='store_true', help='Verify moving AI orders against prior scans and worker timings')
    parser.add_argument('--verify-admission', action='store_true', help='Verify one-slot forage priority, use and synchronous fallback')
    parser.add_argument('--verify-shared', action='store_true', help='Verify one-slot live and shadow competition with cooking parity')
    parser.add_argument('--verify-ground', action='store_true', help='Require AI-consumed ground jobs, overlap and reuse')
    parser.add_argument('--verify-poi', action='store_true', help='Require complete replay plus real villager shadow and apply')
    parser.add_argument('--verify-burst', action='store_true', help='Require same-tick AI use, overlap, reuse and burst routes')
    parser.add_argument('--verify-routes', action='store_true', help='Compare ordered routes, memory and RNG against native')
    parser.add_argument('--verify-goals', action='store_true', help='Require identical assignments, outcomes and arrival ticks')
    parser.add_argument('--verify-workshop', action='store_true', help='Compare every station after each tick against off')
    parser.add_argument('--verify-machines', action='store_true', help='Require mixed pickup and bottle proof as well as workshop parity')
    parser.add_argument('--verify-visits', action='store_true', help='Check every player trip and timed furnace menu request')
    parser.add_argument('--table', action='store_true', help='Print Markdown timing windows in ms/tick unless noted')
    parser.add_argument('--csv', metavar='RUN', help='Print timing windows plus work and worker totals as CSV with this run label')
    args = parser.parse_args()
    if args.paired or args.paired_owner:
        compare_blocks = paired_owner if args.paired_owner else paired_closures
        reference, candidate = args.paired_owner or args.paired
        with args.directory.open(newline='') as stream:
            blocks = list(compare_blocks(csv.DictReader(stream), reference, candidate))
        drift = [block['modes'][reference]['drift'] for block in blocks]
        print(json.dumps(dict(blocks=blocks, medianOwnerSaved=median(block['ownerSaved'] for block in blocks),
                              medianBaseDrift=median(drift) if None not in drift else None), indent=2))
        sys.exit(0)
    if args.verify:
        verify(args.directory)
    if args.verify_forage or args.verify_admission or args.verify_shared:
        print(json.dumps(verify_forage(args.directory, args.verify_admission, args.verify_shared)))
    if args.verify_poi:
        verify_poi(args.directory)
    if args.verify_ground or args.verify_burst:
        verify_ground(args.directory, args.verify_burst)
    if args.verify_routes or args.verify_burst:
        verify_routes(args.directory, args.verify_burst)
    if args.verify_goals:
        verify_goals(args.directory)
    if args.verify_workshop or args.verify_machines:
        print(json.dumps(verify_workshop(args.directory, args.verify_machines)))
    if args.verify_visits:
        print(json.dumps(verify_visits(args.directory)))
    if args.table:
        table(args.directory)
    if args.csv:
        export_csv(args.directory, sys.stdout, args.csv)
    if args.compare:
        print('Matched observations:', compare(*(args.directory / path for path in args.compare)))
    if not any((args.verify, args.verify_poi, args.verify_ground, args.verify_burst, args.verify_routes, args.verify_goals,
                args.verify_workshop, args.verify_machines, args.verify_visits, args.verify_forage, args.verify_admission,
                args.verify_shared, args.table, args.csv)):
        for capture in sorted(args.directory.glob('*-ticks.json')):
            print(capture.name, json.dumps(summary(capture)))
