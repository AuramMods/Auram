#ifndef AURAM_BLISS_OPTICS_PORTAL_VOLUME
#define AURAM_BLISS_OPTICS_PORTAL_VOLUME
#ifdef AURAM_OPTICS_VOLUME_GRID
mat4 opticsVolumeMatrix(int view, int col) {
    return mat4(texelFetch(opticsPortalContexts, ivec2(col, view), 0),
                texelFetch(opticsPortalContexts, ivec2(col+1, view), 0),
                texelFetch(opticsPortalContexts, ivec2(col+2, view), 0),
                texelFetch(opticsPortalContexts, ivec2(col+3, view), 0));
}

vec3 opticsVolumePoint(int view, ivec2 pixel) {
    float z = texelFetch(opticsPortalEntryDepth, pixel, 0).r;
    vec4 local = opticsVolumeMatrix(view, 66) * vec4(vec2(pixel) + 0.5, z, 1.0);
    return local.xyz / local.w;
}

// All exposed voxel faces lie on integer planes relative to the hull origin.
// A face ID includes its plane so distinct ledges with the same normal cannot exchange taps.
int opticsVolumeAxis(vec3 p) {
    vec3 d = abs(p - round(p));
    return d.x < d.y && d.x < d.z ? 0 : d.y < d.z ? 1 : 2;
}
uint opticsVolumeFace(vec3 p, int axis) {
    return uint(1 + axis * 33 + int(clamp(round(p[axis]), 0.0, 32.0)));
}
vec2 opticsFaceUV(vec3 p, int axis, vec3 size) {
    vec3 n = p / size;
    return axis == 0 ? n.zy : axis == 1 ? n.xz : n.xy;
}
vec3 opticsFacePoint(vec3 p, int axis, vec3 size, vec2 uv) {
    if (axis == 0) p.zy = uv * size.zy;
    else if (axis == 1) p.xz = uv * size.xz;
    else p.xy = uv * size.xy;
    p[axis] = round(p[axis]);
    return p;
}
#endif
#endif
