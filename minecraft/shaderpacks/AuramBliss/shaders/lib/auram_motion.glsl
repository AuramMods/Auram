vec2 auramShutterStep(vec2 displacement) {
    return displacement * (0.05 * MOTION_BLUR_STRENGTH / (1.0 + length(displacement)));
}

#ifdef AURAM_PRESENTING
bool auramSameSurface(vec4 center, vec4 other) {
    return center.w == other.w && abs(center.z - other.z) <= center.z * 0.08;
}

vec3 auramMotion(vec2 point, float noise) {
    vec3 original = texture(flowGradedWorld, point).rgb;
    if (flowExposure <= 0.0) return original;
    vec4 field = texture(surface, point);
    if (field.w < 1.0 || field.w > 3.0) return original;
    vec2 sourcePoint = point + flowPhase * field.xy;
    if (!inside(sourcePoint)) return original;
    vec4 sourceField = texture(surface, sourcePoint);
    if (!auramSameSurface(field, sourceField)) return original;
    vec2 previousPoint = sourcePoint + sourceField.xy;
    if (!inside(previousPoint)) return original;
    if (!worldOnly && !auramSameSurface(sourceField, texture(priorSurface, previousPoint))) return original;
    vec2 stepUV = auramShutterStep(-sourceField.xy * flowExposure);
    if (max(abs(stepUV.x) / texelSize.x, abs(stepUV.y) / texelSize.y) < 0.035) return original;
    vec3 sum = vec3(0.0);
    for (int tap = 0; tap < 4; ++tap) {
        vec2 delta = stepUV * (float(tap) - 1.0 - noise);
        if (!auramSameSurface(sourceField, texture(surface, sourcePoint + delta))) return original;
        sum += texture(flowGradedWorld, point + delta).rgb;
    }
    return sum * 0.25;
}
#endif
