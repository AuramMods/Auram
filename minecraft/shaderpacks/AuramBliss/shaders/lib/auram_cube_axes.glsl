#ifndef AURAM_CUBE_AXES
#define AURAM_CUBE_AXES
#ifndef AURAM_VOXY_WATER
uniform int auramCubeViewFace;
uniform ivec3 auramCubeCameraCell;
uniform vec3 auramCubeCameraFraction;

#endif

vec3 cubeFieldDirection(vec3 v) {
    if (auramCubeViewFace == 2) return vec3(v.y, -v.x, v.z);
    if (auramCubeViewFace == 3) return vec3(-v.x, -v.y, v.z);
    if (auramCubeViewFace == 4) return vec3(-v.y, v.x, v.z);
    if (auramCubeViewFace == 5) return vec3(v.x, -v.z, v.y);
    if (auramCubeViewFace == 6) return vec3(v.x, v.z, -v.y);
    return v;
}

#endif
