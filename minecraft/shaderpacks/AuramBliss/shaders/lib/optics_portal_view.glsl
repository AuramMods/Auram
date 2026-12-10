#ifndef AURAM_BLISS_OPTICS_PORTAL_VIEW
#define AURAM_BLISS_OPTICS_PORTAL_VIEW

#ifdef AURAM_OPTICS_PORTALS
uniform bool opticsPortalDataReady;
uniform usampler2D opticsPortalOwners;
uniform sampler2D opticsPortalEntryDepth;
uniform sampler2D opticsPortalContexts;
uniform sampler2D opticsPortalLodDistances;
uniform int opticsPortalLodStamp;
uniform vec4 opticsPortalBounds;

bool opticsPortalInBounds(ivec2 pixel, vec4 bounds, float padding) {
    return all(greaterThanEqual(vec2(pixel), bounds.xy - padding))
        && all(lessThan(vec2(pixel), bounds.zw + padding));
}

float opticsPortalLodDistance(ivec2 pixel) {
    if (opticsPortalLodStamp == 0) return 0.0;
    vec2 distanceAndStamp = texelFetch(opticsPortalLodDistances, pixel, 0).rg;
    return distanceAndStamp.y == float(opticsPortalLodStamp) ? distanceAndStamp.x : 0.0;
}

int opticsPortalViewAt(ivec2 pixel) {
    if (!opticsPortalDataReady || any(lessThan(pixel, ivec2(0)))
        || any(greaterThanEqual(pixel, textureSize(opticsPortalOwners, 0)))) return 0;
    int view = int(texelFetch(opticsPortalOwners, pixel, 0).r);
    return view != 0 && texelFetch(opticsPortalContexts, ivec2(3, view), 0).a > 0.0 ? view : 0;
}
bool opticsPortalCycle(int view) {
    return view != 0 && texelFetch(opticsPortalContexts, ivec2(3, view), 0).a > 1.0;
}

bool opticsPortalCycleAt(ivec2 pixel) {
    return opticsPortalCycle(opticsPortalViewAt(pixel));
}

vec3 opticsPortalClampSample(sampler2D color, ivec2 pixel, int view, vec3 center) {
    return opticsPortalViewAt(pixel) == view ? texelFetch(color, pixel, 0).rgb : center;
}

#endif
#endif
