#ifndef AURAM_CUBE_FIELD
#define AURAM_CUBE_FIELD
#include "/lib/auram_cube_history.glsl"
uniform ivec3 auramCubeCameraStep;

vec3 fieldRelativePosition(vec3 playerPos, vec3 camera) {
    return auramCubeViewFace == 0 ? playerPos + fract(camera)
        : cubeFieldDirection(playerPos) + auramCubeCameraFraction;
}

vec3 viewFromFieldRelativePosition(vec3 fieldPosition, vec3 camera) {
    if (auramCubeViewFace == 0) return fieldPosition - fract(camera);
    mat3 viewToCube = mat3(cubeFieldDirection(vec3(1, 0, 0)), cubeFieldDirection(vec3(0, 1, 0)),
                           cubeFieldDirection(vec3(0, 0, 1)));
    return (fieldPosition - auramCubeCameraFraction) * viewToCube;
}

ivec3 fieldMovement(vec3 camera, vec3 previous) {
    return auramCubeViewFace == 0 ? ivec3(floor(camera) - floor(previous)) : auramCubeCameraStep;
}

// Each axis contributes its negative and positive transmission bits.
uint fieldMask(uint mask, ivec3 relativeCell) {
    if (auramCubeViewFace == 0 || mask == 0u || (mask & 63u) == 63u) return mask;
    ivec3 cell = auramCubeCameraCell + relativeCell;
    ivec3 a = abs(cell);
    uint x = mask & 3u, y = (mask >> 2u) & 3u, z = (mask >> 4u) & 3u;
    uint rx = ((x & 1u) << 1u) | (x >> 1u);
    uint ry = ((y & 1u) << 1u) | (y >> 1u);
    uint rz = ((z & 1u) << 1u) | (z >> 1u);
    if (a.y >= a.x && a.y >= a.z) return cell.y >= 0 ? mask : rx | (ry << 2u) | (z << 4u);
    if (a.x >= a.z) return cell.x >= 0 ? y | (rx << 2u) | (z << 4u) : ry | (x << 2u) | (z << 4u);
    return cell.z >= 0 ? x | (rz << 2u) | (y << 4u) : x | (z << 2u) | (ry << 4u);
}
#endif
