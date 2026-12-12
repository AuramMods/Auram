#include "/lib/auram_ship_fields.glsl"
#include "/lib/auram_cube_field.glsl"

uniform sampler3D auramShipLight;
uniform vec3 auramShipSpillMin;
uniform vec3 auramShipSpillMax;

// Seed open world voxels in a one-block shell around the hull. The world LPV then
// propagates this boundary value using its own terrain, materials and face masks.
vec3 auramShipBoundaryLight(ivec3 voxel, vec3 tint) {
    vec3 position = viewFromFieldRelativePosition(vec3(voxel - ivec3(LpvSize / 2u)) + 0.5, cameraPosition);
    if (any(lessThan(position, auramShipSpillMin)) || any(greaterThan(position, auramShipSpillMax)))
        return vec3(0.0);
    vec3 boundary = vec3(0.0);
    for (int ship = 0; ship < auramShipCount; ship++) {
        if (!auramShipNear(ship, position, 2.0)) continue;
        float layer = auramShipTexel(ship, 3).w;
        if (layer < 0.0) continue;
        vec3 local = auramShipLocal(ship, position);
        if (auramShipHullContains(ship, local, 0.0) || !auramShipHullContains(ship, local, 1.25)) continue;
        vec3 cell = local + auramShipTexel(ship, 6).xyz;
        if (any(lessThan(cell, vec3(0.5))) || any(greaterThan(cell, vec3(AURAM_SHIP_LPV_SIDE - 0.5)))) continue;
        cell.z += layer;
        vec3 encoded = textureLod(auramShipLight, cell / vec3(textureSize(auramShipLight, 0)), 0.0).rgb;
        vec3 hsv = RgbToHsv(encoded);
        hsv.z = exp2(hsv.z * LpvBlockSkyRange.x) - 1.0;
        boundary = max(boundary, HsvToRgb(hsv) * auramShipTexel(ship, 1).w * tint);
    }
    return boundary;
}
