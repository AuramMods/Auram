float moonSunVisibility(float elevation) {
    return smoothstep(0.0, 0.0047, elevation);
}

vec3 moonSky(vec3 direction, vec3 sunDirection, float starField) {
    float diskRadius = length(direction - sunDirection);
    float disk = (1.0 - smoothstep(0.0042, 0.0052, diskRadius)) * step(0.0, direction.y);
    // With no atmosphere, sunlight doesn't wash out stars away from the disk.
    return vec3(mix(starField, 16.0, disk));
}
