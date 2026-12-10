#ifndef AURAM_BLISS_OPTICS_PORTAL_LPV
#define AURAM_BLISS_OPTICS_PORTAL_LPV

#if defined AURAM_OPTICS_PORTALS && defined IS_LPV_ENABLED
uniform sampler3D opticsPortalLightVolume;

const vec3 opticsPortalLpvSize = vec3(48.0);

vec3 opticsPortalLpvLight(vec4 origin, vec3 position) {
    vec3 texel = clamp(position, vec3(0.5), opticsPortalLpvSize - 0.5) + vec3(0.0, 0.0, origin.w - 1.0);
    vec3 encoded = textureLod(opticsPortalLightVolume, texel / vec3(textureSize(opticsPortalLightVolume, 0)), 0.0).rgb;
    float value = max(encoded.r, max(encoded.g, encoded.b));
    // Bliss remaps the HSV value to block-light levels and keeps its hue and saturation.
    float ramp = 1.0 - sqrt(max(1.0 - value, 0.0));
    return encoded * (15.0 * LPV_BLOCK_BRIGHTNESS * ramp * ramp / max(value, 1e-6));
}

vec3 opticsPortalLpvBorder(vec3 position, float width) {
    return clamp(min(position - 0.5, opticsPortalLpvSize - 0.5 - position) / width, 0.0, 1.0);
}
#endif
#endif
