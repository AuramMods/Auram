#ifndef AURAM_BLISS_OPTICS_PORTAL_ATMOSPHERE
#define AURAM_BLISS_OPTICS_PORTAL_ATMOSPHERE

#ifdef AURAM_OPTICS_PORTALS
#include "/lib/midnight_atmosphere.glsl"
#include "/lib/optics_portal_style.glsl"

uniform usampler2D opticsPortalWeather;

float opticsPortalWeatherCell(ivec2 cell, int row, float fallback) {
    uint packedCell = texelFetch(opticsPortalWeather, cell + ivec2(0, row), 0).r;
    if ((packedCell & 0x80000000u) == 0u) return fallback;
    return float((packedCell >> 24u) & 63u) / 63.0;
}

mat3 opticsPortalToDestination(int view) {
    return mat3(
        texelFetch(opticsPortalContexts, ivec2(12, view), 0).xyz,
        texelFetch(opticsPortalContexts, ivec2(13, view), 0).xyz,
        texelFetch(opticsPortalContexts, ivec2(14, view), 0).xyz);
}

#ifdef OVERWORLD_SHADER
bool opticsPortalSharesSky(int view) {
    return textureSize(opticsPortalContexts, 0).x >= 15
        && texelFetch(opticsPortalContexts, ivec2(12, view), 0).w > 0.5;
}

vec3 opticsSharedSky(vec3 direction) {
    return skyFromTex(direction, colortex4) / 30.0 * Sky_Brightness;
}
#endif

vec2 opticsPortalWeatherAt(int view, vec3 world, vec4 environment) {
    vec2 fallback = vec2(environment.z, 0.0);
    if (textureSize(opticsPortalContexts, 0).x < 25) return fallback;
    vec4 tile = texelFetch(opticsPortalContexts, ivec2(24, view), 0);
    if (tile.z < 1.0) return fallback;
    vec2 position = tile.xy + (opticsPortalToDestination(view) * world).xz * environment.y;
    vec2 grid = position / 16.0 - 0.5;
    int side = textureSize(opticsPortalWeather, 0).x;
    if (any(lessThan(grid, vec2(-1.0))) || any(greaterThanEqual(grid, vec2(side)))) return fallback;
    int row = int(tile.z) - 1;
    ivec2 lower = clamp(ivec2(floor(grid)), ivec2(0), ivec2(side - 1));
    ivec2 upper = clamp(ivec2(floor(grid)) + 1, ivec2(0), ivec2(side - 1));
    vec2 blend = fract(grid);
    float dry = tile.w == 0.0 ? environment.z : 0.0;
    float nearCells = mix(opticsPortalWeatherCell(lower, row, dry),
        opticsPortalWeatherCell(ivec2(upper.x, lower.y), row, dry), blend.x);
    float farCells = mix(opticsPortalWeatherCell(ivec2(lower.x, upper.y), row, dry),
        opticsPortalWeatherCell(upper, row, dry), blend.x);
    float strength = mix(nearCells, farCells, blend.y);
    return tile.w == 0.0 ? vec2(strength, 0.0) : vec2(environment.z, strength);
}

bool opticsPortalIsMidnight(int view) {
    return textureSize(opticsPortalContexts, 0).x >= 11
        && texelFetch(opticsPortalContexts, ivec2(10, view), 0).w == 1.0;
}

int opticsPortalParent(int view) {
    int parent = int(texelFetch(opticsPortalContexts, ivec2(10, view), 0).z);
    return parent > 0 && parent < view ? parent : 0;
}

float opticsPortalEntryDistance(int view, vec3 ray, float rootDistance) {
    if (opticsPortalParent(view) == 0) return rootDistance;
    vec4 plane = texelFetch(opticsPortalContexts, ivec2(11, view), 0);
    float alignment = dot(plane.xyz, ray);
    // A nested aperture in a camera feed can be nearer its lens than the physical screen is to the player.
    float minimum = opticsCameraScreen(opticsPortalParent(view)) != 0 ? 0.0 : rootDistance;
    return abs(alignment) > 1e-6 ? max(plane.w / alignment, minimum) : minimum;
}

float opticsPortalFogAmount(float distance, float start, float end) {
    float opticalDistance = max(distance - start, 0.0) / max(end - start, 1.0);
    return 1.0 - exp(-6.0 * opticalDistance * opticalDistance);
}

vec3 opticsPortalFog(vec3 color, int view, float distance, vec2 weather, vec3 ray) {
    vec4 fog = texelFetch(opticsPortalContexts, ivec2(0, view), 0);
    float skyFactor = texelFetch(opticsPortalContexts, ivec2(1, view), 0).a;
    float skylight = texelFetch(opticsPortalContexts, ivec2(2, view), 0).a;
    float scale = texelFetch(opticsPortalContexts, ivec2(3, view), 0).y;
    float start = texelFetch(opticsPortalContexts, ivec2(4, view), 0).a;
    if (opticsPortalIsMidnight(view)) {
        return mix(color, midnightTint * 0.032, opticsPortalFogAmount(distance * scale * MIDNIGHT_FOG_DENSITY, 0.0, fog.a));
    }
    float end = skylight > 0.0 ? max(fog.a, 640.0) : fog.a;
    end *= mix(1.0, 0.53, weather.x) * mix(1.0, 0.16, weather.y);
    vec3 scatter = mix(toLinear(fog.rgb), toLinear(vec3(0.66, 0.39, 0.22)), weather.y);
    scatter *= mix(1.0, skyFactor, skylight);
    #ifdef OVERWORLD_SHADER
        if (opticsPortalSharesSky(view)) {
            vec3 direction = opticsPortalToDestination(view) * ray;
            vec3 horizon = normalize(vec3(direction.x, max(direction.y, 0.05), direction.z));
            scatter = opticsSharedSky(horizon);
        }
    #endif
    return mix(color, scatter, opticsPortalFogAmount(distance * scale, start, end));
}

vec3 opticsPortalAncestorFog(vec3 color, int view, vec3 ray, float rootDistance) {
    color = opticsPortalGrade(color, view);
    float end = opticsPortalEntryDistance(view, ray, rootDistance);
    for (int parent = opticsPortalParent(view); parent != 0; parent = opticsPortalParent(parent)) {
        float start = min(opticsPortalEntryDistance(parent, ray, rootDistance), end);
        vec4 environment = texelFetch(opticsPortalContexts, ivec2(3, parent), 0);
        vec2 weather = opticsPortalWeatherAt(parent, gbufferModelViewInverse[3].xyz + ray * (0.5 * (start + end)), environment);
        color = opticsPortalGrade(opticsPortalFog(color, parent, end - start, weather, ray), parent);
        end = start;
    }
    return color;
}
#endif
#endif
