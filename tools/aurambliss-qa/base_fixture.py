"""Generate the dense-base lifecycle and command batches for the Bliss replay."""

import argparse
import json
from pathlib import Path


CHEST_BLOCKS = {
    "loaded": "ironchest:crystal_chest",
    "empty": "ironchest:crystal_chest",
    "opaque": "ironchest:obsidian_chest",
}
ITEMS = ("diamond", "emerald", "gold_ingot", "iron_ingot", "lapis_lazuli", "redstone", "amethyst_shard")
VIEWS = {
    "front": "48 82 23 0 7",
    "shadows": "38 80 32 -40 17",
    "outdoors": "48 84 47 0 18",
}
REPLAY_VIEWS = {
    "front": VIEWS["front"],
    "edge-west": "127.3 81 27 0 12",
    "edge-east": "128.7 81 27 0 12",
}
REPLAY_GEOMETRY = (
    "fill 113 73 28 142 73 48 minecraft:stone",
    "fill 114 74 43 142 100 43 minecraft:stone",
    "setblock 127 74 39 minecraft:sea_lantern",
    "setblock 129 74 39 minecraft:jack_o_lantern",
    "setblock 128 74 39 minecraft:cyan_stained_glass",
)
REPLAY_OUTSIDE_TERRAIN = (
    "fill 0 73 99 95 73 126 minecraft:stone",
    "fill 0 74 99 95 97 100 minecraft:stone",
    "fill 0 74 110 95 89 111 minecraft:stone",
    "fill 0 74 122 95 92 123 minecraft:stone",
    "execute if block 48 97 100 minecraft:stone",
)
SETUP = (
    "gamerule doDaylightCycle false",
    "gamerule doWeatherCycle false",
    "gamerule doMobSpawning false",
    "gamerule doFireTick false",
    "gamerule doEntityDrops false",
    "gamerule doTileDrops false",
    "weather clear",
    "time set 4000",
    "gamemode spectator @p",
    f"tp @p {VIEWS['front']}",
    "fill 29 73 26 66 73 52 minecraft:stone",
)
HORIZON = (
    "fill 20 74 209 75 76 226 minecraft:stone",
    "fill 28 77 209 35 116 217 minecraft:orange_terracotta",
    "fill 40 77 218 49 127 226 minecraft:cyan_terracotta",
    "fill 54 77 208 67 108 217 minecraft:yellow_terracotta",
    "execute if block 40 127 218 minecraft:cyan_terracotta",
)
KEEP_ENTITIES = '{NoAI:1b,NoGravity:1b,Silent:1b,PersistenceRequired:1b,Tags:["auram_base_fixture"]}'


def row_fill(count, x, y, z, width, block):
    commands = []
    while count > 0:
        row = min(count, width)
        commands.append(f"fill {x} {y} {z} {x + row - 1} {y} {z} {block}")
        count -= row
        y += 1
    return commands


def chests(kind, count):
    block = CHEST_BLOCKS[kind] + "[facing=north]"
    if kind == "loaded":
        items = ",".join(f'{{Slot:{slot}b,id:"minecraft:{item}",Count:{64 - 4 * slot}b}}'
                         for slot, item in enumerate(ITEMS))
        block += "{Items:[" + items + "]}"
    return row_fill(count, 32, 74, 40, 32, block)


def details(args, entities):
    commands = row_fill(args.block_entities, 32, 74, 36, 8, "minecraft:blue_banner[rotation=8]")
    commands += row_fill(args.glass, 58, 74, 35, 6, "minecraft:cyan_stained_glass")
    for i in range(args.lights):
        color = ("red", "lime", "blue")[i % 3]
        commands.append(f"setblock {32 + i} 74 32 minecraft:{color}_candle[candles=4,lit=true]")
    for i in range(args.campfires):
        commands.append(f"setblock {48 + i} 74 34 minecraft:campfire[lit=true]")
    for i in range(entities):
        x, z = 33.5 + 2 * (i % 16), 29.5 + 2 * ((i // 16) % 4)
        y = 75.25 + 1.5 * (i // 64)
        commands.append(f"summon minecraft:allay {x} {y} {z} {KEEP_ENTITIES}")
    return commands


def write_lines(path, lines):
    path.write_text("\n".join(lines) + "\n")


def generate(args):
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    write_lines(output / "setup.mcfunction", SETUP)
    steps = [f"server-batch {output / 'setup.mcfunction'}", "hide-hud"]
    matrix = [("loaded", n, 0) for n in sorted(set(min(n, args.chests) for n in (64, 256, args.chests)))]
    matrix.extend((("empty", args.chests, 0), ("opaque", args.chests, 0), ("mixed", args.chests, args.entities)))
    if args.case == "entities":
        matrix = [("entities", args.chests, count) for count in sorted(set(args.entity_counts))]
    if args.terrain_replay:
        matrix = [("mixed", args.chests, args.entities)]
    cases = []
    for name, count, entities in matrix:
        tag = f"{name}-{entities}" if name == "entities" else f"{name}-{count}"
        if args.case and args.case not in (tag, name):
            continue
        kind = "loaded" if name in ("mixed", "entities") else name
        commands = [
            "fill 32 74 40 63 89 40 minecraft:air",
            "kill @e[type=minecraft:item,x=48,y=82,z=40,distance=..24]",
            *chests(kind, count),
        ]
        if name == "entities":
            commands.append("kill @e[tag=auram_base_fixture]")
        if name in ("mixed", "entities"):
            commands.extend(details(args, entities))
        if args.terrain_replay:
            commands.extend(REPLAY_GEOMETRY)
        command_path = output / f"{tag}.mcfunction"
        write_lines(command_path, commands)
        steps.append(f"server-batch {command_path}")
        steps.append("refresh-chests")
        counts = {"loaded": (count, count, 0), "empty": (count, 0, 0), "opaque": (0, 0, count)}[kind]
        steps.extend(("wait 2", "verify-chests " + ",".join(map(str, counts))))
        if args.extended_terrain:
            terrain_path = output / "outside-terrain.mcfunction"
            write_lines(terrain_path, REPLAY_OUTSIDE_TERRAIN)
            steps.extend(("server tp @p 48 90 111 0 12", "wait 5", f"server-batch {terrain_path}"))
        views = REPLAY_VIEWS if args.terrain_replay else VIEWS if name == "mixed" else {"front": VIEWS["front"]}
        for view, camera in views.items():
            label = f"{tag}-{view}"
            if view == "outdoors":
                horizon_path = output / "horizon.mcfunction"
                write_lines(horizon_path, HORIZON)
                # Visit the distant chunks once so DH has geometry with generation disabled.
                steps.extend(("server tp @p 48 84 192 0 0", "wait 5",
                              f"server-batch {horizon_path}", "wait 7"))
            steps.extend((f"server tp @p {camera}", f"wait {args.warmup}", "snapshot lod=positive light=positive"))
            if args.terrain_replay:
                for repeat in range(1, args.runs + 1):
                    modes = ("stock", "candidate") if repeat % 2 else ("candidate", "stock")
                    for mode in modes:
                        variant = f"{label}-{mode}"
                        steps.extend((f"terrain-cull {mode}", f"frames {variant}.{repeat}",
                                      f"profile {variant}.{repeat}.gpu", f"terrain-readback {variant}.{repeat}"))
                        if repeat == 1:
                            steps.append(f"capture {variant}")
            else:
                steps.append(f"capture {label}")
                for repeat in range(1, args.runs + 1):
                    steps.extend((f"frames {label}.{repeat}", f"profile {label}.{repeat}.gpu"))
            cases.append({"label": label, "chests": counts, "entities": entities, "camera": camera})
    if not cases:
        raise ValueError(f"No fixture case matched {args.case!r}")
    write_lines(output / "lifecycle.txt", steps)
    fixture = {
        "cases": cases, "blockEntities": args.block_entities,
        "glass": args.glass, "lights": args.lights, "campfires": args.campfires,
        "runs": args.runs, "warmupSeconds": args.warmup, "terrainReplay": args.terrain_replay,
        "extendedTerrain": args.extended_terrain,
    }
    if args.case != "entities":
        fixture["entities"] = args.entities
    (output / "fixture.json").write_text(json.dumps(fixture, indent=2) + "\n")


def bounded(low, high):
    def value(text):
        number = int(text)
        if not low <= number <= high:
            raise argparse.ArgumentTypeError(f"Expected {low} to {high}")
        return number
    return value


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--case", help="A fixture case such as loaded-256, empty, opaque, mixed, or entities")
    parser.add_argument("--chests", type=bounded(1, 512), default=512)
    parser.add_argument("--block-entities", type=bounded(0, 64), default=32)
    parser.add_argument("--entities", type=bounded(0, 128), default=24)
    parser.add_argument("--entity-counts", type=bounded(0, 128), nargs="+", default=(0, 24, 96),
                        help="Allay counts for the entities case, with chest count and surroundings held fixed")
    parser.add_argument("--glass", type=bounded(0, 72), default=36)
    parser.add_argument("--lights", type=bounded(0, 32), default=16)
    parser.add_argument("--campfires", type=bounded(0, 16), default=4)
    parser.add_argument("--runs", type=bounded(1, 20), default=3)
    parser.add_argument("--terrain-replay", action="store_true", help="Compare replay variants at a render-region boundary")
    parser.add_argument("--extended-terrain", action="store_true", help="Add shadow-casting terrain outside the light volume")
    parser.add_argument("--warmup", type=float, default=6)
    generate(parser.parse_args())
