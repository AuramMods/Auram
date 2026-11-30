#ifndef AURAM_RADIATION_INCLUDED
#define AURAM_RADIATION_INCLUDED

#include "/lib/auram_flux.glsl"

#ifdef AURAM_FLUX_BACKEND
uniform bool auramRadiationActive;

float auramSampleRadiation(vec2 worldPosition) {
    if (!auramRadiationActive) return 0.0;
    vec2 chunk = worldPosition / 16.0;
    float edge = auramWeatherEdge(chunk, 6.0);
    if (edge <= 0.0) return 0.0;
    vec2 uv = (chunk - auramWeatherGrid.xy) / auramWeatherGrid.z;
    return texture2DLod(auramFlux, uv, 0.0).a * edge;
}

vec3 auramRadiationCloudGlow(vec3 position) {
    float intensity = auramSampleRadiation(position.xz);
    float day = smoothstep(-0.10, 0.12, auramFluxSunAltitude);
    return vec3(0.012, 0.085, 0.024) * intensity * mix(1.0, 0.55, day);
}

vec3 auramTintRadioactiveRain(vec3 light, float intensity) {
    float luma = dot(light, vec3(0.2126, 0.7152, 0.0722));
    vec3 green = vec3(0.58, 1.15, 0.70) * luma;
    return mix(light, green, 0.58 * smoothstep(0.0, 0.70, intensity));
}
#endif

#endif
