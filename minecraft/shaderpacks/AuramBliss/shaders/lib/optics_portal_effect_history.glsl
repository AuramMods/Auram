#ifndef AURAM_BLISS_OPTICS_EFFECT_HISTORY
#define AURAM_BLISS_OPTICS_EFFECT_HISTORY

#ifdef AURAM_OPTICS_HISTORY_FX
vec4 opticsPriorRadiance(int view, vec4 capture, ivec2 pixel, uvec4 key) {
    vec4 bounds = texelFetch(opticsPortalContexts, ivec2(51, view), 0);
    vec3 point = opticsCaptureMatrix(view, 52) * vec3(vec2(pixel) + 0.5, 1.0);
    if (point.z <= 0.0) return vec4(0.0);
    ivec2 offset = ivec2(floor(point.xy / point.z - bounds.xy));
    if (any(lessThan(offset, ivec2(0))) || any(greaterThanEqual(offset, ivec2(bounds.zw)))) return vec4(0.0);
    ivec2 address = ivec2(capture.yz) + offset;
    OPTICS_TRAFFIC(3, 1u);
    if (any(notEqual(imageLoad(opticsHistoryKeys, address), key))) return vec4(0.0);
    OPTICS_TRAFFIC(3, 1u);
    return imageLoad(opticsHistoryColor, address);
}

// Reproject the current destination hit into the previous capture camera. Blur along that
// displacement only. A stationary view has no directional blur even when its content changes.
vec3 opticsShutter(vec3 center, int owner, ivec2 pixel, vec3 ray, float hit, float shutter) {
    vec3 previous = opticsCaptureMatrix(owner, 55) * ray;
    if (hit > 0.0) previous = previous * hit + texelFetch(opticsPortalContexts, ivec2(58, owner), 0).xyz;
    if (previous.z <= 0.0) return center;
    vec2 current = vec2(pixel) + 0.5;
    vec2 velocity = (previous.xy / previous.z - current) * shutter;
    float travel = length(velocity);
    if (travel < 0.75) return center;
    velocity *= min(1.0, 24.0 / travel);
    vec4 policy = opticsImagePolicy(owner);
    vec3 sum = center;
    float count = 1.0;
    for (int i = 1; i <= 6; ++i) {
        ivec2 tap = ivec2(floor(current + velocity * (float(i) / 6.0)));
        if (opticsPortalViewAt(tap) == owner) {
            sum += opticsLitSample(tap, owner, policy);
            count += 1.0;
        }
    }
    return sum / count;
}
#endif
#endif
