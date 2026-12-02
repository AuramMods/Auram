uniform vec3 fogColor;

vec3 auramNetherAmbientColor() {
    // The Nether has no skylight. Use the biome-blended vanilla fog hue for its ambient light.
    const vec3 netherRed = vec3(1.0, 0.16, 0.095);
    vec3 biomeFog = clamp(fogColor, 0.0, 1.0);
    float peak = max(biomeFog.r, max(biomeFog.g, biomeFog.b));
    float low = min(biomeFog.r, min(biomeFog.g, biomeFog.b));
    vec3 biomeHue = biomeFog / max(peak, 1e-5);
    float biomeInfluence = smoothstep(0.01, 0.07, peak - low);
    vec3 biomeTint = biomeHue * mix(vec3(1.0), biomeHue, 0.2);

    // Crystalline Chasm's red-magenta fog can overpower the sky when normalized.
    // Use the blended fog hue so the muted rose fades in at biome boundaries.
    float chasmTint = smoothstep(0.18, 0.40, biomeHue.b - biomeHue.g)
                    * smoothstep(0.06, 0.28, biomeHue.r - biomeHue.b)
                    * (1.0 - smoothstep(0.12, 0.25, biomeHue.g));
    biomeTint = mix(biomeTint, vec3(0.48, 0.22, 0.24), 0.78 * chasmTint);
    return 0.27 * mix(netherRed, biomeTint, biomeInfluence);
}

vec3 auramNetherSkyColor() {
    return auramNetherAmbientColor() * 0.72;
}
