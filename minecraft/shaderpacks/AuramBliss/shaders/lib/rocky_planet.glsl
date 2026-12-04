#ifndef AURAM_ROCKY_PLANET_INCLUDED
#define AURAM_ROCKY_PLANET_INCLUDED

uniform int auramRockyPlanet;
const int auramVenus = 1;
const int auramMercury = 2;

vec3 rockyPlanetSunTint(float elevation) {
    float day = smoothstep(0.0, 0.24, elevation);
    if (auramRockyPlanet == auramVenus) {
        return mix(vec3(0.78, 0.34, 0.12), vec3(0.91, 0.74, 0.46), day) * 0.78;
    }
    if (auramRockyPlanet == auramMercury) {
        return mix(vec3(1.0, 0.28, 0.09), vec3(1.0, 0.66, 0.38), day);
    }
    return mix(vec3(0.44, 0.60, 0.92), vec3(1.0, 0.81, 0.61), day);
}

#endif
