#ifndef AURAM_BLISS_OPTICS_PORTAL_STYLE
#define AURAM_BLISS_OPTICS_PORTAL_STYLE
#define OPTICS_PORTAL_STYLE_API 1

#include "/lib/optics_portal_view.glsl"

// Owner zero is the local scene. Owner indices are valid for this presentation only.
struct OpticsPortalPath {
    int owner;
    int parent;
    int entrance;
    int kind; // 0 home/unknown, 1 linked opening, 2 mirror, 3 block volume
    bool cycle;
    uvec4 key;
    float screenCoverage;
    float instability;
};

#ifdef AURAM_OPTICS_PORTALS
uvec4 opticsPathKey(int owner) {
    uvec4 high = uvec4(texelFetch(opticsPortalContexts, ivec2(5, owner), 0));
    uvec4 low = uvec4(texelFetch(opticsPortalContexts, ivec2(6, owner), 0));
    return uvec4(high.x | (high.y << 16u), high.z | (high.w << 16u),
             low.x | (low.y << 16u), low.z | (low.w << 16u));
}
#endif

OpticsPortalPath opticsDescribePortal(ivec2 pixel) {
    OpticsPortalPath path = OpticsPortalPath(0, 0, 0, 0, false, uvec4(0u), 0.0, 0.0);
#ifdef AURAM_OPTICS_PORTALS
    path.owner = opticsPortalViewAt(pixel);
    if (path.owner == 0) return path;
    path.cycle = opticsPortalCycle(path.owner);
    int columns = textureSize(opticsPortalContexts, 0).x;
    path.entrance = path.owner;
    if (columns >= 11) {
        path.parent = int(texelFetch(opticsPortalContexts, ivec2(10, path.owner), 0).z);
        int ancestor = path.parent;
        while (ancestor > 0 && ancestor < path.entrance) {
            path.entrance = ancestor;
            ancestor = int(texelFetch(opticsPortalContexts, ivec2(10, ancestor), 0).z);
        }
    }
    if (columns >= 7) {
        path.key = opticsPathKey(path.owner);
    }
    if (columns >= 27) {
        vec3 meta = texelFetch(opticsPortalContexts, ivec2(26, path.owner), 0).rgb;
        path.screenCoverage = meta.x;
        path.instability = meta.y;
        path.kind = int(meta.z);
    }
#endif
    return path;
}

// A resource pack can define OPTICS_DESTINATION_MATERIAL as the name of a compatible function
// before including this file. Distance is measured beyond the deepest entry in destination blocks.
#ifndef OPTICS_DESTINATION_MATERIAL
vec3 opticsUnmodifiedMaterial(vec3 albedo, vec3 worldNormal, float distancePastEntry, bool lod, int owner) {
    return albedo;
}
#define OPTICS_DESTINATION_MATERIAL opticsUnmodifiedMaterial
#endif

// Scene-linear destination radiance at the entrance, before its parent's atmosphere.
vec3 opticsPortalGrade(vec3 radiance, int view) {
#ifdef AURAM_OPTICS_PORTALS
    if (view > 0 && textureSize(opticsPortalContexts, 0).x >= 26) {
        vec4 grade = texelFetch(opticsPortalContexts, ivec2(25, view), 0);
        float luminance = dot(radiance, vec3(0.2126, 0.7152, 0.0722));
        radiance = mix(radiance, vec3(luminance), grade.a) * grade.rgb;
        if (textureSize(opticsPortalContexts, 0).x >= 48) {
            vec4 haze = texelFetch(opticsPortalContexts, ivec2(46, view), 0);
            radiance = mix(radiance, haze.rgb, haze.a);
        }
        return radiance;
    }
#endif
    return radiance;
}
#endif
