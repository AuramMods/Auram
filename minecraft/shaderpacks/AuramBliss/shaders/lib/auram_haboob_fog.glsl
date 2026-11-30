#include "/lib/auram_haboob_lighting.glsl"

const float auramHaboobBase = 48.0;
const float auramHaboobHeight = 168.0;
const float auramHaboobStepSize = 24.0;

vec2 auramHaboobInterval(vec3 origin, vec3 direction, float surfaceDistance) {
    if (!auramWeatherActive || auramWeatherDry) return vec2(0.0);
    float end = surfaceDistance < 0.0 ? 768.0 : min(surfaceDistance, 768.0);
    vec2 heights = vec2(auramHaboobBase, auramHaboobBase + auramHaboobHeight);
    if (abs(direction.y) < 1e-6) {
        return origin.y > heights.x && origin.y < heights.y ? vec2(0.0, end) : vec2(0.0);
    }
    vec2 crossings = (heights - origin.y) / direction.y;
    float entry = max(0.0, min(crossings.x, crossings.y));
    float exit = min(end, max(crossings.x, crossings.y));
    return exit > entry ? vec2(entry, exit) : vec2(0.0);
}

// Extinction per block and exposure of the billows to overhead light.
vec2 auramHaboobSample(vec3 position, float distanceAlongRay) {
    float height = position.y - auramHaboobBase;
    AuramWeatherSample weather = auramSampleWeather(position.xz, false);
    float storm = smoothstep(0.035, 0.54, weather.field.w);
    if (storm <= 0.0) return vec2(0.0);

    // Use the actual sky-blocking surface around the viewer. Dark skies can still carry dust.
    float clearance = auramRainRoofClearance(position);
    if (clearance <= -1.0) return vec2(0.0);

    // Wind leans the billows at altitude while the simulated pressure field moves the entire front.
    vec2 billow = position.xz - weather.field.xy * (height * 0.48);
    float time = auramWeatherTime;
    float broad = densityAtPosFog(vec3(billow.x * 0.46, height * 0.56 + time * 0.45, billow.y * 0.46));
    float detailWeight = 1.0 - smoothstep(64.0, 280.0, distanceAlongRay);
    float detail = broad;
    if (detailWeight > 0.0) {
        float fine = densityAtPosFog(vec3(billow.x * 1.45, height * 1.18 + time * 0.79, billow.y * 1.45));
        detail = mix(broad, fine, detailWeight);
    }
    float crest = 56.0 + 112.0 * broad;
    float crestHeight = height / crest;
    float depth = smoothstep(0.0, 10.0, height) * (1.0 - smoothstep(0.54, 1.0, crestHeight));
    float rolls = smoothstep(0.15, 0.83, mix(broad, detail, 0.30));
    float density = mix(0.042, 0.22, rolls) * storm * depth * smoothstep(-1.0, 1.0, clearance);
    float exposure = mix(0.16, 1.0, smoothstep(0.20, 0.88, crestHeight));
    exposure *= mix(0.72, 1.0, smoothstep(0.25, 0.75, detail));
    return vec2(density, exposure);
}

float auramHaboobSampleDistance(vec2 interval, float cellStart) {
    return 0.5 * (max(interval.x, cellStart) + min(interval.y, cellStart + auramHaboobStepSize));
}

// Share the same midpoint even when the atmosphere march splits a dust cell.
vec2 auramHaboobOptics(vec3 origin, vec3 direction, vec2 interval, float start, float end) {
    float first = max(start, interval.x);
    float last = min(end, interval.y);
    if (last <= first) return vec2(0.0);
    vec2 optics = vec2(0.0);
    for (float cellStart = floor(first / auramHaboobStepSize) * auramHaboobStepSize;
            cellStart < last; cellStart += auramHaboobStepSize) {
        float distanceAlongRay = auramHaboobSampleDistance(interval, cellStart);
        vec2 dust = auramHaboobSample(origin + direction * distanceAlongRay, distanceAlongRay);
        float depth = dust.x * (min(last, cellStart + auramHaboobStepSize) - max(first, cellStart));
        optics += vec2(depth, depth * dust.y);
    }
    return vec2(optics.x, optics.y / max(optics.x, 1e-6));
}

vec3 auramHaboobLight(float daylight, float exposure, float fluxFog) {
    // Diffuse skylight reaches the body of the bank, with more light on its exposed crests.
    vec3 night = vec3(0.94, 0.80, 0.61) * mix(0.03432, 0.06396, exposure);
    vec3 day = auramHaboobSandColor * mix(2.75, 4.20, exposure);
    vec3 light = mix(night, day, daylight);
    #ifdef AURAM_FLUX_BACKEND
        light = auramTintFluxLight(light, 0.55 * fluxFog * auramFluxFogTintScale);
    #endif
    return light;
}

// Used for pixels whose surface was missed by the low-resolution fog pass.
vec4 auramTraceHaboob(vec3 origin, vec4 ray, float daylight) {
    vec2 interval = auramHaboobInterval(origin, ray.xyz, ray.w);
    if (interval.y <= interval.x) return vec4(0.0, 0.0, 0.0, 1.0);

    float transmission = 1.0;
    vec3 scattering = vec3(0.0);
    for (float cellStart = floor(interval.x / auramHaboobStepSize) * auramHaboobStepSize;
            cellStart < interval.y && transmission > 1e-5; cellStart += auramHaboobStepSize) {
        float distanceAlongRay = auramHaboobSampleDistance(interval, cellStart);
        vec3 position = origin + ray.xyz * distanceAlongRay;
        vec2 dust = auramHaboobSample(position, distanceAlongRay);
        if (dust.x <= 0.0) continue;
        float stepLength = min(interval.y, cellStart + auramHaboobStepSize) - max(interval.x, cellStart);
        float stepTransmission = exp(-dust.x * stepLength);
        float fluxFog = 0.0;
        #ifdef AURAM_FLUX_BACKEND
            fluxFog = auramFluxFogStrength(auramSampleFlux(position.xz));
        #endif
        scattering += auramHaboobLight(daylight, dust.y, fluxFog) * ((1.0 - stepTransmission) * transmission);
        transmission *= stepTransmission;
    }
    return vec4(scattering, transmission);
}
