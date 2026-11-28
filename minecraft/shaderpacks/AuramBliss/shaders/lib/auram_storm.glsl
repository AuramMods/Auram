#if defined AURAM_LOCAL_WEATHER && defined VOLUMETRIC_CLOUDS && defined CloudLayer0

vec3 auramStormFlash(vec3 position, float cloudBase, float storm) {
    // Each world-space cell has its own schedule and a light contained inside it.
    const float cellSize = 208.0;
    vec2 grid = position.xz / cellSize;
    vec2 cell = floor(grid);
    float seed = auramRainHash(cell + vec2(29.0, 71.0));
    float period = mix(20.0, 34.0, seed);
    float clock = auramWeatherTime / period + seed;
    float age = fract(clock) * period;
    if (age >= 0.49) return vec3(0.0);

    vec2 event = cell + vec2(floor(clock) * 2.13, floor(clock) * 4.37);
    float eventSeed = auramRainHash(event + vec2(92.0, 19.0));
    if (eventSeed < 0.37) return vec3(0.0);

    vec2 center = vec2(eventSeed, auramRainHash(event + vec2(31.0, 67.0)));
    center = mix(vec2(0.36), vec2(0.64), center);
    vec3 offset = vec3((fract(grid) - center) * cellSize, position.y - cloudBase - 32.0 - 32.0 * seed);
    offset.z *= 1.32;
    float reach = 1.0 - smoothstep(7.0, 74.0, length(offset));

    float first = smoothstep(0.0, 0.024, age) * (1.0 - smoothstep(0.055, 0.21, age));
    float second = smoothstep(0.15, 0.18, age) * (1.0 - smoothstep(0.22, 0.49, age));
    float flash = (first + 0.46 * second) * reach * reach * smoothstep(0.42, 0.90, storm);
    vec3 tint = mix(vec3(0.30, 0.30, 1.0), vec3(0.64, 0.31, 1.0), seed);
    return tint * (4.6 * flash);
}

// Trace falling rain in the existing low-resolution scene volume, independent of regular chunk fog range.
void auramComposeRainCurtains(vec3 origin, vec3 ray, float surfaceDistance, float cloudBase,
                            float dither, vec3 ambientLight, inout vec4 cloud, inout float cloudDistance) {
    if (!auramWeatherActive) return;

    const float nearRain = 42.0;
    const float farRain = 2048.0;
    vec3 slabMin = vec3(auramWeatherBounds.x * 16.0, min(-96.0, cloudBase - 160.0), auramWeatherBounds.y * 16.0);
    vec3 slabMax = vec3(auramWeatherBounds.z * 16.0, cloudBase + 17.0, auramWeatherBounds.w * 16.0);
    vec3 inverseRay = mix(vec3(-1.0), vec3(1.0), step(vec3(0.0), ray)) / max(abs(ray), vec3(1e-5));
    vec3 first = (slabMin - origin) * inverseRay;
    vec3 last = (slabMax - origin) * inverseRay;
    vec3 entry = min(first, last);
    vec3 exit = max(first, last);
    float start = max(nearRain, max(entry.x, max(entry.y, entry.z)));
    float end = min(farRain, min(exit.x, min(exit.y, exit.z)));
    if (surfaceDistance >= 0.0) end = min(end, surfaceDistance);
    if (end <= start) return;

    const int samples = 10;
    const float spacingBias = 70.0;
    float stepGrowth = pow((end + spacingBias) / (start + spacingBias), 1.0 / float(samples));
    float from = start;
    float inFront = 0.0;
    float behind = 0.0;
    float frontMoment = 0.0;
    float rearMoment = 0.0;
    float split = cloud.a < 0.9999 ? cloudDistance : end;
    for (int i = 0; i < samples; ++i) {
        float to = i == samples - 1 ? end : (from + spacingBias) * stepGrowth - spacingBias;
        float phase = mix(0.20, 0.80, fract(dither + float(i) * 0.618034));
        float distance = mix(from, to, phase);
        vec3 position = origin + ray * distance;
        vec4 weather = auramSampleWeather(position.xz);
        float rain = smoothstep(0.045, 0.76, abs(weather.w));
        if (rain > 0.0) {
            float drop = clamp(cloudBase - position.y, 0.0, 185.0);
            vec2 column = position.xz - weather.xy * (drop * 0.19);
            vec2 fall = vec2(0.00020, 0.00038) * (position.y + auramWeatherTime * 16.0);
            float streaks = texture2DLod(noisetex, column / vec2(330.0, 465.0) + fall, 0.0).r;
            float curtain = mix(0.22, 1.0, smoothstep(0.26, 0.72, streaks));
            float heightFade = 1.0 - smoothstep(cloudBase - 35.0, cloudBase + 17.0, position.y);
            float visibility = smoothstep(nearRain, 112.0, distance)
                             * (1.0 - smoothstep(farRain - 240.0, farRain, distance));
            float density = 0.016 * rain * curtain * heightFade * visibility;
            float midpoint = clamp(split, from, to);
            float frontDepth = density * (midpoint - from);
            float rearDepth = density * (to - midpoint);
            inFront += frontDepth;
            behind += rearDepth;
            frontMoment += frontDepth * (from + midpoint) * 0.5;
            rearMoment += rearDepth * (midpoint + to) * 0.5;
        }
        from = to;
        if (inFront >= 2.2) break;
    }

    float depth = inFront + behind;
    if (depth < 1e-4) return;
    // Rain ahead of the cloud veils it. Rain on the far side only shows through gaps in the cloud.
    float limit = min(1.0, 1.65 / depth);
    float frontTransmission = exp(-inFront * limit);
    float rearTransmission = exp(-behind * limit);
    float frontOpacity = 1.0 - frontTransmission;
    float rearOpacity = frontTransmission * cloud.a * (1.0 - rearTransmission);
    float visibleCloud = frontTransmission * (1.0 - cloud.a);
    float combinedOpacity = frontOpacity + rearOpacity + visibleCloud;
    vec3 rainLight = ambientLight * vec3(0.48, 0.57, 0.72);
    cloud.rgb = cloud.rgb * frontTransmission + rainLight * (frontOpacity + rearOpacity);
    cloud.a *= frontTransmission * rearTransmission;
    cloudDistance = (visibleCloud * cloudDistance
                   + frontOpacity * (frontMoment / max(inFront, 1e-5))
                   + rearOpacity * (rearMoment / max(behind, 1e-5))) / max(combinedOpacity, 1e-5);
}

#endif
