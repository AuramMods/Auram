#ifndef AURAM_SKY_UP
#define AURAM_SKY_UP

// Cubism eases this up between planet faces so the time of day does not jump where the storage
// axes turn at a seam. It is world up everywhere else.
uniform vec3 auramSkyUp;

// The shortest turn between world up and the sky up. Side 1 turns world directions into the
// frame whose zenith is the sky up, and side -1 turns them back.
vec3 auramTurnSky(vec3 v, float side) {
    vec3 axis = vec3(-auramSkyUp.z, 0.0, auramSkyUp.x);
    float s = length(axis);
    if (s < 1e-5) return v;
    axis /= s;
    float c = auramSkyUp.y;
    return v * c + cross(axis, v) * (s * side) + axis * (dot(axis, v) * (1.0 - c));
}

vec3 auramSkyDirection(vec3 v) {
    return auramTurnSky(v, 1.0);
}

// sphereToCarte reads the heading from xz and the height from y alone. Turn the direction
// it would read, so samples meant around the zenith circle the sky up instead.
vec3 auramSkySample(vec3 pos) {
    vec2 heading = dot(pos.xz, pos.xz) > 0.0 ? normalize(pos.xz) : vec2(0.0, -1.0);
    float across = sqrt(max(1.0 - pos.y * pos.y, 0.0));
    return auramTurnSky(vec3(heading.x * across, pos.y, heading.y * across), -1.0);
}

#endif
