#ifndef AURAM_BLISS_OPTICS_PORTAL_CAPTURE
#define AURAM_BLISS_OPTICS_PORTAL_CAPTURE

#ifdef AURAM_OPTICS_FRAME_CACHE
layout(rgba32f) uniform image2D opticsCaptureAtlas;

vec4 opticsCaptureInfo(int view) {
    return texelFetch(opticsPortalContexts, ivec2(27, view), 0);
}

vec4 opticsCapturedTexel(vec3 recorded, vec4 bounds, vec2 origin) {
    if (recorded.z <= 0.0) return vec4(0.0);
    ivec2 offset = ivec2(floor(recorded.xy / recorded.z - bounds.xy));
    if (any(lessThan(offset, ivec2(0))) || any(greaterThanEqual(offset, ivec2(bounds.zw)))) return vec4(0.0);
    return imageLoad(opticsCaptureAtlas, ivec2(origin) + offset);
}

mat3 opticsCaptureMatrix(int view, int column) {
    return mat3(texelFetch(opticsPortalContexts, ivec2(column, view), 0).xyz,
                texelFetch(opticsPortalContexts, ivec2(column + 1, view), 0).xyz,
                texelFetch(opticsPortalContexts, ivec2(column + 2, view), 0).xyz);
}

vec4 opticsReadCapture(int view, ivec2 pixel, vec3 ray, vec4 info) {
    vec4 bounds = texelFetch(opticsPortalContexts, ivec2(28, view), 0);
    vec3 surfacePixel = opticsCaptureMatrix(view, 29) * vec3(vec2(pixel) + 0.5, 1.0);
    if (info.x == 2.0) return opticsCapturedTexel(surfacePixel, bounds, info.yz);
    vec3 direction = opticsCaptureMatrix(view, 32) * ray;
    vec4 sampleValue = opticsCapturedTexel(direction, bounds, info.yz);
    if (sampleValue.a == 0.0) sampleValue = opticsCapturedTexel(surfacePixel, bounds, info.yz);
    vec3 offset = texelFetch(opticsPortalContexts, ivec2(35, view), 0).xyz;
    vec3 delta = texelFetch(opticsPortalContexts, ivec2(36, view), 0).xyz;
    float along = dot(ray, delta);
    for (int i = 0; i < 3 && sampleValue.a > 0.0; ++i) {
        float radicand = along * along + sampleValue.a * sampleValue.a - dot(delta, delta);
        if (radicand <= 0.0) break;
        float t = sqrt(radicand) - along;
        if (t <= 0.0) break;
        vec4 nextSample = opticsCapturedTexel(direction * t + offset, bounds, info.yz);
        if (nextSample.a == 0.0) break;
        bool converged = abs(nextSample.a - sampleValue.a) < 0.01;
        sampleValue = nextSample;
        if (converged) break;
    }
    return sampleValue;
}

void opticsWriteCapture(int view, ivec2 pixel, vec4 info, vec3 radiance, float hit) {
    vec4 bounds = texelFetch(opticsPortalContexts, ivec2(28, view), 0);
    ivec2 offset = pixel - ivec2(bounds.xy);
    if (all(greaterThanEqual(offset, ivec2(0))) && all(lessThan(offset, ivec2(bounds.zw))))
        imageStore(opticsCaptureAtlas, ivec2(info.yz) + offset, vec4(radiance, hit));
}
#endif
#endif
