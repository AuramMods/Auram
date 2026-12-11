#ifndef AURAM_BLISS_OPTICS_PORTAL_STYLE
#define AURAM_BLISS_OPTICS_PORTAL_STYLE
#define OPTICS_PORTAL_STYLE_API 2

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

OpticsPortalPath opticsDescribeView(int owner) {
    OpticsPortalPath path = OpticsPortalPath(0, 0, 0, 0, false, uvec4(0u), 0.0, 0.0);
#ifdef AURAM_OPTICS_PORTALS
    path.owner = owner;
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

OpticsPortalPath opticsDescribePortal(ivec2 pixel) {
#ifdef AURAM_OPTICS_PORTALS
    return opticsDescribeView(opticsPortalViewAt(pixel));
#else
    return opticsDescribeView(0);
#endif
}

// Pack programs receive four normalized parameters. ID words contain FNV-1a 64, least significant first.
uvec4 opticsEffectKey(int owner) {
#ifdef AURAM_OPTICS_PORTALS
    if (owner > 0 && textureSize(opticsPortalContexts, 0).x >= 62)
        return uvec4(texelFetch(opticsPortalContexts, ivec2(59, owner), 0));
#endif
    return uvec4(0u);
}

vec4 opticsEffectParameters(int owner) {
#ifdef AURAM_OPTICS_PORTALS
    if (owner > 0 && textureSize(opticsPortalContexts, 0).x >= 62)
        return texelFetch(opticsPortalContexts, ivec2(60, owner), 0);
#endif
    return vec4(0.0);
}

// A resource pack can supply this function before including the style API.
// Distance is measured in destination blocks past the deepest entry plane.
#ifndef OPTICS_DESTINATION_MATERIAL
vec3 opticsPackMaterial(vec3 albedo, vec3 worldNormal, float distancePastEntry, bool lod, int owner) {
    if (all(equal(opticsEffectKey(owner), uvec4(61454u, 61038u, 40579u, 5545u)))) { // auram:depth_tint
        vec4 p = opticsEffectParameters(owner);
        float amount = p.w * smoothstep(0.0, 16.0, distancePastEntry);
        return mix(albedo, p.rgb, amount);
    }
    return albedo;
}
#define OPTICS_DESTINATION_MATERIAL opticsPackMaterial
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
