"""Compare interleaved workshop blocks with identical demand at every step."""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
from statistics import median

from chronos_compare import barrel_window, measured_work
from chronos_trials import environment, owner_savings, pooled, reliability


ARMS = ('off', 'prior', 'apply0', 'control')
BARREL_ARMS = ('off', 'apply0', 'slots', 'control')
PERIOD = 19
TICKS = 380
WARMUP = 100
ROWS = 'OPEN LOCKED BLOCKED FEEDING EMPTY_STAND BOTTLES BREW SMOKE CAMPFIRE'.split()
SCHEDULED_ROWS = [row for row in ROWS if row != 'EMPTY_STAND'] + ['RACK']


def schedule(modes, arms=ARMS):
    first = modes[3:7]
    if (tuple(modes[:3]) != arms[:3] or set(first) != {f'switch{row}' for row in range(4)}
            or modes[7:] != first[::-1]):
        raise ValueError('Expected three warm windows and four switchback rows mirrored')
    return first


def split(mode, ticks, blocks, initial, completed, arms):
    if len(blocks) != TICKS // PERIOD:
        raise ValueError(f'{mode}: incomplete blocks')
    previous = initial
    for index, block in enumerate(blocks):
        start = index * PERIOD
        rows = ticks[start:start + PERIOD]
        arm = arms[(int(mode[-1]) + (0, 1, 3, 2)[index % 4] + index // 4) % 4]
        if (block['arm'] != arm or block['lastStep'] != start + PERIOD - 1
                or block['serverTick'] != rows[-1]['serverTick']):
            raise ValueError(f'{mode}: wrong arm or tick at block {index}')
        actions = measured_work(dict(initial=previous, completed=block['completed']))
        yield arm, rows, actions
        previous = block['completed']
    if previous != completed:
        raise ValueError(f'{mode}: last block does not match workshop')


def barrel_blocks(blocks, receipt, blocked, checks):
    calls = direct = 0
    endpoints = []
    for block in blocks:
        totals = block.get('barrels', {})
        delta = totals.get('calls', 0) - calls
        if not 0 < delta <= PERIOD * blocked:
            raise ValueError('Missing or impossible barrel demand')
        calls += delta
        checks[block['arm']] += delta
        if block['arm'] == 'slots':
            direct += delta
        if totals != dict(calls=calls, full=calls, direct=direct):
            raise ValueError('Wrong barrel scan arm or full count')
        endpoints.append(calls)
    if not blocks or blocks[-1]['barrels'] != receipt:
        raise ValueError('Barrel checks do not match workshop')
    return endpoints


def metrics(groups, skip):
    return {arm: pooled([block[skip:] for block in blocks]) for arm, blocks in groups.items()}


def comparison(groups, skip, sparse):
    modes = metrics(groups, skip)
    owner = {arm: stats['owner'] for arm, stats in modes.items() if arm != 'control'}
    control = modes['control']['owner']
    if 'slots' in owner:
        saved = dict(slotsVsApply0=owner['apply0'] - owner['slots'], slotsVsOff=owner['off'] - owner['slots'],
                     slotsVsFasterBaseline=min(owner['apply0'], control) - owner['slots'])
        return dict(modes=modes, drift=abs(owner['apply0'] - control), saved=saved)
    result = dict(modes=modes, drift=abs(owner['off'] - control))
    if not sparse:
        saved = owner_savings(owner, 'off')
        saved['vsFasterControlOrPrior'] = min(saved['apply0VsBest'], control - owner['apply0'])
        saved['vsMeanControlOrPrior'] = min((owner['off'] + control) / 2, owner['prior']) - owner['apply0']
        result['saved'] = saved
    return result


def sleep_blocks(blocks):
    totals = Counter()
    for block in blocks:
        receipt = block.get('sleep', {})
        if block['arm'] != 'apply0':
            if 'sleep' in block:
                raise ValueError('Unexpected sleep in control block')
            continue
        if (receipt.get('parked', 0) <= 0 or receipt.get('skipped', 0) <= 0
                or receipt['skipped'] > (PERIOD - 1) * receipt['parked']):
            raise ValueError('Missing or impossible sleep totals')
        totals.update(receipt)
    return totals


def score(directories, *, sparse_control=False, nearby_player=False, barrel_scan=False, scheduler=False):
    if not directories or len({root.resolve() for root in directories}) != len(directories):
        raise ValueError('Expected distinct launches')
    if sparse_control and barrel_scan:
        raise ValueError('Barrel scans require a workshop')
    if scheduler and (sparse_control or barrel_scan):
        raise ValueError('Scheduler requires a mixed workshop')
    arms = BARREL_ARMS if barrel_scan else ARMS
    expected_rows = SCHEDULED_ROWS if scheduler else ROWS
    productive = ['OPEN', 'LOCKED', 'BLOCKED', 'FEEDING', 'BREW', 'SMOKE']
    if scheduler:
        productive.append('RACK')
    expected = None
    launches, groups = [], defaultdict(list)
    for root in directories:
        paths = sorted(root.glob('*-ticks.json'), key=lambda path: int(path.name.split('-')[0]))
        modes = [path.name.split('-')[1] for path in paths]
        order = schedule(modes, arms)
        loaded, installed, options = environment(root, modes)
        copies = int(options['workshop'])
        required = dict(site='workshop', settled='true', stagger='true', capture='0', areas='2',
                        ticks=str(TICKS), warmup=str(WARMUP), villagers='0', machines='0', drops='0')
        if (any(options.get(key) != value for key, value in required.items()) or copies < 0
                or (copies == 0) != sparse_control or options.get('rows', 'all') != (','.join(expected_rows) if scheduler else 'all')
                or options.get('scheduler', 'false') != str(scheduler).lower()
                or any(options.get(key, 'false') != 'false' for key in ('dispatch', 'orderReplay', 'workshopReplay', 'census'))
                or options.get('barrelScan', 'false') != str(barrel_scan).lower()
                or options.get('stationary', 'false') != str(nearby_player).lower()
                or any(options.get(key, '0') != '0' for key in ('walkers', 'mapInterval'))):
            raise ValueError(f'{root}: wrong switchback fixture')
        windows, local, counts, checks = {}, defaultdict(list), defaultdict(Counter), Counter()
        sleep = Counter()
        last = None
        for index, (path, mode) in enumerate(zip(paths, modes)):
            prefix = f'{index}-{mode}'
            ticks = json.loads(path.read_text())
            if (path.name != f'{prefix}-ticks.json' or len(ticks) != TICKS
                    or last is not None and ticks[0]['serverTick'] != last + WARMUP + 1
                    or any(row['step'] != step + WARMUP or row['serverTick'] != ticks[0]['serverTick'] + step
                           for step, row in enumerate(ticks))):
                raise ValueError(f'{prefix}: incomplete tick sequence')
            last = ticks[-1]['serverTick']
            windows[prefix] = reliability(ticks)
            if any(row['nearbyPlayers'] != int(nearby_player) for row in ticks):
                raise ValueError(f'{prefix}: unexpected nearby player count')
            work = json.loads((root / f'{prefix}-work.json').read_text())
            if work.get('stationary', False) is not nearby_player:
                raise ValueError(f'{prefix}: unexpected observer state')
            shop_path = root / f'{prefix}-workshop.json'
            if index < 3:
                if barrel_scan:
                    barrel_window(json.loads(shop_path.read_text()), TICKS, 2 * copies, mode)
                continue
            if (work['areas'] != 2 or any(work[key] for key in ('smelts', 'combats', 'journeys', 'requestedGc', 'sensorCalls'))
                    or any(row['generation'] or row['travel'] for row in ticks)
                    or (root / f'{prefix}-trace.json').exists()):
                raise ValueError(f'{prefix}: unexpected activity or trace')
            if sparse_control:
                if shop_path.exists():
                    raise ValueError(f'{prefix}: unexpected workshop')
                initial, completed = {}, {}
            else:
                shop = json.loads(shop_path.read_text())
                measured = measured_work(shop)
                if (shop['stations'] != copies * 2 * len(expected_rows) or set(shop['completed']) != set(expected_rows)
                        or shop['events'] or shop['costs'] or not measured
                        or not all(measured[row] for row in productive)):
                    raise ValueError(f'{prefix}: wrong workshop or instrumentation')
                initial, completed = shop['initial'], shop['completed']
            blocks = json.loads((root / f'{prefix}-arms.json').read_text())
            if scheduler:
                sleep.update(sleep_blocks(blocks))
            signature = loaded, installed, options, work['processors'], initial, [block['completed'] for block in blocks]
            if barrel_scan:
                receipt = barrel_window(shop, TICKS, 2 * copies, mode)
                signature += (barrel_blocks(blocks, receipt, 2 * copies, checks),)
            if expected is None:
                expected = signature
            if signature != expected:
                raise ValueError(f'{root}/{prefix}: loaded artifacts, conditions or block outputs differ')
            for arm, rows, actions in split(mode, ticks, blocks, initial, completed, arms):
                local[arm].append(rows)
                groups[arm].append(rows)
                counts[arm].update(actions)
        if any(counts[arm] != counts['off'] or checks[arm] != checks['off'] for arm in arms):
            raise ValueError(f'{root}: completed work differs by arm')
        launches.append(dict(path=str(root), order=order, windows=windows, actionsPerArm=counts['off'],
                             allTicks=comparison(local, 0, sparse_control), interior=comparison(local, 1, sparse_control)))
        if barrel_scan:
            launches[-1]['barrelChecksPerArm'] = checks['off']
        if scheduler:
            launches[-1]['apply0GlobalSleep'] = sleep
    result = dict(launches=launches, sparse=sparse_control, nearbyPlayer=nearby_player)
    for key, skip in [('allTicks', 0), ('interior', 1)]:
        drift = median(launch[key]['drift'] for launch in launches)
        result[key] = dict(modes=metrics(groups, skip), drift=drift)
        if barrel_scan:
            savings = [launch[key]['saved'] for launch in launches]
            gains = [saved['slotsVsApply0'] for saved in savings]
            result[key].update(medianVsApply0=median(gains), threshold=max(.1, drift),
                               medianVsOff=median(saved['slotsVsOff'] for saved in savings),
                               medianVsFasterBaseline=median(saved['slotsVsFasterBaseline'] for saved in savings),
                               consistent=len(gains) >= 3 and min(gains) > 0)
        elif not sparse_control:
            gains = [launch[key]['saved']['apply0VsBest'] for launch in launches]
            result[key].update(medianVsBest=median(gains), threshold=max(.1, drift),
                               medianVsFasterControlOrPrior=median(launch[key]['saved']['vsFasterControlOrPrior'] for launch in launches),
                               medianVsMeanControlOrPrior=median(launch[key]['saved']['vsMeanControlOrPrior'] for launch in launches),
                               consistent=len(gains) >= 3 and min(gains) > 0)
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directories', nargs='+', type=Path)
    control = parser.add_mutually_exclusive_group()
    control.add_argument('--sparse-control', action='store_true')
    control.add_argument('--barrel-scan', action='store_true', help='Compare direct full-barrel scans with duplicate apply0 arms')
    control.add_argument('--scheduler', action='store_true', help='Require mixed campfire and shulker sleep with active automation')
    control.add_argument('--nearby-player', action='store_true', help='Require one stationary observer throughout the trial')
    args = parser.parse_args()
    print(json.dumps(score(args.directories, sparse_control=args.sparse_control, nearby_player=args.nearby_player,
                           barrel_scan=args.barrel_scan, scheduler=args.scheduler), indent=2))
