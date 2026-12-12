#ifndef AURAM_WEATHER_INCLUDED
#define AURAM_WEATHER_INCLUDED

#if defined AURAM_WEATHER_BACKEND && defined OVERWORLD_SHADER && !defined ATUM_SHADER && !defined TWILIGHT_SHADER && !defined MIDNIGHT_SHADER && !defined AETHER_SHADER
#define AURAM_LOCAL_WEATHER
uniform sampler2D auramWeather;
uniform bool auramWeatherActive;
uniform vec3 auramWeatherGrid;
uniform vec4 auramWeatherBounds;
uniform vec3 auramWeatherRoof;
uniform float auramWeatherTime;

vec4 auramSampleWeather(vec2 worldPosition, bool cloudScale, out float lowPressure) {
    lowPressure = 0.0;
    if (!auramWeatherActive) return vec4(0.0);
    float lod = 0.0;
    #ifdef AURAM_WEATHER_CLOUD_LOD
        // Clouds bilinearly sample texels averaged over a wider patch of the weather grid.
        if (cloudScale) lod = float(AURAM_WEATHER_CLOUD_LOD);
    #endif
    float halfTexel = exp2(lod) * 0.5;
    vec2 chunk = worldPosition / 16.0;
    vec2 boundary = min(chunk - auramWeatherBounds.xy, auramWeatherBounds.zw - chunk);
    float edge = smoothstep(0.0, max(2.0, 2.0 * halfTexel), min(boundary.x, boundary.y));
    if (edge <= 0.0) return vec4(0.0);
    float side = auramWeatherGrid.z;
    vec2 cell = clamp(chunk - auramWeatherGrid.xy, vec2(halfTexel), vec2(side - halfTexel));
    vec2 scale = vec2(max(128.0, side), side * 3.0 + 128.0);
    vec2 metaOffset = vec2(0.0, side * 2.0);
    vec2 clockCell = floor(cell / 16.0) * 16.0 + 8.5;
    vec2 timing;
    vec2 pressure = vec2(0.0);
    if (cloudScale) {
        // A tile has one clock. Reuse the filtered pressure fetch for timing within its interior.
        vec4 meta = texture2DLod(auramWeather, (cell + metaOffset) / scale, lod);
        vec2 inTile = mod(cell, 16.0);
        bool crossesTile = any(lessThan(inTile, vec2(halfTexel))) || any(greaterThan(inTile, vec2(16.0 - halfTexel)));
        timing = crossesTile ? texture2DLod(auramWeather, (clockCell + metaOffset) / scale, 0.0).rg : meta.rg;
        pressure = meta.ba;
    } else {
        timing = texture2DLod(auramWeather, (clockCell + metaOffset) / scale, 0.0).rg;
    }
    float blend = clamp((auramWeatherTime - timing.x) * timing.y, 0.0, 1.0);
    vec4 previous = texture2DLod(auramWeather, cell / scale, lod);
    vec4 latest = texture2DLod(auramWeather, (cell + vec2(0.0, side)) / scale, lod);
    lowPressure = mix(pressure.x, pressure.y, blend) * edge;
    return mix(previous, latest, blend) * edge;
}

vec4 auramSampleWeather(vec2 worldPosition) {
    float unusedPressure;
    return auramSampleWeather(worldPosition, false, unusedPressure);
}

bool auramRainRoof(vec3 position) {
    vec2 offset = floor(position.xz - auramWeatherRoof.xy);
    if (auramWeatherRoof.z == 0.0 || any(lessThan(offset, vec2(0.0))) || any(greaterThanEqual(offset, vec2(128.0)))) {
        return false;
    }
    float side = auramWeatherGrid.z;
    vec2 uv = (offset + vec2(0.5, side * 3.0 + 0.5)) / vec2(max(128.0, side), side * 3.0 + 128.0);
    return position.y < texture2DLod(auramWeather, uv, 0.0).r;
}

vec3 auramWeatherWaving(vec3 base, vec3 position, float time) {
    vec2 wind = auramSampleWeather(position.xz).xy;
    float strength = length(wind);
    vec2 phase = position.xz * vec2(0.75, 0.53) + position.y * 0.23;
    float gust = 0.80 + 0.20 * sin(time * (4.4 + 1.9 * strength) + phase.x + phase.y);
    return base * (1.0 + strength * 0.9) + vec3(wind.x, 0.0, wind.y) * (0.22 * gust);
}

float auramRainHash(vec2 cell) {
    vec3 p = fract(vec3(cell.x, cell.y, cell.x) * 0.1031);
    p += dot(p, p.yzx + 33.33);
    return fract((p.x + p.y) * p.z);
}

vec2 auramRainVolume(vec3 origin, vec3 ray, float distance) {
    vec2 opacity = vec2(0.0);
    float along = 1.1;
    for (int band = 0; band < 5; band++, along *= 2.15) {
        float layer = float(band);
        if (along >= distance - 0.15) break;
        vec3 position = origin + ray * along;
        vec4 weather = auramSampleWeather(position.xz);
        bool snow = weather.w < 0.0;
        float intensity = abs(weather.w);
        if (intensity < 0.015 || auramRainRoof(position)) continue;

        float scale = max(0.23, along * 0.017);
        float height = position.y - origin.y;
        vec2 tilted = (position.xz + height * weather.xy * (snow ? 0.72 : 0.48)) / scale;
        if (snow) {
            tilted += vec2(sin(position.y * 0.27 + auramWeatherTime), cos(position.y * 0.33)) * 0.28;
        }
        vec2 cell = floor(tilted);
        float rng = auramRainHash(cell + vec2(layer * 37.0, 0.0));
        vec2 offset = vec2(rng, auramRainHash(cell - vec2(0.0, 51.0 + layer))) * 0.54 + 0.23;
        float dropRadius = snow ? 0.14 : 0.082;
        float dropDistance = length(fract(tilted) - offset);
        float drop = 1.0 - smoothstep(dropRadius * 0.36, dropRadius, dropDistance);
        float falling = fract((position.y + auramWeatherTime * (snow ? 1.7 : 12.0)) / (scale * 10.0) + rng);
        float streak = smoothstep(0.03, 0.07, falling)
                * (1.0 - smoothstep(snow ? 0.12 : 0.35, snow ? 0.18 : 0.52, falling));
        float visible = smoothstep(rng * 0.87, rng * 0.87 + 0.13, intensity);
        float alpha = drop * streak * visible * mix(0.54, 0.31, layer / 4.0);
        // Some drops scatter light, others read as silhouettes against the sky.
        opacity += !snow && rng > 0.48 ? vec2(0.0, alpha) : vec2(alpha, 0.0);
    }
    return min(opacity, vec2(0.82));
}
#endif

#endif
