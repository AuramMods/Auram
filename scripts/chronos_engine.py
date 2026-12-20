"""Project engine exports and optional paired lab evidence into the offline inspector."""
from collections import Counter, defaultdict
import json
import re

from chronos_compare import overlaps


BOUNDARIES = {
    'brewing': 'Brewing callback, external heat or custom fuel uses host code',
    'campfire': 'Host completion, food drops and recurring dirty updates',
    'smelting': 'Host fuel, completion and recipe callbacks; shared services stay ordered',
    'transfer': 'Unknown endpoints and open pickup space require live checks',
    'kitchen': 'Host recipe and serving services',
    'thermal-process': 'Host charge and control services; only the local buffer advances',
    'quantum': 'AE2 owns the grid, cluster updates and packet effects',
    'grid-charge': 'AE2 sets the service cadence and executes transactions',
    'stable-distance': 'Host candidates, visibility, and target effects',
    'ordered-ground-hazards': 'Host chooses paths and moves the entity',
    'carried': 'Host item callbacks in original slot order',
    'drops': 'Host selects pairs and applies movement and pickup rules',
    'button': 'Host selects scheduled blocks and handles arrow contact',
}


def paired_visits(path):
    if path.name != 'engine-trace.json':
        return []
    source = path.with_name('engine-visits.txt')
    if not source.is_file():
        return []
    rows = source.read_text().splitlines()
    if len(rows) != 2 or not rows[0].startswith('engine=false ') or not rows[1].startswith('engine=true '):
        return []
    keys = [('bound', 'Brewing'), ('idle', 'Idle + refill'), ('lid', 'Shulker'), ('daylight', 'Daylight'),
            ('cooking', 'Cooking'), ('transfers', 'Hoppers'), ('thermal', 'Thermal'), ('kitchen', 'Kitchen'),
            ('alias', 'Remote hopper'), ('quantum', 'Quantum rings')]
    def count(row, key):
        match = re.search(rf'\b{key}=(\d+|\[[\d, ]+\])', row)
        return sum(map(int, re.findall(r'\d+', match[1]))) if match else None
    return [[label, *values] for key, label in keys if None not in (values := [count(row, key) for row in rows])]


def coverage(path, engine, excerpt):
    bound = {item['target']: item for item in engine['bindings']}
    sidecar = path.with_name('engine-inventory.json')
    inventory = json.loads(sidecar.read_text()) if path.name == 'engine-trace.json' and sidecar.is_file() else []
    rows = []
    mapped = set()
    for item in engine['coverage']:
        key = item['key']
        target = key['target']
        family = item.get('family')
        if key['kind'] == 'MACHINE':
            mapped.add(target)
        if family == 'fixture':
            continue
        binding = bound.get(target, {})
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
                         base=binding.get('base'), type=binding.get('type')))
    registered = set()
    for item in inventory:
        target = item['target']
        registered.add(target)
        if target in mapped:
            continue
        binding = bound.get(target, {})
        legacy = item['ticker'] == 'server ticker' or binding.get('registration') == 'host ticker'
        rows.append(dict(target=target, type=item['type'], operation='server', status='Legacy' if legacy else 'Unobserved',
                         implementation=binding.get('implementation', item['block']), base=binding.get('base', item['base']),
                         note='No machine port · ' + (binding.get('registration') or item['ticker'])))
    for target, item in bound.items():
        if target not in registered and target not in mapped:
            rows.append(dict(target=target, type=item['type'], operation='server', status='Legacy', note=item['registration'],
                             implementation=item['implementation'], base=item['base']))
    rows.sort(key=lambda row: (not row.get('applied'), row['status'], row['target'], row['operation']))
    counts = Counter(row['status'] for row in rows)
    if excerpt:
        rows = [row for row in rows if 'applied' in row] + [row for row in rows if 'applied' not in row][:12]
    return dict(rows=rows, counts=counts, registrations=len(inventory) if sidecar.is_file() and path.name == 'engine-trace.json' else None)


def area(row):
    return {key: row[key] for key in ('dimension', 'chunkX', 'chunkZ')}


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

    def add(site, location, timing, units):
        if not trace['lane']['workers'] or not timing or timing['end'] <= timing['start']:
            return
        identity = timing['worker'], timing['start'], timing['end']
        admission = admissions.get(timing.get('queued'), {})
        if identity not in jobs:
            jobs[identity] = dict(**area(location), prediction=timing, mode='APPLY', site=site, reason='accepted',
                                  units=0, inherited=admission.get('inherited'), distance=admission.get('distance'),
                                  misses=admission.get('misses'), round=admission.get('round'))
        jobs[identity]['units'] += units

    owners = []
    outcomes = Counter()
    for span in spans:
        outcomes[span['site'] + ' · ' + span['mode'] + ' · ' + span['reason']] += 1
        if span['mode'] == 'APPLY' and span['reason'] == 'accepted':
            add(span['site'], span, span.get('prediction'), 1)
        owners.append(dict(**area(span), site=span['site'], tick=span['tick'], start=span['start'], end=span['end'],
                           mode=span['mode'], reason=span['reason'], target=span.get('input') if span['site'] == 'PRODUCTION' else None))
    if trace['modes'].get('GROUND') == 'APPLY':
        for job in terrain.get('jobs', []):
            if job['uses'] > 0:
                add('GROUND', job['tile']['area'], job.get('timing'), job['uses'])
    ordered = sorted(jobs.values(), key=lambda job: job['prediction']['start'])
    best, pairs = None, 0
    for left, right, duration in overlaps(ordered):
        if duration <= 0:
            continue
        pairs += 1
        left['parallel'] = right['parallel'] = True
        rank = (left['site'] == right['site'] == 'PRODUCTION', duration)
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
    return dict(engine=True, generation=engine['generation'], excerpt=excerpt, lane=trace['lane'], jobs=ordered,
                focus=focus, pairs=pairs, coverage=coverage(path, engine, excerpt), edges=edges, changes=changes,
                owners=owners, visits=paired_visits(path), outcomes=outcomes, production=trace.get('production', {}),
                terrain=terrain.get('outcomes', {}), dropped=engine['dropped'] + trace['dropped']
                + terrain.get('droppedJobs', 0) + terrain.get('droppedUses', 0) + trace.get('admissions', {}).get('dropped', 0))
