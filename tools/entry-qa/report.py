"""Measure complete, real presentations. Each input is a run directory."""
from collections import Counter, defaultdict
from math import ceil
from pathlib import Path
import argparse
import json
import re


def percentile(values, fraction):
    return round(sorted(values)[ceil(fraction * len(values)) - 1], 2) if values else None


def age99(gaps):
    if not gaps or not sum(gaps):
        return 0
    remaining = sum(gaps) / 100
    elapsed = 0
    for count, gap in enumerate(sorted(gaps, reverse=True), 1):
        elapsed += gap
        threshold = (elapsed - remaining) / count
        if threshold >= gap:
            return round((elapsed - gap - remaining) / (count - 1), 2)
    return round((elapsed - remaining) / len(gaps), 2)


def gap_stats(gaps):
    return dict(intervals=len(gaps), p50_ms=percentile(gaps, .5), p95_ms=percentile(gaps, .95),
                p99_ms=percentile(gaps, .99), max_ms=percentile(gaps, 1), age99_ms=age99(gaps),
                stale_ms=round(sum(max(0, gap - 1000) for gap in gaps), 2),
                over_1s=sum(gap > 1000 for gap in gaps))


def stack_owner(stack):
    frames = [frame.rsplit('/', 1)[-1] for frame in re.findall(r'([^\s(]+)\([^)]*\)', stack)
              if '$$Lambda$' not in frame]
    return next((frame for frame in frames if frame.startswith(('art.arcane.aurameconomy.',
                'mezz.jei.', 'dev.latvian.', 'net.minecraftforge.registries.', 'net.minecraft.resources.RegistryDataLoader',
                'net.irisshaders.', 'net.coderbot.'))), next((frame for frame in frames if not frame.startswith(
                ('java.', 'sun.', 'jdk.', 'com.google.', 'it.unimi.', 'org.apache.', 'org.lwjgl.system.'))), stack[:100]))


def summarize(events):
    start = next((instant for instant, kind, _ in events if kind == 'start'), None)
    if start is None:
        return None
    path = next(data for _, kind, data in events if kind == 'start')
    result = dict(path=path, status='incomplete')
    frames = {}
    regressions = 0
    previous = 0
    largest_step = 0
    last_publish = start
    quiet = 0
    pixels = {}
    latencies, gaps, stalls, updates = [], [], [], []
    stacks = Counter()
    phase, screen = 'initial', None
    heartbeat, readback = [], []
    misses = unconfirmed = 0
    last_frame = None
    current_gaps = []
    last_current = start
    latest_value = 0
    last = start
    for instant, kind, data in sorted(events):
        if kind == 'publish':
            quiet = max(quiet, instant - last_publish)
            last_publish = instant
            latest_value = float(data)
            updates.append((instant, latest_value))
        elif kind == 'phase':
            phase = data
        elif kind == 'screen':
            screen = data.rsplit('.', 1)[-1]
        elif kind == 'heartbeat':
            shown, cost = data.split()
            misses += shown == 'false'
            if shown == 'true' and (last_frame is None or last_frame < instant - int(cost)):
                unconfirmed += 1
            heartbeat.append(int(cost) / 1e6)
        elif kind == 'readback':
            readback.append(int(data) / 1e6)
        elif kind == 'pixels':
            number, white, gray, width = map(int, data.split())
            pixels[number] = (white, gray, width)
        elif kind == 'stack':
            stacks[stack_owner(data)] += 1
        elif kind in ('frame', 'play', 'prepared', 'failed', 'cancel'):
            gap = (instant - last) / 1e6
            gaps.append(gap)
            if gap > 1000:
                stalls.append(dict(at_ms=round((last - start) / 1e6), gap_ms=round(gap, 2),
                                   phase=phase, screen=screen, pending=len(updates), samples=stacks.most_common(5)))
            stacks.clear()
            last = instant
            if kind != 'frame':
                current_gaps.append((instant - last_current) / 1e6)
                result.update(status=kind, detail=data, duration_ms=round((instant - start) / 1e6, 2),
                              longest_no_publish_ms=round(max(quiet, instant - last_publish) / 1e6, 2))
                break
            number, progress = data.split()
            number = int(number)
            if number in frames:
                raise ValueError(f'Duplicate presentation {number}')
            progress = float(progress)
            last_frame = instant
            if progress >= latest_value:
                current_gaps.append((instant - last_current) / 1e6)
                last_current = instant
            regressions += progress < previous
            largest_step = max(largest_step, progress - previous)
            previous = progress
            frames[number] = progress
            while updates and updates[0][1] <= progress:
                latencies.append((instant - updates.pop(0)[0]) / 1e6)
    result.update(frames=len(frames), unpresented_at_exit=len(updates),
                  max_step_pp=round(100 * largest_step, 2) if frames else None,
                  heartbeat_count=len(heartbeat), heartbeat_misses=misses, heartbeat_unconfirmed=unconfirmed,
                  heartbeat_total_ms=round(sum(heartbeat), 2), heartbeat_p99_ms=percentile(heartbeat, .99),
                  readback_ms=round(sum(readback), 2),
                  updates_presented=len(latencies), latency_p99_ms=percentile(latencies, .99),
                  latency_max_ms=percentile(latencies, 1))
    samples = pixels.keys() & frames.keys()
    valid = [white for number in samples for white, gray, width in [pixels[number]]
             if white + gray == width and abs(white - width * frames[number]) <= 2]
    result.update(pixel_samples=len(samples), pixel_mismatches=len(samples) - len(valid),
                  bar_widths=len(set(valid)), regressions=regressions)
    if result['status'] != 'incomplete':
        if result['status'] == 'play' and any(kind == 'lost' for _, kind, _ in events):
            result['status'] = 'lost_after_play'
        result.update(gap_stats(gaps), stalls=stalls)
        result['current_at_swap'] = dict(gap_stats(current_gaps), frames=len(current_gaps) - 1,
                                         gaps_over_1s_ms=[round(gap, 2) for gap in current_gaps if gap > 1000])
    return result


def report(root):
    attempts = defaultdict(list)
    for line in (root / 'entry.log').read_text().splitlines():
        instant, attempt, kind, data = line.split(' ', 3)
        attempts[int(attempt)].append((int(instant), kind, data))
    for attempt, events in attempts.items():
        result = summarize(events)
        if result:
            yield dict(run=root.name, attempt=attempt, **result)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('runs', type=Path, nargs='+')
    options = parser.parse_args()
    for root in options.runs:
        rows = list(report(root))
        if not rows:
            raise SystemExit(f'{root}: no attempts recorded')
        for row in rows:
            print(json.dumps(row))
