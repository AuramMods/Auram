float moonSunVisibility(float elevation) {
    return smoothstep(0.0, 0.0047, elevation);
}

vec3 moonSky(vec3 direction, vec3 sunDirection, float starField) {
    float diskRadius = length(direction - sunDirection);
    float disk = (1.0 - smoothstep(0.0042, 0.0052, diskRadius)) * step(0.0, direction.y);
    float starLight = 5.0 * max(starField - exp(-20.0), 0.0);
    starLight *= 1.0 - moonSunVisibility(sunDirection.y);
    return vec3(16.0 * disk + starLight);
}
