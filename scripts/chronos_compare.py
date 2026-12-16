#!/usr/bin/env python3
"""Compare paired Chronos lab observations and summarize independent timing windows."""
import argparse
from collections import Counter
import csv
from itertools import zip_longest
import json
from math import ceil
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


def summary(path):
    rows = json.loads(path.read_text())
    clock = 'vanillaTickNanos' if 'vanillaTickNanos' in rows[0] else 'nanos'
    times = sorted(row[clock] / 1e6 for row in rows)
    result = {'clock': clock, 'ticks': len(rows), 'mean_ms': mean(times), 'max_ms': max(times)}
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
    for field in ('ownerCpu', 'processCpu', 'ownerBytes', 'gcMillis'):
        result[field] = mean(row[field] for row in rows) / (1e6 if field.endswith('Cpu') else 1)
    if len(rows) > 1 and 'wallNanos' in rows[1]:
        intervals = rows[1:]
        result['tps'] = 1e9 / mean(row['wallNanos'] for row in intervals)
        result['process_interval_ms'] = mean(row['intervalCpu'] for row in intervals) / 1e6
        probes = sorted(row['interactionNanos'] for row in rows)
        result['lookup_p95_us'] = probes[ceil(len(rows) * .95) - 1] / 1000
    work = path.with_name(path.name.replace('-ticks.json', '-work.json'))
    if work.exists():
        counts = json.loads(work.read_text())
        result['work'] = counts
        result['calls_per_tick'] = counts['sensorCalls'] / len(rows)
        if 'tps' in result:
            result['calls_per_second'] = result['calls_per_tick'] * result['tps']
            if 'smelts' in counts:
                result['smelts_per_second'] = counts['smelts'] / len(rows) * result['tps']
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
    if trace.exists():
        data = json.loads(trace.read_text())
        result['dropped'] = data['dropped']
        result['operations'] = sorted(data['stats'].items(), key=lambda pair: -pair[1]['nanos'])
        result['captured'] = Counter(span['reason'] for span in data['spans'])
        result['lane'] = data.get('lane')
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
            if span['site'] in ('ITEMS', 'LIVING'):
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


def verify(directory):
    reference = next(directory.glob('*-off.csv'))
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


def windows(directory):
    reference = {}
    for path in sorted(directory.glob('*-ticks.json'), key=lambda entry: int(entry.name.split('-')[0])):
        row = summary(path)
        item = dict(row.get('operations', [])).get('ITEMS')
        work = row.get('work', {})
        counts = {key: work[key] for key in ('areas', 'sensorCalls', 'smelts', 'combats', 'journeys') if key in work}
        counts.update(clock=row['clock'], ticks=row['ticks'])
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
        values = {'Run': label, **metrics(name, row, item), 'Areas': work.get('areas'),
                  'Sensor calls': work.get('sensorCalls'), 'Smelts/s': row.get('smelts_per_second'),
                  'Item sorts': item and item['calls'], 'Visits': work.get('journeys'), 'Attacks': work.get('combats'),
                  'Menus opened': row['menus']['opened'] if 'menus' in row else None,
                  'Post-GC request MiB': work['afterBytes'] / (1 << 20) if work.get('requestedGc') else None,
                  'Submitted': lane.get('submitted'), 'Completed': lane.get('completed'),
                  'Mean queue ms': lane['queueNanos'] / lane['completed'] / 1e6 if lane.get('completed') else None,
                  'Held bytes': lane.get('bytes'), 'Peak jobs': lane.get('highWater'),
                  'Order checks': validation.get('calls'),
                  'Order checks ms/window': validation['nanos'] / 1e6 if validation else None}
        for field in ('accepted', 'cached', 'sync', 'stale', 'late', 'budget'):
            values[field] = item['outcomes'].get(field, 0) if item else None
        for field in ('copiedNanos', 'kernelCpu', 'unusedCpu'):
            values[field + ' ms/window'] = lane[field] / 1e6 if lane.get(field) is not None else None
        if not index:
            writer.writerow(values)
        writer.writerow(round(value, 4) if isinstance(value, float) else value for value in values.values())


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', type=Path)
    parser.add_argument('--compare', nargs=2, type=Path, metavar=('REFERENCE', 'CANDIDATE'))
    parser.add_argument('--verify', action='store_true', help='Check parity and accepted overlap in a paired lab run')
    parser.add_argument('--table', action='store_true', help='Print Markdown timing windows in ms/tick unless noted')
    parser.add_argument('--csv', metavar='RUN', help='Print timing windows plus work and worker totals as CSV with this run label')
    args = parser.parse_args()
    if args.verify:
        verify(args.directory)
    if args.table:
        table(args.directory)
    if args.csv:
        export_csv(args.directory, sys.stdout, args.csv)
    if args.compare:
        print('Matched observations:', compare(*(args.directory / path for path in args.compare)))
    if not args.verify and not args.table and not args.csv:
        for capture in sorted(args.directory.glob('*-ticks.json')):
            print(capture.name, json.dumps(summary(capture)))
