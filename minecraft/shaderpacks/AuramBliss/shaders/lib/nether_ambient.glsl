uniform vec3 fogColor;

vec3 auramNetherAmbientColor() {
    // The Nether has no skylight. Use the biome-blended vanilla fog hue for its ambient light.
    const vec3 netherRed = vec3(1.0, 0.16, 0.095);
    vec3 biomeFog = clamp(fogColor, 0.0, 1.0);
    float peak = max(biomeFog.r, max(biomeFog.g, biomeFog.b));
    float low = min(biomeFog.r, min(biomeFog.g, biomeFog.b));
    vec3 biomeHue = biomeFog / max(peak, 1e-5);
    float biomeInfluence = smoothstep(0.01, 0.07, peak - low);
    return 0.27 * mix(netherRed, biomeHue * mix(vec3(1.0), biomeHue, 0.2), biomeInfluence);
}

vec3 auramNetherSkyColor() {
    return auramNetherAmbientColor() * 0.72;
}
