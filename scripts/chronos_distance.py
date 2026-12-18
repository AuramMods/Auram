"""Measure native player-distance propagation, not a worker speedup."""
import argparse
from collections import Counter
import json
from math import floor
from pathlib import Path
from statistics import median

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


def windows(directory):
    count = len(list(directory.glob('*-ticks.json')))
    loaded, _, options = environment(directory, ['off'] * count)
    if not count or options.get('distanceFlight') != 'true':
        raise ValueError('Expected native flight with lab.distanceFlight=true')
    scores = []
    for phase in range(count):
        ticks = json.loads((directory / f'{phase}-off-ticks.json').read_text())
        if len(ticks) != int(options.get('ticks', 240)):
            raise ValueError(f'Incomplete window {phase}')
        capture = json.loads((directory / f'{phase}-off-distance.json').read_text())
        scores.append(screen(capture, ticks, options.get('distanceOrder') == 'true'))
    return dict(loaded=loaded, windows=scores)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', type=Path)
    print(json.dumps(windows(parser.parse_args().directory), indent=2))
