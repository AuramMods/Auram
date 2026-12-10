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

// Return local up in the frame used by the surface normals.
vec3 auramSurfaceUp(vec3 cameraRelative) {
    if (auramCubeViewFace == 0) return vec3(0, 1, 0);
    vec3 point = vec3(auramCubeCameraCell) + (auramCubeCameraFraction + cubeFieldDirection(cameraRelative));
    vec3 a = abs(point);
    vec3 up;
    if (a.y >= a.x && a.y >= a.z) up = vec3(0, sign(point.y), 0);
    else if (a.x >= a.z) up = vec3(sign(point.x), 0, 0);
    else up = vec3(0, 0, sign(point.z));
    return up * mat3(cubeFieldDirection(vec3(1, 0, 0)), cubeFieldDirection(vec3(0, 1, 0)),
                     cubeFieldDirection(vec3(0, 0, 1)));
}

#endif
