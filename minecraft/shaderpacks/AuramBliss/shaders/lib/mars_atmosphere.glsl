vec3 marsSkyRadiance(vec3 direction, vec3 sunDirection) {
    float altitude = sunDirection.y;
    float daylight = smoothstep(-0.12, 0.43, altitude);
    float twilight = smoothstep(-0.23, -0.035, altitude) * (1.0 - smoothstep(0.06, 0.31, altitude));
    float horizon = exp(-3.2 * abs(direction.y));
    float aboveGround = mix(0.22, 1.0, smoothstep(-0.28, 0.015, direction.y));

    vec3 nightSky = mix(vec3(0.0020, 0.0026, 0.0042), vec3(0.008, 0.0057, 0.0052), horizon);
    vec3 daySky = mix(vec3(0.46, 0.235, 0.100), vec3(0.92, 0.56, 0.26), horizon);
    vec3 duskSky = mix(vec3(0.021, 0.020, 0.028), vec3(0.14, 0.075, 0.047), horizon);
    float sunAngle = 1.0 - max(dot(direction, sunDirection), 0.0);
    vec3 blueAureole = vec3(0.21, 0.43, 0.77) * (0.35 * exp(-18.0 * sunAngle) + 0.65 * exp(-82.0 * sunAngle));
    return aboveGround * (mix(nightSky, daySky, daylight) + twilight * (duskSky + blueAureole));
}

vec3 marsSolarDisk(vec3 direction, vec3 sunDirection) {
    float radius = length(direction - sunDirection);
    float disk = 1.0 - smoothstep(0.011, 0.015, radius);
    float visible = smoothstep(-0.023, 0.006, sunDirection.y) * smoothstep(-0.016, 0.0, direction.y);
    vec3 tint = mix(vec3(0.64, 0.80, 1.0), vec3(1.0, 0.89, 0.76), smoothstep(0.06, 0.26, sunDirection.y));
    return 16.0 * tint * (disk * visible);
}
