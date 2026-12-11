#ifndef AURAM_BLISS_OPTICS_PORTAL_SURFACE
#define AURAM_BLISS_OPTICS_PORTAL_SURFACE

#ifdef AURAM_OPTICS_PORTALS
// Called in composite3 with linear radiance on either side of the entrance.
vec3 opticsSurfaceBlend(vec3 projection, vec3 reflection, int mode) {
    if (mode == 1) return projection + reflection;
    if (mode == 2) return projection * reflection;
    if (mode == 3) return projection + reflection - min(projection, 1.0) * min(reflection, 1.0);
    return reflection;
}

bool opticsParentHit(ivec2 pixel, int parent, out float viewZ, out vec3 color) {
    if (any(lessThan(pixel, ivec2(0))) || any(greaterThanEqual(pixel, ivec2(vec2(textureSize(depthtex1, 0)) * RENDER_SCALE)))) return false;
    if (opticsPortalViewAt(pixel) != parent) return false;
    vec2 uv = (vec2(pixel) + 0.5) * texelSize;
    vec2 ndcUv = uv / RENDER_SCALE - TAA_Offset * texelSize * 0.5;
    float z = texelFetch(depthtex1, pixel, 0).r;
    float lod = parent > 0 ? opticsPortalLodDistance(pixel) : 0.0;
    if (lod > 0.0) {
        vec3 ray = normalize(toScreenSpace(vec3(ndcUv, 0.5)));
        viewZ = ray.z * lod / texelFetch(opticsPortalContexts, ivec2(3, parent), 0).y;
    } else {
        viewZ = toScreenSpace(vec3(ndcUv, z)).z;
        if (z >= 1.0) return false;
    }
    if (parent != 0) {
#ifdef AURAM_OPTICS_FRAME_CACHE
        if (opticsCaptureInfo(parent).x >= 2.0) return false;
#endif
        color = opticsLitSample(pixel, parent, opticsImagePolicy(parent));
    } else color = texelFetch(colortex3, pixel, 0).rgb;
    return true;
}

vec3 opticsScreenReflection(vec3 start, vec3 direction, int parent, float roughness, vec3 miss) {
    float t = 0.08;
    for (int stepIndex = 0; stepIndex < 30; ++stepIndex) {
        vec3 test = start + direction * t;
        vec4 clip = gbufferProjection * vec4(test, 1.0);
        if (clip.w <= 0.0) break;
        vec2 uv = clip.xy / clip.w * 0.5 + 0.5;
        if (any(lessThan(uv, vec2(0))) || any(greaterThanEqual(uv, vec2(1)))) break;
        ivec2 pixel = ivec2((uv + TAA_Offset * texelSize * 0.5) * RENDER_SCALE / texelSize);
        vec3 sampleColor;
        float sampleZ;
        if (opticsParentHit(pixel, parent, sampleZ, sampleColor)) {
            float crossed = sampleZ - test.z;
            if (crossed >= 0.0 && crossed <= 0.12 + 0.18 * t) {
                if (roughness < 0.01) return sampleColor;
                vec3 sum = sampleColor;
                float count = 1.0;
                int radius = int(ceil(roughness * min(12.0, t * 1.5)));
                for (int i = 0; i < 4; ++i) {
                    ivec2 axis = i < 2 ? ivec2(radius, 0) : ivec2(0, radius);
                    vec3 neighbor;
                    float neighborZ;
                    if (opticsParentHit(pixel + (i % 2 == 0 ? axis : -axis), parent, neighborZ, neighbor)
                        && abs(neighborZ - sampleZ) < 0.3 + 0.05 * t) {
                        sum += neighbor;
                        count += 1.0;
                    }
                }
                return sum / count;
            }
        }
        t = t * 1.18 + 0.06;
    }
    return miss;
}

#ifndef OPTICS_SURFACE_COATING
#define OPTICS_SURFACE_COATING opticsDefaultCoating
#endif
vec3 opticsDefaultCoating(vec3 radiance, int view, vec3 start, vec3 normal, vec4 policy, vec3 missColor) {
    vec3 eyeRay = normalize(start);
    float cosine = abs(dot(normal, eyeRay));
    vec3 reflected = opticsScreenReflection(start, reflect(eyeRay, normal), opticsPortalParent(view), policy.y, missColor);
    float weight = policy.x * mix(1.0, pow(1.0 - clamp(cosine, 0.0, 1.0), 5.0), policy.z);
    return mix(radiance, opticsSurfaceBlend(radiance, reflected, int(policy.w)), weight);
}

vec3 opticsCoatedSurface(vec3 radiance, int view, vec3 ray, float entryDistance, vec3 volumeNormal) {
    if (textureSize(opticsPortalContexts, 0).x < 50) return radiance;
    vec4 policy = texelFetch(opticsPortalContexts, ivec2(48, view), 0);
    if (policy.x <= 0.0) return radiance;
    vec3 start = mat3(gbufferModelView) * ray * entryDistance;
    vec3 n = mat3(gbufferModelView) * texelFetch(opticsPortalContexts, ivec2(11, view), 0).xyz;
    if (dot(n, n) < 0.5) n = volumeNormal;
    if (dot(n, n) < 0.0000001) return radiance;
    return OPTICS_SURFACE_COATING(radiance, view, start, normalize(n), policy,
        texelFetch(opticsPortalContexts, ivec2(49, view), 0).rgb);
}
#endif
#endif
