#ifndef AURAM_BLISS_OPTICS_PORTAL_VIEW
#define AURAM_BLISS_OPTICS_PORTAL_VIEW

#ifdef AURAM_OPTICS_PORTALS
uniform bool opticsPortalDataReady;
uniform usampler2D opticsPortalOwners;
uniform sampler2D opticsPortalEntryDepth;
uniform sampler2D opticsPortalContexts;
uniform sampler2D opticsPortalLodDistances;
uniform int opticsPortalLodStamp;

float opticsPortalLodDistance(ivec2 pixel) {
    if (opticsPortalLodStamp == 0) return 0.0;
    vec2 distanceAndStamp = texelFetch(opticsPortalLodDistances, pixel, 0).rg;
    return distanceAndStamp.y == float(opticsPortalLodStamp) ? distanceAndStamp.x : 0.0;
}

int opticsPortalViewAt(ivec2 pixel) {
    if (!opticsPortalDataReady || any(greaterThanEqual(pixel, textureSize(opticsPortalOwners, 0)))) return 0;
    int view = int(texelFetch(opticsPortalOwners, pixel, 0).r);
    return view != 0 && texelFetch(opticsPortalContexts, ivec2(3, view), 0).a > 0.0 ? view : 0;
}
bool opticsPortalCycle(int view) {
    return view != 0 && texelFetch(opticsPortalContexts, ivec2(3, view), 0).a > 1.0;
}

bool opticsPortalCycleAt(ivec2 pixel) {
    return opticsPortalCycle(opticsPortalViewAt(pixel));
}

#endif
#endif
