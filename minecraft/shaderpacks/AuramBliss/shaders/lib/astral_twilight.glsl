#if defined AURAM_WEATHER_BACKEND && defined OVERWORLD_SHADER
uniform bool auramAstralDimension;

float astralTwilightWeight(float sunAltitude) {
    return smoothstep(-0.32, -0.10, sunAltitude) * (1.0 - smoothstep(0.12, 0.43, sunAltitude));
}

const vec3 astralLuminance = vec3(0.2126, 0.7152, 0.0722);

vec3 astralTwilightSky(vec3 sky, vec3 direction, vec3 sunDirection, float weight, float rain) {
    float horizon = 1.0 - smoothstep(0.0, 0.55, abs(direction.y));
    float glow = pow(max(dot(direction, sunDirection), 0.0), 6.0) * horizon;
    vec3 tint = mix(vec3(0.47, 0.57, 1.0), vec3(0.93, 0.68, 1.0), horizon);
    tint = mix(tint, vec3(1.16, 0.61, 0.89), glow);
    tint = mix(tint, vec3(0.80, 0.85, 1.0), rain);
    vec3 graded = tint * (dot(sky, astralLuminance) / dot(tint, astralLuminance));
    return mix(sky, graded * mix(0.94, 0.82, glow), weight);
}

vec3 astralTwilightSun(vec3 sunlight, float weight) {
    return mix(sunlight, vec3(0.94, 0.94, 1.0) * dot(sunlight, astralLuminance), weight);
}
#endif
