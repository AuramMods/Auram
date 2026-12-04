#ifndef AURAM_WEATHER_INCLUDED
#define AURAM_WEATHER_INCLUDED

#if defined AURAM_WEATHER_BACKEND && defined OVERWORLD_SHADER && !defined ATUM_SHADER && !defined MARS_SHADER && !defined MIDNIGHT_SHADER && !defined AETHER_SHADER && !defined MOON_SHADER
#define AURAM_LOCAL_WEATHER
#elif defined AURAM_WEATHER_BACKEND && (defined ATUM_SHADER || defined MARS_SHADER)
#define AURAM_DUST_WEATHER
#endif

#include "/lib/auram_flux.glsl"

#if defined AURAM_LOCAL_WEATHER || defined AURAM_DUST_WEATHER
uniform sampler2D auramWeather;
uniform bool auramWeatherActive;
uniform bool auramWeatherDry;
uniform vec3 auramWeatherRoof;
uniform float auramWeatherTime;

#ifdef AURAM_DUST_WEATHER
const ivec2 auramSandDriftPixel = ivec2(5, 37);
const ivec2 auramSandDriftFractionPixel = ivec2(2, 37);
const float auramSandCell = 0.625;
const float auramSandRepeat = 64.0;
// Tilt the world grid off the terrain axes so empty cell margins don't line up with the horizon.
const mat3 auramSandGridRotation = mat3(
    0.8660254, -0.1710101, 0.4698463,
    0.0,        0.9396926, 0.3420201,
   -0.5,       -0.2961981, 0.8137977);

float auramDustFogNearDepth(float frontDepth, float opaqueDepth, float material, float particleAlpha) {
    // A blended particle can write front depth without being a solid stopping surface.
    return material <= 0.0 && particleAlpha > 0.0 ? opaqueDepth : frontDepth;
}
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
    vec3 timing = texelFetch2D(auramWeather, clock, 0).rgb;
    float age = max(0.0, auramWeatherTime - timing.x);
    float blend = min(age * timing.y, 1.0);
    #ifdef AURAM_DUST_WEATHER
        if (timing.z > 0.0) blend = 1.0 - exp2(-age * timing.z);
    #endif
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
