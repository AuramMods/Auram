#!/usr/bin/env python3
"""Compare paired Chronos lab observations and summarize independent timing windows."""
import argparse
from collections import Counter
from itertools import zip_longest
import json
from math import ceil
from pathlib import Path
from statistics import mean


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
                    raise ValueError(f'step {fields[0]}, base X={fields[1]}, column {column}: {before} != {after}')
        if not count:
            raise ValueError('empty observations: run with -Dlab.parity=true')
        return count


def summary(path):
    rows = json.loads(path.read_text())
    times = sorted(row['nanos'] / 1e6 for row in rows)
    result = {'ticks': len(rows), 'mean_ms': mean(times), 'max_ms': max(times)}
    result['heap_end_mib'] = rows[-1]['usedHeap'] / (1 << 20)
    result['heap_peak_mib'] = max(row['usedHeap'] for row in rows) / (1 << 20)
    for percentile in (50, 95, 99, 99.9):
        result[f'p{percentile}_ms'] = times[ceil(len(times) * percentile / 100) - 1]
    for threshold in (50, 100):
        result[f'over_{threshold}'] = sum(value > threshold for value in times)
    for field in ('ownerCpu', 'processCpu', 'ownerBytes', 'gcMillis'):
        result[field] = mean(row[field] for row in rows) / (1e6 if field.endswith('Cpu') else 1)
    trace = path.with_name(path.name.replace('-ticks.json', '-trace.json'))
    if trace.exists():
        data = json.loads(trace.read_text())
        result['dropped'] = data['dropped']
        result['operations'] = sorted(data['stats'].items(), key=lambda pair: -pair[1]['nanos'])
        result['captured'] = Counter(span['reason'] for span in data['spans'])
        result['lane'] = data.get('lane')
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


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', type=Path)
    parser.add_argument('--compare', nargs=2, type=Path, metavar=('REFERENCE', 'CANDIDATE'))
    args = parser.parse_args()
    if args.compare:
        print('Matched observations:', compare(*(args.directory / path for path in args.compare)))
    for capture in sorted(args.directory.glob('*-ticks.json')):
        print(capture.name, json.dumps(summary(capture)))
