#ifndef AURAM_SHIP_FIELDS_LIB
#define AURAM_SHIP_FIELDS_LIB

// AuramCore publishes one row per nearby Sable ship, nearest first. Positions are camera-relative.
//  0: world hull center, hull radius
//  1: ship position, colored-light weight
//  2: inverse orientation quaternion
//  3: inverse scale, colored-light layer (-1 without a volume)
//  4: hull minimum in ship space, vapor layer (-1 without vapor)
//  5: hull maximum in ship space, vapor blend between ticks
//  6: ship space to colored-light cells
//  7: ship space to vapor cells
//  8: occupied vapor cells minimum
//  9: occupied vapor cells maximum
#ifdef AURAM_SHIP_FIELDS
uniform sampler2D auramShipData;
uniform int auramShipCount;

vec4 auramShipTexel(int ship, int texel) {
    return texelFetch(auramShipData, ivec2(texel, ship), 0);
}

bool auramShipNear(int ship, vec3 position, float margin) {
    vec4 sphere = auramShipTexel(ship, 0);
    vec3 offset = position - sphere.xyz;
    float reach = sphere.w + margin;
    return dot(offset, offset) <= reach * reach;
}

// Ship space is relative to the ship's rotation point, in blocks.
vec3 auramShipLocal(int ship, vec3 position) {
    vec3 relative = position - auramShipTexel(ship, 1).xyz;
    vec4 inverse = auramShipTexel(ship, 2);
    relative += 2.0 * cross(inverse.xyz, cross(inverse.xyz, relative) + inverse.w * relative);
    return relative * auramShipTexel(ship, 3).xyz;
}

bool auramShipHullContains(int ship, vec3 local, float margin) {
    vec3 low = auramShipTexel(ship, 4).xyz - margin;
    vec3 high = auramShipTexel(ship, 5).xyz + margin;
    return all(greaterThanEqual(local, low)) && all(lessThanEqual(local, high));
}

#ifdef AURAM_VAPOR_BACKEND
#include "/lib/vapor_active.glsl"
uniform sampler3D auramShipVapor;

// Distance interval along a camera-relative ray that can contain ship vapor.
vec2 auramShipVaporInterval(vec3 origin, vec3 direction, float rayEnd) {
    vec2 interval = vec2(0.0);
    if (!auramShipVaporActive) return interval;
    for (int ship = 0; ship < auramShipCount; ship++) {
        if (auramShipTexel(ship, 4).w < 0.0) continue;
        vec4 sphere = auramShipTexel(ship, 0);
        float radius = sphere.w + 2.0;
        vec3 offset = origin - sphere.xyz;
        float b = dot(offset, direction);
        float c = dot(offset, offset) - radius * radius;
        float h = b * b - c;
        if (h <= 0.0) continue;
        h = sqrt(h);
        vec2 hit = vec2(max(-b - h, 0.0), min(-b + h, rayEnd));
        if (hit.y <= hit.x) continue;
        interval = interval.y > interval.x ? vec2(min(interval.x, hit.x), max(interval.y, hit.y)) : hit;
    }
    return interval;
}

// Ship vapor density at a camera-relative position. Adds the flux part to fluxDensity.
float auramShipVaporDensity(vec3 position, inout float fluxDensity, out vec3 noisePosition) {
    float total = 0.0;
    float peak = 0.0;
    noisePosition = vec3(0.0);
    for (int ship = 0; ship < auramShipCount; ship++) {
        vec4 low = auramShipTexel(ship, 4);
        if (low.w < 0.0 || !auramShipNear(ship, position, 2.0)) continue;
        vec3 cell = auramShipLocal(ship, position) + auramShipTexel(ship, 7).xyz;
        vec3 occupiedLow = auramShipTexel(ship, 8).xyz;
        vec3 occupiedHigh = auramShipTexel(ship, 9).xyz;
        if (any(lessThan(cell, occupiedLow)) || any(greaterThanEqual(cell, occupiedHigh))) continue;
        float layer = low.w;
        // Full collision cells mask the trilinear filter at the hull's walls.
        if (texelFetch(auramShipVapor, ivec3(floor(cell)) + ivec3(0, 0, int(layer)), 0).b < 0.5) continue;
        vec3 size = vec3(textureSize(auramShipVapor, 0));
        vec3 texel = vec3(cell.xy, layer + clamp(cell.z, 0.5, float(AURAM_SHIP_VAPOR_SIDE) - 0.5));
        vec4 sampleData = textureLod(auramShipVapor, texel / size, 0.0);
        float density = mix(sampleData.r, sampleData.g, auramShipTexel(ship, 5).w);
        if (density > peak) {
            peak = density;
            noisePosition = cell - auramShipTexel(ship, 7).xyz - low.xyz;
        }
        total += density;
        fluxDensity += density * min(1.0, sampleData.a / max(sampleData.g, 0.001));
    }
    return total;
}
#endif
#endif
#endif
