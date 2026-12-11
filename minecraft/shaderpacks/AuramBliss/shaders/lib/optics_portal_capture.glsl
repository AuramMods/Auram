#ifndef AURAM_BLISS_OPTICS_PORTAL_CAPTURE
#define AURAM_BLISS_OPTICS_PORTAL_CAPTURE

// Capture alpha is a tagged distance in destination blocks. These helpers also decode V1 near/sky/cycle values.
const int OPTICS_HOLE = 0, OPTICS_NEAR = 1, OPTICS_LOD = 2, OPTICS_SKY = 3, OPTICS_CYCLE = 4;
int opticsHitKind(float value) {
    if (value > 0.0) return OPTICS_NEAR;
    if (value <= -4.0) return OPTICS_LOD;
    if (value == -1.0) return OPTICS_SKY;
    if (value == -2.0) return OPTICS_CYCLE;
    return OPTICS_HOLE;
}
float opticsHitDistance(float value) {
    return value <= -4.0 ? -value - 4.0 : max(0.0, value);
}
float opticsEncodeHit(int kind, float distance) {
    if (kind == OPTICS_LOD) return -4.0 - distance;
    if (kind == OPTICS_NEAR) return distance;
    if (kind == OPTICS_SKY) return -1.0;
    if (kind == OPTICS_CYCLE) return -2.0;
    return 0.0;
}

#include "/lib/optics_portal_volume.glsl"
#ifdef AURAM_OPTICS_FRAME_CACHE
#ifdef AURAM_OPTICS_VOLUME_GRID
layout(r32ui) uniform uimage2D opticsVolumeFaces;
#endif
#ifdef OPTICS_CAPTURE_TRAFFIC_PROBE
layout(r32ui) uniform uimage2D opticsLightingCounts;
// Count actual image operations, in 16-byte RGBA and 4-byte face texels.
#define OPTICS_TRAFFIC(slot, count) imageAtomicAdd(opticsLightingCounts, ivec2(slot, 0), count)
#else
#define OPTICS_TRAFFIC(slot, count)
#endif
layout(rgba32f) uniform image2D opticsCaptureAtlas;
#ifdef AURAM_OPTICS_HISTORY_FX
layout(rgba32ui) uniform uimage2D opticsCaptureKeys;
layout(rgba32f) uniform image2D opticsHistoryColor;
layout(rgba32ui) uniform uimage2D opticsHistoryKeys;
#endif

vec4 opticsCaptureInfo(int view) {
    return texelFetch(opticsPortalContexts, ivec2(27, view), 0);
}

vec4 opticsCapturedTexel(vec3 recorded, vec4 bounds, vec2 origin, out ivec2 address) {
    address = ivec2(-1);
    if (recorded.z <= 0.0) return vec4(0.0);
    ivec2 offset = ivec2(floor(recorded.xy / recorded.z - bounds.xy));
    if (any(lessThan(offset, ivec2(0))) || any(greaterThanEqual(offset, ivec2(bounds.zw)))) return vec4(0.0);
    address = ivec2(origin) + offset;
    OPTICS_TRAFFIC(3, 1u);
    return imageLoad(opticsCaptureAtlas, address);
}

mat3 opticsCaptureMatrix(int view, int column) {
    return mat3(texelFetch(opticsPortalContexts, ivec2(column, view), 0).xyz,
                texelFetch(opticsPortalContexts, ivec2(column + 1, view), 0).xyz,
                texelFetch(opticsPortalContexts, ivec2(column + 2, view), 0).xyz);
}

vec4 opticsReadCapture(int view, ivec2 pixel, vec3 ray, vec4 info, out ivec2 address) {
    vec4 bounds = texelFetch(opticsPortalContexts, ivec2(28, view), 0);
    vec3 surfacePixel = opticsCaptureMatrix(view, 29) * vec3(vec2(pixel) + 0.5, 1.0);
#ifdef AURAM_OPTICS_VOLUME_GRID
    if (info.x == 2.0 && texelFetch(opticsPortalContexts, ivec2(74, view), 0).w > 0.0) {
        vec3 local = opticsVolumePoint(view, pixel);
        vec4 projected = opticsVolumeMatrix(view, 70) * vec4(local, 1.0);
        vec4 value = opticsCapturedTexel(projected.xyw, bounds, info.yz, address);
        if (value.a == 0.0) return value;
        OPTICS_TRAFFIC(4, 1u);
        if (imageLoad(opticsVolumeFaces, address).r != opticsVolumeFace(local, opticsVolumeAxis(local)))
            return vec4(0.0);
        return value;
    }
#endif
    if (info.x == 2.0) return opticsCapturedTexel(surfacePixel, bounds, info.yz, address);
    vec3 direction = opticsCaptureMatrix(view, 32) * ray;
    vec4 sampleValue = opticsCapturedTexel(direction, bounds, info.yz, address);
    if (sampleValue.a == 0.0) sampleValue = opticsCapturedTexel(surfacePixel, bounds, info.yz, address);
    vec3 offset = texelFetch(opticsPortalContexts, ivec2(35, view), 0).xyz;
    vec3 delta = texelFetch(opticsPortalContexts, ivec2(36, view), 0).xyz;
    float along = dot(ray, delta);
    for (int i = 0; i < 3 && opticsHitDistance(sampleValue.a) > 0.0; ++i) {
        float recordedHit = opticsHitDistance(sampleValue.a);
        float radicand = along * along + recordedHit * recordedHit - dot(delta, delta);
        if (radicand <= 0.0) return vec4(0.0);
        float t = sqrt(radicand) - along;
        if (t <= 0.0) return vec4(0.0);
        ivec2 nextAddress;
        vec4 nextSample = opticsCapturedTexel(direction * t + offset, bounds, info.yz, nextAddress);
        if (nextSample.a == 0.0) return vec4(0.0);
#ifdef AURAM_OPTICS_HISTORY_FX
        OPTICS_TRAFFIC(3, 2u);
        if (any(notEqual(imageLoad(opticsCaptureKeys, nextAddress), imageLoad(opticsCaptureKeys, address)))) return vec4(0.0);
#endif
        bool converged = abs(nextSample.a - sampleValue.a) < 0.01;
        sampleValue = nextSample;
        address = nextAddress;
        if (converged) break;
    }
    return sampleValue;
}

void opticsWriteCapture(int view, ivec2 pixel, vec4 info, vec3 radiance, float hit, uvec4 key) {
    vec4 bounds = texelFetch(opticsPortalContexts, ivec2(28, view), 0);
    ivec2 offset = pixel - ivec2(bounds.xy);
    if (all(greaterThanEqual(offset, ivec2(0))) && all(lessThan(offset, ivec2(bounds.zw)))) {
#ifdef AURAM_OPTICS_VOLUME_GRID
        if (texelFetch(opticsPortalContexts, ivec2(74, view), 0).w > 0.0) {
            vec3 p = opticsVolumePoint(view, pixel);
            OPTICS_TRAFFIC(6, 1u);
            imageStore(opticsVolumeFaces, ivec2(info.yz) + offset, uvec4(opticsVolumeFace(p, opticsVolumeAxis(p))));
        }
#endif
        OPTICS_TRAFFIC(5, 1u);
        imageStore(opticsCaptureAtlas, ivec2(info.yz) + offset, vec4(radiance, hit));
#ifdef AURAM_OPTICS_HISTORY_FX
        OPTICS_TRAFFIC(5, 1u);
        imageStore(opticsCaptureKeys, ivec2(info.yz) + offset, key);
#endif
    }
}
#endif
#endif
