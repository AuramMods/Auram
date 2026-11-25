"""Build a local Tinkers' smeltery and RF replay for the Bliss timer probe."""

import argparse
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from base_fixture import SETUP, bounded, write_lines

VAPOR_PASSES = ("composite2.fsh", "fogBehindTranslucent_pass.fsh", "deferred.fsh")
DIAGNOSTICS = {
    "AuramBliss-Baseline": ("", ()),
    "AuramBliss-VaporOff": ("VOLUMETRIC_VAPOR", VAPOR_PASSES),
    "AuramBliss-AtlasVaporOff": ("VOLUMETRIC_VAPOR", ("deferred.fsh",)),
    "AuramBliss-RfRenderOff": ("RF_FLOW_STREAKS", ("composite6.fsh", "composite11.fsh")),
    "AuramBliss-RfBloomOff": ("RF_FLOW_STREAKS", ("composite6.fsh",)),
    "AuramBliss-RfSharpOff": ("RF_FLOW_STREAKS", ("composite11.fsh",)),
}


def diagnostic_variants(shader, output, variants):
    output.mkdir(parents=True, exist_ok=True)
    for name in variants:
        if name not in DIAGNOSTICS:
            continue
        option, passes = DIAGNOSTICS[name]
        edits = {}
        for program in passes:
            relative = Path("shaders/dimensions") / program
            shader_file = shader / relative
            source = shader_file.read_bytes()
            include = b'#include "/lib/settings.glsl"'
            if source.count(include) != 1:
                raise ValueError(f"Expected one settings include in {shader_file}")
            newline = b"\r\n" if b"\r\n" in source else b"\n"
            edits[relative] = source.replace(include, include + newline + f"#undef {option}".encode())
        with ZipFile(output / (name + ".zip"), "w", ZIP_DEFLATED) as archive:
            for file in sorted(path for path in shader.rglob("*") if path.is_file()):
                relative = file.relative_to(shader)
                if relative in edits:
                    archive.writestr(relative.as_posix(), edits[relative])
                else:
                    archive.write(file, relative.as_posix())


def smeltery(x, z, width):
    far_x, far_z = x + width + 1, z + width + 1
    controller_x = x + 1
    bricks = "tconstruct:seared_bricks"
    commands = [
        f"fill {x} 73 {z} {far_x} 76 {far_z} {bricks}",
        f"fill {x+1} 74 {z+1} {far_x-1} 76 {far_z-1} minecraft:air",
        f"setblock {controller_x} 74 {z} tconstruct:smeltery_controller[facing=north]",
        f"setblock {controller_x+1} 74 {z} tconstruct:seared_fuel_tank",
        f"setblock {controller_x+2} 74 {z} tconstruct:seared_drain[facing=north]",
    ]
    return commands, f"{controller_x},74,{z}"


def generate(args):
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    setup = output / "setup.mcfunction"
    write_lines(setup, (
        *SETUP,
        "fill 33 73 25 62 73 35 minecraft:stone",
        "fill 42 73 25 54 73 28 minecraft:water",
        "fill 34 73 34 36 74 36 minecraft:polished_andesite",
        "fill 56 73 34 60 74 35 minecraft:gold_block",
        "setblock 37 74 39 minecraft:red_candle[candles=4,lit=true]",
        "setblock 58 74 39 minecraft:blue_candle[candles=4,lit=true]",
    ))
    steps = [f"server-batch {setup}", "hide-hud"]
    active_shader = "AuramBliss"
    for density in args.density:
        batch = output / f"{density}.mcfunction"
        layout = ((42, 39, 5), (52, 40, 3)) if density == "dense" else ((34, 40, 2), (57, 40, 2))
        changes = ["fill 33 73 38 62 79 51 minecraft:air"]
        controllers = []
        for size in layout:
            commands, controller = smeltery(*size)
            changes.extend(commands)
            controllers.append(controller)
        write_lines(batch, changes)
        route_count = 16 if density == "dense" else 1
        steps.extend((f"server-batch {batch}", "wait 4", "field-fixture smelteries " + " ".join(controllers),
                      f"field-fixture rf {route_count}", "server tp @p 48 81 22 0 10", f"wait {args.settle}"))

        shutters = {"open": "air", "opaque": "stone", "glass": "glass"}
        for view in args.view:
            steps.extend((f"server fill 31 74 30 65 89 30 minecraft:{shutters[view]}", f"wait {args.warmup}"))
            for attempt in range(1, args.runs + 1):
                for shader in args.shaders if attempt % 2 else reversed(args.shaders):
                    tag = f"{density}-{view}-{Path(shader).stem}"
                    if shader != active_shader:
                        if (output / (shader + '.zip')).is_file():
                            steps.append(f"shader-variant {output / (shader + '.zip')}")
                        else:
                            steps.append(f"shader {shader}")
                        steps.append(f"wait {args.warmup}")
                        active_shader = shader
                    steps.extend(("snapshot lod=positive light=positive", f"field-readback {tag}.{attempt}"))
                    if attempt == 1:
                        steps.append(f"capture {tag}")
                    if args.upload_timing:
                        steps.append("vapor-upload warmup")
                    steps.extend((f"frames {tag}.{attempt}", f"profile {tag}.{attempt}.gpu"))
                    if args.upload_timing:
                        steps.append(f"vapor-upload {tag}.{attempt}")
    write_lines(output / "lifecycle.txt", steps)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--density", nargs="+", choices=("sparse", "dense"), default=("sparse", "dense"))
    parser.add_argument("--view", nargs="+", choices=("open", "opaque", "glass"), default=("opaque", "glass", "open"))
    parser.add_argument("--shaders", nargs="+", default=("AuramBliss",))
    parser.add_argument("--runs", type=bounded(1, 20), default=3)
    parser.add_argument("--warmup", type=float, default=8)
    parser.add_argument("--settle", type=float, default=20, help="Wait for the plume to fill its active volume")
    parser.add_argument("--diagnostics", type=Path, help="Source shaderpack for the named diagnostic variants")
    parser.add_argument("--upload-timing", action="store_true", help="Collect CPU Vapor packing and upload times")
    options = parser.parse_args()
    if options.diagnostics:
        diagnostic_variants(options.diagnostics, options.output, options.shaders)
    generate(options)
