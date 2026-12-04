#ifndef AURAM_GLACIO_ATMOSPHERE_INCLUDED
#define AURAM_GLACIO_ATMOSPHERE_INCLUDED

#if defined AURAM_WEATHER_BACKEND && defined OVERWORLD_SHADER
uniform bool auramGlacioDimension;
#else
const bool auramGlacioDimension = false;
#endif

vec3 glacioSunTint(float altitude) {
    return mix(vec3(0.72, 0.84, 0.94), vec3(1.0, 0.96, 0.86), smoothstep(0.0, 0.24, altitude));
}

vec3 glacioSkyRadiance(vec3 direction, vec3 sunDirection) {
    float daylight = smoothstep(-0.17, 0.24, sunDirection.y);
    float horizon = exp(-3.6 * abs(direction.y));
    float aboveGround = mix(0.32, 1.0, smoothstep(-0.24, 0.02, direction.y));
    vec3 nightSky = mix(vec3(0.0028, 0.0042, 0.0068), vec3(0.010, 0.016, 0.025), horizon);
    vec3 daySky = mix(vec3(0.26, 0.39, 0.46), vec3(0.71, 0.78, 0.78), horizon);
    float sunward = max(dot(direction, sunDirection), 0.0);
    vec3 glare = glacioSunTint(sunDirection.y) * (0.16 * pow(sunward, 10.0) + 0.24 * pow(sunward, 52.0));
    return aboveGround * mix(nightSky, daySky + glare, daylight);
}

vec3 glacioCelestials(vec3 direction, vec3 sunDirection, float starRadiance) {
    float night = 1.0 - smoothstep(-0.24, -0.09, sunDirection.y);
    float starFade = night * smoothstep(-0.014, 0.14, direction.y);
    float disk = 1.0 - smoothstep(0.013, 0.018, length(direction - sunDirection));
    float sunFade = smoothstep(-0.02, 0.015, sunDirection.y) * smoothstep(-0.025, 0.0, direction.y);
    return vec3(0.80, 0.90, 1.0) * (8.0 * starRadiance * starFade)
         + glacioSunTint(sunDirection.y) * (16.0 * disk * sunFade);
}

float glacioCloudDensity(float precipitation) {
    return mix(0.15, 1.0, smoothstep(0.015, 0.38, precipitation));
}

#endif
