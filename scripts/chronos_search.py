"""Screen whole path searches for advance notice. No match here authorizes a cached path."""
import argparse
from collections import Counter
import json
from pathlib import Path

from chronos_trials import environment, pooled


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
    return dict(ticks=len(ticks), startSignals=capture['startSignals'], endSignals=capture['endSignals'],
                busiestTick=busiest, busiestCpuMs=by_tick[busiest] / 1e6,
                closures=[dict(serverTick=tick, calls=row['all'], cpuMs=row['allCpu'] / 1e6,
                               previousWalk=row['previousWalk'], changedWalk=row['changedWalk'],
                               changedWalk1ms=row['changedWalk1ms'], changedCpuMs=row['changedWalkCpu'] / 1e6)
                          for tick, row in closures.items()],
                groups={name: dict(calls=calls[name], cpuMs=cpu[name] / 1e6,
                                   cpuMsPerTick=cpu[name] / len(ticks) / 1e6) for name in groups})


def windows(directory):
    paths = sorted(directory.glob('*-ticks.json'), key=lambda path: int(path.name.split('-')[0]))
    modes = [path.name.split('-')[1] for path in paths]
    loaded, _, options = environment(directory, modes)
    if not modes or options.get('searchDemand') != 'true':
        raise ValueError('Run a village fixture with lab.searchDemand=true')
    scores = {}
    for phase, (path, mode) in enumerate(zip(paths, modes)):
        prefix = f'{phase}-{mode}'
        ticks = json.loads(path.read_text())
        if path.name != f'{prefix}-ticks.json' or len(ticks) != int(options.get('ticks', 240)):
            raise ValueError(f'Incomplete window {prefix}')
        capture = json.loads((directory / f'{prefix}-searches.json').read_text())
        requests = json.loads((directory / f'{prefix}-requests.json').read_text())
        scores[prefix] = dict(screen(capture, ticks, requests), timing=pooled([ticks]))
    return dict(loaded=loaded, windows=scores)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', type=Path)
    print(json.dumps(windows(parser.parse_args().directory), indent=2))
