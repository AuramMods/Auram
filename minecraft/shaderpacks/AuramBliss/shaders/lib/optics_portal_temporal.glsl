#ifndef AURAM_BLISS_OPTICS_PORTAL_TEMPORAL
#define AURAM_BLISS_OPTICS_PORTAL_TEMPORAL

#include "/lib/optics_portal_view.glsl"

#ifdef AURAM_OPTICS_PORTALS
uniform bool opticsPortalHistoryReady;
uniform usampler2D opticsPortalPreviousOwners;
uniform sampler2D opticsPortalPreviousContexts;
uniform vec4 opticsPortalPreviousBounds;

int opticsPortalPreviousViewAt(ivec2 pixel) {
    if (!opticsPortalHistoryReady || !opticsPortalInBounds(pixel, opticsPortalPreviousBounds, 0.0)) return 0;
    int view = int(texelFetch(opticsPortalPreviousOwners, pixel, 0).r);
    return view != 0 && texelFetch(opticsPortalPreviousContexts, ivec2(3, view), 0).a > 0.0 ? view : 0;
}

bool opticsPortalSamePath(int current, int previous) {
    if (current == 0 || previous == 0) return current == previous;
    if (texelFetch(opticsPortalContexts, ivec2(13, current), 0).w > 0.5
        || texelFetch(opticsPortalPreviousContexts, ivec2(13, previous), 0).w > 0.5) return false;
    if (opticsPortalCycle(current) || texelFetch(opticsPortalPreviousContexts, ivec2(3, previous), 0).a > 1.0) return false;
    return all(equal(texelFetch(opticsPortalContexts, ivec2(5, current), 0),
        texelFetch(opticsPortalPreviousContexts, ivec2(5, previous), 0)))
        && all(equal(texelFetch(opticsPortalContexts, ivec2(6, current), 0),
        texelFetch(opticsPortalPreviousContexts, ivec2(6, previous), 0)));
}

ivec2 opticsPortalPixel(vec2 uv, vec2 jitter) {
    vec2 extent = TAA_VIEWPORT_SIZE(1.0 / texelSize);
    return ivec2(clamp(floor((uv * RENDER_SCALE + jitter) / texelSize), vec2(0.0), extent - 1.0));
}

// Portal terrain was projected into the source camera's space. For a stable path
// that affine transform also maps the previous camera's view of the same terrain.
vec4 opticsPortalPreviousClip(vec2 uv, ivec2 pixel, int view, float depth) {
    // All depths in a live image, including sky, move with its outermost camera screen.
    int screen = opticsCameraScreen(view);
    float farDistance = screen == 0 ? opticsPortalLodDistance(pixel) : 0.0;
    if (screen != 0) depth = texelFetch(opticsPortalEntryDepth, pixel, 0).r;
    float scale = texelFetch(opticsPortalContexts, ivec2(3, view), 0).y;
    bool sky = depth >= 1.0 && farDistance == 0.0;
    vec3 viewPos = depth < 1.0 && farDistance == 0.0 ? toScreenSpace(vec3(uv, depth))
        : toScreenSpaceVector(vec3(uv, 0.5));
    if (farDistance > 0.0) viewPos *= farDistance / scale;
    if (screen != 0 && texelFetch(opticsPortalContexts, ivec2(10, screen), 0).z > 0.0) {
        vec4 plane = texelFetch(opticsPortalContexts, ivec2(11, screen), 0);
        vec3 ray = normalize(mat3(gbufferModelViewInverse) * viewPos);
        float alignment = dot(plane.xyz, ray);
        if (abs(alignment) > 1e-6) viewPos = normalize(viewPos) * (plane.w / alignment);
    }
    vec3 playerPos = mat3(gbufferModelViewInverse) * viewPos;
    vec3 previousPos = mat3(gbufferPreviousModelView) * playerPos;
    if (!sky) {
        previousPos = mat3(gbufferPreviousModelView)
            * (playerPos + gbufferModelViewInverse[3].xyz + cameraPosition - previousCameraPosition)
            + gbufferPreviousModelView[3].xyz;
    }
    return gbufferPreviousProjection * vec4(previousPos, sky ? 0.0 : 1.0);
}
#endif
#endif
