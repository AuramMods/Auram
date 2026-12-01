const float auramLpvEmitterMask = 0.8;
const float auramLpvEmissiveMask = 0.85;

vec3 auramLpvEmitterPosition(vec3 position) {
    // Sample the source voxel even where the mesh faces the next block.
    return floor(position) + 0.5;
}

bool auramLpvUseEmitterCell(float materialMask, vec3 position) {
    if (abs(materialMask - auramLpvEmitterMask) < 0.01) return true;
    if (abs(materialMask - auramLpvEmissiveMask) >= 0.01) return false;

    // An unregistered light can use its own cell on inset geometry. Keep the
    // outward offset on cube faces so they still pick up surrounding light.
    return all(lessThan(abs(fract(position) - 0.5), vec3(0.46)));
}
