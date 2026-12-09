#ifndef AURAM_CUBE_HISTORY
#define AURAM_CUBE_HISTORY
#include "/lib/auram_cube_axes.glsl"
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

bool auramHistoryAvailable() {
    return auramCubeViewFace == 0 || auramCubeHistoryFace != 0;
}

vec3 auramPreviousPlayerPosition(vec3 playerPos, vec3 storageCameraDelta) {
    if (auramCubeViewFace == 0) return playerPos + storageCameraDelta;
    return previousFaceDirection(cubeFieldDirection(playerPos) + auramCubeCameraDelta);
}
#endif
