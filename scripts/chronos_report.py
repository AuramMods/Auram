#!/usr/bin/env python3
"""Render a standalone Chronos inspector from an operator or lab export."""
import argparse
from collections import Counter
import csv
import json
from pathlib import Path
from statistics import median

from chronos_compare import ground_proof, overlaps, paired_closures, paired_owner, sleep_activity, summary


def area_key(area):
    return area['dimension'], area['chunkX'], area['chunkZ']


def tile_key(tile):
    return area_key(tile['area']), tile['height']


def ground_data(trace, excerpt):
    terrain = trace.get('terrain')
    if not terrain:
        return None
    try:
        proof = ground_proof(trace)
    except ValueError as error:
        terrain['proofError'] = str(error)
        proof = None
    jobs, uses = terrain['jobs'], terrain['uses']
    terrain['mode'] = trace['modes']['GROUND']
    terrain['proof'] = proof
    coverage = {}
    pending, recovered = {}, None
    for job in jobs:
        if job['reason'] == 'edit':
            pending.setdefault(tile_key(job['tile']), []).append(job)
    misses = {}
    for use in uses:
        area = use['tile']['area']
        counts = coverage.setdefault(area_key(area), dict(**area, requested=0, covered=0))
        counts['requested'] += use['calls']
        if use['reason'] in ('applied', 'matched', 'lazy', 'seam'):
            counts['covered'] += use['calls']
        if recovered:
            continue
        key = tile_key(use['tile'])
        if use['reason'] == 'pending' and key in pending:
            for job in pending[key]:
                if job['retired'] <= use['search']['tick'] and job['retiredAt'] < use['time'] and job['job'] < use['job']:
                    misses.setdefault(use['job'], (job, use))
        if use['reason'] == 'applied' and use['job'] in misses:
            prior, miss = misses[use['job']]
            recovered = dict(old=prior['job'], edit=prior['retired'], new=use['job'],
                             miss=miss['search']['tick'], hit=use['search']['tick'])
    terrain['coverage'] = list(coverage.values())
    terrain['recovery'] = recovered
    if excerpt:
        keep = set(proof['best'][:2] if proof and proof['best'] else [])
        if recovered:
            keep.update((recovered['old'], recovered['new']))
        keep.update(job['job'] for job in jobs[:4])
        terrain['jobs'] = [job for job in jobs if job['job'] in keep]
        selected = {}
        for use in uses:
            if use['job'] in keep:
                selected.setdefault((use['job'], use['search']['request'], use['reason']), use)
        terrain['uses'] = list(selected.values())
    return terrain


def burst_data(path, trace, excerpt):
    history = trace.get('ground', {}).get('bursts')
    if not history or not history['worst']:
        return None
    ticks = path.with_name(path.name.replace('-trace.json', '-ticks.json'))
    samples = {}
    if ticks != path and ticks.exists():
        for row in json.loads(ticks.read_text()):
            if 'serverTick' in row:
                if row['serverTick'] in samples:
                    raise ValueError('Ambiguous server tick')
                samples[row['serverTick']] = row
    for burst in history['worst']:
        burst['sample'] = samples.get(burst['tick'])
        calls = burst['calls']
        calls.sort(key=lambda call: -call['elapsed'])
        if excerpt and len(calls) > 12:
            burst['omitted'] += len(calls) - 12
            del calls[12:]
        for call in calls:
            call.pop('start', None)
    history['profile'] = trace['modes']['GROUND'] == 'OBSERVE'
    return history


def survey_data(spans):
    records = [span for span in spans if span['site'] == 'SURVEY']
    if not records:
        return None
    updates = [span for span in records if span['reason'] in ('reused', 'matched', 'native')]
    for span in records:
        if span['start'] == span['end'] == 0:
            span['start'] = span['end'] = None
    return dict(updates=len(updates), selected=sum(span['size'] for span in updates),
                reads=sum(int(span['input']) for span in updates),
                applied=sum(span['reason'] == 'accepted' and span['mode'] == 'APPLY' for span in records),
                shadow=sum(span['reason'] == 'accepted' and span['mode'] == 'SHADOW' for span in records),
                inline=sum(span['reason'] == 'inline' for span in records),
                late=sum(span['reason'] == 'late' for span in records))


def last_slot(trace):
    if not trace.get('lane') or trace['lane'].get('jobLimit') != 1:
        return None
    uses = {span['prediction']['queued']: span for span in trace['spans']
            if span['site'] == 'FORAGE' and span['reason'] == 'accepted' and span.get('prediction')}
    selected, choice, best = None, None, (False, False, 0)
    for group in trace.get('admissions', {}).get('groups', []):
        winner = group[0]
        span = uses.get(winner.get('queued'))
        first = next(job for job in group if job['arrival'] == 0)
        shadow = first.get('source', {}).get('purpose') == 'SHADOW'
        if (not span or span['tick'] != winner['deadline'] or first.get('queued') is not None
                or first.get('distance') is None or winner.get('distance') is None
                or first['area']['dimension'] != span['dimension']
                or any(span[key] != winner['area'][key] for key in ('dimension', 'chunkX', 'chunkZ'))):
            continue
        gap = first['distance'] - winner['distance']
        other_chunk = first['area'] != winner['area']
        score = shadow, other_chunk, abs(gap)
        if score > best and (shadow or other_chunk and gap > 0):
            best, selected = score, span
            choice = dict(arrived=winner['arrival'] + 1, eligible=len(group), distance=winner['distance'],
                          first=first['area'], firstDistance=first['distance'])
            if shadow:
                choice['shadow'] = first['source']['site']
    if selected:
        selected['admission'] = choice
    return selected


def sleep_data(trace):
    entries = sleep_activity(trace)
    if entries is None or not trace['sleep']['parked']:
        return None
    groups = {}
    for span, entry in entries:
        key = (*area_key(span), span['input'])
        if key not in groups:
            groups[key] = dict(id=len(groups), dimension=span['dimension'], chunkX=span['chunkX'],
                               chunkZ=span['chunkZ'], operation=span['input'], skipped=0, clockVisits=0, ends=Counter())
        group = groups[key]
        group['skipped'] += entry['skipped']
        group['clockVisits'] += entry['clockVisits']
        group['ends'][entry['end']] += 1
        packed = span['position']
        block = [packed >> 38, (packed + 2048) % 4096 - 2048, ((packed >> 12) + (1 << 25)) % (1 << 26) - (1 << 25)]
        span['park'] = dict(group=group['id'], block=block, skipped=entry['skipped'],
                            clockVisits=entry['clockVisits'], end=entry['end'])
    return dict(groups=sorted(groups.values(), key=lambda group: -group['skipped']),
                attributed=sum(group['skipped'] for group in groups.values()), recorded=len(entries))


def load(path, excerpt):
    trace = json.loads(path.read_text())
    if 'engine' in trace:
        from chronos_engine import inspect_engine
        return inspect_engine(path, trace, excerpt)
    bursts = burst_data(path, trace, excerpt)
    terrain = ground_data(trace, excerpt)
    priority = last_slot(trace)
    activity = sleep_data(trace)
    spans = trace.pop('spans')
    if not spans:
        raise ValueError(f'{path.name}: no spans. Start a capture before exporting.')
    pairs, best = 0, None
    for pair in overlaps(spans):
        pairs += 1
        if not best or pair[2] > best[2]:
            best = pair
    focus = best[0]['prediction']['submitted'] if best else spans[0]['tick']
    highlights = [spans.index(span) for span in best[:2]] if best else []
    for index in highlights:
        spans[index]['highlight'] = True
    counts = Counter(span['reason'] for span in spans)
    idle_only = all(span['site'] in ('CAMPFIRE', 'STANDBY', 'SHULKER', 'DISPATCH', 'SLEEP') for span in spans)
    survey = survey_data(spans)
    if excerpt:
        selected = {focus, *(spans[index]['prediction']['submitted'] for index in highlights)}
        if priority:
            selected.update((priority['tick'], priority['prediction']['submitted']))
        if bursts:
            selected.update(entry['tick'] for entry in bursts['worst'])
        if activity:
            examples = {}
            for span in spans:
                if park := span.get('park'):
                    examples.setdefault((span['input'], park['end']), span['tick'])
            selected.update(examples.values())
        if idle_only:
            first = {}
            for span in spans:
                first.setdefault((span['input'], span['output'], span['reason']), span['tick'])
            selected.update(first.values())
        for reason in ('wake', 'stale', 'sleep', 'eager', 'cold', 'matched', 'reused-empty', 'reused-occupied',
                       'changed', 'reused', 'mismatch', 'accepted', 'worker-matched', 'late', 'unexpected-slot', 'moved', 'budget'):
            event = next((span for span in spans if span['reason'] == reason), None)
            if event:
                selected.add(event.get('prediction', {}).get('submitted', event['tick']))
        spans = [span for span in spans if span['tick'] in selected or span.get('prediction', {}).get('submitted') in selected]
    base = min((span.get('prediction', {}).get('queued', span['start']) for span in spans
                if span['start'] is not None), default=0)
    if terrain:
        for job in terrain['jobs']:
            if timing := job.get('timing'):
                for stamp in ('start', 'end', 'queued'):
                    timing[stamp] -= base
            if job.get('retiredAt', -1) >= 0:
                job['retiredAt'] -= base
        for use in terrain['uses']:
            use['time'] -= base
    for span in spans:
        span.pop('position', None)
        if span['start'] is None:
            continue
        for stamp in ('start', 'end'):
            span[stamp] -= base
        if job := span.get('prediction'):
            for stamp in ('start', 'end', 'queued'):
                job[stamp] -= base
    explorer = trace.get('stats', {}).get('EXPLORER', {})
    return dict(name=path.stem.removesuffix('-trace'), spans=spans, counts=counts, dropped=trace['dropped'],
                explorer=explorer.get('outcomes') if explorer.get('calls') else None,
                lane=trace.get('lane'), focus=focus, pairs=pairs, overlap=best[2] if best else None, excerpt=excerpt,
                terrain=terrain, bursts=bursts, forage=trace.get('forage'), survey=survey, idleOnly=idle_only,
                sleep=trace.get('sleep'), activity=activity)


def paired_data(rows, reference, candidate, *, whole_tick=False):
    result = dict(reference=reference, candidate=candidate, wholeTick=whole_tick)
    compare = paired_owner if whole_tick else paired_closures
    try:
        blocks = list(compare(rows, reference, candidate))
    except (ValueError, KeyError, TypeError) as error:
        return dict(result, error=str(error))
    drift = [block['modes'][reference]['drift'] for block in blocks]
    return dict(result, blocks=blocks, saved=median(block['ownerSaved'] for block in blocks),
                drift=median(drift) if None not in drift else None)


def render(trace, baseline, output, excerpt, series=(), paired=(), paired_owner_modes=()):
    data = load(trace, excerpt)
    if data.get('engine'):
        template = Path(__file__).with_name('chronos_engine.html').read_text()
        encoded = json.dumps(data, separators=(',', ':'), allow_nan=False).replace('<', '\\u003c')
        output.write_text(template.replace('"CHRONOS_TRACE_PAYLOAD"', encoded))
        return
    data['windows'] = []
    data['paired'] = []
    for index, source in enumerate(series):
        with source.open(newline='') as stream:
            rows = list(csv.DictReader(stream))
        if index == 0:
            data['paired'] = [paired_data(rows, *pair) for pair in paired]
        if index == len(series) - 1:
            data['paired'].extend(paired_data(rows, *pair, whole_tick=True) for pair in paired_owner_modes)
        data['windows'].extend(rows)
    data['comparison'] = []
    for path in (baseline, trace.with_name(trace.name.replace('-trace.json', '-ticks.json'))):
        if path and path != trace and path.exists():
            metrics = summary(path, include_trace=False)
            data['comparison'].append([path.stem.removesuffix('-ticks'), metrics['ticks'], metrics['p95_ms'], metrics['ownerCpu']])
    template = Path(__file__).with_name('chronos_report.html').read_text()
    encoded = json.dumps(data, separators=(',', ':'), allow_nan=False).replace('<', '\\u003c')
    output.write_text(template.replace('"CHRONOS_TRACE_PAYLOAD"', encoded))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('trace', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--baseline', type=Path, help='Matching reference -ticks.json')
    parser.add_argument('--excerpt', action='store_true', help='Include representative ticks only, with full capture totals')
    parser.add_argument('--series', type=Path, action='append', default=[], help='Add chronos_compare --csv windows (repeatable)')
    parser.add_argument('--paired', nargs=2, metavar=('BASE', 'CANDIDATE'), action='append', default=[],
                        help='Pair warmed closures in the first --series CSV (repeatable); keep controls separate')
    parser.add_argument('--paired-owner', nargs=2, metavar=('BASE', 'CANDIDATE'), action='append', default=[],
                        help='Pair whole-tick owner CPU in the last --series CSV (POI launches; repeatable)')
    args = parser.parse_args()
    if (args.paired or args.paired_owner) and not args.series:
        parser.error('Pairing requires a --series CSV')
    render(args.trace, args.baseline, args.output, args.excerpt, args.series, args.paired, args.paired_owner)
