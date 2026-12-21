uniform vec3 cameraPosition;
uniform mat4 gbufferProjection;
uniform int worldTime;
uniform float blindness;
uniform float darknessFactor;
flat varying vec3 auramSandDrift;
#include "/lib/auram_weather_particles.glsl"
#include "/lib/auram_haboob_lighting.glsl"
#include "/lib/fog_noise.glsl"
#include "/lib/auram_haboob_profile.glsl"
#include "/lib/auram_visibility.glsl"

vec3 auramResolveSand(vec3 color, vec2 uv) {
    mat3 viewToWorld = mat3(gbufferModelViewInverse);
    vec3 origin = cameraPosition + gbufferModelViewInverse[3].xyz;
    AuramWeatherSample weather = auramSampleWeather(origin.xz, false);
    if (!auramWeatherActive || auramWeatherDry) return color;
    float strength = length(weather.field.xy);
#ifdef MARS_SHADER
    if (origin.y <= auramHaboobBase - 15.0 || origin.y >= auramHaboobTop + 15.0) return color;
    float storm = 1.0;
#else
    float storm = smoothstep(0.12, 0.65, weather.field.w);
    if (storm <= 0.0 || strength <= 0.01) return color;
#endif

    vec4 viewRay = auramWeatherViewRay(uv);
    vec3 worldRay = viewToWorld * viewRay.xyz;
    vec3 ray = auramSandGridRotation * worldRay;
    float end = viewRay.w < 0.0 ? 15.0 : min(viewRay.w, 15.0);
    if (end <= 0.35) return color;

    // Keep the cell keys and distances in the same periodic space as the integrated drift.
    vec3 grid = mod(auramSandGridRotation * origin / auramSandCell - auramSandDrift, auramSandRepeat);
    vec3 cell = floor(grid);
    vec3 stepAxis = mix(vec3(-1.0), vec3(1.0), step(vec3(0.0), ray));
    vec3 stride = auramSandCell / max(abs(ray), vec3(1e-5));
    vec3 edge = mix(fract(grid), 1.0 - fract(grid), step(vec3(0.0), ray)) * stride;
    edge = mix(vec3(1e6), edge, greaterThan(abs(ray), vec3(1e-5)));
    vec3 flow = auramSandGridRotation * (strength > 0.01
              ? normalize(vec3(weather.field.x, -0.08 * strength, weather.field.y)) : vec3(1.0, 0.0, 0.0));
    vec3 stretchedRay = ray - 0.64 * dot(ray, flow) * flow;
    float inverseRayLengthSquared = 1.0 / dot(stretchedRay, stretchedRay);
    const float presenceFeather = 0.08;
    float stormCutoff = storm * 0.85;
    float opacity = 0.0;

    for (int i = 0; i < 45; i++) {
        vec3 key = mod(cell, auramSandRepeat);
        vec2 seed = key.xz + key.y * vec2(13.13, 41.37);
        float pick = auramRainHash(seed);
        if (stormCutoff > pick - presenceFeather) {
            vec3 jitter = vec3(auramRainHash(seed + 11.5), auramRainHash(seed + 31.7), auramRainHash(seed - 17.1));
            // The largest blurred grain still fits within the owner's cell.
            vec3 delta = (cell - grid + 0.20 + 0.60 * jitter) * auramSandCell;
            // The rain envelope is compressed into short, soft grains along the wind.
            vec3 stretchedDelta = delta - 0.64 * dot(delta, flow) * flow;
            float along = dot(stretchedDelta, stretchedRay) * inverseRayLengthSquared;
            if (along > 0.35 && along < end) {
                vec3 miss = delta - ray * along;
                vec3 crosswind = miss - dot(miss, flow) * flow;
                float pixelSize = along * max(texelSize.x, texelSize.y);
                float radius = mix(0.012, 0.030, jitter.y) + min(0.015, pixelSize * 0.55);
                float alongFlow = dot(miss, flow) / (radius * 2.45);
                float profile = max(0.0, 1.0 - dot(crosswind, crosswind) / (radius * radius));
                float grain = profile * profile * auramStreakEnvelope(alongFlow);
                if (grain > 0.0) {
                    vec3 center = origin + transpose(auramSandGridRotation) * delta;
                    if (center.y > auramHaboobBase && center.y < auramHaboobTop && !auramSandClear(center - cameraPosition)) {
                        AuramWeatherSample local = auramSampleWeather(center.xz, false);
                        float depth = auramHaboobProfile(center, local.field.xy).depth;
#ifdef MARS_SHADER
                        depth *= auramDustStormStrength(local.field.w);
#endif
                        float cutoff = mix(-presenceFeather, stormCutoff, depth);
                        float presence = smoothstep(pick - presenceFeather, pick + presenceFeather, cutoff);
                        if (presence > 0.0) {
                            float exposed = smoothstep(-0.25, 0.25, auramRainRoofClearance(center));
                            float fade = smoothstep(0.35, 1.0, along) * (1.0 - smoothstep(7.0, 15.0, along))
                                       * smoothstep(0.0, 0.20, end - along);
                            opacity += (1.0 - opacity) * grain * presence * exposed * fade * mix(0.40, 0.72, storm);
                        }
                    }
                }
            }
        }
        float nextEdge = min(edge.x, min(edge.y, edge.z));
        if (nextEdge >= end || opacity > 0.97) break;
        bvec3 crossed = lessThanEqual(edge, vec3(nextEdge));
        edge += mix(vec3(0.0), stride, crossed);
        cell += mix(vec3(0.0), stepAxis, crossed);
    }

    vec3 sand = auramHaboobSandColor() * auramHaboobDisplayIntensity(auramHaboobDaylight(worldTime), 0.30);
    opacity *= (1.0 - blindness) * (1.0 - 0.80 * darknessFactor);
    return mix(color, sand, opacity);
}
