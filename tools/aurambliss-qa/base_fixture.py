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
        command_path = output / f"{tag}.mcfunction"
        write_lines(command_path, commands)
        steps.append(f"server-batch {command_path}")
        steps.append("refresh-chests")
        counts = {"loaded": (count, count, 0), "empty": (count, 0, 0), "opaque": (0, 0, count)}[kind]
        steps.extend(("wait 2", "verify-chests " + ",".join(map(str, counts))))
        for view in (VIEWS if name == "mixed" else ("front",)):
            label = f"{tag}-{view}"
            if view == "outdoors":
                horizon_path = output / "horizon.mcfunction"
                write_lines(horizon_path, HORIZON)
                # Visit the distant chunks once so DH has geometry with generation disabled.
                steps.extend(("server tp @p 48 84 192 0 0", "wait 5",
                              f"server-batch {horizon_path}", "wait 7"))
            steps.extend((f"server tp @p {VIEWS[view]}", f"wait {args.warmup}",
                          "snapshot lod=positive light=positive", f"capture {label}"))
            for repeat in range(1, args.runs + 1):
                steps.extend((f"frames {label}.{repeat}", f"profile {label}.{repeat}.gpu"))
            cases.append({"label": label, "chests": counts, "entities": entities, "camera": VIEWS[view]})
    if not cases:
        raise ValueError(f"No fixture case matched {args.case!r}")
    write_lines(output / "lifecycle.txt", steps)
    fixture = {
        "cases": cases, "blockEntities": args.block_entities,
        "glass": args.glass, "lights": args.lights, "campfires": args.campfires,
        "runs": args.runs, "warmupSeconds": args.warmup,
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
    parser.add_argument("--warmup", type=float, default=6)
    generate(parser.parse_args())
