#ifndef AURAM_BLISS_OPTICS_PORTAL_SAMPLING
#define AURAM_BLISS_OPTICS_PORTAL_SAMPLING

#include "/lib/optics_portal_volume.glsl"

#ifdef AURAM_OPTICS_PORTALS
vec4 opticsImagePolicy(int owner) {
    return textureSize(opticsPortalContexts, 0).x >= 46
        ? texelFetch(opticsPortalContexts, ivec2(43, owner), 0) : vec4(0.0, 0.0, 1.0, 0.0);
}

mat3 opticsSampleTransform(int column, int owner) {
    return mat3(texelFetch(opticsPortalContexts, ivec2(column, owner), 0).xyz,
                texelFetch(opticsPortalContexts, ivec2(column + 1, owner), 0).xyz,
                texelFetch(opticsPortalContexts, ivec2(column + 2, owner), 0).xyz);
}

ivec2 opticsWarpPixel(ivec2 pixel, int owner, float displayTime) {
    if (textureSize(opticsPortalContexts, 0).x < 48) return pixel;
    vec3 warp = texelFetch(opticsPortalContexts, ivec2(47, owner), 0).xyz;
    float amplitude = warp.x + warp.y * texelFetch(opticsPortalContexts, ivec2(26, owner), 0).y;
    if (amplitude <= 0.0) return pixel;
    float phase = displayTime * warp.z * 6.2831853;
    vec2 p = vec2(pixel) * 0.06;
    vec2 offset = 0.5 * amplitude * vec2(sin(p.y + phase) + sin(p.y * 0.39 - phase),
                                         cos(p.x - phase) + cos(p.x * 0.41 + phase));
    ivec2 displaced = pixel + ivec2(round(offset));
    return opticsPortalViewAt(displaced) == owner ? displaced : pixel;
}

// Older contexts leave the lattice owner at zero; their own opening defines the grid.
int opticsGridOwner(int owner) {
    int lattice = int(texelFetch(opticsPortalContexts, ivec2(45, owner), 0).y);
    return lattice > 0 ? lattice : owner;
}

// The two matrices parameterize the exact plane at this pixel. Hull faces may lie inside the bounding box.
bool opticsGridFrame(ivec2 pixel, int owner, out vec2 uv, out mat3 fromUv, out uint face) {
    owner = opticsGridOwner(owner);
    face = 0u;
#ifdef AURAM_OPTICS_VOLUME_GRID
    vec3 size = texelFetch(opticsPortalContexts, ivec2(74, owner), 0).xyz;
    if (size.x > 0.0) {
        vec3 p = opticsVolumePoint(owner, pixel);
        int axis = opticsVolumeAxis(p);
        face = opticsVolumeFace(p, axis);
        uv = opticsFaceUV(p, axis, size);
        mat4 proj = opticsVolumeMatrix(owner, 62);
        vec3 origin = opticsFacePoint(p, axis, size, vec2(0.0));
        fromUv = mat3((proj * vec4(opticsFacePoint(p, axis, size, vec2(1,0)) - origin, 0)).xyw,
                      (proj * vec4(opticsFacePoint(p, axis, size, vec2(0,1)) - origin, 0)).xyw,
                      (proj * vec4(origin, 1)).xyw);
        return true;
    }
#endif
    vec3 h = opticsSampleTransform(40, owner) * vec3(vec2(pixel) + 0.5, 1.0);
    if (h.z <= 0.0) return false;
    uv = h.xy / h.z;
    fromUv = opticsSampleTransform(37, owner);
    return true;
}

bool opticsGridTap(ivec2 tap, int owner, uint face, vec2 cell, vec2 grid) {
    if (opticsPortalViewAt(tap) != owner) return false;
    owner = opticsGridOwner(owner);
#ifdef AURAM_OPTICS_VOLUME_GRID
    if (face != 0u) {
        vec3 p = opticsVolumePoint(owner, tap);
        int axis = opticsVolumeAxis(p);
        vec3 size = texelFetch(opticsPortalContexts, ivec2(74, owner), 0).xyz;
        return opticsVolumeFace(p, axis) == face && all(equal(floor(opticsFaceUV(p, axis, size) * grid), cell));
    }
#endif
    vec3 check = opticsSampleTransform(40, owner) * vec3(vec2(tap) + 0.5, 1.0);
    return check.z > 0.0 && all(equal(floor(check.xy / check.z * grid), cell));
}

ivec2 opticsCellPixel(vec3 point, int owner) {
    vec2 pixel = point.xy / point.z;
#ifdef TAA
    // The exact mask jitters with Bliss. Explicit-grid geometry is sampled on an unjittered lattice.
    if (texelFetch(opticsPortalContexts, ivec2(45, owner), 0).w > 0.5) pixel -= 0.5 * TAA_Offset;
#endif
    return ivec2(floor(pixel));
}

// Each representative must also choose itself in the lighting pass.
// Subpixel cells, cutouts and foreground intersections retain the original sample.
ivec2 opticsLightSample(ivec2 pixel, int owner, vec4 policy) {
    ivec2 representative;
    if (policy.x > 0.0) {
        vec2 uv;
        mat3 fromUv;
        uint face;
        if (!opticsGridFrame(pixel, owner, uv, fromUv, face)) return pixel;
        vec2 cell = floor(uv * policy.xy);
        vec3 point = fromUv * vec3((cell + 0.5) / policy.xy, 1.0);
        if (point.z <= 0.0) return pixel;
        representative = opticsCellPixel(point, owner);
        return opticsGridTap(representative, owner, face, cell, policy.xy) ? representative : pixel;
    } else if (policy.z > 0.0 && policy.z < 1.0) {
        vec4 crop = texelFetch(opticsPortalContexts, ivec2(44, owner), 0);
        vec2 cells = ceil(crop.zw * policy.z);
        vec2 cell = floor((vec2(pixel) + 0.5 - crop.xy) * cells / crop.zw);
        representative = ivec2(crop.xy + floor((cell + 0.5) * crop.zw / cells));
    } else return pixel;
    return opticsPortalViewAt(representative) == owner ? representative : pixel;
}
#endif
#endif
