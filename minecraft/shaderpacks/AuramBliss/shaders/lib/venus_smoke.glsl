#include "/lib/rocky_planet.glsl"
#include "/lib/nether_smoke.glsl"

const float venusSmokeBase = 44.0;
const float venusSmokeTop = 126.0;
const float venusSmokeRange = 256.0;

vec2 venusSmokeInterval(vec3 origin, vec3 direction, float surfaceDistance) {
    if (auramRockyPlanet != auramVenus) return vec2(0.0);
    float end = surfaceDistance < 0.0 ? venusSmokeRange : min(surfaceDistance, venusSmokeRange);
    if (abs(direction.y) < 1e-5) {
        return origin.y > venusSmokeBase && origin.y < venusSmokeTop ? vec2(0.0, end) : vec2(0.0);
    }
    vec2 bounds = (vec2(venusSmokeBase, venusSmokeTop) - origin.y) / direction.y;
    return clamp(vec2(min(bounds.x, bounds.y), max(bounds.x, bounds.y)), 0.0, end);
}

vec2 venusSmokeOptics(vec3 origin, vec3 direction, vec2 interval, float start, float end, float dither) {
    start = max(start, interval.x);
    float lengthInSmoke = min(end, interval.y) - start;
    if (lengthInSmoke <= 0.0) return vec2(0.0);

    int samples = min(6, int(ceil(lengthInSmoke / 8.0)));
    float stride = lengthInSmoke / float(samples);
    vec2 optics = vec2(0.0);
    for (int index = 0; index < samples; index++) {
        float distance = start + (float(index) + dither) * stride;
        vec3 position = origin + direction * distance;
        float heightFade = smoothstep(venusSmokeBase, 63.0, position.y)
                         * (1.0 - smoothstep(94.0, venusSmokeTop, position.y));
        float rangeFade = 1.0 - smoothstep(venusSmokeRange * 0.64, venusSmokeRange, distance);
        position.y -= 38.0;
        float field = netherSmokeField(position, 1.55, frameTimeCounter * 7.0);
        float density = 0.018 * netherSmokePlumeDensity(field, position.y) * heightFade * rangeFade;
        optics += density * vec2(1.0, netherSmokePlumeLight(field));
    }
    return optics * stride;
}
