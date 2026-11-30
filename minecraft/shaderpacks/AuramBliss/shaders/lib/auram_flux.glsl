#ifndef AURAM_FLUX_INCLUDED
#define AURAM_FLUX_INCLUDED

#if defined AURAM_LOCAL_WEATHER || defined AURAM_ATUM_WEATHER || defined AURAM_FLUX_BACKEND
uniform vec3 auramWeatherGrid;
uniform vec4 auramWeatherBounds;

float auramWeatherEdge(vec2 chunk, float featherWidth) {
    vec2 boundary = min(chunk - auramWeatherBounds.xy, auramWeatherBounds.zw - chunk);
    return smoothstep(0.0, featherWidth, min(boundary.x, boundary.y));
}
#endif

#ifdef AURAM_FLUX_BACKEND
uniform sampler2D auramFlux;
uniform bool auramFluxActive;
uniform bool auramFluxLocalField;
uniform bool auramFluxOverworld;
uniform float auramFluxTime;
uniform float auramFluxSunAltitude;

const float auramFluxFogTintScale = 0.5;

float auramFluxSource(vec3 source, vec2 fromCenter) {
    if (source.r <= 0.0) return 0.0;
    vec2 outside = sign(fromCenter) * max(abs(fromCenter) - 8.0, 0.0);
    float distanceFromChunk = length(outside);
    if (distanceFromChunk <= 0.0) return source.r;
    if (distanceFromChunk >= 8.0) return 0.0;

    vec2 wind = (source.gb * 255.0 - 128.0) / 127.0;
    float windSpeed = min(1.0, length(wind));
    float downwind = dot(outside, wind) / distanceFromChunk;
    float shelter = clamp(0.5 * (windSpeed - downwind), 0.0, 1.0);
    float reach = 8.0 * (1.0 - 0.45 * shelter);
    float fringe = 1.0 - smoothstep(0.0, reach, distanceFromChunk);
    // Advect the fringe's variation downwind without moving its interpreted source.
    float phase = dot(outside, wind) * 0.65 - auramFluxTime * 0.3141592654;
    float drift = 1.0 - (0.5 + 0.5 * sin(phase)) * (0.12 * windSpeed * (1.0 - fringe));
    return source.r * fringe * drift;
}

float auramSampleFlux(vec2 worldPosition) {
    if (!auramFluxActive) return 0.0;
    vec2 chunk = worldPosition / 16.0;
    float edge = auramWeatherEdge(chunk, 6.0);
    if (edge <= 0.0) return 0.0;
    vec2 local = chunk - auramWeatherGrid.xy;
    if (!auramFluxLocalField) {
        return texture2DLod(auramFlux, local / auramWeatherGrid.z, 0.0).r * edge;
    }

    // An eight-block fringe can only reach the four nearest chunk centers.
    ivec2 base = ivec2(floor(local - 0.5));
    ivec2 size = ivec2(int(auramWeatherGrid.z));
    float intensity = 0.0;
    for (int z = 0; z < 2; z++) {
        for (int x = 0; x < 2; x++) {
            ivec2 cell = base + ivec2(x, z);
            if (any(lessThan(cell, ivec2(0))) || any(greaterThanEqual(cell, size))) continue;
            vec3 source = texelFetch2D(auramFlux, cell, 0).rgb;
            intensity = max(intensity, auramFluxSource(source, (local - vec2(cell) - 0.5) * 16.0));
        }
    }
    return intensity * edge;
}

vec3 auramTintFluxLight(vec3 light, float amount) {
    float luma = dot(light, vec3(0.2126, 0.7152, 0.0722));
    return mix(light, luma * vec3(1.10, 0.39, 1.80), amount);
}

float auramFluxFogStrength(float flux) {
    return sqrt(smoothstep(0.010, 0.24, flux));
}

vec3 auramFluxCloudGlow(vec3 position, float flux) {
    if (flux <= 0.003) return vec3(0.0);
    #if defined NETHER_SHADER || defined END_SHADER || defined MIDNIGHT_SHADER || defined TWILIGHT_SHADER
        const float night = 1.0;
    #else
        float night = mix(auramFluxOverworld ? 0.0 : 0.18, 1.0,
            1.0 - smoothstep(-0.14, 0.015, auramFluxSunAltitude));
        if (night <= 0.0) return vec3(0.0);
    #endif
    float pulse = sin(dot(position, vec3(0.012, 0.022, -0.017)) + auramFluxTime * 0.17453293);
    float wave = sin(dot(position, vec3(0.021, -0.016, 0.006)) - auramFluxTime * 0.10471976);
    float shimmer = mix(0.46, 1.0, smoothstep(-0.90, 0.85, 0.65 * pulse + 0.35 * wave));
    float glow = flux * inversesqrt(max(flux, 0.05)) * smoothstep(0.003, 0.035, flux) * shimmer;
    return vec3(0.072, 0.008, 0.106) * (night * glow);
}

vec3 auramFluxCloudGlow(vec3 position) {
    if (auramFluxOverworld && auramFluxSunAltitude >= 0.015) return vec3(0.0);
    return auramFluxCloudGlow(position, auramSampleFlux(position.xz));
}

// Thin independent scattering keeps purple haze visible below existing cloud and smoke layers.
const vec3 auramFluxMistColor = vec3(0.086, 0.010, 0.132) * auramFluxFogTintScale;

void auramCompositeFluxMist(float strength, float stepLength, inout vec3 color, inout float transmission) {
    float opacity = 1.0 - exp(-0.007 * strength * stepLength);
    color += auramFluxMistColor * (opacity * transmission);
    transmission *= 1.0 - opacity;
}
#endif
#endif
