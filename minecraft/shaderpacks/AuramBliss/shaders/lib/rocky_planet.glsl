#ifndef AURAM_ROCKY_PLANET_INCLUDED
#define AURAM_ROCKY_PLANET_INCLUDED

uniform int auramRockyPlanet;
const int auramMars = 0;
const int auramVenus = 1;
const int auramMercury = 2;

// A solar reference holds exposure steady when sky, terrain or dust fill the view.
float rockyPlanetExposure(float elevation) {
    float daylight = smoothstep(-0.24, 0.10, elevation);
    float noon = smoothstep(0.15, 0.75, elevation);
    return mix(0.42, mix(0.20, 0.13, noon), daylight);
}

vec3 rockyPlanetSunTint(float elevation) {
    float day = smoothstep(0.0, 0.24, elevation);
    if (auramRockyPlanet == auramVenus) {
        return mix(vec3(0.78, 0.34, 0.12), vec3(0.91, 0.74, 0.46), day) * 0.13;
    }
    if (auramRockyPlanet == auramMercury) {
        return mix(vec3(1.0, 0.28, 0.09), vec3(1.0, 0.66, 0.38), day) * 0.22;
    }
    return mix(vec3(0.44, 0.60, 0.92), vec3(1.0, 0.81, 0.61), day) * 0.13;
}

#endif
