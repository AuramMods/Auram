uniform vec4 blissHeldLightMin;
uniform vec4 blissHeldLightMax;
uniform vec4 blissHeldLight0;
uniform vec4 blissHeldLight1;
uniform vec4 blissHeldLight2;
uniform vec4 blissHeldLight3;
uniform vec4 blissHeldLight4;
uniform vec4 blissHeldLight5;
uniform vec4 blissHeldLight6;
uniform vec4 blissHeldLight7;

vec3 blissHeldItemEmission(int id) {
    if (id == 0) return vec3(0.0);
    #ifdef BLISS_RASTER_LPV
        vec4 material = blissUnpackMaterial(texelFetch(light_data_sampler, ivec2(id, 0), 0).r);
    #else
        vec4 material = unpackUnorm4x8(imageLoad(imgBlockData, id).r);
    #endif
    if (material.a == 0.0) return vec3(0.0);
    vec3 hsv = RgbToHsv(srgbToLinear(material.rgb));
    hsv.z = 0.5 * (exp2(material.a * 255.0) - 1.0);
    return HsvToRgb(hsv);
}

vec3 blissHeldLightEmission(ivec3 voxel) {
    int count = int(blissHeldLightMin.w);
    if (count == 0) return vec3(0.0);
    vec3 block = vec3(voxel - ivec3(LpvSize / 2u));
    if (any(lessThan(block, blissHeldLightMin.xyz)) || any(greaterThan(block, blissHeldLightMax.xyz))) {
        return vec3(0.0);
    }
    vec4 sources[8] = vec4[8](blissHeldLight0, blissHeldLight1, blissHeldLight2, blissHeldLight3,
                              blissHeldLight4, blissHeldLight5, blissHeldLight6, blissHeldLight7);
    vec3 emission = vec3(0.0);
    for (int index = 0; index < count; index++) {
        vec4 source = sources[index];
        if (source.xyz != block) continue;
        // Each entry holds both 11-bit palette IDs exactly in one float.
        int hands = int(source.w);
        emission += blissHeldItemEmission(hands & 2047) + blissHeldItemEmission(hands >> 11);
    }
    return emission;
}
