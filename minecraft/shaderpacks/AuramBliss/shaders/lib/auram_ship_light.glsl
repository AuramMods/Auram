#ifndef AURAM_SHIP_LIGHT_LIB
#define AURAM_SHIP_LIGHT_LIB

// Needs lpv_common.glsl, lpv_render.glsl and hsv.glsl before it.
#include "/lib/auram_ship_fields.glsl"

#if defined AURAM_SHIP_FIELDS && defined IS_LPV_ENABLED
uniform sampler3D auramShipLight;

// Decodes like SampleLpvLinear and GetLpvBlockLight, from a ship's own volume.
vec3 auramShipLpvLight(vec3 cell, float layer) {
    vec3 size = vec3(textureSize(auramShipLight, 0));
    vec3 texel = vec3(cell.xy, layer + clamp(cell.z, 0.5, float(AURAM_SHIP_LPV_SIDE) - 0.5));
    vec4 encoded = textureLod(auramShipLight, texel / size, 0.0);
    vec3 hsv = RgbToHsv(encoded.rgb);
    hsv.z = lpvCurve(hsv.b) * LpvBlockSkyRange.x;
    return LpvBlockBrightness * HsvToRgb(hsv);
}

// Colored light from the ship's volume and how much of it applies here, for a camera-relative position.
vec4 auramShipVolumeLight(int ship, vec3 local) {
    float weight = auramShipTexel(ship, 1).w;
    float layer = auramShipTexel(ship, 3).w;
    if (weight <= 0.0 || layer < 0.0) return vec4(0.0);
    vec3 cell = local + auramShipTexel(ship, 6).xyz;
    vec3 border = clamp(min(cell - 0.5, float(AURAM_SHIP_LPV_SIDE) - 0.5 - cell) / 4.0, 0.0, 1.0);
    float influence = weight * border.x * border.y * border.z;
    if (influence <= 0.0) return vec4(0.0);
    return vec4(auramShipLpvLight(cell, layer), influence);
}

// Block light for a surface on a ship. probe is the camera-relative lighting position, already pushed off
// the surface. vanillaLight is the surface's lightmap light, which Sable computes in the ship's own plot.
// Returns alpha 0 when the surface is not on a ship.
vec4 auramShipBlockLight(vec3 probe, vec3 vanillaLight) {
    for (int ship = 0; ship < auramShipCount; ship++) {
        if (!auramShipNear(ship, probe, 1.5)) continue;
        vec3 local = auramShipLocal(ship, probe);
        // The probe sits half a block off the surface, so outer faces lie just outside the hull.
        if (!auramShipHullContains(ship, local, 1.0)) continue;
        vec4 volume = auramShipVolumeLight(ship, local);
        return vec4(mix(vanillaLight, volume.rgb / 5.0, volume.a * (1.0 - smoothstep(24.0, 32.0, length(probe)))), 1.0);
    }
    return vec4(0.0);
}

// Undivided colored light inside ships' volumes, for lighting vapor and fog.
vec3 auramShipMediaLight(vec3 position) {
    vec3 light = vec3(0.0);
    for (int ship = 0; ship < auramShipCount; ship++) {
        if (auramShipTexel(ship, 3).w < 0.0 || !auramShipNear(ship, position, 2.0)) continue;
        vec4 volume = auramShipVolumeLight(ship, auramShipLocal(ship, position));
        light += volume.rgb * volume.a;
    }
    return light;
}
#endif
#endif
