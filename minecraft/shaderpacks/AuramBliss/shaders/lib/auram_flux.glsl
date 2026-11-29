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
uniform bool auramFluxOverworld;
uniform float auramFluxTime;
uniform float auramFluxSunAltitude;

float auramSampleFlux(vec2 worldPosition) {
    if (!auramFluxActive) return 0.0;
    vec2 chunk = worldPosition / 16.0;
    float edge = auramWeatherEdge(chunk, 6.0);
    if (edge <= 0.0) return 0.0;
    vec2 uv = (chunk - auramWeatherGrid.xy) / auramWeatherGrid.z;
    return texture2DLod(auramFlux, uv, 0.0).r * edge;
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
const vec3 auramFluxMistColor = vec3(0.086, 0.010, 0.132);

void auramCompositeFluxMist(float strength, float stepLength, inout vec3 color, inout float transmission) {
    float opacity = 1.0 - exp(-0.007 * strength * stepLength);
    color += auramFluxMistColor * (opacity * transmission);
    transmission *= 1.0 - opacity;
}
#endif
#endif
