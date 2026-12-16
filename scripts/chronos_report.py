#!/usr/bin/env python3
"""Render a standalone Chronos inspector from an operator or lab export."""
import argparse
from collections import Counter
import json
from pathlib import Path

from chronos_compare import overlaps, summary


def load(path, excerpt):
    trace = json.loads(path.read_text())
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
    if excerpt:
        selected = {focus, *(spans[index]['prediction']['submitted'] for index in highlights)}
        for reason in ('wake', 'stale', 'sleep', 'eager', 'cold', 'matched'):
            event = next((span for span in spans if span['reason'] == reason), None)
            if event:
                selected.add(event.get('prediction', {}).get('submitted', event['tick']))
        spans = [span for span in spans if span['tick'] in selected or span.get('prediction', {}).get('submitted') in selected]
    base = min(span.get('prediction', {}).get('queued', span['start']) for span in spans)
    for span in spans:
        span.pop('position', None)
        for stamp in ('start', 'end'):
            span[stamp] -= base
        if job := span.get('prediction'):
            for stamp in ('start', 'end', 'queued'):
                job[stamp] -= base
    return dict(name=path.stem.removesuffix('-trace'), spans=spans, counts=counts, dropped=trace['dropped'],
                lane=trace.get('lane'), focus=focus, pairs=pairs, overlap=best[2] if best else None, excerpt=excerpt)


def render(trace, baseline, output, excerpt):
    data = load(trace, excerpt)
    data['comparison'] = []
    for path in (baseline, trace.with_name(trace.name.replace('-trace.json', '-ticks.json'))):
        if path and path != trace and path.exists():
            metrics = summary(path)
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
    args = parser.parse_args()
    render(args.trace, args.baseline, args.output, args.excerpt)
