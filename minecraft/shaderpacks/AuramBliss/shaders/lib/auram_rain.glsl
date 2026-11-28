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

float auramRainStreak(vec3 position, vec2 slope, float heightFromCamera, float spacing,
                      float along, float pixelRadius,
                      float intensity, bool snow, vec2 layerOffset, out vec3 normal) {
    normal = vec3(0.0);
    float speed = snow ? 4.0 : 25.0;
    float period = snow ? 1.45 : max(2.5, spacing * 5.5);
    float falling = (position.y + auramWeatherTime * speed) / period;
    float phase = fract(falling);

    // Keep the streak inside its falling row so it fades out before the next row.
    float extent = snow ? min(0.27, 0.11 + along * 0.0018)
                        : clamp(0.26 + along * 0.028, 0.26, 1.10);
    float halfLength = min(extent / period, 0.28);
    if (phase < 0.40 - halfLength || phase > 0.60 + halfLength) return 0.0;

    // Shear around camera height to avoid large shifts when the wind changes.
    // The grid stays constant along the drop's velocity (slope.x, -1, slope.y).
    vec2 grid = (position.xz + slope * heightFromCamera) / spacing + layerOffset;
    vec2 cell = floor(grid) + floor(falling) * vec2(0.703125, 0.4140625);
    float seed = auramRainHash(cell);
    float coverage = smoothstep(seed * 0.88 + 0.035, seed * 0.88 + 0.135, intensity);
    if (coverage <= 0.0) return 0.0;

    vec2 center = 0.24 + 0.52 * vec2(auramRainHash(cell + 13.7), auramRainHash(cell - 28.3));
    vec2 offset = fract(grid) - center;
    float core = (snow ? 0.11 : 0.043) * mix(0.72, 1.20, seed);
    float radius = length(offset);
    float aa = min(0.06, pixelRadius);
    float across = 1.0 - smoothstep(max(core - aa, core * 0.30), core + aa, radius);
    if (across <= 0.0) return 0.0;

    float head = mix(0.40, 0.60, seed);
    float height = (phase - head) / halfLength;
    float streak = 1.0 - smoothstep(snow ? 0.20 : 0.45, 1.0, abs(height));
    normal = vec3(offset.x, dot(offset, slope), offset.y) / max(radius, 0.025);
    return across * streak * coverage * min(1.0, core / max(aa, 0.001));
}

AuramRainSample auramTraceRain(vec3 origin, vec3 ray, float surfaceDistance) {
    AuramRainSample sampleHit = AuramRainSample(0.0, 0.0, 0.0, vec3(0.0));
    if (surfaceDistance >= 0.0 && surfaceDistance <= 1.65) return sampleHit;

    vec2 wind = auramSampleWeather(origin.xz).xy;
    // One wind vector for the near field keeps neighboring streaks parallel.
    vec2 windSlope = wind * (0.70 / max(1.0, length(wind)));
    float pixelWidth = 2.0 * texelSize.y * abs(gbufferProjectionInverse[1].y);
    float along = 1.65;
    for (int band = 0; band < 7; ++band, along *= 1.80) {
        if (surfaceDistance >= 0.0 && along >= surfaceDistance) break;
        vec3 position = origin + ray * along;
        float precipitation = auramSampleWeather(position.xz).w;
        bool snow = precipitation < 0.0;
        float intensity = abs(precipitation);
        #if defined VOLUMETRIC_CLOUDS && defined CloudLayer0
            intensity *= 1.0 - smoothstep(float(CloudLayer0_height) + 18.0,
                                          float(CloudLayer0_height) + 62.0, position.y);
        #endif
        if (intensity <= 0.035) continue;

        float spacing = max(snow ? 0.62 : 0.36, along * 0.015);
        float pixelRadius = along * pixelWidth / spacing;
        vec2 slope = windSlope * (snow ? 0.55 : 1.0);
        float heightFromCamera = ray.y * along;
        vec3 normal;
        float alpha = auramRainStreak(position, slope, heightFromCamera, spacing, along, pixelRadius,
                                      intensity, snow, vec2(float(band) * 7.31, 0.0), normal);
        if (!snow && intensity > 0.35) {
            vec3 extraNormal;
            float extra = auramRainStreak(position, slope, heightFromCamera, spacing * 0.64, along, pixelRadius / 0.64,
                                          (intensity - 0.35) / 0.65, false,
                                          vec2(float(band) * 4.83 + 51.17, 23.43), extraNormal);
            normal = (normal * alpha + extraNormal * extra) / max(alpha + extra, 0.001);
            alpha += (1.0 - alpha) * extra;
        }
        if (alpha < 0.002 || auramRainRoof(position)) continue;

        if (surfaceDistance >= 0.0) alpha *= smoothstep(0.0, 0.45, surfaceDistance - along);
        alpha *= (snow ? 0.42 : 0.56) * (1.0 - smoothstep(10.0, 66.0, along) * 0.75);
        if (sampleHit.distance == 0.0) sampleHit.distance = along;
        if (snow) {
            sampleHit.snow += (1.0 - sampleHit.snow) * alpha;
        } else {
            float added = (1.0 - sampleHit.rain) * alpha;
            sampleHit.rain += added;
            sampleHit.normal += added * normal;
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
    if (drops.rain > 0.005) {
        vec3 normal = transpose(viewToWorld) * (drops.normal / drops.rain);
        vec2 offset = normal.xy * texelSize * (1.5 + 0.8 * drops.rain);
        vec2 warpedUV = clamp(uv + offset, 0.5 * texelSize, 1.0 - 0.5 * texelSize);
        float warpedDepth = auramRainViewRay(warpedUV).w;
        if (warpedDepth < 0.0 || warpedDepth > drops.distance) {
            refracted = texture2DLod(colortex5, warpedUV, sceneLod).rgb;
        }
    }

    color = mix(color, refracted, drops.rain * visibility);
    // Against a bright sky, droplets slightly dim the scene along the streak.
    float extinction = mix(0.08, 0.29, smoothstep(-0.05, 0.27, sunElevation));
    color *= 1.0 - extinction * drops.rain * visibility;
    return color + lit * (drops.rain + 1.3 * drops.snow) * visibility;
}
