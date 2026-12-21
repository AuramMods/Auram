import csv
import json
import math
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path


CELLS = {
    'alias': (('variant', 'binding'), 15, 1),
    'volume': (('stage',), 1, 48),
    'flow': (('stage',), 1, 1),
    'depth': (('phase',), 2, 6),
    'fence': (('maps', 'flags', 'api', 'order', 'copies'), 360, 12),
    'streams': (('kind', 'pieces', 'api', 'order'), 72, 16),
    'transfer': (('direction', 'path', 'size', 'pieces', 'scatter'), 90, 9),
    'uniforms': (('path', 'views'), 12, 24),
    'dispatch': (('side', 'arm'), 12, 8),
    'indexed': (('side', 'arm'), 18, 8),
    'shared': (('stage',), 1, 48),
}


def stats(samples):
    values = sorted(int(value) / 1000 for value in samples)
    yield round(statistics.fmean(values), 3)
    for quantile in (0.5, 0.95, 0.99, 1.0):
        yield values[math.ceil(len(values) * quantile) - 1]


def check_alias(key, row):
    variant, binding = key
    if binding == 'collision' and variant == 'live':
        return
    if row['status'] != '1':
        if binding == 'collision' and variant in ('unused', 'dead'):
            return
        raise ValueError(f'{key}: could not link')
    expected = 'ffffffff' if variant in ('live', 'explicit') else 'ff00ffff'
    if row['mesh'] != '3' or row['pixel'] != expected:
        raise ValueError(f'{key}: mesh slot {row["mesh"]}, pixel {row["pixel"]}, expected 3, {expected}')
    if variant == 'explicit' and row['terrain'] != '7':
        raise ValueError(f'{key}: explicit location changed')
    if variant == 'live' and binding == 'free' and row['terrain'] != '8':
        raise ValueError(f'{key}: requested free location changed')


def summarize(folder, suite, arm, outputs):
    dimensions, count, rounds = CELLS[suite]
    groups = defaultdict(list)
    observed = {}
    with (folder / 'out.csv').open(newline='') as stream:
        for row in csv.DictReader(stream):
            groups[tuple(row[key] for key in dimensions)].append(row)
            if 'sha256' in row:
                key = (row['side'], row['revision'])
                digest = observed.setdefault(key, row['sha256'])
                if digest != row['sha256'] or digest != outputs.get(key, digest):
                    raise ValueError(f'color/stencil differs for {key} {row["arm"]}')
    if suite in ('shared', 'volume'):
        stages = {('shared',), ('warm',)} if arm.endswith('warm') else {('shared',)}
        if groups.keys() != stages:
            raise ValueError(f'incomplete stages: {list(groups)}')
        count = len(stages)
    elif suite == 'dispatch' and not any(key[1] == 'count' for key in groups):
        count -= 3
    if len(groups) != count:
        raise ValueError(f'{len(groups)} of {count} expected cases')
    result = []
    for key, samples in sorted(groups.items()):
        if suite == 'alias':
            check_alias(key, samples[0])
        index = next(field for field in ('round', 'repeat', 'program') if field in samples[0])
        if sorted(int(row[index]) for row in samples) != list(range(rounds)):
            raise ValueError(f'incomplete or duplicate {index} for {key}')
        if suite == 'depth':
            if key not in {('copy',), ('draw',)}:
                raise ValueError(f'unexpected depth phase {key}')
            for row in samples:
                size = 2570 * 1498 if arm.startswith('full') else 64 * 64
                if int(row['pixels']) != size or any(int(row[field]) for field in
                        ('attachment', 'dsa', 'shader', 'bound', 'different', 'previous', 'untouched')):
                    raise ValueError(f'depth/stencil mismatch: {row}')
        statuses = Counter(row['status'] for row in samples if 'status' in row)
        for metric in samples[0]:
            if metric.endswith('_ns'):
                result.append(
                    [
                        folder.name,
                        *key,
                        metric[:-3],
                        len(samples),
                        *stats(row[metric] for row in samples),
                        json.dumps(statuses, sort_keys=True),
                    ]
                )
    outputs.update(observed)
    return result


def report(output):
    manifest = json.loads((output / 'replay.json').read_text())
    rows = defaultdict(list)
    failures = 0
    outputs = {}
    for name, suite, arm in manifest['trials']:
        folder = output / name
        try:
            if not (folder / 'done').is_file() or (folder / 'exit.txt').read_text().strip() != '0':
                raise ValueError('failed or unfinished; inspect err.log and any stuck.* stacks')
            rows[suite].extend(summarize(folder, suite, arm, outputs))
        except (OSError, ValueError, KeyError, TypeError, csv.Error) as error:
            print(name, error, file=sys.stderr)
            failures += 1
    for suite, entries in rows.items():
        with (output / f'{suite}-us.csv').open('w', newline='') as stream:
            writer = csv.writer(stream)
            writer.writerow(
                [
                    'launch',
                    *CELLS[suite][0],
                    'metric',
                    'samples',
                    'mean',
                    'p50',
                    'p95',
                    'p99',
                    'max',
                    'statuses',
                ]
            )
            writer.writerows(entries)
    print(
        f'{len(manifest["trials"])} planned launches, {failures} failed or incomplete; {len(outputs)} output revisions'
    )
    return failures


if __name__ == '__main__':
    raise SystemExit(bool(report(Path(sys.argv[1]))))
