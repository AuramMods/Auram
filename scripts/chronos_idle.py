"""Compare workshop ticker visits, native method entries and Chronos decisions."""
import argparse
from collections import Counter, defaultdict
from itertools import groupby
import json
from pathlib import Path

from chronos_compare import measured_work, verify_workshop
from chronos_trials import environment, pooled


def interruptions(trace, mode, tick):
    spans = [span for span in trace['spans'] if span['tick'] == tick and span['dimension'] == 'minecraft:overworld']
    positions = {span['position'] for span in spans if span['input'] == 'standby' and span['slot'] == 412}
    if len(positions) != 1:
        raise ValueError('Missing or ambiguous same-tick brewing replay')
    controls = [span for span in spans if span['position'] in positions]
    expected = [
        ('standby', 'FUEL FUEL QUIET BOTTLES QUIET BOTTLES BOTTLES QUIET BOTTLES BOTTLES QUIET INPUT'.split()
         + ['BREWING'] * 400),
        ('standby', ['FUEL']),
        ('cook', ['QUIET', 'INPUT', 'QUIET', 'INPUT', 'INPUT']),
        ('cooldown', ['COOLING', 'COOLING', 'QUIET']),
        ('cook', ['UNSUPPORTED'] * 5),
        ('cooldown', ['UNSUPPORTED'] * 3),
    ]
    groups = [list(group) for _, group in groupby(controls, key=lambda span: span['lifetime'])]
    if len(groups) != len(expected) or len({span['lifetime'] for span in controls}) != len(expected):
        raise ValueError('Missing replacement in same-tick replay')
    for group, (operation, states) in zip(groups, expected):
        site = 'STANDBY' if operation == 'standby' else 'CAMPFIRE'
        quiet = 'body-avoided' if mode == 'APPLY' else 'would-avoid'
        actual = [(span['site'], span['mode'], span['input'], span['slot'], span['output'], span['reason']) for span in group]
        if actual != [(site, mode, operation, slot, state, quiet if state == 'QUIET' else 'native')
                      for slot, state in enumerate(states, 1)]:
            raise ValueError(f'Wrong same-tick decision for {operation}')
    return len(controls)


def decisions(trace, mode, stations, ticks, costs):
    sites = {'CAMPFIRE', 'STANDBY'}
    if trace['dropped'] or {key for key, value in trace['modes'].items() if value != 'OFF'} != sites:
        raise ValueError('Need complete campfire and standby traces only')
    if any(trace['modes'][site] != mode for site in sites):
        raise ValueError('Wrong idle mode')
    calls = {}
    results = defaultdict(Counter)
    for span in trace['spans']:
        position = str(span['position'])
        if span['dimension'] != 'minecraft:overworld' or position not in stations:
            continue
        row = stations[position]
        site = 'CAMPFIRE' if row == 'CAMPFIRE' else 'STANDBY'
        step = ticks.get(span['tick'])
        state = span['output']
        reason = 'native'
        if state == 'QUIET':
            reason = 'body-avoided' if mode == 'APPLY' else 'would-avoid'
        if (step is None or (position, step) in calls or span['slot'] != step + 1
                or span['site'] != site or span['mode'] != mode or span['reason'] != reason):
            raise ValueError(f'Bad decision at {position}, step {step}')
        calls[position, step] = span['input'], state
        results[row][reason] += 1
    if len(calls) != len(stations) * len(ticks):
        raise ValueError('Missing idle decisions')
    for row, counts in results.items():
        cost = costs[row]
        if cost['calls'] != sum(counts.values()) or cost['bodies'] != cost['calls'] - counts['body-avoided']:
            raise ValueError(f'{row}: native method entries disagree with guards')
    return calls, dict(results)


def sleep_proof(stations, predictions, ticks, calls=None):
    fires = [pos for pos, row in stations.items() if row == 'CAMPFIRE']
    if not fires or len(fires) % 4 or set(predictions) != set(fires) or ticks < 365:
        raise ValueError('Missing campfire dispatch histories or deadline controls')
    totals = Counter()
    for index, position in enumerate(fires):
        expected = ['CHECK'] * ticks
        if index % 4 == 0:
            expected[1:24] = ['SLEEP'] * 23
            expected[24] = 'WRITE'
            if calls is not None and (calls[position, 24] != ('cook', 'INPUT')
                                      or calls[position, 64] != ('cooldown', 'COOLING')):
                raise ValueError('Missing insertion or extinguish at the expected slot')
        elif index % 4 == 2:
            expected[1:] = ['SLEEP'] * (ticks - 1)
            expected[64] = 'WRITE'
            for step in range(164, ticks, 100):
                expected[step] = 'DUE'
            if calls is not None and calls[position, 64] != ('cook', 'QUIET'):
                raise ValueError('Expected a restored empty slot after two writes')
        if predictions[position] != expected:
            raise ValueError(f'Wrong sleep, write or deadline at campfire {position}')
        if calls is not None and any(calls[position, step] != ('cook', 'QUIET')
                                     for step, decision in enumerate(expected) if decision == 'SLEEP'):
            raise ValueError(f'False campfire sleep at {position}')
        totals.update(expected)
    return dict(totals)


def verify(root):
    modes = ['off', 'shadow', 'apply0', 'off']
    loaded, installed, options = environment(root, modes)
    if installed[0] or options['site'] != 'idle' or options.get('settled') != 'false':
        raise ValueError('Use the full idle fixture with a reset after warmup')
    result = verify_workshop(root)
    if result['windows'] != len(modes) or not result.get('controlRows') or result['measured']['BREW'] <= 0:
        raise ValueError('Incomplete replay or no completed brews')
    result['loaded'] = loaded
    result.pop('proofs')
    sleep = options.get('sleepReplay', 'false').lower() == 'true'
    if sleep and (options.get('workshop') != '4' or options.get('stagger', 'false').lower() != 'false'):
        raise ValueError('Use four copies per row and synchronized writes for the sleep replay')
    for index, mode in enumerate(modes):
        prefix = f'{index}-{mode}'
        shop = json.loads((root / f'{prefix}-workshop.json').read_text())
        costs = shop['costs']
        if set(costs) != {'CAMPFIRE', 'EMPTY_STAND', 'BOTTLES', 'BREW'}:
            raise ValueError('Need a census of all four idle rows')
        stations = {event.split(':', 3)[2]: event.split(':', 3)[1] for event in shop['events'][:shop['stations']]}
        fires = costs['CAMPFIRE']
        predictions = fires.get('predictions', {})
        if sleep and mode != 'off':
            if fires.get('attempts') != fires['calls']:
                raise ValueError('Bound visits and eligible campfire calls disagree')
        elif predictions or fires.get('attempts'):
            raise ValueError('Unexpected sleep probe in control')
        if mode == 'off':
            if any(cost['calls'] != cost['bodies'] for cost in costs.values()):
                raise ValueError('Missing native method entries with Chronos off')
            continue
        samples = json.loads((root / f'{prefix}-ticks.json').read_text())
        ticks = {sample['serverTick']: step for step, sample in enumerate(samples)}
        if len(ticks) < 401 or len(ticks) != int(options['ticks']):
            raise ValueError('Need a full brewing cycle')
        trace = json.loads((root / f'{prefix}-trace.json').read_text())
        guard_mode = 'SHADOW' if mode == 'shadow' else 'APPLY'
        calls, counts = decisions(trace, guard_mode, stations, ticks, costs)
        if sleep:
            result['dispatchPredictionsPerWindow'] = sleep_proof(stations, predictions, len(ticks), calls)
        result['sameTickCalls'] = interruptions(trace, guard_mode, samples[0]['serverTick'] - 1)
        result[mode] = counts
        if mode == 'shadow':
            predicted = calls
        elif calls != predicted:
            raise ValueError('Shadow and apply disagree on a due call')
        for position, row in stations.items():
            if row == 'BOTTLES' and any(calls[position, step] != ('standby', 'BOTTLES') for step in (24, 64)):
                raise ValueError('Missed bottle change')
            if row == 'BREW' and any(calls[position, step][1] == 'QUIET' for step in range(401)):
                raise ValueError('Suppressed active brewing')
        seen = set(calls.values())
        if not {('cook', 'INPUT'), ('cook', 'QUIET'), ('cooldown', 'COOLING'), ('cooldown', 'QUIET'),
                ('standby', 'QUIET'), ('standby', 'BREWING')} <= seen:
            raise ValueError('Missing quiet or active machine states')
    return result


def timing(root):
    modes = ['off', 'apply0', 'off', 'apply0', 'apply0', 'off']
    loaded, installed, options = environment(root, modes)
    if (installed[0] or options['site'] != 'idle' or options['capture'] != '0'
            or options.get('sleepReplay', 'false').lower() == 'true'):
        raise ValueError('Use the full idle fixture without tracing')
    windows = defaultdict(list)
    for index, mode in enumerate(modes):
        prefix = f'{index}-{mode}'
        shop = json.loads((root / f'{prefix}-workshop.json').read_text())
        samples = json.loads((root / f'{prefix}-ticks.json').read_text())
        if shop['events'] or shop['costs'] or len(samples) != int(options['ticks']):
            raise ValueError('Incomplete or instrumented timing window')
        if index < 2:
            continue
        conditions = shop['stations'], shop['initial'], measured_work(shop)
        if index == 2:
            reference = conditions
        if conditions != reference or not conditions[2]['BREW']:
            raise ValueError('Mismatched workload or no completed brews')
        windows[mode].append(samples)
    metrics = {mode: pooled(rows) for mode, rows in windows.items()}
    owner = {mode: [pooled([window])['owner'] for window in rows] for mode, rows in windows.items()}
    return dict(loaded=loaded, workload=reference, metrics=metrics, owner=owner,
                saved=metrics['off']['owner'] - metrics['apply0']['owner'],
                drift=abs(owner['off'][0] - owner['off'][1]))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', type=Path)
    parser.add_argument('--timing', action='store_true')
    args = parser.parse_args()
    print(json.dumps(timing(args.root) if args.timing else verify(args.root), indent=2))
