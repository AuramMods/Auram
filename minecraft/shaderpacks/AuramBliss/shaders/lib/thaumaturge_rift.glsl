// The end-portal texture is supplied by the rift's entity layer.
vec3 thaumaturgeRiftColor(vec3 direction, float rim) {
    const float tau = 6.28318530718;
    const float pi = 3.14159265359;
    vec3 result = vec3(0.022, 0.017, 0.039);
    for (int i = 0; i < 12; ++i) {
        float layer = float(i);
        float yaw = layer * 2.399963 + 0.32;
        float tilt = layer * 1.287002 + 0.63;
        vec3 ray = direction;
        ray.xz = mat2(cos(yaw), -sin(yaw), sin(yaw), cos(yaw)) * ray.xz;
        ray.xy = mat2(cos(tilt), -sin(tilt), sin(tilt), cos(tilt)) * ray.xy;
        vec2 uv = vec2(atan(ray.z, ray.x) / tau, asin(clamp(ray.y, -1.0, 1.0)) / pi);
        uv *= vec2(7.75 - layer * 0.43, 4.65 - layer * 0.26);
        uv += vec2(0.27, 0.41) * layer + vec2(0.0, frameTimeCounter * (4.0 + layer) / 3600.0);
        float star = texture2D(texture, fract(uv)).r;
        float polarFade = 1.0 - smoothstep(0.86, 1.0, abs(ray.y));
        vec3 tint = mix(vec3(0.099, 0.082, 0.190), vec3(0.095, 0.164, 0.211), fract(layer * 0.618034));
        result = mix(result, tint, star * polarFade * (0.09 + 0.46 / (12.0 - layer)));
    }
    return result + vec3(0.019, 0.008, 0.035) * rim;
}
