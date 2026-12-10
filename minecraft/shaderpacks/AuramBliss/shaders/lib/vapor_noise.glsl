#ifndef AURAM_VAPOR_NOISE
#define AURAM_VAPOR_NOISE

const float vaporNoisePeriod = 512.0;
const float vaporNoiseFixedPoint = 65536.0;
const uint vaporNoiseMask = uint(vaporNoisePeriod * vaporNoiseFixedPoint) - 1u;
const vec3 vaporBendScale = vec3(1.8, 1.0, 1.8) * (0.72 * VAPOR_WISP_SCALE / 3.0);
const vec3 vaporDetailScale = vec3(1.8, 1.0, 1.8) * (2.1 * VAPOR_WISP_SCALE / 3.0);

float vaporDetailNoise(vec3 position) {
    position = mod(position, vaporNoisePeriod);
    vec3 cell = floor(position);
    vec3 blend = fract(position);
    blend = blend * blend * (3.0 - 2.0 * blend);
    // Use two slices of the existing noise texture as a repeatable 3D field.
    const vec2 sliceOffset = vec2(37.0, 151.0);
    vec2 base = mod(cell.xz + cell.y * sliceOffset, vaporNoisePeriod) + blend.xz + 0.5;
    float lower = textureLod(noisetex, base / vaporNoisePeriod, 0.0).a;
    float upper = textureLod(noisetex, (base + sliceOffset) / vaporNoisePeriod, 0.0).a;
    return mix(lower, upper, blend.y);
}

vec3 vaporWorldPhase(ivec3 worldOrigin, vec3 scale, out vec3 frequency) {
    // Multiply whole-block coordinates in fixed point. Periodic sampling
    // needs only the low bits, even near the world border.
    uvec3 fixedScale = uvec3(scale * vaporNoiseFixedPoint + 0.5);
    frequency = vec3(fixedScale) / vaporNoiseFixedPoint;
    uvec3 phase = (uvec3(worldOrigin) * fixedScale) & uvec3(vaporNoiseMask);
    return vec3(phase) / vaporNoiseFixedPoint;
}

#endif
