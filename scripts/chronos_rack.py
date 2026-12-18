"""Check actual list visits, native animation turns and hopper transfers in a storage rack."""
import argparse
from collections import defaultdict
import json
from pathlib import Path

from chronos_compare import measured_work, verify_workshop
from chronos_idle import order_wakes
from chronos_trials import environment, pooled


def check_event(event, step, fed):
    if fed:
        count = 1 + step // 8
        carrot = f'Count:{count}b,Slot:0b,id:"minecraft:carrot"'
        if carrot not in event or f':{64 - count}:lid=' not in event:
            raise ValueError(f'Wrong transfer at step {step}')
    elif 'minecraft:carrot' in event:
        raise ValueError('Transfer without a feeder')
    if fed and (24 <= step < 34 or 64 <= step < 74):
        status, previous, current = event.split(':lid=')[1].split(',')
        opening = step < 34
        start = step - 24 if opening else 74 - step
        end = start + (1 if opening else -1)
        expected = 'OPENING' if opening else 'CLOSING'
        if end in (0, 10):
            expected = 'OPENED' if opening else 'CLOSED'
        if status != expected or abs(float(previous) - start / 10) > 1e-6 or abs(float(current) - end / 10) > 1e-6:
            raise ValueError(f'Wrong animation at step {step}')
        return 'MOVING'
    lid = 'OPENED,1.0,1.0' if fed and 34 <= step < 64 else 'CLOSED,0.0,0.0'
    if not event.endswith(':lid=' + lid):
        raise ValueError(f'Unsettled endpoint at step {step}')
    return 'SETTLING' if fed and step in (34, 74) else 'QUIET'


def check_turns(shop, timeline, mode, spans):
    cost = shop['costs']['RACK']
    size = shop['stations']
    positions = [event.split(':', 3)[2] for event in shop['events'][:size]]
    visited = {(position, timeline[tick]) for position, ticks in cost['outer'].items() for tick in ticks}
    decisions = defaultdict(list)
    for span in spans:
        position = str(span['position'])
        if position in cost['outer'] and span['dimension'] == 'minecraft:overworld':
            if span['input'] != 'lid' or span['tick'] not in timeline:
                raise ValueError('Unexpected operation at a box')
            decisions[position, timeline[span['tick']]].append((span['site'], span['output'], span['reason']))
    native = quiet_revisits = 0
    parked = set()
    for index, event in enumerate(shop['events']):
        step, station = divmod(index, size)
        position = positions[station]
        state = check_event(event, step, station % 8 == 0)
        expected = []
        if (position, step) not in visited:
            if mode != 'apply0' or position not in parked or state != 'QUIET':
                raise ValueError(f'Unjustified absence: {position} at step {step}')
        elif state != 'QUIET':
            parked.discard(position)
            if mode != 'off':
                expected.append(('SHULKER', state, 'native'))
            native += 1
        elif mode in ('shadow', 'off'):
            native += 1
            if mode == 'shadow':
                expected = [('DISPATCH', state, 'would-skip'), ('SHULKER', state, 'would-avoid')]
        else:
            if mode == 'apply0':
                if position in parked:
                    quiet_revisits += 1
                parked.add(position)
                expected.append(('SLEEP', state, 'parked'))
            expected.append(('DISPATCH', state, 'dispatch-skipped'))
        if decisions.get((position, step), []) != expected:
            raise ValueError(f'Wrong lid decision: {position} at step {step}')
    if cost['calls'] != native or cost['bodies'] != native:
        raise ValueError('Native animation count disagrees with replay')
    return dict(visits=len(visited), native=native, skipped=len(shop['events']) - len(visited),
                quietRevisits=quiet_revisits)


def verify(root, timing=False, require_local_wakes=False):
    arms = ['off', 'bound', 'apply0']
    modes = arms + arms + arms[::-1] if timing else ['off', 'shadow', 'bound', 'apply0', 'off']
    loaded, installed, options = environment(root, modes)
    if installed[0] or options['site'] != 'rack' or options['rows'] != 'RACK' or options['settled'] != str(timing).lower():
        raise ValueError('Expected full-pack storage fixture')
    copies = int(options['workshop'])
    ticks = int(options['ticks'])
    size = int(options['areas']) * copies
    if copies % 8 or ticks < 76 or (timing and (ticks % 8 or options['capture'] != '0')):
        raise ValueError('Incomplete rack, animation or timing interval')
    transfers = size // 8 * ((ticks + 7) // 8)
    result = dict(loaded=loaded, stations=size, transfers=transfers, ticks=ticks)
    if not timing:
        replay = verify_workshop(root)
        if replay.get('controlRows') != 12 or replay['windows'] != len(modes):
            raise ValueError('Missing order markers or windows')
        markers = (root / '0-off.csv').read_text().splitlines()
        if [line for line in markers if line.startswith('lid:')] != [
                'lid:4:false:0.1', 'lid:16:false:1.0', 'lid:17:true:1.0', 'lid:17:false:0.9', 'lid:18:false:1.0']:
            raise ValueError('Wrong earlier or later lid event')
    windows = defaultdict(list)
    for index, mode in enumerate(modes):
        prefix = f'{index}-{mode}'
        shop = json.loads((root / f'{prefix}-workshop.json').read_text())
        samples = json.loads((root / f'{prefix}-ticks.json').read_text())
        timeline = {row['serverTick']: step for step, row in enumerate(samples)}
        if len(samples) != ticks or shop['stations'] != size or measured_work(shop) != {'RACK': transfers}:
            raise ValueError(f'{prefix}: mismatched demand')
        first = samples[0]['serverTick']
        if any(row['serverTick'] != first + step or row['step'] != int(options['warmup']) + step
               for step, row in enumerate(samples)):
            raise ValueError(f'{prefix}: discontinuous tick sequence')
        trace_path = root / f'{prefix}-trace.json'
        spans = []
        if mode != 'off':
            trace = json.loads(trace_path.read_text())
            expected = {'SHULKER', 'DISPATCH'}
            if mode != 'bound':
                expected.add('SLEEP')
            if not timing:
                expected.add('CAMPFIRE')
            active = {site: value for site, value in trace['modes'].items() if value != 'OFF'}
            if active != dict.fromkeys(expected, 'SHADOW' if mode == 'shadow' else 'APPLY') or trace['lane']['workers'] or trace['dropped']:
                raise ValueError(f'{prefix}: wrong sites or incomplete trace')
            spans = trace['spans']
            if mode == 'apply0':
                if trace['sleep']['skipped'] <= 0:
                    raise ValueError('No visits skipped')
                if not timing or index >= len(arms):
                    result.setdefault('serverSleep', []).append(trace['sleep'])
        elif trace_path.exists():
            raise ValueError('Unexpected trace with Chronos off')
        if timing:
            if shop['events'] or shop['costs'] or spans or options.get('orderReplay') == 'true':
                raise ValueError('Instrumented timing window')
            if index >= len(arms):
                if result.setdefault('initial', shop['initial']) != shop['initial']:
                    raise ValueError('Mismatched initial inventories')
                windows[mode].append(samples)
        else:
            result[prefix] = check_turns(shop, timeline, mode, spans)
            if mode == 'apply0':
                if require_local_wakes and result[prefix]['quietRevisits']:
                    raise ValueError('Unrelated removal revisited a parked rack without a lid change')
                fire, = {span['position'] for span in spans if span['output'] == 'INPUT'}
                order_wakes([span for span in spans if span['position'] == fire], min(timeline))
                box = [span for span in spans if span['position'] == fire + 2]
                if [timeline[span['tick']] for span in box if span['site'] == 'SLEEP'] != [0, 15, 20]:
                    raise ValueError('Missing sleep before or after marker events')
    if timing:
        metrics = {mode: pooled(rows) for mode, rows in windows.items()}
        owner = {mode: [pooled([row])['owner'] for row in rows] for mode, rows in windows.items()}
        result.update(metrics=metrics, owner=owner,
                      saved={mode: metrics[mode]['owner'] - metrics['apply0']['owner'] for mode in arms[:2]},
                      drift={mode: abs(values[0] - values[1]) for mode, values in owner.items()})
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--timing', action='store_true')
    mode.add_argument('--require-local-wakes', action='store_true', help='Reject a repeat visit to an unchanged, parked box')
    args = parser.parse_args()
    print(json.dumps(verify(args.root, args.timing, args.require_local_wakes), indent=2))
