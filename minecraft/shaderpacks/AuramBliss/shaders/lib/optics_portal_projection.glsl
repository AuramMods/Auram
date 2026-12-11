#ifndef AURAM_BLISS_OPTICS_PROJECTION
#define AURAM_BLISS_OPTICS_PROJECTION
#include "/lib/optics_portal_style.glsl"
// Composite stage after owner resolution and capture lookup. Each invocation describes one displayed surface.
struct OpticsProjection {
    OpticsPortalPath path;   // live path that owns the surface being processed
    uvec4 deepestKey;        // captured descendant identity survives a held parent
    int hitKind;
    float hitBlocks;         // unfolded distance from the virtual eye, in this path's destination units
    float entryBlocks;       // unfolded distance from the eye to the surface, in the same units
    float entryDepth;        // root entrance device depth at the current pixel
    vec3 entryNormal;        // camera/view-space surface normal
    vec2 uv;                 // entrance coordinates on the winning plane or volume face; (-1,-1) when unavailable
    float density;
    int captureMode;         // 0 direct, 1 fresh, 2 held surface, 3 held depth
    float age;
    vec2 clocks;             // seconds since renderer creation: display, capture
};

#ifdef AURAM_OPTICS_PORTALS
OpticsProjection opticsProjectionAt(int view, ivec2 pixel, uvec4 key, int kind, float hit, float first,
                                   float entryDepth, vec3 volumeNormal) {
    OpticsPortalPath path = opticsDescribeView(view);
    int columns = textureSize(opticsPortalContexts, 0).x;
    vec3 n = mat3(gbufferModelView) * texelFetch(opticsPortalContexts, ivec2(11, view), 0).xyz;
    if (dot(n,n) < 0.000001) n = volumeNormal;
    if (dot(n,n) > 0.000001) n = normalize(n);
    vec3 coord = columns >= 46 ? opticsSampleTransform(40, view) * vec3(vec2(pixel) + 0.5, 1.0) : vec3(0.0);
#ifdef AURAM_OPTICS_VOLUME_GRID
    vec3 volumeSize = texelFetch(opticsPortalContexts, ivec2(74, view), 0).xyz;
    if (volumeSize.x > 0.0) {
        vec3 p = opticsVolumePoint(view, pixel);
        coord = vec3(opticsFaceUV(p, opticsVolumeAxis(p), volumeSize), 1.0);
    }
#endif
    float scale = texelFetch(opticsPortalContexts, ivec2(3, view), 0).y;
    vec4 info = columns >= 37 ? texelFetch(opticsPortalContexts, ivec2(27, view), 0) : vec4(0.0);
    vec2 clocks = columns >= 62 ? texelFetch(opticsPortalContexts, ivec2(61, view), 0).xy : vec2(0.0);
    return OpticsProjection(path, key, kind, max(0.0, hit) * scale, first * scale, entryDepth, n,
        coord.z > 0.0 ? coord.xy / coord.z : vec2(-1.0), opticsImagePolicy(view).z, int(info.x), info.w, clocks);
}

// Called with scene-linear radiance after history and before the surface coating.
// Pack authors can define OPTICS_PROJECTION_SAMPLE before this include.
#ifndef OPTICS_PROJECTION_SAMPLE
vec3 opticsPackProjection(vec3 radiance, OpticsProjection p) {
    if (all(equal(opticsEffectKey(p.path.owner), uvec4(39593u, 38378u, 42725u, 35924u)))) { // auram:hit_kind
        vec3 display = p.hitKind == OPTICS_LOD ? vec3(0.0, 0.3, 1.0)
                     : p.hitKind == OPTICS_NEAR ? vec3(0.05, 1.0, 0.1)
                     : p.hitKind == OPTICS_SKY ? vec3(0.75, 0.1, 0.75) : vec3(0.0);
        return mix(radiance, display, opticsEffectParameters(p.path.owner).w);
    }
    return radiance;
}
#define OPTICS_PROJECTION_SAMPLE opticsPackProjection
#define OPTICS_BUILTIN_PROJECTION_SAMPLE
#endif
#endif
#endif
