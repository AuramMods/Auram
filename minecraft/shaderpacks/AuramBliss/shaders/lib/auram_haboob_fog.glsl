float auramHaboobRange(float surfaceDistance) {
    if (!auramWeatherActive || auramWeatherDry) return 0.0;
    return surfaceDistance < 0.0 ? 768.0 : min(surfaceDistance, 768.0);
}

// Extinction per block and exposure of the billows to overhead light.
vec2 auramHaboobSample(vec3 position) {
    float height = position.y - 48.0;
    if (height <= 0.0 || height >= 168.0) return vec2(0.0);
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
    float detail = densityAtPosFog(vec3(billow.x * 1.45, height * 1.18 + time * 0.79, billow.y * 1.45));
    float crest = 56.0 + 112.0 * broad;
    float crestHeight = height / crest;
    float depth = smoothstep(0.0, 10.0, height) * (1.0 - smoothstep(0.54, 1.0, crestHeight));
    float rolls = smoothstep(0.15, 0.83, mix(broad, detail, 0.30));
    float density = mix(0.042, 0.22, rolls) * storm * depth * smoothstep(-1.0, 1.0, clearance);
    float exposure = mix(0.16, 1.0, smoothstep(0.20, 0.88, crestHeight));
    exposure *= mix(0.72, 1.0, smoothstep(0.25, 0.75, detail));
    return vec2(density, exposure);
}

vec3 auramHaboobLight(float sunHeight, float exposure, float fluxFog) {
    float daylight = smoothstep(-0.16, 0.18, sunHeight);
    // Diffuse skylight reaches the body of the bank, with more light on its exposed crests.
    float reflected = mix(0.052, 0.92, daylight) * mix(0.66, 1.23, exposure);
    vec3 sandColor = mix(vec3(0.94, 0.80, 0.61), vec3(1.0, 0.79, 0.55), daylight);
    vec3 light = reflected * sandColor;
    #ifdef AURAM_FLUX_BACKEND
        light = auramTintFluxLight(light, 0.55 * fluxFog);
    #endif
    return light;
}

// Used for pixels whose surface was missed by the low-resolution fog pass.
vec4 auramTraceHaboob(vec3 origin, vec4 ray, float sunHeight, float dither) {
    float rayEnd = auramHaboobRange(ray.w);
    if (rayEnd <= 0.0) return vec4(0.0, 0.0, 0.0, 1.0);

    const int steps = 32;
    float stepLength = rayEnd / float(steps);
    float transmission = 1.0;
    vec3 scattering = vec3(0.0);
    for (int i = 0; i < steps && transmission > 1e-5; i++) {
        vec3 position = origin + ray.xyz * ((float(i) + dither) * stepLength);
        vec2 dust = auramHaboobSample(position);
        if (dust.x <= 0.0) continue;
        float stepTransmission = exp(-dust.x * stepLength);
        float fluxFog = 0.0;
        #ifdef AURAM_FLUX_BACKEND
            fluxFog = auramFluxFogStrength(auramSampleFlux(position.xz));
        #endif
        scattering += auramHaboobLight(sunHeight, dust.y, fluxFog) * ((1.0 - stepTransmission) * transmission);
        transmission *= stepTransmission;
    }
    return vec4(scattering, transmission);
}
