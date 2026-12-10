#ifndef AURAM_BLISS_OPTICS_PORTAL_ATMOSPHERE
#define AURAM_BLISS_OPTICS_PORTAL_ATMOSPHERE

#ifdef AURAM_OPTICS_PORTALS
#include "/lib/midnight_atmosphere.glsl"

bool opticsPortalIsMidnight(int view) {
    return textureSize(opticsPortalContexts, 0).x >= 11
        && texelFetch(opticsPortalContexts, ivec2(10, view), 0).w == 1.0;
}

int opticsPortalParent(int view) {
    int parent = int(texelFetch(opticsPortalContexts, ivec2(10, view), 0).z);
    return parent > 0 && parent < view ? parent : 0;
}

float opticsPortalEntryDistance(int view, vec3 ray, float rootDistance) {
    if (opticsPortalParent(view) == 0) return rootDistance;
    vec4 plane = texelFetch(opticsPortalContexts, ivec2(11, view), 0);
    float alignment = dot(plane.xyz, ray);
    return abs(alignment) > 1e-6 ? max(plane.w / alignment, rootDistance) : rootDistance;
}

float opticsPortalFogAmount(float distance, float start, float end) {
    float opticalDistance = max(distance - start, 0.0) / max(end - start, 1.0);
    return 1.0 - exp(-6.0 * opticalDistance * opticalDistance);
}

vec3 opticsPortalFog(vec3 color, int view, float distance) {
    vec4 fog = texelFetch(opticsPortalContexts, ivec2(0, view), 0);
    float skyFactor = texelFetch(opticsPortalContexts, ivec2(1, view), 0).a;
    float skylight = texelFetch(opticsPortalContexts, ivec2(2, view), 0).a;
    float scale = texelFetch(opticsPortalContexts, ivec2(3, view), 0).y;
    float start = texelFetch(opticsPortalContexts, ivec2(4, view), 0).a;
    if (opticsPortalIsMidnight(view)) {
        return mix(color, midnightTint * 0.032, opticsPortalFogAmount(distance * scale * MIDNIGHT_FOG_DENSITY, 0.0, fog.a));
    }
    float end = skylight > 0.0 ? max(fog.a, 640.0) : fog.a;
    return mix(color, toLinear(fog.rgb) * mix(1.0, skyFactor, skylight),
        opticsPortalFogAmount(distance * scale, start, end));
}

vec3 opticsPortalAncestorFog(vec3 color, int view, vec3 ray, float rootDistance) {
    float end = opticsPortalEntryDistance(view, ray, rootDistance);
    for (int parent = opticsPortalParent(view); parent != 0; parent = opticsPortalParent(parent)) {
        float start = min(opticsPortalEntryDistance(parent, ray, rootDistance), end);
        color = opticsPortalFog(color, parent, end - start);
        end = start;
    }
    return color;
}
#endif
#endif
