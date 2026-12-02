const vec3 twilightMoonTint = vec3(0.57, 0.81, 1.0);

vec3 twilightMoonDirection(vec3 lightDirection) {
    return normalize(vec3(lightDirection.x, max(lightDirection.y, 0.075), lightDirection.z));
}

vec3 twilightSkyRadiance(vec3 direction, vec3 moonDirection) {
    const vec3 zenith = vec3(TWILIGHT_ZENITH_R, TWILIGHT_ZENITH_G, TWILIGHT_ZENITH_B);
    const vec3 horizon = vec3(TWILIGHT_HORIZON_R, TWILIGHT_HORIZON_G, TWILIGHT_HORIZON_B);
    float horizonGlow = exp(-5.0 * abs(direction.y));
    float moonGlow = exp(72.0 * (dot(direction, moonDirection) - 1.0));
    float belowHorizon = mix(0.32, 1.0, smoothstep(-0.48, 0.06, direction.y));
    vec3 sky = mix(zenith, horizon, horizonGlow);
    sky += twilightMoonTint * (0.042 * moonGlow * TWILIGHT_MOON_GLOW);
    return sky * (belowHorizon * TWILIGHT_SKY_BRIGHTNESS);
}

float twilightMoonDisk(vec3 direction, vec3 moonDirection) {
    return smoothstep(0.99972, 0.99980, dot(direction, moonDirection));
}
