uniform sampler2D colortex4;
uniform vec3 cameraPosition;
uniform mat4 gbufferProjection;
uniform float sunElevation;
uniform float blindness;
uniform float darknessFactor;
uniform float darknessLightFactor;
#if defined AURAM_FLOW_WEATHER && defined AURAM_FLOW_V1 && (defined TAA || defined AURAM_FLOW_CAMERA_V1)
    #define AURAM_FLOW_PRECIPITATION
    uniform sampler2D colortex2;
    vec4 auramFlowWeather;
    vec3 auramFlowFall;
#endif
#include "/lib/auram_weather_particles.glsl"
#include "/lib/auram_cube_clouds.glsl"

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


const float auramPrecipitationColumnScale = 0.70710678;

float auramPrecipitationDaylight() {
    return smoothstep(-0.05, 0.27, sunElevation);
}

vec2 auramRainColumn(vec3 position, vec2 slope) {
    return position.xz + slope * (position.y - 128.0);
}

vec4 auramRainPlaneCoordinates(vec2 column) {
    return vec4(column, vec2(column.x + column.y, column.y - column.x) * auramPrecipitationColumnScale);
}

float auramRainStreak(vec3 position, vec2 slope, float spacing,
                      float bandRadius, float pixelRadius, float intensity, float density,
                      vec2 layerOffset, float sceneClearance, inout float roofClearance, out vec3 normal) {
    normal = vec3(0.0);
    // Double spacing on both axes to put a quarter as many streaks on each plane.
    vec2 grid = auramRainColumn(position, slope) / (2.0 * spacing) + layerOffset;
    vec2 column = floor(grid);
    float columnPhase = auramRainHash(column + vec2(19.19, 83.17));
    float depth = min(bandRadius, 40.0);
    // Keep the fall cadence tied to drop size, independent of how far apart the columns are.
    float period = max(4.8 + depth * 0.035, (spacing / auramPrecipitationColumnScale) * 8.4);
    float falling = (position.y + auramWeatherTime * 25.0) / period + columnPhase;
    float phase = fract(falling);

    // Leave room for the tapered ends to fade before each column's next drop.
    float extent = mix(0.59 + depth * 0.022, 1.55 + depth * 0.035, intensity);
    float halfLength = 0.5 * min(extent / period, 0.43);
    if (phase < 0.45 - halfLength || phase > 0.55 + halfLength) return 0.0;

    vec2 cell = column + floor(falling) * vec2(0.703125, 0.4140625);
    float seed = auramRainHash(cell);
    float onset = seed * 0.80 + 0.035;
    float coverage = smoothstep(onset, onset + 0.16, density);
    float height = (phase - mix(0.45, 0.55, seed)) / (halfLength * mix(0.85, 1.0, seed));
    if (coverage <= 0.0 || abs(height) >= 1.0) return 0.0;

    // Fade a stable half of the streaks as each layer reaches peak rain.
    if (intensity > 0.55 && auramRainHash(cell + vec2(42.17, 97.63)) < 0.5) {
        coverage *= 1.0 - smoothstep(0.55, 0.95, intensity);
        if (coverage <= 0.0) return 0.0;
    }

    vec2 center = 0.24 + 0.52 * vec2(auramRainHash(cell + 13.7), auramRainHash(cell - 28.3));
    // Measure the profile in the original units so sparser columns still contain the same size drops.
    vec2 offset = (fract(grid) - center) * 2.0;
    // Rain has a bright head and a tapered tail.
    float taper = mix(1.0, 0.58, smoothstep(-0.20, 1.0, height));
    float core = 0.045 * mix(0.72, 1.20, seed) * taper;
    float aa = min(0.06, pixelRadius);
    float inner = max(core - max(aa, core * 0.44), core * 0.30);
    float outer = core + aa;
    float blurRadius = max(core * 2.0, outer * 1.48);
    float radiusSquared = dot(offset, offset);
    const float maxHalo = 0.43;
    if (radiusSquared >= maxHalo * maxHalo) return 0.0;
    // Only fetch the height once for a plane with a possible hit.
    if (roofClearance == 3.0) roofClearance = min(auramRainRoofClearance(position), 2.0);
    float clearance = min(sceneClearance, roofClearance);
    if (clearance <= 0.0) return 0.0;
    // Use visible depth for the actual surface and the height map for ground under shallow views.
    float contactBlur = 1.0 - smoothstep(0.0, 1.0, clearance);
    blurRadius *= mix(1.0 + 0.08 * auramPrecipitationDaylight(), 1.8, contactBlur);
    // Both halo limits fit inside the doubled column.
    float haloRadius = min(blurRadius * 1.65, mix(0.23, maxHalo, contactBlur));
    float haloRadiusSquared = haloRadius * haloRadius;
    float haloProfile = 1.0 - radiusSquared / haloRadiusSquared;
    if (haloProfile <= 0.0) return 0.0;
    float blurRadiusSquared = blurRadius * blurRadius;
    float profile = max(1.0 - radiusSquared / blurRadiusSquared, 0.0);
    // Move some opacity into the halo while keeping the integrated cross-section constant.
    float bodyShare = mix(0.72, 0.34, contactBlur);
    float body = bodyShare * profile * profile / blurRadiusSquared;
    float halo = (1.0 - bodyShare) * haloProfile * haloProfile / haloRadiusSquared;
    float edgeWidth = outer - inner;
    float area = inner * outer + 0.30 * edgeWidth * edgeWidth;
    float across = 3.0 * area * (body + halo);

    float streak = auramStreakEnvelope(height);
    // Only the body contributes a refracting rim.
    float refractionWeight = (body / (body + halo)) * (1.0 - contactBlur);
    normal = vec3(offset.x, dot(offset, slope), offset.y) * (refractionWeight / max(sqrt(radiusSquared), 0.025));
    return across * streak * coverage * min(1.0, core / max(aa, 0.001)) * smoothstep(0.0, 0.22, clearance);
}

// A crystalline mask is only needed for flakes that cover several pixels.
float auramSnowCrystal(vec3 offset, float pixelRatio, float seed) {
    float detail = 1.0 - smoothstep(0.24, 0.52, pixelRatio);
    if (detail <= 0.0) return 1.0;

    vec2 shape = vec2(dot(offset, gbufferModelViewInverse[0].xyz),
                      dot(offset, gbufferModelViewInverse[1].xyz));
    float angle = seed * 6.283185;
    float c = cos(angle);
    float s = sin(angle);
    shape = mat2(c, -s, s, c) * shape;
    float arm = min(abs(shape.y), min(abs(dot(shape, vec2(0.8660254, 0.5))),
                                     abs(dot(shape, vec2(0.8660254, -0.5)))));
    float crystal = 1.0 - smoothstep(0.04, 0.30 + pixelRatio * 0.6, arm);
    return mix(1.0, 0.90 + 0.10 * crystal, detail);
}

float auramSnowFlake(vec3 position, float spacing, float pixelWidth,
                     float nearBlur, vec2 layerOffset, out float onset) {
    onset = 0.0;
    vec2 grid = position.xz / spacing + layerOffset;
    vec2 column = floor(grid);
    vec2 group = floor(column * 0.5);
    float groupSeed = auramRainHash(group + vec2(17.4, 43.1));
    const float period = 0.26;
    // Adjacent columns share one flake per slot in the falling frame.
    float slot = position.y / period + groupSeed;
    float height = (fract(slot) - 0.5) * period;
    float feather = min(spacing * 0.052, pixelWidth * 0.58) + spacing * 0.031 * nearBlur;
    float blur = min(4.0 * feather, spacing * 0.15);
    if (abs(height) > length(vec2(spacing * 0.104, blur))) return 0.0;

    vec2 cell = group + floor(slot) * vec2(0.421875, 0.796875);
    vec2 member = column - 2.0 * group;
    // Each falling slot picks a fresh column within the group.
    float picked = floor(4.0 * auramRainHash(cell + vec2(8.43, 26.19)));
    if (dot(member, vec2(1.0, 2.0)) != picked) return 0.0;
    float seed = auramRainHash(cell + vec2(23.0, 61.0));
    onset = seed * 0.76 + 0.025;

    vec2 center = 0.32 + 0.36 * vec2(auramRainHash(cell + 13.7), auramRainHash(cell - 28.3));
    float core = spacing * mix(0.052, 0.104, seed);
    // Spread the flake's brightness over the wider footprint.
    float radius = length(vec2(core, blur));
    float coreWeight = core * core / (radius * radius);
    vec2 offset = (fract(grid) - center) * spacing;
    vec3 local = vec3(offset.x, height, offset.y) / radius;
    float distanceSquared = dot(local, local);
    if (distanceSquared >= 1.0) return 0.0;

    float pixelRatio = pixelWidth / core;
    float falloff = 1.0 - distanceSquared;
    float profile = falloff * falloff * mix(1.0, falloff, nearBlur);
    return profile * auramSnowCrystal(local, pixelRatio, seed) * coreWeight
         * min(1.0, 1.35 / max(pixelRatio, 0.001));
}

vec2 auramPrecipitationAmounts(AuramWeatherSample weather) {
    return vec2(max(0.0, weather.field.w - weather.detail.y), weather.detail.y);
}

void auramTracePrecipitationPlane(inout AuramRainSample sampleHit, vec3 position, vec2 windSlope,
                                  float along, float bandRadius, float pixelWidth, float visibility,
                                  vec2 planeSeed, vec2 precipitation, float sceneClearance,
                                  bool snow, float snowAlpha, float snowOnset, bool checkRoofEarly,
                                  inout bool otherPhase) {
    #if defined VOLUMETRIC_CLOUDS && defined CloudLayer0
        float height = position.y;
        if (auramCubeViewFace != 0) {
            // Evaluate the streak on the same rounded shell and compressed height scale as the deck.
            vec3 camera = cloudCubeCamera();
            float center = auramCloudCenterHeight(cameraPosition.y, camera);
            float core = auramCloudCore(center);
            vec3 point = camera + cubeFieldDirection(position - cameraPosition);
            float altitude = center + core + length(auramCloudNormalVector(point, core));
            height = auramProfileCloudBase + (altitude - auramCubeCloudBase) / auramCubeCloudHeightScale;
        }
        precipitation *= 1.0 - smoothstep(float(CloudLayer0_height) + 18.0,
                                          float(CloudLayer0_height) + 62.0, height);
    #endif
    otherPhase = otherPhase || (snow ? precipitation.x : precipitation.y) > 0.035;
    float intensity = snow ? precipitation.y : precipitation.x;
    if (intensity <= 0.035) return;

    float alpha;
    vec3 normal = vec3(0.0);
    if (snow) {
        alpha = snowAlpha * smoothstep(snowOnset, snowOnset + 0.17, intensity);
        if (alpha < 0.0005 || auramRainRoofClearance(position) < 0.0) return;
    } else {
        float spacing = max(0.36, bandRadius * 0.015) * auramPrecipitationColumnScale;
        float pixelRadius = along * pixelWidth / spacing;
        if (checkRoofEarly && auramRainRoofClearance(position) <= 0.0) return;
        float roofClearance = 3.0;
        alpha = auramRainStreak(position, windSlope, spacing, bandRadius, pixelRadius,
                                intensity, intensity, planeSeed, sceneClearance, roofClearance, normal);
        // Add independent grids as the storm strengthens.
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
                                          offset, sceneClearance, roofClearance, extraNormal);
            float added = (1.0 - alpha) * extra;
            normal = (normal * alpha + extraNormal * added) / max(alpha + added, 0.001);
            alpha += added;
        }
        if (alpha < 0.002) return;
    }

    float farFade = smoothstep(10.0, 66.0, along);
    #ifdef AURAM_FLOW_PRECIPITATION
        if (sampleHit.distance == 0.0 || along < sampleHit.distance) {
            auramFlowFall = vec3(windSlope.x, -1.0, windSlope.y) * (snow ? vec3(1.0, 2.1, 1.0) : vec3(25.0));
        }
    #endif
    sampleHit.distance = sampleHit.distance == 0.0 ? along : min(sampleHit.distance, along);
    if (snow) {
        alpha *= visibility * 0.56 * (1.0 - 0.62 * farFade);
        sampleHit.snow += (1.0 - sampleHit.snow) * alpha;
    } else {
        // Keep sparse drizzle visible after distributing it across all four directions.
        float drizzle = 1.0 - intensity;
        float layerOpacity = 0.76 + 0.78 * drizzle * drizzle;
        alpha *= visibility * layerOpacity * (1.0 - 0.55 * farFade);
        float added = (1.0 - sampleHit.rain) * alpha;
        sampleHit.rain += added;
        sampleHit.normal += added * normal;
    }
}

bool auramTracePrecipitation(inout AuramRainSample sampleHit, vec3 origin, vec3 ray,
                             float surfaceDistance, vec2 windSlope, vec2 localPrecipitation, bool snow) {
    vec4 columnOrigin;
    vec4 acrossRay;
    vec4 axisWeights;
    const mat3 snowAxes = mat3(vec3(0.81649658, 0.57735027, 0.0),
                              vec3(-0.40824829, 0.57735027, 0.70710678),
                              vec3(-0.40824829, 0.57735027, -0.70710678));
    vec3 fallOffset = vec3(0.0);
    if (snow) {
        // Move the tilted planes with the flakes so they stay visible as they fall.
        fallOffset.y = auramWeatherTime * 2.1;
        columnOrigin = vec4((origin + fallOffset) * snowAxes, 0.0);
        acrossRay = vec4(ray * snowAxes, 0.0);
        vec3 rate = abs(acrossRay.xyz);
        vec3 weight = rate * smoothstep(vec3(0.22), vec3(0.52), rate);
        // Intersection frequency varies with the view angle, so normalize the combined density.
        axisWeights = vec4(weight / max(dot(rate, weight), 0.001), 0.0);
    } else {
        columnOrigin = auramRainPlaneCoordinates(auramRainColumn(origin, windSlope));
        acrossRay = auramRainPlaneCoordinates(ray.xz + windSlope * ray.y);
        vec4 across = abs(acrossRay);
        vec2 weights = smoothstep(vec2(-0.23), vec2(0.23),
                                  (across.xz - across.yw) / max(length(acrossRay.xy), 0.001));
        axisWeights = vec4(weights.x, 1.0 - weights.x, weights.y, 1.0 - weights.y);
    }
    bool otherPhase = false;
    float pixelWidth = 2.0 * texelSize.y * abs(gbufferProjectionInverse[1].y);
    float depthLimit = surfaceDistance < 0.0 ? auramRainStreakEnd : min(surfaceDistance, auramRainStreakEnd);
    const vec3 planeSpacing = vec3(2.35, 7.5, 23.0);
    const vec3 detailRadius = vec3(4.0, 14.0, 38.0);
    const vec3 nearStart = vec3(1.00, 5.5, 22.0);
    const vec3 nearEnd = vec3(1.75, 8.0, 27.0);
    const vec3 farStart = vec3(5.5, 22.0, 58.0);
    const vec3 farEnd = vec3(8.0, 27.0, 82.0);
    // Share these half-chunk taps across all rain planes and interpolate between them.
    const float weatherStep = 8.0;
    vec2 rainWeather[int(ceil(auramRainStreakEnd / weatherStep)) + 1];
    if (!snow) {
        rainWeather[0] = localPrecipitation;
        for (int sampleIndex = 1; sampleIndex < rainWeather.length(); ++sampleIndex) {
            float previousDistance = float(sampleIndex - 1) * weatherStep;
            if (previousDistance >= depthLimit) break;
            vec2 weatherPosition = origin.xz + ray.xz * (float(sampleIndex) * weatherStep);
            rainWeather[sampleIndex] = auramPrecipitationAmounts(auramSampleWeather(weatherPosition, true));
        }
    }
    bool checkRoofEarly = !snow && auramRainRoofClearance(origin) <= 0.0;
    int subdivisions = snow ? 4 : 2;
    for (int axis = 0; axis < (snow ? 3 : 4); ++axis) {
        float axisWeight = axisWeights[axis];
        float rate = acrossRay[axis];
        if (axisWeight <= 0.0 || abs(rate) < 0.001) continue;
        float direction = sign(rate);
        float planeOffset = !snow && axis >= 2 ? 0.25 : 0.5;
        vec3 windOnPlane = vec3(0.0);
        if (snow) {
            vec3 planeNormal = snowAxes[axis];
            vec3 horizontalWind = vec3(windSlope.x, 0.0, windSlope.y);
            windOnPlane = horizontalWind - planeNormal * dot(horizontalWind, planeNormal);
        }
        for (int tier = 0; tier < 3; ++tier) {
            if (depthLimit <= nearStart[tier]) break;
            float stepSize = planeSpacing[tier] / float(subdivisions);
            float first = (columnOrigin[axis] + rate * nearStart[tier]) / stepSize - planeOffset;
            // Fixed plane IDs keep the particles in world space when the viewpoint moves.
            float plane = direction > 0.0 ? ceil(first) : floor(first);
            float limit = min(depthLimit, farEnd[tier]);
            for (int i = 0; i < 4 * subdivisions; ++i, plane += direction) {
                float along = ((plane + planeOffset) * stepSize - columnOrigin[axis]) / rate;
                if (along >= limit) break;
                float visibility = axisWeight * smoothstep(nearStart[tier], nearEnd[tier], along)
                                 * (1.0 - smoothstep(farStart[tier], farEnd[tier], along))
                                 * (1.0 - smoothstep(auramRainMistStart, auramRainStreakEnd, along));
                if (snow) visibility *= smoothstep(0.0, 0.45, depthLimit - along);
                if (visibility <= 0.0) continue;
                vec2 planeSeed = vec2(17.31, 23.47) * vec2(float(axis) + plane * 0.37, float(tier) - plane * 0.61);
                vec3 position = origin + ray * along;
                float snowAlpha = 0.0;
                float snowOnset = 0.0;
                vec2 precipitation;
                if (snow) {
                    float spacing = max(0.55, detailRadius[tier] * 0.015) * (auramPrecipitationColumnScale * 0.43);
                    float nearBlur = 1.0 - smoothstep(3.0, 11.0, along);
                    // Stagger the fade so each plane can recycle its wind offset out of sight.
                    float seed = auramRainHash(planeSeed);
                    float age = fract(auramWeatherTime / 1.5 + seed);
                    float fade = smoothstep(0.0, 0.12, age) * (1.0 - smoothstep(0.88, 1.0, age));
                    float drift = (age - 0.5) * 1.5;
                    vec3 flurry = cross(snowAxes[axis], vec3(0.0, 1.0, 0.0))
                                * (0.055 * sin(auramWeatherTime * 2.4 + seed * 6.283185));
                    vec3 snowPosition = position + fallOffset - windOnPlane * drift - flurry;
                    snowAlpha = auramSnowFlake(snowPosition, spacing, along * pixelWidth, nearBlur,
                                               planeSeed + vec2(91.7, 15.3), snowOnset);
                    snowAlpha *= (fade / 0.88) * smoothstep(2.75, 5.5, along);
                    // Check for adjacent rain at the original cadence. Empty subdivisions need no atlas lookup.
                    if (snowAlpha < 0.0005 && i % subdivisions != 0) continue;
                    precipitation = auramPrecipitationAmounts(auramSampleWeather(position.xz, true));
                } else {
                    float weatherCell = along / weatherStep;
                    int weatherIndex = int(weatherCell);
                    precipitation = mix(rainWeather[weatherIndex], rainWeather[weatherIndex + 1], fract(weatherCell));
                }
                float sceneClearance = surfaceDistance < 0.0 ? 2.0 : surfaceDistance - along;
                auramTracePrecipitationPlane(sampleHit, position, windSlope, along, detailRadius[tier],
                                              pixelWidth, visibility, planeSeed, precipitation, sceneClearance,
                                              snow, snowAlpha, snowOnset, checkRoofEarly, otherPhase);
            }
        }
    }
    return otherPhase;
}

AuramRainSample auramTraceRain(vec3 origin, vec3 ray, float surfaceDistance, vec2 rainWind) {
    AuramRainSample sampleHit = AuramRainSample(0.0, 0.0, 0.0, vec3(0.0));
    if (auramWeatherDry) return sampleHit;

    AuramWeatherSample local = auramSampleWeather(origin.xz, true);
    vec2 snowWind = local.field.xy;
    vec2 snowSlope = snowWind * (0.70 / max(1.0, length(snowWind)));
    vec2 rainSlope = rainWind * (0.70 / max(1.0, length(rainWind)));
    vec2 precipitation = auramPrecipitationAmounts(local);
    bool snow = precipitation.y > precipitation.x;
    bool mixed = min(precipitation.x, precipitation.y) > 0.035;
    bool otherPhase = auramTracePrecipitation(sampleHit, origin, ray, surfaceDistance,
                                              snow ? snowSlope : rainSlope, precipitation, snow);
    if (mixed || otherPhase) {
        auramTracePrecipitation(sampleHit, origin, ray, surfaceDistance,
                                snow ? rainSlope : snowSlope, precipitation, !snow);
    }
    return sampleHit;
}

void auramPrecipitationLight(vec3 worldPosition, float cameraSky, out vec3 sky, out vec3 blockLight,
                             out float skyExposure) {
    skyExposure = cameraSky;
    float torchExposure = clamp(float(eyeBrightnessSmooth.x) / 240.0, 0.0, 1.0);
    blockLight = vec3(1.0, 0.46, 0.18) * (0.12 * torchExposure * torchExposure);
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
    sky = max(texelFetch2D(colortex4, ivec2(0, 37), 0).rgb, vec3(0.0));
    blockLight *= 0.075;
}

#include "/lib/auram_radiation.glsl"

vec3 auramResolveRain(vec3 color, vec2 uv, float sceneLod, vec2 rainWind) {
    vec4 viewRay = auramWeatherViewRay(uv);
    mat3 viewToWorld = mat3(gbufferModelViewInverse);
    vec3 ray = viewToWorld * viewRay.xyz;
    vec3 origin = cameraPosition + gbufferModelViewInverse[3].xyz;
    AuramRainSample drops = auramTraceRain(origin, ray, viewRay.w, rainWind);
    if (drops.distance == 0.0) return color;

    #ifdef AURAM_FLUX_BACKEND
        vec2 rainWorldXZ = (origin + ray * drops.distance).xz;
        float flux = auramSampleFlux(rainWorldXZ);
        float radiationTint = drops.rain > 0.0 ? auramSampleRadiation(rainWorldXZ) : 0.0;
        float fluxTint = smoothstep(0.020, 0.037, flux) * mix(0.44, 0.88, smoothstep(0.037, 0.25, flux));
    #endif

    float blindDistance = drops.distance * (blindness * 0.2);
    float visibility = mix(1.0, exp(-5.0 * blindDistance * blindDistance), blindness);
    float darkDistance = drops.distance * (darknessFactor * 0.07);
    visibility *= mix(1.0, max(0.0, 1.0 - darknessLightFactor * 2.0)
                           * clamp(1.0 - darkDistance * darkDistance, 0.0, 1.0), darknessFactor);
    const float atmosphericBlend = 0.20;
    float daylight = auramPrecipitationDaylight();
    float rainDaylight = smoothstep(-0.14, 0.10, sunElevation);
    float rainOpacity = drops.rain * visibility * mix(0.60, 1.0, mix(daylight, rainDaylight, atmosphericBlend))
                       * (1.0 - 0.10 * daylight);
    float rim = 0.5;
    if (rainOpacity > 0.0 && drops.rain > 0.005) {
        vec3 normal = transpose(viewToWorld) * (drops.normal / drops.rain);
        // The streak profile bends the scene behind it like a drop of water on the lens.
        rim = smoothstep(-0.65, 0.65, dot(normal.xy, vec2(-0.6, 0.8)));
        if (dot(normal.xy, normal.xy) > 0.0) {
            vec2 offset = normal.xy * texelSize * (mix(1.7, 3.8, rainDaylight) + drops.rain);
            vec2 warpedUV = clamp(uv + offset, 0.5 * texelSize, 1.0 - 0.5 * texelSize);
            float warpedDepth = auramWeatherViewRay(warpedUV).w;
            if (warpedDepth < 0.0 || warpedDepth > drops.distance) {
                color = mix(color, texture2DLod(colortex5, warpedUV, sceneLod).rgb, rainOpacity);
            }
        }
    }

    if (rainOpacity <= 0.0 && drops.snow <= 0.0) return color;

    #ifdef AURAM_FLOW_PRECIPITATION
        if (auramFlowWeather.w >= 1.0 && auramFlowWeather.w <= 3.0 && max(rainOpacity, drops.snow * visibility) > 0.025) {
            vec3 velocity = transpose(viewToWorld) * auramFlowFall;
            float distance = max(0.1, -viewRay.z * drops.distance);
            vec2 rate = vec2(gbufferProjection[0].x, gbufferProjection[1].y) * velocity.xy;
            vec2 backward = -(rate + (uv * 2.0 - 1.0) * velocity.z) * (0.5 / distance);
            auramFlowWeather = vec4(backward, distance, auramFlowFall.y < -10.0 ? 10.0 : 11.0);
        }
    #endif

    float cameraSky = clamp(float(eyeBrightnessSmooth.y) / 240.0, 0.0, 1.0);
    vec3 sky;
    vec3 blockLight;
    float skyExposure;
    auramPrecipitationLight(origin + ray * drops.distance, cameraSky, sky, blockLight, skyExposure);
    // Open-air precipitation retains skylight where the local volume has dark or missing cells.
    float openSky = max(skyExposure, cameraSky);
    if (rainOpacity > 0.0 && rainDaylight > 0.0) {
        // The rim catches sky color over dark terrain while the opposite side softens bright backgrounds.
        vec3 reflectedSky = sky * mix(0.045, 0.16, rim) * mix(0.35, 1.0, openSky);
        const vec3 lumaWeights = vec3(0.2126, 0.7152, 0.0722);
        float skyLuma = max(dot(sky, lumaWeights), 0.10);
        float backlit = smoothstep(0.85, 2.6, dot(color, lumaWeights) / skyLuma);
        float transmission = mix(0.72, 0.91, rim) - 0.19 * backlit;
        vec3 tintedScene = color * transmission + reflectedSky + 0.60 * blockLight;
        #ifdef AURAM_FLUX_BACKEND
            tintedScene = auramTintRadioactiveRain(auramTintFluxLight(tintedScene, fluxTint), radiationTint);
        #endif
        color = mix(color, tintedScene, rainOpacity * rainDaylight);
    }
    vec3 celestialLight = vec3(0.0);
    if (sunElevation < 0.0 || drops.snow > 0.0) {
        // The direct-light LUT follows the sun or moon, including the current moon phase.
        celestialLight = max(texelFetch2D(colortex4, ivec2(6, 37), 0).rgb, vec3(0.0));
    }
    float rainLightingOpacity = rainOpacity * (1.0 - rainDaylight);
    if (rainLightingOpacity > 0.0) {
        float openSkyExtinction = 0.14 * (1.0 - rainDaylight) * (1.0 - 0.65 * openSky);
        float extinction = mix(mix(0.14, 0.42, daylight), openSkyExtinction, atmosphericBlend);
        color *= 1.0 - extinction * rainLightingOpacity;
        vec3 rainSky = sky * mix(0.25, 0.55, rainDaylight);
        if (sunElevation < 0.0) rainSky += celestialLight * (0.16 * (1.0 - rainDaylight));
        rainSky = mix(sky * (skyExposure * 0.25), rainSky * openSky, atmosphericBlend);
        float highlight = mix(0.90, 1.90, rim);
        vec3 rainLight = blockLight + rainSky;
        #ifdef AURAM_FLUX_BACKEND
            rainLight = auramTintRadioactiveRain(auramTintFluxLight(rainLight, fluxTint), radiationTint);
        #endif
        color += rainLight * (0.80 * highlight * mix(1.0, 1.30, daylight)) * rainLightingOpacity;
    }
    if (drops.snow > 0.0) {
        vec3 skyScatter = sky * mix(0.30, 0.95, daylight) + celestialLight * mix(0.70, 0.055, daylight);
        vec3 snowLight = auramSnowScatter(skyScatter) * openSky + 1.8 * blockLight;
        #ifdef AURAM_FLUX_BACKEND
            snowLight = auramTintFluxLight(snowLight, fluxTint);
        #endif
        float flakeScatter = mix(0.78, 0.38, daylight);
        color += snowLight * (drops.snow * visibility * flakeScatter);
    }
    return color;
}
