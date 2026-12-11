#ifndef AURAM_BLISS_OPTICS_PORTAL_SAMPLING
#define AURAM_BLISS_OPTICS_PORTAL_SAMPLING

#ifdef AURAM_OPTICS_PORTALS
vec4 opticsImagePolicy(int owner) {
    return textureSize(opticsPortalContexts, 0).x >= 46
        ? texelFetch(opticsPortalContexts, ivec2(43, owner), 0) : vec4(0.0, 0.0, 1.0, 0.0);
}

mat3 opticsSampleTransform(int column, int owner) {
    return mat3(texelFetch(opticsPortalContexts, ivec2(column, owner), 0).xyz,
                texelFetch(opticsPortalContexts, ivec2(column + 1, owner), 0).xyz,
                texelFetch(opticsPortalContexts, ivec2(column + 2, owner), 0).xyz);
}

ivec2 opticsWarpPixel(ivec2 pixel, int owner, float displayTime) {
    if (textureSize(opticsPortalContexts, 0).x < 48) return pixel;
    vec3 warp = texelFetch(opticsPortalContexts, ivec2(47, owner), 0).xyz;
    float amplitude = warp.x + warp.y * texelFetch(opticsPortalContexts, ivec2(26, owner), 0).y;
    if (amplitude <= 0.0) return pixel;
    float phase = displayTime * warp.z * 6.2831853;
    vec2 p = vec2(pixel) * 0.06;
    vec2 offset = 0.5 * amplitude * vec2(sin(p.y + phase) + sin(p.y * 0.39 - phase),
                                         cos(p.x - phase) + cos(p.x * 0.41 + phase));
    ivec2 displaced = pixel + ivec2(round(offset));
    return opticsPortalViewAt(displaced) == owner ? displaced : pixel;
}

// Each representative must also choose itself in the lighting pass.
// Subpixel cells, cutouts and foreground intersections retain the original sample.
ivec2 opticsLightSample(ivec2 pixel, int owner, vec4 policy) {
    ivec2 representative;
    if (policy.x > 0.0) {
        mat3 toUv = opticsSampleTransform(40, owner);
        vec3 coords = toUv * vec3(vec2(pixel) + 0.5, 1.0);
        if (coords.z <= 0.0) return pixel;
        vec2 cell = floor(coords.xy / coords.z * policy.xy);
        vec3 point = opticsSampleTransform(37, owner) * vec3((cell + 0.5) / policy.xy, 1.0);
        if (point.z <= 0.0) return pixel;
        representative = ivec2(floor(point.xy / point.z));
        vec3 check = toUv * vec3(vec2(representative) + 0.5, 1.0);
        if (check.z <= 0.0 || any(notEqual(floor(check.xy / check.z * policy.xy), cell))) return pixel;
    } else if (policy.z > 0.0 && policy.z < 1.0) {
        vec4 crop = texelFetch(opticsPortalContexts, ivec2(44, owner), 0);
        vec2 cells = ceil(crop.zw * policy.z);
        vec2 cell = floor((vec2(pixel) + 0.5 - crop.xy) * cells / crop.zw);
        representative = ivec2(crop.xy + floor((cell + 0.5) * crop.zw / cells));
    } else return pixel;
    return opticsPortalViewAt(representative) == owner ? representative : pixel;
}
#endif
#endif
