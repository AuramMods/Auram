uniform sampler2D colortex4;
uniform vec3 cameraPosition;
uniform mat4 gbufferProjection;
uniform float sunElevation;
uniform float blindness;
uniform float darknessFactor;
uniform float darknessLightFactor;
#if defined AURAM_VOXY_DEPTH && defined DH_OVERDRAW_PREVENTION
    uniform sampler2D dhDepthTex1;
#endif

#define diagonal3(m) vec3((m)[0].x, (m)[1].y, (m)[2].z)
#define projMAD(m, v) (diagonal3(m) * (v) + (m)[3].xyz)
#include "/lib/DistantHorizons_projections.glsl"

#ifdef IS_LPV_ENABLED
    #include "/lib/lpv_samplers.glsl"
    #include "/lib/hsv.glsl"
    #include "/lib/lpv_common.glsl"
    #include "/lib/lpv_render.glsl"
#endif

struct AuramRainSample {
    float rain;
    float snow;
    float distance;
    vec3 normal;
};

vec4 auramRainViewRay(vec2 uv) {
    vec2 depthUV = uv * RENDER_SCALE;
    #ifdef TAA
        depthUV += offsets[framemod8] * texelSize * 0.5;
    #endif
    vec2 lastCenter = (TAA_VIEWPORT_SIZE(1.0 / texelSize) - 0.5) * texelSize;
    depthUV = clamp(depthUV, 0.5 * texelSize, lastCenter);
    float nearDepth = texture2DLod(depthtex0, depthUV, 0.0).r;
    float lodDepth = 1.0;
    #ifdef AURAM_LOD_DEPTH
        lodDepth = sampleLodDepth(dhDepthTex, depthUV).r;
        #if defined AURAM_VOXY_DEPTH && defined DH_OVERDRAW_PREVENTION
            float nearOpaque = texture2DLod(depthtex1, depthUV, 0.0).r;
            float lodOpaque = sampleLodOpaqueDepth(dhDepthTex1, depthUV);
            vec2 depths = auramVoxyFogSurface(uv, nearDepth, nearOpaque, lodDepth, lodOpaque);
            nearDepth = depths.x;
            lodDepth = depths.y;
        #endif
    #endif
    return volumeViewRay(uv, nearDepth, lodDepth);
}

vec2 auramRainColumn(vec3 position, vec2 slope) {
    return position.xz + slope * (position.y - 128.0);
}

float auramRainStreak(vec3 position, vec2 slope, float spacing,
                      float bandRadius, float pixelRadius, float intensity, float density,
                      bool snow, vec2 layerOffset, out vec3 normal) {
    normal = vec3(0.0);
    // The sheared column is constant along the drop's velocity (slope.x, -1, slope.y).
    vec2 grid = auramRainColumn(position, slope) / spacing + layerOffset;
    vec2 column = floor(grid);
    float columnPhase = auramRainHash(column + vec2(19.19, 83.17));
    float speed = snow ? 4.0 : 25.0;
    float depth = min(bandRadius, 40.0);
    float period = snow ? 1.45 : max(4.8 + depth * 0.035, spacing * 8.4);
    float falling = (position.y + auramWeatherTime * speed) / period + columnPhase;
    float phase = fract(falling);

    // Leave room for the tapered ends to fade before each column's next drop.
    float extent = snow ? min(0.27, 0.11 + bandRadius * 0.0018)
                        : mix(0.59 + depth * 0.022, 1.55 + depth * 0.035, intensity);
    float halfLength = min(extent / period, 0.43);
    if (phase < 0.45 - halfLength || phase > 0.55 + halfLength) return 0.0;

    vec2 cell = column + floor(falling) * vec2(0.703125, 0.4140625);
    float seed = auramRainHash(cell);
    float onset = seed * 0.80 + 0.035;
    float coverage = smoothstep(onset, onset + 0.16, density);
    float height = (phase - mix(0.45, 0.55, seed)) / (halfLength * mix(0.85, 1.0, seed));
    if (coverage <= 0.0 || abs(height) >= 1.0) return 0.0;

    vec2 center = 0.24 + 0.52 * vec2(auramRainHash(cell + 13.7), auramRainHash(cell - 28.3));
    vec2 offset = fract(grid) - center;
    // Rain has a bright head and a tapered tail. Snow keeps its round profile.
    float taper = snow ? 1.0 : mix(1.0, 0.58, smoothstep(-0.20, 1.0, height));
    float core = (snow ? 0.11 : 0.045) * mix(0.72, 1.20, seed) * taper;
    float radius = length(offset);
    float aa = min(0.06, pixelRadius);
    float feather = snow ? aa : max(aa, core * 0.44);
    float across = 1.0 - smoothstep(max(core - feather, core * 0.30), core + aa, radius);
    if (across <= 0.0) return 0.0;

    float streak = snow ? 1.0 - smoothstep(0.20, 1.0, abs(height))
                        : smoothstep(-1.0, -0.70, height) * (1.0 - smoothstep(0.18, 1.0, height));
    normal = vec3(offset.x, dot(offset, slope), offset.y) / max(radius, 0.025);
    return across * streak * coverage * min(1.0, core / max(aa, 0.001));
}

void auramTraceRainPlane(inout AuramRainSample sampleHit, vec3 position, vec2 windSlope,
                         float along, float bandRadius, float pixelWidth, float visibility, vec2 planeSeed) {
    AuramWeatherSample weather = auramSampleWeather(position.xz, true);
    float intensity = weather.field.w;
    bool snow = weather.detail.y > intensity * 0.5;
    #if defined VOLUMETRIC_CLOUDS && defined CloudLayer0
        intensity *= 1.0 - smoothstep(float(CloudLayer0_height) + 18.0,
                                      float(CloudLayer0_height) + 62.0, position.y);
    #endif
    if (intensity <= 0.035) return;

    float spacing = max(snow ? 0.62 : 0.36, bandRadius * 0.015);
    float pixelRadius = along * pixelWidth / spacing;
    vec3 normal;
    float alpha = auramRainStreak(position, windSlope, spacing, bandRadius, pixelRadius,
                                  intensity, intensity, snow, planeSeed, normal);
    // Add independent grids as the storm strengthens. The last two grids
    // together add half as many columns as the original three grids.
    if (!snow) {
        const vec4 onsets = vec4(0.26, 0.60, 0.76, 0.86);
        const vec4 scales = vec4(0.62, 0.49, 0.72, 0.72);
        for (int layer = 0; layer < 4; ++layer) {
            float threshold = onsets[layer];
            if (intensity <= threshold) break;
            float spacingScale = scales[layer];
            vec2 offset = planeSeed + vec2(51.17, 23.43) + float(layer) * vec2(37.11, 13.73);
            vec3 extraNormal;
            float density = (intensity - threshold) / (1.0 - threshold);
            float extra = auramRainStreak(position, windSlope, spacing * spacingScale,
                                          bandRadius, pixelRadius / spacingScale, intensity, density,
                                          false, offset, extraNormal);
            float added = (1.0 - alpha) * extra;
            normal = (normal * alpha + extraNormal * added) / max(alpha + added, 0.001);
            alpha += added;
        }
    }
    if (alpha < 0.002 || auramRainRoof(position)) return;

    float farFade = smoothstep(10.0, 66.0, along);
    alpha *= visibility * (snow ? 0.42 * (1.0 - 0.75 * farFade) : 0.72 * (1.0 - 0.55 * farFade));
    sampleHit.distance = sampleHit.distance == 0.0 ? along : min(sampleHit.distance, along);
    if (snow) {
        sampleHit.snow += (1.0 - sampleHit.snow) * alpha;
    } else {
        float added = (1.0 - sampleHit.rain) * alpha;
        sampleHit.rain += added;
        sampleHit.normal += added * normal;
    }
}

AuramRainSample auramTraceRain(vec3 origin, vec3 ray, float surfaceDistance) {
    AuramRainSample sampleHit = AuramRainSample(0.0, 0.0, 0.0, vec3(0.0));
    if (auramWeatherDry) return sampleHit;
    vec2 wind = auramSampleWeather(origin.xz, false).field.xy;
    vec2 windSlope = wind * (0.70 / max(1.0, length(wind)));
    vec2 columnOrigin = auramRainColumn(origin, windSlope);
    vec2 acrossRay = ray.xz + windSlope * ray.y;
    vec2 across = abs(acrossRay);
    // Switch between crossed plane stacks gradually near a diagonal view.
    float xWeight = smoothstep(-0.23, 0.23, (across.x - across.y) / max(length(acrossRay), 0.001));
    vec2 axisWeights = vec2(xWeight, 1.0 - xWeight);
    float pixelWidth = 2.0 * texelSize.y * abs(gbufferProjectionInverse[1].y);
    float depthLimit = surfaceDistance < 0.0 ? auramRainStreakEnd : min(surfaceDistance, auramRainStreakEnd);
    const vec3 planeSpacing = vec3(2.35, 7.5, 23.0);
    const vec3 detailRadius = vec3(4.0, 14.0, 38.0);
    const vec3 nearStart = vec3(1.00, 5.5, 22.0);
    const vec3 nearEnd = vec3(1.75, 8.0, 27.0);
    const vec3 farStart = vec3(5.5, 22.0, 58.0);
    const vec3 farEnd = vec3(8.0, 27.0, 82.0);
    for (int axis = 0; axis < 2; ++axis) {
        float axisWeight = axisWeights[axis];
        float rate = acrossRay[axis];
        if (axisWeight <= 0.0 || abs(rate) < 0.001) continue;
        float direction = sign(rate);
        for (int tier = 0; tier < 3; ++tier) {
            if (depthLimit <= nearStart[tier]) break;
            float stepSize = planeSpacing[tier];
            float first = (columnOrigin[axis] + rate * nearStart[tier]) / stepSize - 0.5;
            // Fixed plane IDs keep the same rain visible when the viewpoint moves.
            float plane = direction > 0.0 ? ceil(first) : floor(first);
            float limit = min(depthLimit, farEnd[tier]);
            for (int i = 0; i < 4; ++i, plane += direction) {
                float along = ((plane + 0.5) * stepSize - columnOrigin[axis]) / rate;
                if (along >= limit) break;
                float visibility = axisWeight * smoothstep(nearStart[tier], nearEnd[tier], along)
                                 * (1.0 - smoothstep(farStart[tier], farEnd[tier], along))
                                 * (1.0 - smoothstep(auramRainMistStart, auramRainStreakEnd, along))
                                 * smoothstep(0.0, 0.45, depthLimit - along);
                if (visibility <= 0.0) continue;
                vec2 planeSeed = vec2(17.31, 23.47) * vec2(float(axis) + plane * 0.37, float(tier) - plane * 0.61);
                vec3 position = origin + ray * along;
                auramTraceRainPlane(sampleHit, position, windSlope, along, detailRadius[tier],
                                    pixelWidth, visibility, planeSeed);
            }
        }
    }
    return sampleHit;
}

vec3 auramRainLight(vec3 worldPosition) {
    float skyExposure = clamp(float(eyeBrightnessSmooth.y) / 240.0, 0.0, 1.0);
    float torchExposure = clamp(float(eyeBrightnessSmooth.x) / 240.0, 0.0, 1.0);
    vec3 blockLight = vec3(1.0, 0.46, 0.18) * (0.12 * torchExposure * torchExposure);
    #ifdef IS_LPV_ENABLED
        vec3 cell = GetLpvPosition(worldPosition - cameraPosition);
        vec3 edge = min(cell, vec3(LpvSize3) - cell);
        float inside = smoothstep(0.5, 4.0, min(edge.x, min(edge.y, edge.z)));
        if (inside > 0.0) {
            vec4 light = SampleLpvLinear(cell);
            blockLight = mix(blockLight, GetLpvBlockLight(light), inside);
            skyExposure = mix(skyExposure, GetLpvSkyLight(light), inside);
        }
    #endif
    // The sky LUT contains the pack's time-of-day and cloud-tinted ambient light.
    vec3 sky = max(texelFetch2D(colortex4, ivec2(0, 37), 0).rgb, vec3(0.0));
    return blockLight * 0.075 + sky * (skyExposure * 0.25);
}

vec3 auramResolveRain(vec3 color, vec2 uv, float sceneLod) {
    vec4 viewRay = auramRainViewRay(uv);
    mat3 viewToWorld = mat3(gbufferModelViewInverse);
    vec3 ray = viewToWorld * viewRay.xyz;
    vec3 origin = cameraPosition + gbufferModelViewInverse[3].xyz;
    AuramRainSample drops = auramTraceRain(origin, ray, viewRay.w);
    if (drops.distance == 0.0) return color;

    float blindDistance = drops.distance * (blindness * 0.2);
    float visibility = mix(1.0, exp(-5.0 * blindDistance * blindDistance), blindness);
    float darkDistance = drops.distance * (darknessFactor * 0.07);
    visibility *= mix(1.0, max(0.0, 1.0 - darknessLightFactor * 2.0)
                           * clamp(1.0 - darkDistance * darkDistance, 0.0, 1.0), darknessFactor);
    vec3 lit = auramRainLight(origin + ray * drops.distance);
    vec3 refracted = color;
    float highlight = 1.4;
    if (drops.rain > 0.005) {
        vec3 normal = transpose(viewToWorld) * (drops.normal / drops.rain);
        // A lit rim and a darker edge keep streaks legible against flat sky and fog.
        highlight = mix(0.90, 1.90, smoothstep(-0.65, 0.65, dot(normal.xy, vec2(-0.6, 0.8))));
        vec2 offset = normal.xy * texelSize * (1.7 + 1.0 * drops.rain);
        vec2 warpedUV = clamp(uv + offset, 0.5 * texelSize, 1.0 - 0.5 * texelSize);
        float warpedDepth = auramRainViewRay(warpedUV).w;
        if (warpedDepth < 0.0 || warpedDepth > drops.distance) {
            refracted = texture2DLod(colortex5, warpedUV, sceneLod).rgb;
        }
    }

    color = mix(color, refracted, drops.rain * visibility);
    // Against a bright sky, droplets slightly dim the scene along the streak.
    float extinction = mix(0.14, 0.42, smoothstep(-0.05, 0.27, sunElevation));
    color *= 1.0 - extinction * drops.rain * visibility;
    return color + lit * (0.80 * highlight * drops.rain + 1.3 * drops.snow) * visibility;
}
