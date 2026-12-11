#ifndef AURAM_VAPOR_BOUNDS
#define AURAM_VAPOR_BOUNDS

#ifdef AURAM_VAPOR_BACKEND
#include "/lib/vapor_active.glsl"
    #ifdef AURAM_VAPOR_RADIUS
uniform vec3 auramVaporCenter;
    #endif
#endif

vec3 vaporCenter() {
    #if defined AURAM_VAPOR_BACKEND && defined AURAM_VAPOR_RADIUS
        if (auramVaporActive) return auramVaporCenter;
    #endif
    return vec3(0.0);
}

#include "/lib/vapor_interval.glsl"

vec2 vaporCubeInterval(vec3 origin, vec3 direction, vec3 center, float surfaceDistance) {
    const vec3 radius = vec3(float(VAPOR_RENDER_RANGE));
    float rayEnd = surfaceDistance >= 0.0 ? surfaceDistance : length(abs(origin - center) + radius);
    return vaporBoundsInterval(origin, direction, center - radius, center + radius, rayEnd);
}

float vaporEdgeFade(vec3 fromCenter) {
    vec3 offset = abs(fromCenter);
    float edge = max(offset.x, max(offset.y, offset.z));
    return 1.0 - smoothstep(float(VAPOR_RENDER_RANGE) - 4.0, float(VAPOR_RENDER_RANGE), edge);
}

#endif
