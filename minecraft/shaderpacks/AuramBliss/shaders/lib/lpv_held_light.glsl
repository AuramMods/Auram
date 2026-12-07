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

uint blissHeldLightFaceMask(ivec3 voxel);

bool blissHeldLightConnected(ivec3 origin, ivec3 voxel, uint voxelMask) {
    ivec3 delta = voxel - origin;
    if (delta == ivec3(0)) return true;

    // Each subset of moved axes identifies a voxel in the splat. Check all
    // shortest face-connected paths so a diagonal splat cannot jump a wall.
    ivec3 axes = abs(delta);
    int target = axes.x | (axes.y << 1) | (axes.z << 2);
    uint reachable = 1u;
    uint faces[8];
    faces[0] = blissHeldLightFaceMask(origin);
    for (int subset = 1; subset <= target; subset++) {
        if ((subset & target) != subset) continue;
        ivec3 offset = delta * ((ivec3(subset) >> ivec3(0, 1, 2)) & 1);
        uint mask = subset == target ? voxelMask : blissHeldLightFaceMask(origin + offset);
        for (int axis = 0; axis < 3; axis++) {
            int bit = 1 << axis;
            if ((subset & bit) == 0) continue;
            int previous = subset ^ bit;
            if ((reachable & (1u << previous)) == 0u) continue;
            int face = 2 * axis + int(delta[axis] > 0);
            if (((faces[previous] >> face) & (mask >> (face ^ 1)) & 1u) == 0u) continue;
            reachable |= 1u << subset;
            faces[subset] = mask;
            break;
        }
    }
    return (reachable & (1u << target)) != 0u;
}

vec3 blissHeldLightEmission(ivec3 voxel, uint mask) {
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
        vec3 weight = 1.0 - abs(block + 0.5 - source.xyz);
        if (any(lessThanEqual(weight, vec3(0.0)))) continue;
        ivec3 origin = ivec3(floor(source.xyz)) + ivec3(LpvSize / 2u);
        if (!blissHeldLightConnected(origin, voxel, mask)) continue;
        // Each entry holds both 11-bit palette IDs exactly in one float.
        int hands = int(source.w);
        vec3 color = blissHeldItemEmission(hands & 2047) + blissHeldItemEmission(hands >> 11);
        emission += color * (weight.x * weight.y * weight.z);
    }
    return emission;
}
