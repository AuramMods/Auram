#ifndef AURAM_WEATHER_INCLUDED
#define AURAM_WEATHER_INCLUDED

#if defined AURAM_WEATHER_BACKEND && defined OVERWORLD_SHADER && !defined ATUM_SHADER && !defined TWILIGHT_SHADER && !defined MIDNIGHT_SHADER && !defined AETHER_SHADER
#define AURAM_LOCAL_WEATHER
#elif defined AURAM_WEATHER_BACKEND && defined ATUM_SHADER
#define AURAM_ATUM_WEATHER
#endif

#if defined AURAM_LOCAL_WEATHER || defined AURAM_ATUM_WEATHER
uniform sampler2D auramWeather;
uniform bool auramWeatherActive;
uniform bool auramWeatherDry;
uniform vec3 auramWeatherGrid;
uniform vec4 auramWeatherBounds;
uniform vec3 auramWeatherRoof;
uniform float auramWeatherTime;

#ifdef AURAM_ATUM_WEATHER
const ivec2 auramSandDriftPixel = ivec2(5, 37);
const float auramSandCell = 0.625;
const float auramSandRepeat = 64.0;
#endif

const float auramRainMistStart = 20.0;
const float auramRainStreakEnd = 40.0;
const ivec2 auramRainWindStartPixel = ivec2(3, 37);
const ivec2 auramRainWindTargetPixel = ivec2(4, 37);

struct AuramWeatherSample {
    vec4 field; // Wind x and z, humidity, total precipitation.
    vec2 detail; // Low pressure, snow.
};

vec2 auramWeatherAtlasSize(float side) {
    return vec2(max(128.0, side), side * 3.0 + 128.0 + side / 16.0);
}

AuramWeatherSample auramMixWeather(AuramWeatherSample a, AuramWeatherSample b, float amount) {
    return AuramWeatherSample(mix(a.field, b.field, amount), mix(a.detail, b.detail, amount));
}

AuramWeatherSample auramReadWeather(vec2 cell, float side, vec2 scale, bool fullField) {
    // This tap stays within its tile, so the filtered snapshots share one update clock.
    ivec2 clock = ivec2(cell / 16.0) + ivec2(0, int(side * 3.0) + 128);
    vec2 timing = texelFetch2D(auramWeather, clock, 0).rg;
    float blend = clamp((auramWeatherTime - timing.x) * timing.y, 0.0, 1.0);
    vec4 previous = texture2DLod(auramWeather, cell / scale, 0.0);
    vec4 latest = texture2DLod(auramWeather, (cell + vec2(0.0, side)) / scale, 0.0);
    vec4 field = mix(previous, latest, blend);
    vec2 detail = vec2(0.0);
    if (fullField) {
        vec4 metadata = texture2DLod(auramWeather, (cell + vec2(0.0, side * 2.0)) / scale, 0.0);
        detail = mix(metadata.rb, metadata.ga, blend);
        // Rain and snow are independent amounts. Neither phase can erase the other.
        field.w += detail.y;
    }
    return AuramWeatherSample(field, detail);
}

// Sample the chunk grid separately from the effect's visibility taper.
AuramWeatherSample auramSampleWeatherCells(vec2 chunk, bool fullField) {
    float side = auramWeatherGrid.z;
    vec2 scale = auramWeatherAtlasSize(side);
    vec2 cell = clamp(chunk - auramWeatherGrid.xy, vec2(0.5), vec2(side - 0.5));
    vec2 first = floor(cell - 0.5) + 0.5;
    vec2 fraction = cell - first;
    vec2 inTile = mod(first, 16.0);
    bool crossX = inTile.x > 15.0 && fraction.x > 0.0;
    bool crossZ = inTile.y > 15.0 && fraction.y > 0.0;
    vec2 low = vec2(crossX ? first.x : cell.x, crossZ ? first.y : cell.y);
    AuramWeatherSample result = auramReadWeather(low, side, scale, fullField);
    // Resolve each tile's time first, then interpolate across its border.
    if (crossX) {
        result = auramMixWeather(result, auramReadWeather(low + vec2(1.0, 0.0), side, scale, fullField), fraction.x);
    }
    if (crossZ) {
        low.y += 1.0;
        AuramWeatherSample farSide = auramReadWeather(low, side, scale, fullField);
        if (crossX) {
            farSide = auramMixWeather(farSide, auramReadWeather(low + vec2(1.0, 0.0), side, scale, fullField), fraction.x);
        }
        result = auramMixWeather(result, farSide, fraction.y);
    }
    return result;
}

float auramWeatherEdge(vec2 chunk, float featherWidth) {
    vec2 boundary = min(chunk - auramWeatherBounds.xy, auramWeatherBounds.zw - chunk);
    return smoothstep(0.0, featherWidth, min(boundary.x, boundary.y));
}

#if defined AURAM_FLUX_BACKEND && defined AURAM_LOCAL_WEATHER
uniform sampler2D auramFlux;
uniform bool auramFluxActive;
uniform float auramFluxTime;
uniform float auramFluxSunAltitude;

float auramSampleFlux(vec2 worldPosition) {
    if (!auramFluxActive) return 0.0;
    vec2 chunk = worldPosition / 16.0;
    float edge = auramWeatherEdge(chunk, 6.0);
    if (edge <= 0.0) return 0.0;
    vec2 uv = (chunk - auramWeatherGrid.xy) / auramWeatherGrid.z;
    return texture2DLod(auramFlux, uv, 0.0).r * edge;
}

vec3 auramTintFluxLight(vec3 light, float amount) {
    float luma = dot(light, vec3(0.2126, 0.7152, 0.0722));
    return mix(light, luma * vec3(1.10, 0.39, 1.80), amount);
}

vec3 auramFluxCloudGlow(vec3 position) {
    float night = 1.0 - smoothstep(-0.14, 0.015, auramFluxSunAltitude);
    if (night <= 0.0) return vec3(0.0);

    float flux = auramSampleFlux(position.xz);
    if (flux <= 0.003) return vec3(0.0);
    float pulse = sin(dot(position, vec3(0.012, 0.022, -0.017)) + auramFluxTime * 0.17453293);
    float wave = sin(dot(position, vec3(0.021, -0.016, 0.006)) - auramFluxTime * 0.10471976);
    float shimmer = mix(0.46, 1.0, smoothstep(-0.90, 0.85, 0.65 * pulse + 0.35 * wave));
    float glow = flux * inversesqrt(max(flux, 0.05)) * smoothstep(0.003, 0.035, flux) * shimmer;
    return vec3(0.072, 0.008, 0.106) * (night * glow);
}
#endif

AuramWeatherSample auramSampleWeather(vec2 worldPosition, bool fullField) {
    if (!auramWeatherActive) return AuramWeatherSample(vec4(0.0), vec2(0.0));
    vec2 chunk = worldPosition / 16.0;
    float edge = auramWeatherEdge(chunk, 2.0);
    if (edge <= 0.0) return AuramWeatherSample(vec4(0.0), vec2(0.0));
    AuramWeatherSample result = auramSampleWeatherCells(chunk, fullField);
    return AuramWeatherSample(result.field * edge, result.detail * edge);
}

vec3 auramRainWindGoal(vec2 worldPosition) {
    vec2 chunk = worldPosition / 16.0;
    float edge = auramWeatherEdge(chunk, 2.0);
    if (edge <= 0.0) return vec3(0.0, 0.0, 1.0);
    float side = auramWeatherGrid.z;
    vec2 cell = clamp(chunk - auramWeatherGrid.xy, vec2(0.5), vec2(side - 0.5));
    // Latest wind can filter across tiles because it does not use their individual blend phases.
    vec2 wind = texture2DLod(auramWeather, (cell + vec2(0.0, side)) / auramWeatherAtlasSize(side), 0.0).xy;
    ivec2 clock = ivec2(cell / 16.0) + ivec2(0, int(side * 3.0) + 128);
    float rate = texelFetch2D(auramWeather, clock, 0).g;
    return vec3(wind * edge, rate > 0.0 ? rate : 1.0);
}

vec2 auramBlendRainWind(vec3 start, vec2 target) {
    return mix(start.xy, target, start.z);
}

float auramRainRoofClearance(vec3 position) {
    vec2 offset = floor(position.xz - auramWeatherRoof.xy);
    if (auramWeatherRoof.z == 0.0 || any(lessThan(offset, vec2(0.0))) || any(greaterThanEqual(offset, vec2(128.0)))) {
        return 2.0;
    }
    float side = auramWeatherGrid.z;
    vec2 uv = (offset + vec2(0.5, side * 3.0 + 0.5)) / auramWeatherAtlasSize(side);
    return position.y - texture2DLod(auramWeather, uv, 0.0).r;
}

vec3 auramWeatherWaving(vec3 base, vec3 position, float time) {
    vec2 wind = auramSampleWeather(position.xz, false).field.xy;
    float strength = length(wind);
    vec2 phase = position.xz * vec2(0.75, 0.53) + position.y * 0.23;
    float gust = 0.80 + 0.20 * sin(time * (4.4 + 1.9 * strength) + phase.x + phase.y);
    return base * (1.0 + strength * 0.9) + vec3(wind.x, 0.0, wind.y) * (0.22 * gust);
}

vec3 auramSnowScatter(vec3 light) {
    float luminance = dot(light, vec3(0.2126, 0.7152, 0.0722));
    return mix(light, vec3(luminance), 0.86);
}

float auramRainHash(vec2 cell) {
    vec3 p = fract(vec3(cell.x, cell.y, cell.x) * 0.1031);
    p += dot(p, p.yzx + 33.33);
    return fract((p.x + p.y) * p.z);
}

#endif

#endif
