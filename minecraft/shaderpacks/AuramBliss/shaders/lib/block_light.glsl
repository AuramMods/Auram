float blockLightCurve(float lightmap) {
    return pow(1.0 - sqrt(1.0 - clamp(lightmap, 0.0, 1.0)), 2.0) * 2.0;
}

float blockLightExposureBoost(float exposure) {
    return mix(1.0, 30.0, clamp(exp(-10.0 * exposure), 0.0, 1.0));
}
