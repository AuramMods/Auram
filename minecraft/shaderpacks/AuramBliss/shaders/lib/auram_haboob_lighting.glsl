#ifndef AURAM_HABOOB_LIGHTING
#define AURAM_HABOOB_LIGHTING

#ifdef MARS_SHADER
    #include "/lib/rocky_planet.glsl"
#endif

vec3 auramHaboobSandColor() {
    #ifdef MARS_SHADER
        if (auramRockyPlanet == auramVenus) return vec3(1.0, 0.70, 0.29);
        if (auramRockyPlanet == auramMercury) return vec3(1.0, 0.31, 0.15);
        return vec3(1.0, 0.43, 0.23);
    #else
        return vec3(1.0, 0.69, 0.38);
    #endif
}

float auramHaboobDaylight(int dayTime) {
    // Atum follows the dimension clock. Dust stays lit under its overcast sky.
    float sunHeight = cos((float(dayTime) - 6000.0) * (6.28318530718 / 24000.0));
    return smoothstep(-0.29, 0.30, sunHeight);
}

float auramHaboobDisplayIntensity(float daylight, float exposure) {
    // Diffuse light keeps the shaded body of the billow visible throughout twilight and night.
    return mix(mix(0.105, 0.19, exposure), mix(0.39, 0.64, exposure), daylight);
}

vec2 auramHaboobColorGuide(float daylight, float exposure, float fluxFog, float weight) {
    float sand = auramHaboobDisplayIntensity(daylight, exposure) * weight;
    #ifdef AURAM_FLUX_BACKEND
        return vec2(sand, sand * (0.55 * fluxFog * auramFluxFogTintScale));
    #else
        return vec2(sand, 0.0);
    #endif
}

vec3 auramResolveHaboobColor(vec2 guide) {
    vec3 sand = auramHaboobSandColor() * guide.x;
    #ifdef AURAM_FLUX_BACKEND
        sand = auramTintFluxLight(sand, guide.y / max(guide.x, 1e-6));
    #endif
    return sand;
}

#endif
