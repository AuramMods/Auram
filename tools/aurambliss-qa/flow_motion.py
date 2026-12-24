"""Offscreen AuramFlow presentation regression. Requires moderngl and numpy."""

import re
import zipfile
from pathlib import Path

import moderngl as gl
import numpy as np

GAME = Path(__file__).resolve().parents[2] / "minecraft"
SHADERS = GAME / "shaderpacks/AuramBliss/shaders"
WIDTH, HEIGHT = 512, 128


def source(jar, name):
    if name in ("screen.vert", "present.frag", "hud.glsl"):
        text = jar.read("assets/auramflow/shaders/" + name).decode()
    else:
        path = "lib/auram_present.glsl" if name == "auram_present.glsl" else name.lstrip("/")
        text = (SHADERS / path).read_text()
    return re.sub(r'^[ \t]*#include "([^"]+)"', lambda m: source(jar, m[1]) + "\n", text, flags=re.M)


def main():
    ctx = gl.create_standalone_context()
    with zipfile.ZipFile(next((GAME / "mods").glob("AuramFlow-*.jar"))) as jar:
        vertex = source(jar, "screen.vert")
        version, fragment = source(jar, "present.frag").split("\n", 1)
    fragment = version + """
#define FLOW_GRADE
#define IS_IRIS
#define DH_KNOWN_ISSUES 0
#define MC_RENDER_QUALITY 1.0
#define AURAM_FLOW_CAMERA_V1
#define MOTION_BLUR
#define TAA_UPSCALING
""" + fragment

    # Feed the final pass a striped graded image and a uniform 24-pixel pan.
    # Only depth, material and history vary between the moving bands.
    x = np.arange(WIDTH)
    graded = np.zeros((HEIGHT, WIDTH, 4), dtype="u1")
    graded[:, :, 0] = (x // 8 % 2) * 255
    graded[:, :, 3] = 255
    world = np.zeros_like(graded)
    composite = world.copy()
    composite[:4] = [0, 0, 255, 255]  # Opaque HUD
    field = np.empty_like(graded, dtype="f2")
    field[:] = [24 / WIDTH, 0, 10, 1]
    field[24:48, :, 2] = np.where(x // 3 % 2, 30, 10)
    field[48:72, :, 3] = 1 + x // 3 % 7
    field[72:96, :, 3] = 4 + np.arange(24)[:, None] // 6
    field[80:96, 250:262, 3] = 8
    graded[80:96, 250:262] = [0, 255, 0, 255]  # Green hand against red stripes
    field[96:116, :, 3] = np.repeat([8, 9, 10, 11, 0], 4)[:, None]
    field[116:, :, 0] = 0
    prior = field.copy()
    prior[16:24, :, 2] = 90

    target = ctx.simple_framebuffer((WIDTH, HEIGHT), components=4)
    target.use()
    inputs = dict(world=world, composite=composite, surface=field, priorSurface=prior, flowGradedWorld=graded)
    textures = {}
    for name, data in inputs.items():
        motion = data.dtype == np.float16
        texture = ctx.texture(target.size, 4, data.tobytes(), dtype="f2" if motion else "f1")
        texture.repeat_x = texture.repeat_y = False
        if motion:
            texture.filter = (gl.NEAREST, gl.NEAREST)
        textures[name] = texture

    def draw(strength, phase, exposure):
        shader = re.sub(r"^#define MOTION_BLUR_STRENGTH .*", f"#define MOTION_BLUR_STRENGTH {strength:.1f}",
                        fragment, flags=re.M)
        program = ctx.program(vertex_shader=vertex, fragment_shader=shader)
        uniforms = dict(flowPhase=phase, flowExposure=exposure, texelSize=(1 / WIDTH, 1 / HEIGHT),
                        flowUseGrade=True, currentPlayerHealth=20, maxPlayerHealth=20, aspectRatio=WIDTH / HEIGHT)
        for unit, (name, texture) in enumerate(textures.items()):
            texture.use(unit)
            uniforms[name] = unit
        for name, value in uniforms.items():
            if name in program:
                program[name] = value
        ctx.vertex_array(program, []).render(vertices=3)
        return np.frombuffer(target.read(components=4), dtype="u1").reshape(graded.shape)

    expected = graded.copy()
    expected[:4] = composite[:4]
    np.testing.assert_array_equal(draw(5, 0, 0), expected)
    np.testing.assert_array_equal(draw(0, -0.5, 0.5), expected)
    real = draw(5, 0, 1)
    np.testing.assert_array_equal(real[:4], expected[:4])
    np.testing.assert_array_equal(real[96:], expected[96:])
    np.testing.assert_array_equal(real[:, :, 1], expected[:, :, 1])

    # Every moving row should respond to the slider, even across silhouettes.
    def row_change(image):
        return np.abs(image[4:96, :, 0].astype(float) - graded[4:96, :, 0]).mean(axis=1)

    mild = row_change(draw(1, 0, 1))
    np.testing.assert_array_less(0, mild)
    np.testing.assert_array_less(mild, row_change(real))
    for phase in (0, -1 / 3, -2 / 3):
        np.testing.assert_array_equal(draw(5, phase, 1 / 3), real)
    print("Flow motion passed on", ctx.info["GL_RENDERER"])


if __name__ == "__main__":
    main()
