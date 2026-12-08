#ifndef AURAM_CUBE_FIELD
#define AURAM_CUBE_FIELD
uniform int auramCubeViewFace;
uniform ivec3 auramCubeCameraCell;
uniform ivec3 auramCubeCameraStep;
uniform vec3 auramCubeCameraFraction;

vec3 cubeFieldDirection(vec3 v) {
    if (auramCubeViewFace == 2) return vec3(v.y, -v.x, v.z);
    if (auramCubeViewFace == 3) return vec3(-v.x, -v.y, v.z);
    if (auramCubeViewFace == 4) return vec3(-v.y, v.x, v.z);
    if (auramCubeViewFace == 5) return vec3(v.x, -v.z, v.y);
    if (auramCubeViewFace == 6) return vec3(v.x, v.z, -v.y);
    return v;
}

uniform int auramCubeHistoryFace;
uniform vec3 auramCubeCameraDelta;

// Inverse of the previous storage face's axis rotation.
vec3 previousFaceDirection(vec3 v) {
    if (auramCubeHistoryFace == 2) return vec3(-v.y, v.x, v.z);
    if (auramCubeHistoryFace == 3) return vec3(-v.x, -v.y, v.z);
    if (auramCubeHistoryFace == 4) return vec3(v.y, -v.x, v.z);
    if (auramCubeHistoryFace == 5) return vec3(v.x, v.z, -v.y);
    if (auramCubeHistoryFace == 6) return vec3(v.x, -v.z, v.y);
    return v;
}

vec3 fieldRelativePosition(vec3 playerPos, vec3 camera) {
    return auramCubeViewFace == 0 ? playerPos + fract(camera)
        : cubeFieldDirection(playerPos) + auramCubeCameraFraction;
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
