"""Summarize repeated dense-base measurements and optional JFR CPU samples."""

import argparse
from collections import Counter, defaultdict
from datetime import datetime
import json
from pathlib import Path
import statistics


CPU_GROUPS = {
    "shadows": ("IrisRenderingPipeline.renderShadows",),
    "blockEntities": ("renderBlockEntit", "BlockEntityRenderDispatcher"),
    "crystalChestItems": ("IronChestRenderer.renderItem",),
    "clientTick": ("Minecraft.m_91398_",),
    "cyclicSoundScans": ("BlockstatesUtil.findBlocks",),
    "blissComposites": ("CompositeRenderer.renderAll",),
    "voxelLighting": ("RasterLightVolume.",),
    "vapor": ("auram.vapor.",),
}


def quantiles(samples):
    return {
        key: {
            "median": round(statistics.median(row[key] for row in samples), 4),
            "min": min(row[key] for row in samples),
            "max": max(row[key] for row in samples),
        }
        for key in ("medianMs", "p95Ms", "p99Ms")
    }


def collect_cpu(path):
    if path is None:
        return []
    result = []
    with path.open() as stream:
        for line in stream:
            timestamp, *stack = line.rstrip("\n").split("\t")
            groups = {group for group, terms in CPU_GROUPS.items()
                      if any(term in frame for term in terms for frame in stack)}
            result.append((datetime.fromisoformat(timestamp), groups, stack[0]))
    return result


def report(profiles, cpu):
    cases = defaultdict(lambda: {"frame": [], "gpu": defaultdict(list), "cpu": Counter(), "methods": Counter()})
    for run in profiles:
        timed = run["measurement"] == "profile"
        case = run["label"].removesuffix(".gpu").rsplit(".", 1)[0]
        acc = cases[case]
        by_event = {event["event"]: event["context"] for event in run["events"]}
        if any(event.get("gl", 0) != 0 for event in by_event.values()):
            raise ValueError(f"OpenGL error in {run['label']}")
        if timed:
            for name, sample in by_event["render_pass_timing"]["gpu"].items():
                acc["gpu"][name].append(sample)
            continue
        acc["frame"].append(by_event["frame_timing"]["frame"])
        start, end = (datetime.fromisoformat(run[key]) for key in ("started", "finished"))
        for timestamp, groups, top in cpu:
            if start <= timestamp <= end:
                acc["cpu"].update(groups)
                acc["cpu"]["samples"] += 1
                acc["methods"][top] += 1
    return {
        case: {
            "runs": len(acc["frame"]),
            "frame": quantiles(acc["frame"]),
            "gpu": {name: quantiles(rows) for name, rows in sorted(acc["gpu"].items())},
            "renderThreadCpuSamples": dict(acc["cpu"]),
            "topCpuMethods": acc["methods"].most_common(12),
        }
        for case, acc in cases.items()
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profiles", type=Path)
    parser.add_argument("--cpu-samples", type=Path, help="Render-thread execution samples from CpuSamples.java")
    args = parser.parse_args()
    print(json.dumps(report(json.loads(args.profiles.read_text()), collect_cpu(args.cpu_samples)), indent=2))
