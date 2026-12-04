#include "/lib/glacio_atmosphere.glsl"

#if defined AURAM_LOCAL_WEATHER && defined VOLUMETRIC_CLOUDS && defined CloudLayer0

const float auramFlashCellSize = 208.0;
#ifdef TWILIGHT_SHADER
    const float auramFlashFrequency = 2.0;
    const float auramFlashSize = 0.70;
#else
    const float auramFlashFrequency = 1.0;
    const float auramFlashSize = 1.0;
#endif
const float auramFlashRadius = 111.0 * auramFlashSize;
const float auramFlashMinChance = 0.5;

vec3 auramStormPulse(vec3 position, vec2 cell, float base, float thickness, float chance) {
    float seed = auramRainHash(cell + vec2(29.0, 71.0));
    float frequency = auramGlacioDimension ? 4.0 : auramFlashFrequency;
    float period = mix(20.0, 34.0, seed) / (2.10 * frequency);
    float clock = auramWeatherTime / period + seed;
    float age = fract(clock) * period;
    if (age >= 0.49) return vec3(0.0);

    vec2 event = cell + vec2(floor(clock) * 2.13, floor(clock) * 4.37);
    float eventSeed = auramRainHash(event + vec2(92.0, 19.0));
    if (eventSeed < 0.37) return vec3(0.0);
    // Keep the event's position independent of the additional precipitation roll.
    float onset = max(auramFlashMinChance, auramRainHash(event + vec2(61.0, 43.0)));
    if (chance <= onset) return vec3(0.0);
    float fade = smoothstep(onset, min(1.0, onset + 0.08), chance);

    vec2 center = vec2(eventSeed, auramRainHash(event + vec2(31.0, 67.0)));
    center = (cell + mix(vec2(0.36), vec2(0.64), center)) * auramFlashCellSize;
    float coreY = base + thickness * mix(0.54, 0.71, seed);
    vec3 offset = vec3(position.xz - center, (position.y - coreY) * 1.32);
    float reach = 1.0 - smoothstep(10.5 * auramFlashSize, auramFlashRadius, length(offset));

    float first = smoothstep(0.0, 0.024, age) * (1.0 - smoothstep(0.055, 0.21, age));
    float second = smoothstep(0.15, 0.18, age) * (1.0 - smoothstep(0.22, 0.49, age));
    float flash = (first + 0.46 * second) * reach * reach;
    vec3 tint = auramGlacioDimension ? mix(vec3(0.15, 0.48, 1.0), vec3(0.29, 0.67, 1.0), seed)
                                    : mix(vec3(0.30, 0.30, 1.0), vec3(0.64, 0.31, 1.0), seed);
    return tint * (8.97 * flash * fade);
}

vec3 auramStormFlash(vec3 position, float base, float top, float density, float precipitation) {
    float chance = precipitation * precipitation;
    if (chance <= auramFlashMinChance) return vec3(0.0);
    float h = (position.y - base) / (top - base);
    float interior = smoothstep(0.20, 0.50, h) * (1.0 - smoothstep(0.76, 0.96, h))
                   * smoothstep(0.08, 0.39, density);
    if (interior <= 0.0) return vec3(0.0);

    vec2 grid = position.xz / auramFlashCellSize;
    vec2 cell = floor(grid);
    vec2 local = fract(grid);
    vec2 neighbor = sign(local - 0.5);
    vec2 edge = min(local, 1.0 - local);
    const float border = auramFlashRadius / auramFlashCellSize - 0.36;

    // A pulse can cross a scheduling-cell boundary without a cut in its glow.
    vec3 light = auramStormPulse(position, cell, base, top - base, chance);
    if (edge.x < border) light += auramStormPulse(position, cell + vec2(neighbor.x, 0.0), base, top - base, chance);
    if (edge.y < border) light += auramStormPulse(position, cell + vec2(0.0, neighbor.y), base, top - base, chance);
    if (edge.x < border && edge.y < border) light += auramStormPulse(position, cell + neighbor, base, top - base, chance);
    return light * interior;
}

void auramAddRainCurtainCorner(vec2 chunk, float weight, inout vec4 optics, inout vec2 wind, inout float coverage) {
    if (weight <= 0.0) return;
    chunk = clamp(chunk, auramWeatherBounds.xy + 0.5, auramWeatherBounds.zw - 0.5);
    float side = auramWeatherGrid.z;
    // Anchors sit at chunk centers and need only their own tile's update clock.
    vec2 cell = chunk - auramWeatherGrid.xy;
    AuramWeatherSample weather = auramReadWeather(cell, side, auramWeatherAtlasSize(side), true);
    float precipitation = weather.field.w;
    float snowFraction = clamp(weather.detail.y / max(precipitation, 1e-5), 0.0, 1.0);
    float haze = smoothstep(0.22, 0.74, precipitation);
    float downpour = smoothstep(mix(0.68, 0.58, snowFraction), mix(1.0, 0.98, snowFraction), precipitation);
    vec2 density = vec2(mix(0.00020, 0.00058, snowFraction) * haze * haze,
                        mix(0.036, 0.048, snowFraction) * downpour * downpour * downpour) * weight;
    optics += vec4(density, density * snowFraction);
    wind += weather.field.xy * density.y;
    coverage += weight * smoothstep(mix(0.65, 0.58, snowFraction), mix(0.80, 0.74, snowFraction), precipitation);
}

float auramRainCurtainBands(vec3 position, vec2 wind, float cloudBase, float snowFraction) {
    // Stretch the fog along the front, with slow lateral drift and a changing bend.
    float drop = clamp(cloudBase - position.y, 0.0, 185.0);
    vec2 column = position.xz - wind * (drop * 0.19);
    vec2 bands = vec2(dot(column, vec2(0.8, 0.6)), dot(column, vec2(-0.6, 0.8)));
    float bend = sin(bands.y * 0.017 + drop * 0.012 + auramWeatherTime * 0.055);
    bands += vec2(11.0 * bend, drop * 0.23) + auramWeatherTime * vec2(1.05, 0.72);
    float noise = texture2DLod(noisetex, bands / vec2(11264.0, 38912.0), 0.0).b;
    // Powder drifts in softer bands than sheets of falling rain.
    return mix(mix(0.16, 0.34, snowFraction), 1.0,
               smoothstep(mix(0.28, 0.18, snowFraction), mix(0.72, 0.82, snowFraction), noise));
}

vec2 auramRainCurtainDensity(vec3 position, float cloudBase) {
    // Blend extinction on a wider grid. Applying the downpour curve after blending
    // precipitation would push most of the opacity back into a thin rim.
    const float spacing = 5.0; // Chunks between fog samples.
    vec2 chunk = position.xz / 16.0;
    vec2 bend = 1.15 * sin(chunk.yx * vec2(0.17, 0.13) + position.y * vec2(0.023, -0.018));
    vec2 grid = (chunk + bend - 0.5) / spacing;
    vec2 first = floor(grid) * spacing + 0.5;
    vec2 part = fract(grid);
    vec2 middle = first + (part.x > part.y ? vec2(spacing, 0.0) : vec2(0.0, spacing));
    vec4 optics = vec4(0.0); // Haze and dense fog, then the snow portion of each.
    vec2 wind = vec2(0.0);
    float coverage = 0.0;
    auramAddRainCurtainCorner(first, 1.0 - max(part.x, part.y), optics, wind, coverage);
    auramAddRainCurtainCorner(middle, abs(part.x - part.y), optics, wind, coverage);
    auramAddRainCurtainCorner(first + spacing, min(part.x, part.y), optics, wind, coverage);
    if (optics.y <= 0.0) return optics.xz;

    float band = auramRainCurtainBands(position, wind / optics.y, cloudBase, optics.w / optics.y);
    // Dim the fringe where only part of the neighborhood contains a downpour.
    return optics.xz + optics.yw * (band * coverage * coverage);
}

// Trace falling rain in the existing low-resolution scene volume, independent of regular chunk fog range.
void auramComposeRainCurtains(vec3 origin, vec3 ray, float surfaceDistance, float cloudBase,
                            float dither, vec3 ambientLight, vec3 directLight, inout vec4 cloud, inout float cloudDistance) {
    if (!auramWeatherActive || auramWeatherDry) return;

    const float farRain = 2048.0;
    vec3 slabMin = vec3(auramWeatherBounds.x * 16.0, min(-96.0, cloudBase - 160.0), auramWeatherBounds.y * 16.0);
    vec3 slabMax = vec3(auramWeatherBounds.z * 16.0, cloudBase + 25.0, auramWeatherBounds.w * 16.0);
    vec3 inverseRay = mix(vec3(-1.0), vec3(1.0), step(vec3(0.0), ray)) / max(abs(ray), vec3(1e-5));
    vec3 first = (slabMin - origin) * inverseRay;
    vec3 last = (slabMax - origin) * inverseRay;
    vec3 entry = min(first, last);
    vec3 exit = max(first, last);
    float start = max(auramRainMistStart, max(entry.x, max(entry.y, entry.z)));
    float end = min(farRain, min(exit.x, min(exit.y, exit.z)));
    if (surfaceDistance >= 0.0) end = min(end, surfaceDistance);
    if (end <= start) return;

    const int samples = 10;
    const float spacingBias = 128.0;
    const float stepGrowth = 1.31;
    vec2 featherWidth = min(vec2(320.0), (slabMax.xz - slabMin.xz) * 0.36);
    float from = auramRainMistStart;
    float inFront = 0.0;
    float behind = 0.0;
    float frontMoment = 0.0;
    float rearMoment = 0.0;
    vec2 snowDepth = vec2(0.0);
    float split = cloud.a < 0.9999 ? cloudDistance : end;
    for (int i = 0; i < samples; ++i) {
        // Fixed distance intervals keep terrain and the weather window from shifting every sample along the ray.
        float to = i == samples - 1 ? farRain : (from + spacingBias) * stepGrowth - spacingBias;
        if (to > start) {
            float firstSample = max(from, start);
            float lastSample = min(to, end);
            float jitter = mix(0.24, 0.64, smoothstep(110.0, 430.0, firstSample));
            float phase = 0.5 + jitter * (fract(dither + float(i) * 0.618034) - 0.5);
            float distance = mix(firstSample, lastSample, phase);
            vec3 position = origin + ray * distance;
            vec2 margin = min(position.xz - slabMin.xz, slabMax.xz - position.xz);
            vec2 edge = smoothstep(vec2(0.0), featherWidth, margin);
            float coverage = edge.x * edge.y;
            float rainFade = smoothstep(auramRainMistStart, 180.0, distance);
            float snowFade = smoothstep(auramRainMistStart, 130.0, distance);
            float farFade = 1.0 - smoothstep(farRain - 440.0, farRain, distance);
            float heightFade = smoothstep(slabMin.y, slabMin.y + 64.0, position.y)
                             * (1.0 - smoothstep(cloudBase - 62.0, slabMax.y, position.y));
            // Attenuate optical depth after measuring precipitation so the dense-rain threshold doesn't sharpen the feather.
            float visibility = coverage * coverage * farFade * heightFade;
            if (visibility > 0.0) {
                vec2 density = auramRainCurtainDensity(position, cloudBase) * visibility;
                // Snow can fill in closer to the camera than a distant rain curtain.
                float rain = (density.x - density.y) * rainFade * rainFade;
                density.y *= snowFade * snowFade;
                density.x = rain + density.y;
                float midpoint = clamp(split, firstSample, lastSample);
                vec2 lengths = vec2(midpoint - firstSample, lastSample - midpoint);
                float frontDepth = density.x * lengths.x;
                float rearDepth = density.x * lengths.y;
                inFront += frontDepth;
                behind += rearDepth;
                snowDepth += density.y * lengths;
                frontMoment += frontDepth * (firstSample + midpoint) * 0.5;
                rearMoment += rearDepth * (midpoint + lastSample) * 0.5;
            }
        }
        if (to >= end) break;
        from = to;
    }

    float depth = inFront + behind;
    if (depth < 1e-4) return;
    // Rain ahead of the cloud veils it. Rain on the far side only shows through gaps in the cloud.
    // Soften the optical-depth ceiling so nearby strong bands stay distinct at a distance.
    float excess = max(0.0, depth - 1.2);
    float limitedDepth = min(depth, 1.2) + 1.6 * excess / (1.6 + excess);
    float limit = limitedDepth / depth;
    float frontTransmission = exp(-inFront * limit);
    float rearTransmission = exp(-behind * limit);
    float frontOpacity = 1.0 - frontTransmission;
    float rearOpacity = frontTransmission * cloud.a * (1.0 - rearTransmission);
    float visibleCloud = frontTransmission * (1.0 - cloud.a);
    float combinedOpacity = frontOpacity + rearOpacity + visibleCloud;
    vec3 rainLight = ambientLight * vec3(0.38, 0.45, 0.55);
    vec2 snowShare = snowDepth / max(vec2(inFront, behind), vec2(1e-5));
    float snowOpacity = dot(vec2(frontOpacity, rearOpacity), snowShare);
    // Powder scatters the same sun or moon light as the scene. There is no emission floor.
    vec3 snowLight = auramSnowScatter(ambientLight * 1.45 + directLight * 0.24);
    cloud.rgb = cloud.rgb * frontTransmission + rainLight * (frontOpacity + rearOpacity - snowOpacity)
              + snowLight * snowOpacity;
    cloud.a *= frontTransmission * rearTransmission;
    cloudDistance = (visibleCloud * cloudDistance
                   + frontOpacity * (frontMoment / max(inFront, 1e-5))
                   + rearOpacity * (rearMoment / max(behind, 1e-5))) / max(combinedOpacity, 1e-5);
}

#endif
