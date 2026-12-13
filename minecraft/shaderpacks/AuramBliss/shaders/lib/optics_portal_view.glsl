#ifndef AURAM_BLISS_OPTICS_PORTAL_VIEW
#define AURAM_BLISS_OPTICS_PORTAL_VIEW

#ifdef AURAM_OPTICS_PORTALS
uniform bool opticsPortalDataReady;
uniform usampler2D opticsPortalOwners;
uniform sampler2D opticsPortalEntryDepth;
uniform sampler2D opticsPortalContexts;
uniform sampler2D opticsPortalLodDistances;
uniform sampler2D opticsPortalShadowAtlas;
uniform sampler2D opticsPortalMotionShadowAtlas;
uniform int opticsPortalMotionShadowTiles;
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

// A camera projects onto a physical display. Its raster basis may stretch or shear
// a ray, while the G-buffer normals use an orthogonal basis.
int opticsCameraScreen(int view) {
    return textureSize(opticsPortalContexts, 0).x >= 79
        ? int(texelFetch(opticsPortalContexts, ivec2(76, view), 0).w) : 0;
}

bool opticsCameraLens(int view) {
    return textureSize(opticsPortalContexts, 0).x >= 79
        && texelFetch(opticsPortalContexts, ivec2(77, view), 0).w > 0.5;
}

vec3 opticsViewEyeOffset(int view, vec3 observerOffset) {
    return opticsCameraScreen(view) == 0 ? observerOffset : vec3(0.0);
}

mat3 opticsRayCorrection(int view) {
    if (opticsCameraScreen(view) == 0) return mat3(1.0);
    return mat3(texelFetch(opticsPortalContexts, ivec2(76, view), 0).xyz,
                texelFetch(opticsPortalContexts, ivec2(77, view), 0).xyz,
                texelFetch(opticsPortalContexts, ivec2(78, view), 0).xyz);
}

int opticsPortalViewAt(ivec2 pixel) {
    if (!opticsPortalDataReady || any(lessThan(pixel, ivec2(0)))
        || any(greaterThanEqual(pixel, textureSize(opticsPortalOwners, 0)))) return 0;
    int view = int(texelFetch(opticsPortalOwners, pixel, 0).r);
    return view != 0 && texelFetch(opticsPortalContexts, ivec2(3, view), 0).a > 0.0 ? view : 0;
}
// The root mask retains the nearest source-space opening even when a nested view wins ownership.
float opticsPortalSourceDepth(ivec2 pixel) {
    // AsyncParticles can bind a program before and after Optics publishes the mask in one frame.
    // The depth sampler is rebound at each draw. Its extent is zero while the mask is unavailable.
    ivec2 size = textureSize(opticsPortalEntryDepth, 0);
    if (any(lessThan(pixel, ivec2(0))) || any(greaterThanEqual(pixel, size))) return 1.0;
    float entry = texelFetch(opticsPortalEntryDepth, pixel, 0).r;
    if (entry >= 1.0) return 1.0;
    int view = int(texelFetch(opticsPortalOwners, pixel, 0).r);
    return view != 0 && texelFetch(opticsPortalContexts, ivec2(3, view), 0).a > 0.0 ? entry : 1.0;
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

vec2 opticsPortalSunAndShadow(int view, float fallbackElevation) {
    // Older Optics supplies the first seven columns.
    return textureSize(opticsPortalContexts, 0).x >= 11
        ? texelFetch(opticsPortalContexts, ivec2(10, view), 0).yx : vec2(fallbackElevation, 0.0);
}

float opticsPortalShadow(int view, int tile, vec3 sourcePosition, vec3 normal, float cosine) {
    const int tilesPerRow = 4;
    const float depthSpan = 256.0;
    vec4 position = vec4(sourcePosition, 1.0);
    vec4 rowX = texelFetch(opticsPortalContexts, ivec2(7, view), 0);
    vec4 rowY = texelFetch(opticsPortalContexts, ivec2(8, view), 0);
    vec4 rowZ = texelFetch(opticsPortalContexts, ivec2(9, view), 0);
    vec3 clip = vec3(dot(rowX, position), dot(rowY, position), dot(rowZ, position));
    float weight = 1.0 - smoothstep(0.84, 0.99, max(max(abs(clip.x), abs(clip.y)), abs(clip.z)));
    if (weight <= 0.0) return 1.0;
    int size = textureSize(opticsPortalShadowAtlas, 0).x / tilesPerRow;
    ivec2 offset = ivec2(tile % tilesPerRow, tile / tilesPerRow) * size;
    vec2 atlasPixel = (clip.xy * 0.5 + 0.5) * float(size);
    ivec2 center = ivec2(floor(atlasPixel));
    // Integrate a two-texel box. The outer taps enter and leave continuously as the receiver moves.
    vec2 phase = fract(atlasPixel);
    vec3 weightsX = 0.5 * vec3(1.0 - phase.x, 1.0, phase.x);
    vec3 weightsY = 0.5 * vec3(1.0 - phase.y, 1.0, phase.y);
    // Evaluate the receiver plane at each texel center to avoid self-shadowing on slopes.
    float depthToWidth = length(rowZ.xyz) / length(rowX.xyz);
    float faceZ = min(dot(normal, normalize(rowZ.xyz)), -0.05);
    vec2 slope = -vec2(dot(normal, normalize(rowX.xyz)), dot(normal, normalize(rowY.xyz))) * depthToWidth / faceZ;
    float bias = (0.045 + 0.08 * (1.0 - cosine)) / depthSpan;
    bool hasMotion = (opticsPortalMotionShadowTiles & (1 << tile)) != 0;
    float lit = 0.0;
    for (int y = -1; y <= 1; y++) {
        for (int x = -1; x <= 1; x++) {
            ivec2 tap = clamp(center + ivec2(x, y), ivec2(0), ivec2(size - 1));
            vec2 delta = (vec2(tap) + 0.5) / float(size) - (clip.xy * 0.5 + 0.5);
            float receiver = clip.z * 0.5 + 0.5 + dot(slope, delta) - bias;
            ivec2 texel = offset + tap;
            float casterDepth = texelFetch(opticsPortalShadowAtlas, texel, 0).r;
            if (hasMotion) {
                casterDepth = min(casterDepth, texelFetch(opticsPortalMotionShadowAtlas, texel, 0).r);
            }
            lit += step(receiver, casterDepth) * weightsX[x + 1] * weightsY[y + 1];
        }
    }
    return mix(1.0, lit, weight);
}

#endif

// Home-world lighting must not interpret destination depth as a nearby occluder.
bool opticsPortalCoversPixel(ivec2 pixel) {
#ifdef AURAM_OPTICS_PORTALS
    return opticsPortalDataReady && opticsPortalInBounds(pixel, opticsPortalBounds, 0.0)
        && opticsPortalViewAt(pixel) != 0;
#else
    return false;
#endif
}
#endif
