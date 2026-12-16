#!/usr/bin/env python3
"""Compare paired Chronos lab observations and summarize independent timing windows."""
import argparse
from collections import Counter
from itertools import zip_longest
import json
from math import ceil
from pathlib import Path
from statistics import mean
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
    trace = path.with_name(path.name.replace('-ticks.json', '-trace.json'))
    if trace.exists():
        data = json.loads(trace.read_text())
        result['dropped'] = data['dropped']
        result['operations'] = sorted(data['stats'].items(), key=lambda pair: -pair[1]['nanos'])
        result['captured'] = Counter(span['reason'] for span in data['spans'])
        result['lane'] = data.get('lane')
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


def table(directory):
    print('| Window | Ticks | p50 | p95 | p99 | p99.9 | Max | >50 | >100 | TPS | Owner CPU | Process CPU | Owner KiB | GC ms | Lookup µs p95 | Menu ms p95 | Sensor calls/s | Item sort µs/call | Sensor ms/tick | Candidates | Smelts |')
    print('|---|' + '---:|' * 20)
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
        values = [row['ticks'], row['p50_ms'], row['p95_ms'], row['p99_ms'], row['p99.9_ms'], row['max_ms'], row['over_50'], row['over_100'],
                  row.get('tps'), row['ownerCpu'], row.get('process_interval_ms'), row['ownerBytes'] / 1024,
                  row['gcMillis'], row.get('lookup_p95_us'), row.get('menu_p95_ms'), row.get('calls_per_second'),
                  item['nanos'] / item['calls'] / 1000 if item and item['calls'] else None,
                  row.get('sensors_ms'), counts.get('candidates'), counts.get('smelts')]
        print('|', path.stem.removesuffix('-ticks'), '|', ' | '.join(
            '—' if value is None else str(value) if isinstance(value, int) else f'{value:.2f}' for value in values), '|')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', type=Path)
    parser.add_argument('--compare', nargs=2, type=Path, metavar=('REFERENCE', 'CANDIDATE'))
    parser.add_argument('--verify', action='store_true', help='Check parity and accepted overlap in a paired lab run')
    parser.add_argument('--table', action='store_true', help='Print Markdown timing windows in ms/tick unless noted')
    args = parser.parse_args()
    if args.verify:
        verify(args.directory)
    if args.table:
        table(args.directory)
    if args.compare:
        print('Matched observations:', compare(*(args.directory / path for path in args.compare)))
    if not args.verify and not args.table:
        for capture in sorted(args.directory.glob('*-ticks.json')):
            print(capture.name, json.dumps(summary(capture)))
