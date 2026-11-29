uniform vec3 cameraPosition;
uniform mat4 gbufferProjection;
uniform float sunElevation;
uniform float blindness;
uniform float darknessFactor;
flat varying vec2 auramSandDrift;
#include "/lib/auram_weather_particles.glsl"

vec3 auramResolveSand(vec3 color, vec2 uv) {
    mat3 viewToWorld = mat3(gbufferModelViewInverse);
    vec3 origin = cameraPosition + gbufferModelViewInverse[3].xyz;
    AuramWeatherSample weather = auramSampleWeather(origin.xz, false);
    float storm = smoothstep(0.12, 0.65, weather.field.w);
    float strength = length(weather.field.xy);
    if (storm <= 0.0 || strength <= 0.01) return color;

    vec4 viewRay = auramWeatherViewRay(uv);
    vec3 ray = viewToWorld * viewRay.xyz;
    float end = viewRay.w < 0.0 ? 15.0 : min(viewRay.w, 15.0);
    if (end <= 0.35) return color;

    // Traverse the same world-space cells from any angle. Move their origin with the integrated wind.
    vec3 point = origin - vec3(auramSandDrift.x, 0.0, auramSandDrift.y);
    vec3 grid = point / auramSandCell;
    vec3 cell = floor(grid);
    vec3 stepAxis = mix(vec3(-1.0), vec3(1.0), step(vec3(0.0), ray));
    vec3 stride = auramSandCell / max(abs(ray), vec3(1e-5));
    vec3 edge = mix(fract(grid), 1.0 - fract(grid), step(vec3(0.0), ray)) * stride;
    vec3 flow = normalize(vec3(weather.field.x, -0.08 * strength, weather.field.y));
    float opacity = 0.0;

    for (int i = 0; i < 45; i++) {
        vec3 key = vec3(mod(cell.x, auramSandRepeat), cell.y, mod(cell.z, auramSandRepeat));
        vec2 seed = key.xz + key.y * vec2(13.13, 41.37);
        float pick = auramRainHash(seed);
        if (pick < storm * 0.85) {
            vec3 jitter = vec3(auramRainHash(seed + 11.5), auramRainHash(seed + 31.7), auramRainHash(seed - 17.1));
            vec3 center = (cell + 0.24 + 0.52 * jitter) * auramSandCell;
            vec3 delta = center - point;
            // The rain envelope is compressed into short, soft grains along the wind.
            vec3 stretchedRay = ray - 0.64 * dot(ray, flow) * flow;
            vec3 stretchedDelta = delta - 0.64 * dot(delta, flow) * flow;
            float along = dot(stretchedDelta, stretchedRay) / dot(stretchedRay, stretchedRay);
            if (along > 0.35 && along < end) {
                vec3 miss = delta - ray * along;
                vec3 crosswind = miss - dot(miss, flow) * flow;
                float pixelSize = along * max(texelSize.x, texelSize.y);
                float radius = mix(0.012, 0.030, jitter.y) + min(0.015, pixelSize * 0.55);
                float alongFlow = dot(miss, flow) / (radius * 2.45);
                float profile = max(0.0, 1.0 - dot(crosswind, crosswind) / (radius * radius));
                float grain = profile * profile * auramStreakEnvelope(alongFlow);
                if (grain > 0.0 && auramRainRoofClearance(origin + ray * along) > -0.1) {
                    float fade = smoothstep(0.35, 1.0, along) * (1.0 - smoothstep(7.0, 15.0, along))
                               * smoothstep(0.0, 0.20, end - along);
                    opacity += (1.0 - opacity) * grain * fade * mix(0.40, 0.72, storm);
                }
            }
        }
        int axis = edge.x <= edge.y && edge.x <= edge.z ? 0 : edge.y <= edge.z ? 1 : 2;
        if (edge[axis] >= end || opacity > 0.97) break;
        edge[axis] += stride[axis];
        cell[axis] += stepAxis[axis];
    }

    float day = smoothstep(-0.05, 0.23, sunElevation);
    float sky = clamp(float(eyeBrightnessSmooth.y) / 240.0, 0.0, 1.0);
    vec3 sand = vec3(0.38, 0.245, 0.125) * (day * sky * sky);
    opacity *= (1.0 - blindness) * (1.0 - 0.80 * darknessFactor);
    return mix(color, sand, opacity);
}
