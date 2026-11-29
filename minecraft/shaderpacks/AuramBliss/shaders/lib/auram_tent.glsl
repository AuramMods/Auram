#ifndef AURAM_TENT_GLSL
#define AURAM_TENT_GLSL

uniform bool auramTentInterior;

vec3 auramTentNeutralLight(vec3 light) {
    return vec3(dot(light, vec3(0.2126, 0.7152, 0.0722)));
}

float auramTentSunExposure(float skylight) {
    return smoothstep(0.65, 0.98, skylight);
}

#endif
