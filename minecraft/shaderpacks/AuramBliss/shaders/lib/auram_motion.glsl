vec2 auramShutterStep(vec2 displacement) {
    return displacement * (0.05 * MOTION_BLUR_STRENGTH / (1.0 + length(displacement)));
}

#ifdef AURAM_PRESENTING
// Classes 1-7 carry camera displacement. Hands, portal owners and weather
// have separate motion or units and must not enter the world shutter.
bool auramWorldMotion(vec4 field) {
    return field.w >= 1.0 && field.w <= 7.0;
}

// The graded image is bilinear, but the surface IDs are nearest-filtered.
// Check all contributing texels so a hand or portal cannot bleed into the world.
bool auramWorldTap(vec2 uv) {
    vec2 pixel = uv / texelSize - 0.5;
    vec2 lo = (floor(pixel) + 0.5) * texelSize;
    vec2 hi = (ceil(pixel) + 0.5) * texelSize;
    return auramWorldMotion(texture(surface, lo))
        && auramWorldMotion(texture(surface, hi))
        && auramWorldMotion(texture(surface, vec2(lo.x, hi.y)))
        && auramWorldMotion(texture(surface, vec2(hi.x, lo.y)));
}

vec3 auramMotion(vec2 point, float noise) {
    vec3 original = texture(flowGradedWorld, point).rgb;
    if (flowExposure <= 0.0) return original;
    vec4 field = texture(surface, point);
    if (!auramWorldMotion(field)) return original;

    // A generated pixel may have moved across a silhouette. Refine its vector
    // where possible, but keep the local estimate on newly revealed surfaces.
    vec2 sourcePoint = point + flowPhase * field.xy;
    if (flowPhase != 0.0 && inside(sourcePoint)) {
        vec4 sourceField = texture(surface, sourcePoint);
        if (auramWorldMotion(sourceField) && abs(field.z - sourceField.z) <= field.z * 0.08)
            field = sourceField;
    }

    // Match the native Bliss shutter even when Flow splits a source interval
    // across multiple presentations. Zero exposure still signals a reset.
    vec2 stepUV = auramShutterStep(-field.xy);
    if (max(abs(stepUV.x) / texelSize.x, abs(stepUV.y) / texelSize.y) < 0.035) return original;
    vec3 sum = vec3(0.0);
    float weight = 0.0;
    for (int tap = 0; tap < 4; ++tap) {
        vec2 uv = point + stepUV * (float(tap) - 1.0 - noise);
        if (!auramWorldTap(uv)) continue;
        sum += texture(flowGradedWorld, uv).rgb;
        weight += 1.0;
    }
    return weight > 0.0 ? sum / weight : original;
}
#endif
