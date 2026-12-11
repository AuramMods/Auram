// LPV block brightness scale
const float LpvBlockBrightness = LPV_BLOCK_BRIGHTNESS;


float lpvCurve(float values) {
    // return values;
    return pow(1.0 - sqrt(1.0-values), 2.0);
}

#ifdef Hand_Held_lights
// XYZ is relative to the camera block, preserving sub-block motion at large coordinates.
uniform vec4 blissLocalHand;

vec3 blissDirectHand(int id, float distanceToHand) {
    if (id == 0) return vec3(0.0);
    #ifdef BLISS_RASTER_LPV
        int side = int(LpvSize);
        vec4 material = texelFetch(auram_bliss_light, ivec3(id % side, id / side, side), 0);
    #else
        vec4 material = unpackUnorm4x8(texelFetch(texBlockData, id, 0).r);
    #endif
    float radius = material.a * 255.0;
    if (distanceToHand >= radius) return vec3(0.0);
    float falloff = 1.0 - distanceToHand / radius;
    vec3 linearColor = mix(material.rgb / 12.92, pow((material.rgb + 0.055) / 1.055, vec3(2.4)),
                           step(vec3(0.04045), material.rgb));
    return linearColor * (falloff * falloff * falloff);
}
#endif

vec4 SampleLpvLinear(const in vec3 lpvPos) {
    // Trilinear filtering changes slope abruptly at the center of a bright voxel.
    // Round the interpolation over the nearest quarter-block on each side.
    vec3 offset = fract(lpvPos) - 0.5;
    vec3 shoulder = max(1.0 - 4.0 * abs(offset), vec3(0.0));
    vec3 samplePos = lpvPos - offset * shoulder * shoulder;
    vec3 texcoord = samplePos / LpvSize3;

    #ifdef BLISS_RASTER_LPV
        // The last slice holds the handheld material colors.
        float z = clamp(samplePos.z, 0.5, float(LpvSize) - 0.5) / float(LpvSize + 1u);
        vec4 lpvSample = textureLod(auram_bliss_light, vec3(texcoord.xy, z), 0);
    #else
        vec4 lpvSample = (frameCounter % 2) == 0
            ? textureLod(texLpv1, texcoord, 0)
            : textureLod(texLpv2, texcoord, 0);
    #endif

    vec3 hsv = RgbToHsv(lpvSample.rgb);
    hsv.z = lpvCurve(hsv.b) * LpvBlockSkyRange.x;
    lpvSample.rgb = HsvToRgb(hsv);

    #ifdef Hand_Held_lights
        int hands = int(blissLocalHand.w);
        if (hands != 0) {
            float distanceToHand = length(lpvPos - vec3(LpvSize3 / 2u) - blissLocalHand.xyz);
            // Surface diffuse lighting divides this decoded brightness by five.
            lpvSample.rgb += 5.0 * (blissDirectHand(hands & 2047, distanceToHand)
                                  + blissDirectHand(hands >> 11, distanceToHand));
        }
    #endif
    return lpvSample;
}

vec3 GetLpvBlockLight(const in vec4 lpvSample) {
    return LpvBlockBrightness * lpvSample.rgb;
}

float GetLpvSkyLight(const in vec4 lpvSample) {
    float skyLight = saturate(lpvSample.a);
    return skyLight*skyLight;
}
