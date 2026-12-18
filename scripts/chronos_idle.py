"""Compare workshop ticker visits, native method entries and Chronos decisions."""
import argparse
from collections import Counter, defaultdict
from itertools import groupby
import json
from pathlib import Path

from chronos_compare import measured_work, outer_visits, verify_workshop
from chronos_trials import environment, pooled


def wrapper_interruptions(spans, mode):
    groups = [list(group) for _, group in groupby(spans, key=lambda span: span['lifetime'])]
    if len(groups) != 2:
        raise ValueError('Missing wrapper replacement')
    quiet = 'body-avoided' if mode == 'APPLY' else 'would-avoid'
    skip = 'dispatch-skipped' if mode == 'APPLY' else 'would-skip'
    expected = []
    for wake in ('INPUT', 'INPUT', 'INPUT', 'COOLING'):
        expected.append(('CAMPFIRE', 'cook', 'QUIET', quiet))
        expected.append(('DISPATCH', 'cook', 'QUIET', skip))
        if mode == 'SHADOW':
            expected.append(('CAMPFIRE', 'cook', 'QUIET', quiet))
        expected.append(('CAMPFIRE', 'cooldown' if wake == 'COOLING' else 'cook', wake, 'native'))
    for group, sequence in zip(groups, [expected, [('CAMPFIRE', 'cook', 'INPUT', 'native')]]):
        slots = Counter()
        if len(group) != len(sequence):
            raise ValueError('Missing or duplicated wrapper call')
        for span, event in zip(group, sequence):
            site = span['site']
            slots[site] += 1
            if (span['mode'] != mode or span['slot'] != slots[site]
                    or (site, span['input'], span['output'], span['reason']) != event):
                raise ValueError('Wrong same-tick wrapper decision')


def order_wakes(spans, first_tick):
    groups = [list(group) for _, group in groupby(spans, key=lambda span: span['lifetime'])]
    if len(groups) != 2:
        raise ValueError('Order replay needs a new lifetime after replacement')
    original, replacement = groups
    parks = [span['tick'] - first_tick for span in original if span['site'] == 'SLEEP']
    if parks != [1, 6, 13, 17]:
        raise ValueError('Missing park before marker write, rebind or removal')
    if any(span['tick'] - first_tick in (2, 3, 7, 8, 9, 18, 19, 20) for span in original):
        raise ValueError('Unexpected call between park and wake')
    for group, expected in ((original, [(4, 'INPUT'), (10, 'INPUT'), (14, 'COOLING')]),
                            (replacement, [(21, 'INPUT'), (22, 'INPUT')])):
        native = [(span['tick'] - first_tick, span['output']) for span in group if span['reason'] == 'native']
        if native != expected:
            raise ValueError('Wrong wake tick or duplicate native call')


def interruptions(trace, mode, tick, dispatch=False, park=False):
    spans = [span for span in trace['spans'] if span['tick'] == tick and span['dimension'] == 'minecraft:overworld']
    positions = {span['position'] for span in spans if span['input'] == 'standby' and span['slot'] == 412}
    if len(positions) != 1:
        raise ValueError('Missing or ambiguous same-tick brewing replay')
    if dispatch:
        wrapper = next(iter(positions)) + 1
        wrapper_interruptions([span for span in spans if span['position'] == wrapper], mode)
        if park and mode == 'APPLY':
            order_wakes([span for span in trace['spans'] if span['dimension'] == 'minecraft:overworld'
                         and span['position'] == wrapper + 1], tick + 1)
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


def decisions(trace, mode, stations, ticks, costs, dispatch=False, park=False):
    sites = {'CAMPFIRE', 'STANDBY'}
    if dispatch:
        sites.add('DISPATCH')
    if park:
        sites.add('SLEEP')
    if trace['dropped'] or {key for key, value in trace['modes'].items() if value != 'OFF'} != sites:
        raise ValueError('Need complete campfire and standby traces only')
    if any(trace['modes'][site] != mode for site in sites):
        raise ValueError('Wrong idle mode')
    calls = {}
    results = defaultdict(Counter)
    slots = Counter()
    gates = {}
    parked = set()
    omitted = outer_visits(costs, stations, ticks, trace) if park else set()
    if park:
        parks = [span for span in trace['spans'] if span['site'] == 'SLEEP']
        if (trace['sleep']['parked'] != len(parks) or any(span['reason'] != 'parked' for span in parks)
                or mode == 'SHADOW' and any(trace['sleep'].values())):
            raise ValueError('Sleep counters disagree with the recorded parks')
    for span in trace['spans']:
        position = str(span['position'])
        if span['dimension'] != 'minecraft:overworld' or position not in stations:
            continue
        row = stations[position]
        site = 'CAMPFIRE' if row == 'CAMPFIRE' else 'STANDBY'
        step = ticks.get(span['tick'])
        state = span['output']
        slots[position, span['site']] += 1
        if (step is None or span['slot'] != slots[position, span['site']] or span['mode'] != mode):
            raise ValueError(f'Bad decision at {position}, step {step}')
        if park and span['site'] == 'SLEEP':
            if (mode != 'APPLY' or row != 'CAMPFIRE' or span['reason'] != 'parked' or state != 'QUIET'
                    or span['input'] != 'cook' or (position, step) in parked):
                raise ValueError('Only quiet cooking calls may park')
            parked.add((position, step))
            continue
        if dispatch and span['site'] == 'DISPATCH':
            reason = 'dispatch-skipped' if mode == 'APPLY' else 'would-skip'
            operation = 'cook' if row == 'CAMPFIRE' else 'standby'
            if ((position, step) in gates or state != 'QUIET' or span['reason'] != reason
                    or span['input'] != operation or (position, step) in calls):
                raise ValueError(f'Bad dispatch at {position}, step {step}')
            gates[position, step] = operation, state
            if mode == 'APPLY':
                calls[position, step] = operation, state
            results[row][reason] += 1
            continue
        reason = 'native'
        if state == 'QUIET':
            reason = 'body-avoided' if mode == 'APPLY' else 'would-avoid'
        if ((position, step) in calls or span['site'] != site or span['reason'] != reason
                or not dispatch and span['slot'] != step + 1):
            raise ValueError(f'Bad decision at {position}, step {step}')
        calls[position, step] = span['input'], state
        results[row][reason] += 1
    asleep = parked | omitted
    if not parked <= gates.keys() or any(key in calls or (key[0], key[1] - 1) not in asleep for key in omitted):
        raise ValueError('List omission without a matching prior park')
    for key in omitted:
        calls[key] = 'cook', 'QUIET'
    if omitted:
        results['CAMPFIRE']['visits-removed'] = len(omitted)
    if len(calls) != len(stations) * len(ticks):
        raise ValueError('Missing idle decisions')
    if dispatch:
        fires = [pos for pos, row in stations.items() if row == 'CAMPFIRE']
        expected = {(pos, step): ('cook', 'QUIET') for index, pos in enumerate(fires)
                    for step in range(1, len(ticks))
                    if index % 4 == 0 and step < 24 or index % 4 == 2 and step != 64}
        expected.update({key: value for key, value in calls.items() if value == ('standby', 'QUIET')})
        if not expected or gates.keys() | omitted != expected.keys() or any(calls[key] != value for key, value in expected.items()):
            raise ValueError('Dispatch missed a wake or disagreed with the live guard')
    for row, counts in results.items():
        cost = costs[row]
        entered = counts['native'] + counts['would-avoid'] + counts['body-avoided']
        if dispatch and (cost['bound'] != entered or cost['visits'] != entered + counts['dispatch-skipped']):
            raise ValueError(f'{row}: bound dispatch count mismatch')
        if cost['calls'] != entered or cost['bodies'] != cost['calls'] - counts['body-avoided']:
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
    dispatch = options.get('dispatch', 'false').lower() == 'true'
    park = options.get('park') == 'true'
    if park and (not dispatch or options.get('orderReplay') != 'true'):
        raise ValueError('Visit replay requires dispatch and independent iterator probes')
    if sleep and dispatch:
        raise ValueError('Run sleep prediction and live dispatch separately')
    if (sleep or dispatch) and (options.get('workshop') != '4' or options.get('stagger', 'false').lower() != 'false'):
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
        if park:
            markers = [line for line in (root / f'{prefix}.csv').read_text().splitlines() if line.startswith('order:')]
            if markers != ['order:4:false:1', 'order:9:false:0', 'order:10:true:0', 'order:10:false:1',
                           'order:14:false:6', 'order:20:false:0', 'order:22:true:1']:
                raise ValueError('Missing earlier/later write, rebind or replacement')
            if any('outer' not in cost for cost in costs.values()):
                raise ValueError('Missing iterator probe')
        if sleep and mode != 'off':
            if fires.get('attempts') != fires['calls']:
                raise ValueError('Bound visits and eligible campfire calls disagree')
        elif predictions or fires.get('attempts'):
            raise ValueError('Unexpected sleep probe in control')
        if mode == 'off':
            if dispatch and any(cost['visits'] != cost['calls'] or cost['bound'] != cost['calls'] for cost in costs.values()):
                raise ValueError('Skipped bound dispatch with Chronos off')
            if any(cost['calls'] != cost['bodies'] for cost in costs.values()):
                raise ValueError('Missing native method entries with Chronos off')
            continue
        samples = json.loads((root / f'{prefix}-ticks.json').read_text())
        ticks = {sample['serverTick']: step for step, sample in enumerate(samples)}
        if len(ticks) < 401 or len(ticks) != int(options['ticks']):
            raise ValueError('Need a full brewing cycle')
        trace = json.loads((root / f'{prefix}-trace.json').read_text())
        guard_mode = 'SHADOW' if mode == 'shadow' else 'APPLY'
        calls, counts = decisions(trace, guard_mode, stations, ticks, costs, dispatch, park)
        if sleep:
            result['dispatchPredictionsPerWindow'] = sleep_proof(stations, predictions, len(ticks), calls)
        result['sameTickCalls'] = interruptions(trace, guard_mode, samples[0]['serverTick'] - 1, dispatch, park)
        if park and mode == 'apply0':
            result['serverSleep'] = trace['sleep']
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
    modes = [path.name.split('-')[1] for path in sorted(root.glob('*-ticks.json'))]
    loaded, installed, options = environment(root, modes)
    dispatch = options.get('dispatch') == 'true'
    park = options.get('park') == 'true'
    baseline = 'bound' if park else 'inline' if dispatch else 'off'
    warmup = ['off', baseline, 'apply0'] if dispatch else ['off', 'apply0']
    if modes != warmup + [baseline, 'apply0', 'apply0', baseline]:
        raise ValueError('Need warmup and mirrored idle windows')
    if dispatch and '-Dauramchronos.dispatch=true' not in json.loads((root / 'lab.json').read_text())['command']:
        raise ValueError('Missing production dispatch switch')
    if park and (not dispatch or options.get('orderReplay') == 'true'):
        raise ValueError('Time the bound comparator without iterator probes')
    skips = []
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
        if index < len(warmup):
            continue
        if dispatch:
            trace = json.loads((root / f'{prefix}-trace.json').read_text())
            active = {site: value for site, value in trace['modes'].items() if value != 'OFF'}
            expected = {'CAMPFIRE': 'APPLY', 'STANDBY': 'APPLY'}
            if mode in ('apply0', 'bound'):
                expected['DISPATCH'] = 'APPLY'
            if park and mode == 'apply0':
                expected['SLEEP'] = 'APPLY'
                skips.append(trace['sleep'])
                if trace['sleep']['skipped'] <= 0:
                    raise ValueError('No visits removed')
            if active != expected or trace['spans'] or trace['lane']['workers'] != 0:
                raise ValueError(f'Unexpected runtime settings for {prefix}')
        conditions = shop['stations'], shop['initial'], measured_work(shop)
        if index == len(warmup):
            reference = conditions
        if conditions != reference or not conditions[2]['BREW']:
            raise ValueError('Mismatched workload or no completed brews')
        windows[mode].append(samples)
    metrics = {mode: pooled(rows) for mode, rows in windows.items()}
    owner = {mode: [pooled([window])['owner'] for window in rows] for mode, rows in windows.items()}
    result = dict(loaded=loaded, workload=reference, metrics=metrics, owner=owner,
                  saved=metrics[baseline]['owner'] - metrics['apply0']['owner'],
                  drift=abs(owner[baseline][0] - owner[baseline][1]))
    if park:
        result['serverSleep'] = skips
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', type=Path)
    parser.add_argument('--timing', action='store_true')
    args = parser.parse_args()
    print(json.dumps(timing(args.root) if args.timing else verify(args.root), indent=2))
