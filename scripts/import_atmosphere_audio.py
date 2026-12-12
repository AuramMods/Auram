import argparse
import json
import re
import shutil
from pathlib import Path


FAMILIES = {
    "distant-thunder": "distant_thunder",
    "thunder": "thunder",
    "rain-heavy": "rain_heavy",
    "rain-inside": "rain_inside",
    "rain-subtle": "rain_subtle",
    "wind-medium": "wind_medium",
}
TRACKS = {
    "distant-thunder-ambient": "storm_bed",
    "wind-high": "wind_high",
    "snow-wind": "snow_wind",
    "dark-forest": "dark_forest",
    "evil": "evil",
    "forest": "forest",
    "forest-night": "forest_night",
    "ocean-waves-shore": "shore",
}


def event_name(stem):
    if stem in TRACKS:
        return TRACKS[stem]
    family = re.sub(r"\d+$", "", stem)
    if family not in FAMILIES:
        raise ValueError(f"Unrecognized atmosphere track: {stem}")
    return FAMILIES[family]


def import_tracks(source, assets):
    tracks = sorted(source.glob("*.ogg"))
    groups = {}
    for track in tracks:
        event = f"atmosphere.{event_name(track.stem)}"
        groups.setdefault(event, {"replace": True, "sounds": []})["sounds"].append(
            {"name": f"auram:atmosphere/{track.stem}", "stream": True}
        )
    missing = (set(FAMILIES.values()) | set(TRACKS.values())) - {key.split(".")[1] for key in groups}
    if missing:
        raise ValueError(f"Missing atmosphere events: {', '.join(sorted(missing))}")

    destination = assets / "sounds" / "atmosphere"
    destination.mkdir(parents=True, exist_ok=True)
    for track in tracks:
        shutil.copyfile(track, destination / track.name)
    definitions = assets / "sounds.json"
    existing = json.loads(definitions.read_text(encoding="utf-8")) if definitions.exists() else {}
    definitions.write_text(json.dumps(existing | groups, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return len(tracks)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Import Auram's original atmosphere recordings.")
    parser.add_argument("source", type=Path)
    args = parser.parse_args()
    pack_assets = Path(__file__).resolve().parents[1] / "minecraft/kubejs/assets/auram"
    print(f"Imported {import_tracks(args.source, pack_assets)} atmosphere recordings.")
