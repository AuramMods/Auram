"""Validate explorer preview replays and compare mirrored, capture-free launches."""
import argparse
from base64 import b64decode
from collections import Counter, defaultdict
import csv
import json
from pathlib import Path
from statistics import mean, median

from chronos_compare import measured_work, menu_responses, menu_timings, overlaps, sleep_activity, verify_workshop
from chronos_rack import menu_window
from chronos_switchback import SCHEDULED_ROWS
from chronos_trials import environment, pooled, reliability


def mirror(modes):
    first = modes[3:8]
    if (set(first) != {'off', 'apply0', 'apply1', 'apply2', 'apply4'} or
            modes != ['off', 'apply0', 'apply1'] + first + ['apply0', 'apply0'] + first[::-1]):
        raise ValueError('Expected three warm windows, five arms, two inline controls and reversed arms')


def pixels(actions, steps, replay):
    if [action['step'] for action in actions] != list(steps) or not actions:
        raise ValueError('Incomplete map cadence')
    result = [(action['centerX'], action['centerZ'], action['manager'], b64decode(action['pixels'], validate=True))
              for action in actions]
    if any(len(row[-1]) != 16384 for row in result):
        raise ValueError('Incomplete map raster')
    if replay and (len(result) < 4 or result[0][:3] != result[1][:3] or result[0][-1] == result[1][-1]):
        raise ValueError('Missing same-grid coastline transition')
    return result


def forecast_pressure(trace, spans, mode, last_tick, baseline=False):
    lane, forecasts, admissions = trace['lane'], trace['forecasts'], trace['admissions']
    groups = admissions['groups']
    if lane['jobLimit'] != 2 or admissions['dropped'] or lane['highWater'] > 2:
        raise ValueError('Expected complete two-slot admission history')
    deadlines = {}
    for group in groups:
        if (len(group) != 2 or group[0]['area'] == group[1]['area'] or group[0]['deadline'] in deadlines
                or any(job['source'] != dict(site='COOKING', purpose='SHADOW') or not job.get('queued')
                       or job['deadline'] != group[0]['deadline'] for job in group)):
            raise ValueError('Expected two admitted cooking chunks per forecast round')
        deadlines[group[0]['deadline']] = max(job['queued'] for job in group)
    held = 2 if last_tick + 1 in deadlines else 0
    batches = len(groups) * 2
    if (lane['held'] != held or lane['bytes'] != held * 4096 or lane['queue'] or lane['running']
            or not baseline and (lane.get('forecastHeld') != held or lane.get('forecastBytes') != lane['bytes'])
            or forecasts['batches'] != batches or forecasts['submitted'] != batches * 8
            or forecasts['declined'] or bool(forecasts['verified']) != bool(lane['workers'])):
        raise ValueError('Unaccounted reservations or missing smoker comparisons')
    attempts = [span for span in spans if lane['workers'] and span['slot'] > 1 and span['reason'] != 'reused']
    contested = [span for span in attempts if deadlines.get(span['tick'] + 1, float('inf')) <= span['start']]
    by_tick = Counter(span['tick'] for span in attempts if span['reason'] != 'declined')
    submitted = sum(by_tick.values())
    recovered = sum(span['reason'] != 'declined' for span in contested)
    accepted = sum(span['reason'] == 'accepted' for span in contested)
    declines = len(attempts) - submitted
    live = not baseline and mode.startswith('apply') and lane['workers'] > 0
    if (lane['submitted'] != batches + submitted or lane['declined'] != ({'jobs': declines} if declines else {})
            or max(by_tick.values(), default=0) > 2 or bool(contested) != bool(lane['workers'])
            or lane.get('forecastYields', 0) != recovered or bool(recovered) != live or bool(accepted) != live):
        raise ValueError('Forecast yields do not match contested live requests')
    return dict(batches=batches, contested=len(contested), yielded=recovered, accepted=accepted)


def route_pressure(trace, spans, mode, last_tick, baseline=False):
    """Count only bands beyond the free capacity before each preview."""
    lane, admissions = trace['lane'], trace['admissions']
    if lane['jobLimit'] != 2 or lane['highWater'] != 2 or admissions['dropped'] or not trace['terrain']['lazy']:
        raise ValueError('Expected complete two-slot route admissions and inline ground')
    reserved = {}
    denied = 0
    for group in admissions['groups']:
        deadline = group[0]['deadline']
        queued = [job['queued'] for job in group if job.get('queued')]
        if (deadline in reserved or deadline > last_tick + 1 or len(queued) > 2
                or any(job['deadline'] != deadline or job['source'] != dict(site='ROUTES', purpose='SHADOW') for job in group)):
            raise ValueError('Unexpected route forecast group')
        reserved[deadline] = queued
        denied += len(group) - len(queued)
    routes = sum(map(len, reserved.values()))
    held = len(reserved.get(last_tick + 1, []))
    if (not routes or lane['held'] != held or lane['bytes'] != held * 512 * 1024
            or lane['forecastHeld'] != (0 if baseline else held) or lane['forecastBytes'] != (0 if baseline else lane['bytes'])
            or lane['queue'] or lane['running'] or lane['expired'] or trace['routes']['invalidated']
            or lane['cancelled'] > sum(span['reason'] == 'late' for span in spans)
            or not 0 <= lane['submitted'] - lane['completed'] <= lane['cancelled']):
        raise ValueError('Unaccounted route reservations')
    attempts = defaultdict(list)
    for span in spans:
        if lane['workers'] and span['slot'] > 1 and span['reason'] != 'reused':
            attempts[span['tick'] + 1].append(span)
    contested = starved = submitted = accepted = 0
    recovered = Counter()
    for deadline, requests in attempts.items():
        queued = reserved.get(deadline, [])
        admitted = [span for span in requests if span['reason'] != 'declined']
        if len(admitted) > 2 or any(time > requests[0]['start'] for time in queued):
            raise ValueError('Invalid reservation order at preview')
        contested += bool(queued)
        starved += len(queued) == 2 and not admitted
        submitted += len(admitted)
        denied += len(requests) - len(admitted)
        extra = admitted[2 - len(queued):]
        recovered[deadline] = len(extra)
        accepted += sum(span['reason'] == 'accepted' for span in extra)
    live = not baseline and mode.startswith('apply') and lane['workers'] > 0
    if (lane['submitted'] != routes + submitted or sum(lane['declined'].values()) != denied
            or set(lane['declined']) - {'jobs', 'copy-budget'}
            or bool(contested) != bool(lane['workers']) or lane['forecastYields'] != recovered.total()
            or bool(recovered.total()) != live or bool(accepted) != live):
        raise ValueError('Route yields do not match live preview admissions')
    checks = [span for span in trace['spans'] if span['site'] == 'ROUTES']
    for span in checks:
        job = span.get('prediction')
        if (span['mode'] != 'SHADOW' or span['reason'].startswith('mismatch') or span['reason'] == 'matched' and not job
                or span['reason'] == 'yielded' and job or job and (job['deadline'] != span['tick']
                    or job['queued'] not in reserved.get(span['tick'], []) or job['end'] > span['end'])):
            raise ValueError('Invalid shadow route receipt')
    yielded = Counter(span['tick'] for span in checks if span['reason'] == 'yielded')
    outcomes = Counter(span['reason'] for span in checks)
    if not outcomes['matched'] or outcomes != trace['stats']['ROUTES']['outcomes'] or yielded - recovered:
        raise ValueError('Missing or inconsistent route comparisons')
    return dict(routes=routes, contested=contested, starved=starved, yielded=recovered.total(), accepted=accepted,
                compared=outcomes['matched'], observedYields=yielded.total())


def bands(trace, mode, ticks, actions, replay, capture, combined=False, scheduler=False, pressure=None, baseline=False):
    workers = int(mode[-1])
    state = mode[:-1].upper()
    lane, stats = trace['lane'], trace['stats']['EXPLORER']
    outcomes = stats['outcomes']
    count = 8 * (len(actions) - int(replay))
    fresh = count // 8 - int(replay)
    used = 'accepted' if state == 'APPLY' else 'shadow-worker'
    active = {site: value for site, value in trace['modes'].items() if value != 'OFF'}
    expected = {'EXPLORER': state}
    if combined:
        expected.update(PICKUP='APPLY', BOTTLES='APPLY')
    if scheduler:
        expected.update(CAMPFIRE='APPLY', SHULKER='APPLY', STANDBY='APPLY', DISPATCH='APPLY', SLEEP='APPLY')
        sleep = trace.get('sleep', {})
        machine_sites = expected.keys() - {'EXPLORER'}
        if (not combined or any(bool(trace['stats'][site]['calls']) != bool(capture) for site in machine_sites)
                or any(sleep.get(key, 0) <= 0 for key in ('parked', 'skipped', 'writes'))
                or sleep['skipped'] > (len(ticks) - 1) * sleep['parked']):
            raise ValueError('Missing scheduler activity, skips or write wakes')
    if pressure == 'cooking':
        expected.update(FURNACE='SHADOW', SMOKER='SHADOW')
    if pressure == 'routes':
        expected.update(ROUTES='SHADOW', GROUND='APPLY', POI='APPLY')
    if (active != expected or lane['workers'] != workers or trace['dropped'] or
            (not capture and trace['spans']) or outcomes.get(used, 0) > lane['completed'] or
            (not pressure and any(lane[field] for field in ('held', 'bytes', 'queue', 'running'))) or
            stats['calls'] != count or stats['units'] != count * 2048 or sum(outcomes.values()) != count or
            outcomes.get('reused', 0) != 8 * int(replay) or
            outcomes.get('inline', 0) != fresh * (1 if workers else 8) or
            set(outcomes) - {'inline', 'late', 'reused', 'declined', used} or
            (not workers and (lane['submitted'] and pressure != 'routes' or set(outcomes) - {'inline', 'reused'}))):
        raise ValueError('Unexpected preview coverage, mode, fallback or outstanding jobs')
    spans = [span for span in trace['spans'] if span['site'] == 'EXPLORER']
    concurrent = 0
    if capture:
        if Counter(span['reason'] for span in spans) != outcomes:
            raise ValueError('Incomplete band trace')
        lifetimes = set()
        stream = iter(spans)
        for index, action in enumerate(actions):
            if replay and index == 2:
                continue
            tick = ticks[action['step']]['serverTick'] - 1
            for slot in range(1, 9):
                span = next(stream)
                if slot == 1:
                    lifetime = span['lifetime']
                    first = span['start']
                    if lifetime in lifetimes:
                        raise ValueError('Repeated map lifetime')
                    lifetimes.add(lifetime)
                if (span['tick'] != tick or span['lifetime'] != lifetime or span['slot'] != slot or
                        span['mode'] != state or span['size'] != 2048 or span['dimension'] != 'minecraft:overworld' or
                        span['chunkX'] != (action['centerX'] - 256) >> 4 or
                        span['chunkZ'] != (action['centerZ'] - 256 + 64 * (slot - 1)) >> 4 or
                        (span['reason'] == 'inline') != (not (replay and index == 1) and (not workers or slot == 1)) or
                        (span['reason'] == 'reused') != (replay and index == 1)):
                    raise ValueError('Band consumed at the wrong observation point')
                job = span.get('prediction')
                if (span['reason'] == used) != bool(job) or job and not (
                        workers and slot > 1 and job['worker'].startswith('Chronos-') and
                        job['submitted'] == tick == job['deadline'] and
                        job['queued'] <= job['start'] <= job['end'] <= span['end']):
                    raise ValueError('Invalid worker provenance')
                if job and job['end'] > first and job['start'] < span['start']:
                    concurrent += 1
    result = dict(outcomes=outcomes, pairs=sum(1 for _ in overlaps(spans)), concurrent=concurrent,
                  selectionMs=stats['nanos'] / 1e6, lane=lane)
    if scheduler:
        result['globalSleep'] = sleep
    if pressure == 'cooking':
        result['pressure'] = forecast_pressure(trace, spans, mode, ticks[-1]['serverTick'], baseline)
    if pressure == 'routes':
        result['routePressure'] = route_pressure(trace, spans, mode, ticks[-1]['serverTick'], baseline)
    return result


def scheduled_workshop(options, shop, work, ticks, replay):
    copies = int(options.get('workshop', 0))
    observer = options.get('boxMenu') == 'true' or options.get('routeForecasts') == 'true'
    measured = measured_work(shop)
    if (copies < 1 or options.get('rows') != ','.join(SCHEDULED_ROWS) or options.get('stagger') != 'true'
            or options.get('settled') != 'false' or work['areas'] != 2
            or shop['stations'] != copies * work['areas'] * len(SCHEDULED_ROWS)
            or observer and (not replay or options.get('stationary') != 'true' or not work.get('stationary'))
            or any(row['nearbyPlayers'] != int(observer) for row in ticks)
            or any(work[key] for key in ('smelts', 'combats', 'journeys'))
            or any(options.get(key, 'false') != str(replay).lower() for key in ('census', 'workshopReplay', 'dispatch', 'orderReplay'))
            or bool(shop['events']) != replay or bool(shop['costs']) != replay):
        raise ValueError('Wrong scheduler fixture or instrumentation')
    productive = {'OPEN', 'LOCKED', 'BLOCKED', 'FEEDING', 'SMOKE', 'RACK'}
    if len(ticks) > 400:
        productive.add('BREW')
    if not measured or set(measured) != set(SCHEDULED_ROWS) or not all(measured[row] for row in productive):
        raise ValueError('Missing scheduler transfers or recipe completions')


def band_costs(details, action_count):
    outcomes = Counter()
    for window in details:
        outcomes.update(window['outcomes'])
    result = dict(outcomes=dict(outcomes), selectionMs=sum(window['selectionMs'] for window in details) / action_count)
    for field in ('kernelCpu', 'unusedCpu', 'queueNanos', 'copiedNanos'):
        values = [window['lane'].get(field) for window in details]
        result[field.removesuffix('Nanos') + 'Ms'] = None if None in values else sum(values) / (action_count * 1e6)
    return result


def paired_costs(details, local):
    pairs = list(zip(details[3:8], reversed(details[10:])))
    action = {left['mode']: (left['ownerMs'] + right['ownerMs']) / 2 for left, right in pairs}
    ticks = {mode: pooled(windows) for mode, windows in local.items()}
    return dict(driftMs=abs(details[8]['ownerMs'] - details[9]['ownerMs']),
                savedMs={mode: action['apply0'] - value for mode, value in action.items()},
                full=ticks,
                tickDriftMs=abs(details[8]['full']['owner'] - details[9]['full']['owner']),
                p95DriftMs=abs(details[8]['full']['fullMs'][2] - details[9]['full']['fullMs'][2]),
                tickSavedMs={mode: {key: ticks['apply0'][key] - costs[key] for key in ('owner', 'elapsed', 'process')}
                             for mode, costs in ticks.items()})


def demand_costs(windows, interval):
    demand = [row for window in windows for row in window[::interval]]
    other = [row['ownerCpu'] for window in windows for offset, row in enumerate(window) if offset % interval]
    return dict(demandOwnerMs=mean(row['ownerCpu'] for row in demand) / 1e6,
                demandP95Ms=reliability(demand)['p95'], otherOwnerMs=mean(other) / 1e6 if other else None)


def timing_csv(result, output):
    writer = None
    for launch in result['launches']:
        for index, detail in enumerate(launch['windows']):
            role = 'warm' if index < 3 else 'drift' if index in (8, 9) else 'scored'
            row = dict(run=Path(launch['directory']).name, window=index, mode=detail['mode'], role=role,
                       maps=detail['actions'], mapOwnerMs=detail['ownerMs'], mapElapsedMs=detail['elapsedMs'],
                       mapOwnerKiB=detail['ownerKiB'])
            row.update(detail['demand'])
            if 'scheduledStations' in launch:
                row.update(detail['measured'])
                for key in ('parked', 'skipped', 'writes'):
                    row['global_' + key] = detail.get('globalSleep', {}).get(key, 0)
            costs = band_costs([detail], detail['actions']) if detail['mode'] != 'off' else {}
            for key in ('inline', 'accepted', 'late', 'declined'):
                row[key] = costs.get('outcomes', {}).get(key, 0)
            for key in ('selectionMs', 'kernelCpuMs', 'unusedCpuMs', 'queueMs', 'copiedMs'):
                row[key] = costs.get(key)
            full = detail['full']
            row.update({key: value for key, value in full.items() if key != 'fullMs'})
            row.update(zip(('mean', 'p50', 'p95', 'p99', 'p999', 'max'), full['fullMs']))
            row['over100WithGC'] = detail['reliability']['withGC']
            if writer is None:
                writer = csv.DictWriter(output, fieldnames=list(row), lineterminator='\n')
                writer.writeheader()
            writer.writerow({key: round(value, 6) if isinstance(value, float) else value for key, value in row.items()})


def score(directories, timing, cold_first=False, pressure_baseline=False):
    if len({directory.resolve() for directory in directories}) != len(directories):
        raise ValueError('Repeated launch')
    expected = reference = workload = None
    launches = []
    windows, previews, selections = defaultdict(list), defaultdict(list), defaultdict(list)
    for directory in directories:
        paths = sorted(directory.glob('*-ticks.json'), key=lambda path: int(path.name.split('-')[0]))
        modes = [path.name.split('-')[1] for path in paths]
        if modes[:1] != ['off'] or any(path.name != f'{index}-{modes[index]}-ticks.json' for index, path in enumerate(paths)):
            raise ValueError('Missing native reference or window')
        loaded, installed, options = environment(directory, modes)
        if expected is None:
            expected = loaded, installed, options
        if expected != (loaded, installed, options) or options['site'] != 'explorer':
            raise ValueError('Unmatched fixture or installation')
        replay = options.get('mapReplay') == 'true'
        combined = options.get('combined') == 'true'
        scheduler = options.get('scheduler') == 'true'
        pressure = 'cooking' if options.get('forecasts') == 'true' else None
        if options.get('routeForecasts') == 'true':
            if pressure or options.get('walkers') != '20':
                raise ValueError('Route pressure requires the 40-villager scheduler replay without cooking forecasts')
            pressure = 'routes'
        if (pressure_baseline and not pressure or pressure and (not scheduler or not replay or timing
                or options.get('jobs') != '2' or options.get('workshop') != '8')):
            raise ValueError('Forecast pressure requires a two-slot, eight-copy scheduler replay')
        box_menu = options.get('boxMenu') == 'true'
        if box_menu and (not scheduler or timing or not replay):
            raise ValueError('Box interactions require a captured scheduler replay')
        if box_menu:
            responses = iter(json.loads((directory / 'interactions.json').read_text()))
        capture = int(options['capture'])
        if scheduler and (not combined or cold_first or replay != bool(capture) or not (timing or replay)):
            raise ValueError('Scheduler requires a matched combined timing or captured replay')
        if cold_first and (timing or not combined or modes[:2] != ['off', 'off']):
            raise ValueError('A cold workshop needs a second native window before comparison')
        if timing:
            mirror(modes)
            if capture or replay or options.get('mapCensus') == 'true':
                raise ValueError('Diagnostic run is not a timing trial')
        details = []
        local = defaultdict(list)
        previous_tick = None
        for index, (path, mode) in enumerate(zip(paths, modes)):
            ticks = json.loads(path.read_text())
            prefix = f'{index}-{mode}'
            work = json.loads((directory / f'{prefix}-work.json').read_text())
            trace_path = directory / f'{prefix}-trace.json'
            if mode == 'off' and trace_path.exists():
                raise ValueError(f'{prefix}: unexpected active session')
            if work['sensorCalls'] or work['requestedGc'] or any(row['generation'] or row['travel'] for row in ticks):
                raise ValueError(f'{prefix}: unexpected activity')
            signature = [work['processors'], work['areas']]
            cold = cold_first and index == 0
            if combined:
                shop = json.loads((directory / f'{prefix}-workshop.json').read_text())
                if scheduler:
                    scheduled_workshop(options, shop, work, ticks, replay)
                elif shop['costs'] or shop['events'] or not any(measured_work(shop).values()):
                    raise ValueError(f'{prefix}: missing or instrumented workshop activity')
                signature.append(shop['stations'])
            if index == 0:
                fixture = signature
            if fixture != signature:
                raise ValueError(f'{prefix}: changed fixture')
            if not cold:
                observed = (signature, shop['initial'], shop['completed']) if combined else signature
                if workload is None:
                    workload = observed
                if observed != workload:
                    raise ValueError(f'{prefix}: changed fixture or work')
            if len(ticks) < 2 or len(ticks) != int(options['ticks']) or any(
                    row['step'] != int(options['warmup']) + offset or row['serverTick'] != ticks[0]['serverTick'] + offset
                    for offset, row in enumerate(ticks)):
                raise ValueError(f'{prefix}: incomplete tick window')
            if timing:
                if previous_tick is not None and ticks[0]['serverTick'] != previous_tick + int(options['warmup']) + 1:
                    raise ValueError(f'{prefix}: discontinuous timing windows')
                previous_tick = ticks[-1]['serverTick']
                if not combined and (any(row['nearbyPlayers'] for row in ticks) or
                                     any(work[key] for key in ('smelts', 'combats', 'journeys'))):
                    raise ValueError(f'{prefix}: unexpected gameplay in isolated preview trial')
            actions = json.loads((directory / f'{prefix}-maps.json').read_text())
            interval = int(options['mapInterval'])
            raster = pixels(actions, range(0, len(ticks), interval), replay)
            if reference is None:
                reference = raster
            if reference != raster:
                raise ValueError(f'{prefix}: changed map coordinates, manager or pixels')
            detail = dict(mode=mode, ownerMs=mean(action['ownerCpu'] for action in actions) / 1e6)
            if timing:
                detail.update(actions=len(actions), elapsedMs=mean(action['nanos'] for action in actions) / 1e6,
                              ownerKiB=mean(action['ownerBytes'] for action in actions) / 1024,
                              full=pooled([ticks]), reliability=reliability(ticks), demand=demand_costs([ticks], interval))
            if combined:
                detail.update(initial=shop['initial'], measured=measured_work(shop))
            if cold:
                detail['cold'] = pooled([ticks])
            if mode != 'off':
                trace = json.loads(trace_path.read_text())
                detail.update(bands(trace, mode, ticks, actions, replay, capture, combined, scheduler,
                                    pressure, pressure_baseline))
            if box_menu:
                opened = menu_responses(responses, index, mode, (40, 140))
                samples = json.loads((directory / f'{prefix}-box.json').read_text())
                activity = None if mode == 'off' else sleep_activity(trace)
                if activity is not None and sum(entry['skipped'] for _, entry in activity) != trace['sleep']['skipped']:
                    raise ValueError(f'{prefix}: incomplete skip attribution in menu replay')
                detail['boxMenu'] = menu_window(samples, ticks, mode != 'off', [] if mode == 'off' else trace['spans'], activity)
                detail['boxMenu'].update(menu_timings(opened))
            details.append(detail)
            if not cold and (not timing or 3 <= index < 8 or index >= 10):
                local[mode].append(ticks)
                windows[mode].append(ticks)
                previews[mode].extend(actions)
                if mode != 'off':
                    selections[mode].append(detail)
        launch = dict(directory=str(directory), windows=details)
        if box_menu and list(responses):
            raise ValueError('Unexpected extra box response')
        if scheduler:
            launch['scheduledStations'] = shop['stations']
            if replay:
                if (modes != ['off', 'shadow1', 'apply0', 'apply1', 'apply2', 'apply4', 'off']
                        or not all(details[index]['concurrent'] for index in (1, 3, 4, 5))
                        or not any(details[index]['pairs'] for index in (4, 5))):
                    raise ValueError('Missing replay modes or overlapping worker answers')
                launch['schedulerProof'] = verify_workshop(directory, require_proof=True)
                if not launch['schedulerProof'].get('controlRows'):
                    raise ValueError('Missing scheduler order markers')
        if timing:
            launch.update(paired_costs(details, local))
        launches.append(launch)
    summary = {}
    for mode, actions in previews.items():
        full = pooled(windows[mode])
        summary[mode] = dict(actions=len(actions), perSecond=len(actions) * full['tps'] / full['ticks'],
                             ownerMs=mean(row['ownerCpu'] for row in actions) / 1e6,
                             elapsedMs=mean(row['nanos'] for row in actions) / 1e6,
                             ownerKiB=mean(row['ownerBytes'] for row in actions) / 1024, full=full)
        if selections[mode] and pressure != 'routes':
            summary[mode]['bands'] = band_costs(selections[mode], len(actions))
        if timing:
            deltas = [run['savedMs'][mode] for run in launches]
            owner = [run['tickSavedMs'][mode]['owner'] for run in launches]
            summary[mode].update(demand=demand_costs(windows[mode], interval),
                                 medianSavedMs=median(deltas), consistent=len(deltas) >= 3 and min(deltas) > 0,
                                 medianTickOwnerSavedMs=median(owner), tickConsistent=len(owner) >= 3 and min(owner) > 0)
    result = dict(launches=launches, summary=summary)
    if timing:
        result['driftMs'] = median(run['driftMs'] for run in launches)
        result['thresholdMs'] = max(.1, result['driftMs'])
        result['tickDriftMs'] = median(run['tickDriftMs'] for run in launches)
        result['p95DriftMs'] = median(run['p95DriftMs'] for run in launches)
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('launches', nargs='+', type=Path)
    parser.add_argument('--csv', type=Path, help='Write all timing windows, including warm-up and drift controls')
    comparison = parser.add_mutually_exclusive_group()
    comparison.add_argument('--timing', action='store_true')
    comparison.add_argument('--cold-first', action='store_true', help='Report the first off workshop separately; require another off reference')
    comparison.add_argument('--pressure-baseline', action='store_true', help='Require the pre-fix replay with no reclaimed slots')
    args = parser.parse_args()
    if args.csv and not args.timing:
        parser.error('--csv requires --timing')
    result = score(args.launches, args.timing, args.cold_first, args.pressure_baseline)
    if args.csv:
        with args.csv.open('w', newline='') as output:
            timing_csv(result, output)
    print(json.dumps(result, indent=2))
