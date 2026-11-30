const vec3 atumAtmosphereTint = vec3(ATUM_ATMOSPHERE_R, ATUM_ATMOSPHERE_G, ATUM_ATMOSPHERE_B);

vec3 tintAtumAtmosphere(vec3 color, vec3 tint) {
    const vec3 luminanceWeights = vec3(0.2126, 0.7152, 0.0722);
    vec3 tinted = tint * (dot(color, luminanceWeights) / max(dot(tint, luminanceWeights), 0.001));
    return mix(color, tinted, ATUM_ATMOSPHERE_STRENGTH);
}

vec3 tintAtumAtmosphere(vec3 color) {
    return tintAtumAtmosphere(color, atumAtmosphereTint);
}

vec3 tintAtumSky(vec3 color, float elevation, float sunElevation) {
    float daylight = smoothstep(-0.08, 0.30, sunElevation);
    float upperSky = smoothstep(0.05, 0.58, elevation);
    vec3 horizonTint = atumAtmosphereTint * vec3(1.08, 1.0, 0.76);
    const vec3 dustyBlue = vec3(0.55, 0.75, 1.0);
    vec3 daytimeTint = mix(horizonTint, dustyBlue, 0.86 * upperSky);
    return tintAtumAtmosphere(color, mix(atumAtmosphereTint, daytimeTint, daylight));
}
