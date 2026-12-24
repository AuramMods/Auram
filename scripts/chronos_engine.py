"""Project engine exports and optional paired lab evidence into the offline inspector."""
from collections import Counter, defaultdict
import argparse
import json
from pathlib import Path
import re

from chronos import sha
from chronos_compare import overlaps


BOUNDARIES = {
    'brewing': 'Host brew callback, heat pulses and bio crystal consumption; unknown fuel stays native',
    'campfire': 'Host completion, food drops and recurring dirty updates',
    'smelting': 'Host fuel, completion and recipe callbacks; shared services stay ordered',
    'transfer': 'Empty air intake watches item and container entry. Occupied or unknown endpoints use live attempts.',
    'gateway': 'Watch empty portals for entry. Select passengers and invoke transformed teleportation in slot order.',
    'conduit': 'Keep the public counter ordered. Sample frames and apply live effects on the world clock.',
    'hive': 'Project residence on reads. While occupied, draw sound RNG in slot order and retain host releases.',
    'beacon': 'Watch stable columns. Keep incremental scans, redirects, base checks and effect callbacks in order.',
    'spawner': 'Watch player range and control inputs. Retain paid activation, spawn hooks, caps and RNG at the attempt.',
    'vibration': 'Listen for selection and chunk readiness. Keep travel, dirty callbacks and particle delivery ordered.',
    'catalyst': 'Watch the cursor list. Retain each live spread, RNG and display effect in order.',
    'sculk-pulse': 'Host selects the scheduled turn. Chronos resolves reset, rearm and response.',
    'viewers': 'Host selects open-container checks and finds viewers with transformed reach. Chronos reconciles counts and reschedules.',
    'trigger': 'Chronos latches power edges and schedules pulses. Host selects delivery and runs item and inventory hooks.',
    'compare': 'Chronos determines strength and power from transformed samples. Host selects refresh and propagates changes.',
    'occupancy': 'Host inventory accepts books. Chronos publishes changed occupancy bits and last slot.',
    'page-pulse': 'Host accepts book and menu edits and selects reset. Chronos starts and resets the page signal.',
    'command': 'Chronos arms pulses, applies the latched condition and reschedules. The host authorizes and dispatches commands.',
    'command-link': 'Chronos resolves the preceding result. The host enforces chain length, direction and same-turn execution guards.',
    'brush': 'Chronos owns stroke cooldown, dust and decay. Host selects scheduled checks and handles loot, completion and falling.',
    'kitchen': 'Host recipe and serving services',
    'thermal-process': 'Host charge and control services; only the local buffer advances',
    'quantum': 'AE2 owns the grid, cluster updates and packet effects',
    'grid-charge': 'AE2 sets the service cadence and executes transactions',
    'grid-automation': 'Chronos compiles the filter. AE2 schedules requests and owns permissions, power and transfers.',
    'stable-distance': 'Host candidates, visibility, and target effects',
    'ordered-ground-hazards': 'Host chooses paths and moves the entity',
    'carried': 'Host item callbacks in original slot order',
    'drops': 'Host selects pairs and applies movement and pickup rules',
    'button': 'Host selects scheduled blocks and handles arrow contact',
}

SERVICES = {
    ('ae2:import_bus', 'filter-types'): ('appeng.parts.automation.ImportBusPart', ('item', 'fluid')),
    ('ae2:export_bus', 'export-slots'): ('appeng.parts.automation.ExportBusPart', ('item', 'fluid')),
    ('ae2:charger', 'charge'): ('appeng.blockentity.misc.ChargerBlockEntity', ('',)),
}
LIMITS = {
    'thermal': 'Metered processors only. Crafter, dynamos, ducts, creative power and foreign subclasses stay native.',
    'ae2': 'Grid, transactions, autocrafting, addons and non-default export order stay native. Membership is not a transfer.',
}


def paired_work(path):
    if path.name != 'engine-trace.json':
        return [], None
    source = path.with_name('engine-visits.txt')
    if not source.is_file():
        return [], None
    rows = source.read_text().splitlines()
    if len(rows) != 2 or not rows[0].startswith('engine=false ') or not rows[1].startswith('engine=true '):
        return [], None
    keys = [('bound', 'Brewing'), ('idle', 'Idle + refill'), ('heatVisits', 'Heated stand'), ('lid', 'Shulker'), ('daylight', 'Daylight'),
            ('jukebox', 'Jukebox'), ('signs', 'Signs'), ('bell', 'Bell'), ('cooking', 'Cooking'),
            ('transfers', 'Hoppers'), ('sources', 'Hopper source queries'), ('intakeGrid', 'Four-chunk intake grid'),
            ('thermal', 'Thermal'), ('kitchen', 'Kitchen'),
            ('gateway', 'End gateway'), ('gateSearches', 'Portal searches'), ('conduit', 'Conduit'),
            ('frameSearches', 'Frame scans'), ('hives', 'Hives and nests'), ('beeScans', 'Occupant scans'),
            ('beacon', 'Beacon'), ('beamHeights', 'Beam height queries'), ('spawner', 'Spawner'),
            ('spawnHost', 'Host spawner ticks'), ('spawnNear', 'Host activation tests'),
            ('vibration', 'Vibration listeners'), ('receipts', 'Sensor delivery checks'),
            ('catalyst', 'Catalyst'), ('cursorUpdates', 'Charge updates'),
            ('alias', 'Remote hopper'), ('quantum', 'Quantum rings')]
    def count(row, key):
        match = re.search(rf'\b{key}=(\d+|\[[\d, ]+\])', row)
        return sum(map(int, re.findall(r'\d+', match[1]))) if match else None
    visits = [[label, *values] for key, label in keys if None not in (values := [count(row, key) for row in rows])
              and (key != 'heatVisits' or values[0])]
    status = re.search(r' \{([^{}]+)\}$', rows[1])
    counters = {key: int(value) for key, value in re.findall(r'([\w.-]+)=(-?\d+)', status[1])} if status else None
    return visits, counters or None


def evidence_status(path):
    manifest = path.with_name('lab.json')
    if path.name != 'engine-trace.json' or not manifest.is_file():
        return 'unverified', []
    run = json.loads(manifest.read_text())
    evidence = run.get('evidence', {})
    changed = [name for name, digest in evidence.items()
               if not (path.parent / name).is_file() or sha(path.parent / name) != digest]
    loaded = path.with_name('chronos-loaded.json')
    if loaded.name in evidence and loaded.name not in changed and json.loads(loaded.read_text()) != run.get('runtime'):
        changed.append(loaded.name)
    required = {'engine-inventory.json', path.name}
    for name in ('engine-witness.json', 'engine-factories.json', 'engine-visits.txt'):
        if path.with_name(name).is_file():
            required.add(name)
    return ('stale' if changed else 'matched' if required <= evidence.keys() else 'unverified'), changed


def coverage(path, engine, excerpt):
    bound = {item['target']: item for item in engine['bindings']}
    sidecar = path.with_name('engine-inventory.json')
    inventory = json.loads(sidecar.read_text()) if path.name == 'engine-trace.json' and sidecar.is_file() else []
    variants = defaultdict(dict)
    for entry in inventory:
        variants[entry['target']][entry['type']] = entry
    identity, changed = evidence_status(path)
    source = path.with_name('engine-witness.json')
    witnesses = {}
    if identity == 'matched' and source.is_file():
        for record in json.loads(source.read_text()):
            key = record.pop('key')
            witnesses[key['type'], key['target'], key['operation']] = record
    history = defaultdict(Counter)
    for change in engine['changes']:
        counts = history[change['target'], change['family']]
        counts[change['cause']] += 1
        counts['services'] += change.get('services', 0)
    rows = []
    mapped = set()
    fixtures = set()
    for item in engine['coverage']:
        key = item['key']
        target = key['target']
        family = item.get('family')
        if family == 'fixture':
            fixtures.add(target)
            continue
        machine = key['kind'] == 'MACHINE'
        binding = bound.get(target, {}) if machine else {}
        type_id = binding.get('type')
        if key['kind'] in ('MACHINE', 'BLOCK') and not type_id and len(variants[target]) == 1:
            type_id = next(iter(variants[target]))
        if key['kind'] == 'BLOCK' and not type_id:
            matches = [candidate for candidate in variants[target] if (candidate, target, key['operation']) in witnesses]
            if len(matches) == 1:
                type_id = matches[0]
        if machine:
            mapped.add((target, type_id))
        if item['source'] == 'REJECTED':
            status, note = 'Legacy', item['reason']
        elif item['source'] == 'TOPOLOGY':
            status, note = 'Topology', 'Identity only; see link history for observed connections'
        elif not item['applied']:
            status = 'Legacy' if item['fallback'] else 'Unobserved'
            note = 'Host only in this capture' if item['fallback'] else 'Registered, no applied transition captured'
        elif item['fallback'] or family in BOUNDARIES:
            status, note = 'Hybrid', BOUNDARIES.get(family, 'Host fallback observed')
        else:
            status, note = 'Engine', 'Live operation; host still owns world effects'
        rows.append(dict(target=target, operation=key['operation'], family=family, status=status, note=note,
                         applied=item['applied'], fallback=item['fallback'], clock=item.get('clock'),
                         implementation=binding.get('implementation', item.get('implementation')),
                         base=binding.get('base'), type=type_id, source=item['source']))
        if item.get('reasons'):
            rows[-1]['reasons'] = item['reasons']
            rows[-1]['note'] += ' · ' + ', '.join(f'{reason}: {count}' for reason, count in sorted(item['reasons'].items()))
        counts = history.get((target, family))
        if machine and counts:
            rows[-1].update(services=counts['services'], worker=counts['worker'], inline=counts['inline'])
        service = SERVICES.get((target, key['operation'])) if key['kind'] == 'SERVICE' else None
        if service:
            owner, kinds = service
            aggregate = rows.pop()
            for variant in kinds:
                operation = key['operation'] + (':' + variant if variant else '')
                row = dict(aggregate, type=owner, operation=operation, variant=variant or 'charge')
                if variant:
                    row['group'] = key['operation']
                    row.pop('applied')
                    row.pop('fallback')
                    row.pop('reasons', None)
                    row['note'] = aggregate['note'] + ' Counts and refusals on the group row.'
                    if aggregate['applied'] and (owner, target, operation) not in witnesses:
                        row['status'] = 'Unobserved'
                rows.append(row)
            if len(kinds) > 1:
                rows.append(dict(aggregate, type=owner, variant='aggregate'))
    registered = set()
    for item in inventory:
        target = item['target']
        pair = target, item['type']
        registered.add(pair)
        if pair in mapped:
            continue
        binding = bound.get(target, {})
        if binding.get('type') != item['type'] or target in fixtures:
            binding = {}
        legacy = item.get('tickingStates') or item['ticker'] == 'server ticker' or binding.get('registration') == 'host ticker'
        rows.append(dict(target=target, type=item['type'], operation='server', status='Legacy' if legacy else 'Unobserved',
                         implementation=binding.get('implementation', item['block']), base=binding.get('base', item['base']),
                         note='No machine port · ' + (binding.get('registration') or item['ticker'])))
    for target, item in bound.items():
        pair = target, item['type']
        if pair not in registered and pair not in mapped and target not in fixtures:
            rows.append(dict(target=target, type=item['type'], operation='server', status='Legacy', note=item['registration'],
                             implementation=item['implementation'], base=item['base']))
    for (type_id, target, operation), witness in witnesses.items():
        if not type_id and witness.get('mode') == 'MENU':
            rows.append(dict(target=target, type=type_id, operation=operation, status='Menu',
                             note='Host menu and recipe callbacks; no block entity or server slot'))
    for row in rows:
        witness = witnesses.get((row.get('type'), row['target'], row['operation']))
        if witness and (not row.get('variant') or witness.get('mode') == 'SERVICE' and row['status'] == 'Hybrid'):
            row['witness'] = witness
        else:
            witness = None
        row['exercise'] = ('unknown' if identity != 'matched' else 'paired' if witness else
                           'decision' if row.get('applied') else 'unobserved')
        entry = variants.get(row['target'], {}).get(row.get('type'))
        if entry:
            row.update({field: entry[field] for field in ('states', 'tickingStates', 'tickingExample', 'factories') if field in entry})
            factories = entry.get('factories', {})
            if (identity == 'matched' and row['status'] == 'Unobserved' and row['operation'] == 'server' and not witness
                    and factories and sum(factories.values()) == entry.get('states') and row['type'] not in factories
                    and all(receiver in variants[row['target']] for receiver in factories)):
                row.update(status='Registration only', exercise='factory', note='State factories create ' + ', '.join(factories))
            if row['operation'] == 'server' and entry.get('tickingStates') and entry['ticker'] == 'none on default state':
                row['note'] += ' · Conditional ticker: ' + entry.get('tickingExample', 'non-default state')
        if witness and witness.get('mode') == 'STORAGE' and row.get('tickingStates') == 0 and row['status'] == 'Unobserved':
            row.update(status='Storage', note='No live server slot in either pass; host retains storage and client behavior')
        if witness and witness.get('hostEffect'):
            if row['status'] == 'Engine':
                row['status'] = 'Hybrid'
            row['note'] += ' · Original body retained for ' + witness['hostEffect']
        row['mod'] = row['target'].partition(':')[0]
        row['ownership'] = {'Legacy': 'native', 'Registration only': 'no simulation', 'Storage': 'no simulation',
                            'Menu': 'native', 'Topology': 'topology only', 'Unobserved': 'unknown',
                            'Hybrid': 'hybrid', 'Engine': 'engine'}[row['status']]
        if row['status'] == 'Unobserved' and row.get('family') in BOUNDARIES:
            row['ownership'] = 'hybrid'
        row['proof'] = row['exercise']
        if witness:
            effects = witness.get('engine', {}).get('effects', {})
            if witness['mode'] == 'SERVICE':
                row['proof'] = 'integration' if effects.get('worked') else 'idle'
            elif row.get('family') == 'thermal-process':
                row['proof'] = 'active' if effects.get('finish') else 'idle'
            else:
                row['proof'] = 'regression'
    rows.sort(key=lambda row: (not row.get('applied'), row['status'], row['target'], row['operation']))
    counts = Counter(row['status'] for row in rows)
    mods = {}
    for row in rows:
        if row.get('variant') == 'aggregate':
            continue
        summary = mods.setdefault(row['mod'], dict(ownership=Counter(), proof=Counter(), limits=LIMITS.get(row['mod'])))
        summary['ownership'][row['ownership']] += 1
        summary['proof'][row['proof']] += 1
    if excerpt:
        observed = [row for row in rows if 'applied' in row or 'witness' in row]
        rows = observed + [row for row in rows if 'applied' not in row and 'witness' not in row][:12]
    return dict(rows=rows, counts=counts, mods=mods, evidence=identity, changed=changed,
                registrations=len(inventory) if sidecar.is_file() and path.name == 'engine-trace.json' else None)


def area(row):
    return {key: row[key] for key in ('dimension', 'chunkX', 'chunkZ')}


def operation_ledger(root):
    path = root / 'engine-trace.json'
    manifest = json.loads((root / 'lab.json').read_text())
    capture = inspect_engine(path, json.loads(path.read_text()), False)
    report = capture['coverage']
    return dict(pack=manifest['pack'], runtime=manifest.get('runtime'), evidence=report['evidence'], changed=report['changed'],
                droppedBySource=capture['droppedBySource'], mods=report['mods'], operations=report['rows'],
                workload=dict(workers=capture['lane']['workers'], owner=capture['ownerCounters'], visits=capture['visits'],
                              consumed=capture['consumed'], parallel=capture['parallel']))


def vanilla_summary(rows):
    entries = [row for row in rows if row['scope'] == 'vanilla']
    recurring = [row['witness'] for row in entries if row['operation'] == 'server'
                 and row.get('witness', {}).get('mode') in ('MODEL', 'MIXED', 'BOUNDARY')]
    counts = {arm: {key: sum(record[arm][key] for record in recurring) for key in ('bound', 'bodies')}
              for arm in ('original', 'engine')} if recurring else None
    def keys(matching):
        return sorted([row['type'], row['target'], row['operation']] for row in entries if matching(row))
    return dict(operations=len(entries), status=Counter(row['status'] for row in entries),
                recurringWitnesses=len(recurring), recurringCounts=counts,
                paired=Counter(row['witness'].get('mode', 'unspecified') for row in entries if row.get('witness')),
                unresolved=keys(lambda row: row['exercise'] not in ('paired', 'factory')
                                or row['status'] in ('Unobserved', 'Legacy')),
                refusals=keys(lambda row: row.get('fallback', 0) > 0))


def factory_audit(root, inventory, evidence):
    source = root / 'engine-factories.json'
    if evidence != 'matched' or not source.is_file():
        return None
    registry = json.loads(source.read_text())
    blocks = registry['blocks']
    pairs = {(receiver, target) for target, counts in blocks.items() for receiver in counts
             if receiver != 'none' and not receiver.startswith('unresolved:')}
    expected = {(receiver, target) for receiver, target in inventory if target.startswith('minecraft:')}
    return dict(types=len(registry['types']), blocks=len(blocks), states=sum(sum(counts.values()) for counts in blocks.values()),
                unmappedTypes=sorted(set(registry['types']) - {receiver for receiver, target in inventory}),
                unregistered=sorted(pairs - expected), notCreated=sorted(expected - pairs),
                unresolved=sorted((target, name, count) for target, counts in blocks.items()
                                  for name, count in counts.items() if name.startswith('unresolved:')),
                noTileStates={target: counts['none'] for target, counts in blocks.items() if 'none' in counts})


def vanilla_ledger(root, reference=None):
    path = root / 'engine-trace.json'
    trace = json.loads(path.read_text())
    manifest = json.loads((root / 'lab.json').read_text())
    capture = inspect_engine(path, trace, False)
    report = capture['coverage']
    scope = lambda name: name.startswith('minecraft:')
    def read_inventory(directory):
        inventory = json.loads((directory / 'engine-inventory.json').read_text())
        return {(row['type'], row['target']): row for row in inventory if scope(row['target']) or scope(row['type'])}
    inventory = read_inventory(root)
    vanilla = {key: entry for key, entry in inventory.items() if all(map(scope, key))}
    rows = [row for row in report['rows'] if (row.get('type'), row['target']) in inventory]
    for row in rows:
        row['scope'] = ('vanilla' if scope(row['target']) and scope(row['type']) else
                        'foreign block' if scope(row['type']) else 'foreign type')
    result = dict(pack=manifest['pack'], runtime=manifest.get('runtime'), evidence=report['evidence'], changed=report['changed'],
                  dropped=capture['dropped'], droppedBySource=capture['droppedBySource'],
                  types=len({key[0] for key in vanilla}), mappings=len(vanilla),
                  workload=dict(workers=trace['lane']['workers'], jobs=Counter(job['site'] for job in capture['jobs']),
                                owner=capture['ownerCounters'],
                                overlappingPairs=capture['pairs'], sameSitePairs=capture['sameSitePairs']),
                  tickingTypes=len({key[0] for key, entry in vanilla.items() if entry.get('tickingStates')}),
                  unknownStates=sum('tickingStates' not in entry for entry in vanilla.values()),
                  factories=factory_audit(root, inventory, report['evidence']),
                  visits=capture['visits'], operations=rows, summary=vanilla_summary(rows),
                  stateMappings=sum(entry['states'] for entry in vanilla.values())
                  if all('states' in entry for entry in vanilla.values()) else None,
                  compatibility=[row for row in report['rows'] if row['status'] == 'Menu' and scope(row['target'])])
    if reference:
        baseline = read_inventory(reference)
        previous = json.loads((reference / 'lab.json').read_text())
        def artifact_identity(name):
            def digest(run):
                return (run.get('runtime') or {}).get(name, {}).get('sha256')
            first, second = digest(previous), digest(manifest)
            return 'unknown' if not first or not second else 'matched' if first == second else 'different'
        def signature(entry):
            return [entry.get(field) for field in ('block', 'base', 'states', 'tickingStates', 'ticker', 'factories')]
        result['comparison'] = dict(pack=previous['pack'], evidence=evidence_status(reference / 'engine-trace.json')[0],
                                    artifacts={name: artifact_identity(name) for name in ('auramchronos', 'auramchronos_smoke')},
                                    missing=sorted(baseline.keys() - inventory.keys()),
                                    added=sorted(inventory.keys() - baseline.keys()),
                                    modified=sorted(key for key in baseline.keys() & inventory.keys()
                                                    if signature(inventory[key]) != signature(baseline[key])))
    return result


def example_histories(changes):
    targets = defaultdict(lambda: defaultdict(list))
    for row in changes:
        location = row['location']
        identity = location['dimension'], location['lifetime']
        targets[row['target']][identity].append(row)

    def score(history):
        causes = {row['cause'] for row in history}
        return 'worker' in causes, 'input' in causes, len(causes), len(history)

    selected = []
    for histories in targets.values():
        ranked = sorted(histories.values(), key=score, reverse=True)
        choices = ranked[:1]
        if len(ranked) > 1:
            choices.append(next((history for history in ranked[1:] if history[0]['state'] != ranked[0][0]['state']), ranked[1]))
        for history in choices:
            selected.extend(history if len(history) <= 32 else history[:16] + history[-16:])
    return sorted(selected, key=lambda row: row['start'])


def inspect_engine(path, trace, excerpt):
    engine = trace['engine']
    if engine['schema'] != 1:
        raise ValueError(f"Unsupported engine trace schema {engine['schema']}")
    changes = [row for row in engine['changes'] if row['family'] != 'fixture']
    spans, terrain = trace['spans'], trace.get('terrain', {})
    admissions = {entry['queued']: entry for group in trace.get('admissions', {}).get('groups', [])
                  for entry in group if entry.get('queued') is not None}
    jobs = {}

    def add(site, location, timing, units, target=None):
        if not trace['lane']['workers'] or not timing or timing['end'] <= timing['start']:
            return
        identity = timing['worker'], timing['start'], timing['end']
        admission = admissions.get(timing.get('queued'), {})
        if identity not in jobs:
            jobs[identity] = dict(**area(location), prediction=timing, mode='APPLY', site=site, reason='accepted',
                                  units=0, inherited=admission.get('inherited'), distance=admission.get('distance'),
                                  misses=admission.get('misses'), round=admission.get('round'))
        jobs[identity]['units'] += units
        if site == 'PRODUCTION':
            jobs[identity].setdefault('targets', Counter())[target or 'unknown'] += units

    owners = []
    outcomes = Counter()
    for span in spans:
        outcomes[span['site'] + ' · ' + span['mode'] + ' · ' + span['reason']] += 1
        if span['mode'] == 'APPLY' and span['reason'] == 'accepted':
            add(span['site'], span, span.get('prediction'), 1, span.get('input'))
        owners.append(dict(**area(span), site=span['site'], tick=span['tick'], start=span['start'], end=span['end'],
                           mode=span['mode'], reason=span['reason'], target=span.get('input') if span['site'] == 'PRODUCTION' else None))
    for receipt in engine.get('arrivals', []):
        add('ARRIVALS', receipt['area'], receipt['timing'], receipt['bounds'])
    if trace['modes'].get('GROUND') == 'APPLY':
        for job in terrain.get('jobs', []):
            if job['uses'] > 0:
                add('GROUND', job['tile']['area'], job.get('timing'), job['uses'])
    ordered = sorted(jobs.values(), key=lambda job: job['prediction']['start'])
    best, pairs = None, 0
    same_site = Counter()
    consumed, parallel = Counter(), {}
    for job in ordered:
        if 'targets' in job:
            consumed.update(job['targets'])
            mods = {name.partition(':')[0] for name in job['targets']}
            job['mod'] = next(iter(mods)) if len(mods) == 1 else 'mixed'
    for left, right, duration in overlaps(ordered):
        if duration <= 0:
            continue
        pairs += 1
        if left['site'] == right['site']:
            same_site[left['site']] += 1
        mod = left.get('mod')
        if mod and mod == right.get('mod') and mod not in ('mixed', 'unknown'):
            proof = parallel.setdefault(mod, dict(pairs=0, first=[left, right], overlapNanos=duration))
            proof['pairs'] += 1
        left['parallel'] = right['parallel'] = True
        rank = (mod == right.get('mod') == 'thermal', left['site'] == right['site'] == 'PRODUCTION', duration)
        if best is None or rank > best[0]:
            best = rank, left, right
    focus = ordered.index(best[1]) if best else 0
    if excerpt:
        changes = example_histories(changes)
        seen = Counter()
        keep = []
        for row in owners:
            key = row['site'], row['reason'], row['tick']
            if seen[key] < 2:
                keep.append(row)
            seen[key] += 1
        owners = keep[:700]
    base = min([job['prediction']['start'] for job in ordered] + [row['start'] for row in owners + changes], default=0)
    for row in owners + changes + [job['prediction'] for job in ordered]:
        for name in ('start', 'end', 'queued'):
            if name in row:
                row[name] -= base
    edges = engine['edges']
    if excerpt:
        edges = [edge for edge in edges if edge['relation'] != 'LOCAL'][:200] + [edge for edge in edges if edge['relation'] == 'LOCAL'][:10]
        edges.sort(key=lambda edge: (edge['tick'], edge['generation']))
    report = coverage(path, engine, excerpt)
    visits, counters = paired_work(path) if report['evidence'] != 'stale' else ([], None)
    drops = dict(engine=engine['dropped'], spans=trace['dropped'], admissions=trace.get('admissions', {}).get('dropped', 0),
                 terrainJobs=terrain.get('droppedJobs', 0), terrainUses=terrain.get('droppedUses', 0))
    return dict(engine=True, generation=engine['generation'], excerpt=excerpt, lane=trace['lane'], jobs=ordered,
                focus=focus, pairs=pairs, sameSitePairs=same_site, consumed=consumed, parallel=parallel,
                coverage=report, edges=edges, changes=changes,
                owners=owners, visits=visits, ownerCounters=counters if report['evidence'] == 'matched' else None,
                outcomes=outcomes, production=trace.get('production', {}),
                terrain=terrain.get('outcomes', {}), dropped=sum(drops.values()), droppedBySource=drops)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Export the operation ledger from an isolated lab directory.')
    parser.add_argument('root', type=Path)
    parser.add_argument('--all-mods', action='store_true', help='Include part services, per-mod summaries and worker receipts')
    parser.add_argument('--reference', type=Path, help='Minimal Forge replay directory for registry comparison')
    options = parser.parse_args()
    print(json.dumps(operation_ledger(options.root) if options.all_mods else vanilla_ledger(options.root, options.reference), indent=2))
