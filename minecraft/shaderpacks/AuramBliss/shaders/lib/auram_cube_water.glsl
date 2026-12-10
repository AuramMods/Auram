#include "/lib/auram_cube_axes.glsl"

// Project the physical surface onto a stable pair of cube axes, even when its mesh changes owners.
vec3 auramCubeWaterNormal(vec3 cameraRelative, vec3 surfaceNormal, out vec2 tangentBump) {
    mat3 toCube = mat3(cubeFieldDirection(vec3(1, 0, 0)), cubeFieldDirection(vec3(0, 1, 0)),
                       cubeFieldDirection(vec3(0, 0, 1)));
    vec3 n = normalize(toCube * surfaceNormal);
    vec3 a = abs(n);
    vec3 axis;
    if (a.y >= a.x && a.y >= a.z) axis = vec3(sign(n.y), 0, 0);
    else if (a.x >= a.z) axis = vec3(0, -sign(n.x), 0);
    else axis = vec3(1, 0, 0);
    vec3 t = normalize(axis - n * dot(axis, n));
    vec3 b = cross(t, n);
    vec3 cube = vec3(auramCubeCameraCell) + auramCubeCameraFraction + toCube * cameraRelative;
    vec2 uv = vec2(dot(cube, t), dot(cube, b));
    vec3 bump = auramWaveNormalAtRange(uv, min(length(cameraRelative) / 224.0, 3.0));
    bump = mix(vec3(0, 0, 1), bump, 10.0 * WATER_WAVE_STRENGTH);
    tangentBump = bump.xy;
    return normalize((t * bump.x + b * bump.y + n * bump.z) * toCube);
}
