float auramHaboobRange(float surfaceDistance) {
    if (!auramWeatherActive || auramWeatherDry) return 0.0;
    return surfaceDistance < 0.0 ? 768.0 : min(surfaceDistance, 768.0);
}

float auramHaboobDensity(vec3 position) {
    float height = position.y - 52.0;
    if (height < 0.0 || height > 144.0) return 0.0;
    AuramWeatherSample weather = auramSampleWeather(position.xz, false);
    float storm = smoothstep(0.025, 0.64, weather.field.w);
    if (storm <= 0.0) return 0.0;

    // Wind leans the billows at altitude while the simulated pressure field moves the entire front.
    vec2 billow = position.xz - weather.field.xy * (height * 0.48);
    float time = auramWeatherTime;
    float broad = densityAtPosFog(vec3(billow.x * 0.46, height * 0.56 + time * 0.45, billow.y * 0.46));
    float detail = densityAtPosFog(vec3(billow.x * 1.45, height * 1.18 + time * 0.79, billow.y * 1.45));
    float crest = 52.0 + 88.0 * broad;
    float depth = smoothstep(0.0, 8.0, height) * (1.0 - smoothstep(crest * 0.54, crest, height));
    float rolls = smoothstep(0.15, 0.83, mix(broad, detail, 0.25));
    return storm * depth * mix(0.004, 0.028, rolls);
}

vec3 auramHaboobLight(float sunHeight, vec3 directLight, vec3 indirectLight) {
    float daylight = smoothstep(-0.12, 0.21, sunHeight);
    float illumination = dot(max(directLight * 0.38 + indirectLight, vec3(0.0)), vec3(0.2126, 0.7152, 0.0722));
    float reflected = mix(0.004, 0.20, daylight) + min(0.32, illumination) * (0.4 + 0.6 * daylight);
    return reflected * vec3(1.0, 0.71, 0.42);
}
