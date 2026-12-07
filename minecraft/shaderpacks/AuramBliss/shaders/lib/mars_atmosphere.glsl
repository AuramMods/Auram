#include "/lib/rocky_planet.glsl"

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
    return aboveGround * (mix(nightSky, daySky * 0.55, daylight) + twilight * (duskSky + blueAureole));
}

vec3 marsSolarDisk(vec3 direction, vec3 sunDirection) {
    float radius = length(direction - sunDirection);
    float disk = 1.0 - smoothstep(0.011, 0.015, radius);
    float visible = smoothstep(-0.023, 0.006, sunDirection.y) * smoothstep(-0.016, 0.0, direction.y);
    vec3 tint = mix(vec3(0.64, 0.80, 1.0), vec3(1.0, 0.89, 0.76), smoothstep(0.06, 0.26, sunDirection.y));
    return 16.0 * tint * (disk * visible);
}

float rockyPlanetCloudCover(vec3 direction, float time, sampler2D noiseAtlas) {
    if (auramRockyPlanet == auramMars) return 0.0;
    bool venus = auramRockyPlanet == auramVenus;
    vec2 cloudUV = direction.xz / (0.28 + max(direction.y, 0.0));
    cloudUV *= venus ? vec2(0.008, 0.028) : vec2(0.046, 0.087);
    cloudUV += time * (venus ? vec2(0.0007, 0.00012) : vec2(0.001, -0.00035));
    float broad = texture2DLod(noiseAtlas, cloudUV, 0.0).r;
    float detail = texture2DLod(noiseAtlas, cloudUV * 3.1 + vec2(0.14, 0.53), 0.0).g;
    float field = mix(broad, detail, 0.24);
    if (venus) return mix(0.34, 0.94, smoothstep(0.21, 0.77, field));
    return 0.49 * smoothstep(0.54, 0.79, field) * smoothstep(0.0, 0.12, direction.y);
}

vec3 rockyPlanetSky(vec3 direction, vec3 sunDirection, float time, sampler2D noiseAtlas) {
    if (auramRockyPlanet == auramMars) return marsSkyRadiance(direction, sunDirection);
    bool venus = auramRockyPlanet == auramVenus;
    float daylight = smoothstep(-0.17, 0.36, sunDirection.y);
    float horizon = exp(-3.8 * abs(direction.y));
    float aboveGround = mix(0.22, 1.0, smoothstep(-0.28, 0.015, direction.y));
    float sunGlow = exp((max(dot(direction, sunDirection), 0.0) - 1.0) * (venus ? 8.0 : 17.0));
    float clouds = rockyPlanetCloudCover(direction, time, noiseAtlas);
    vec3 daySky = venus ? mix(vec3(0.39, 0.24, 0.092), vec3(0.92, 0.53, 0.21), horizon)
                        : mix(vec3(0.30, 0.034, 0.009), vec3(1.23, 0.28, 0.042), horizon);
    vec3 nightSky = venus ? mix(vec3(0.004, 0.0027, 0.0016), vec3(0.035, 0.013, 0.0045), horizon)
                          : mix(vec3(0.0016, 0.0009, 0.0013), vec3(0.021, 0.0028, 0.0015), horizon);
    vec3 glow = venus ? vec3(0.57, 0.36, 0.13) : vec3(1.0, 0.21, 0.036);
    vec3 dayCloud = venus ? mix(vec3(0.29, 0.16, 0.049), vec3(0.84, 0.62, 0.28), sunGlow)
                          : mix(vec3(0.31, 0.042, 0.016), vec3(1.22, 0.36, 0.08), 0.35 + 0.65 * sunGlow);
    vec3 sky = mix(nightSky, daySky + glow * sunGlow, daylight);
    vec3 cloud = mix(nightSky * 0.58, dayCloud, daylight);
    return aboveGround * mix(sky, cloud, clouds);
}

vec3 rockyPlanetCelestials(vec3 direction, vec3 sunDirection, float starLight, float time, sampler2D noiseAtlas) {
    float night = 1.0 - smoothstep(-0.26, -0.07, sunDirection.y);
    vec3 stars = vec3(starLight * 4.0 * night * smoothstep(0.0, 0.15, direction.y));
    if (auramRockyPlanet == auramMars) return stars + marsSolarDisk(direction, sunDirection);
    float cloud = rockyPlanetCloudCover(direction, time, noiseAtlas);
    if (auramRockyPlanet == auramVenus) {
        float angle = 1.0 - max(dot(direction, sunDirection), 0.0);
        float glow = exp(-85.0 * angle) * smoothstep(-0.04, 0.11, sunDirection.y);
        return stars * (0.10 * (1.0 - cloud)) + vec3(0.85, 0.54, 0.22) * glow * (1.0 - 0.65 * cloud);
    }
    float disk = 1.0 - smoothstep(0.022, 0.027, length(direction - sunDirection));
    float visible = smoothstep(-0.025, 0.005, sunDirection.y) * smoothstep(-0.016, 0.0, direction.y);
    return (stars + vec3(18.0, 9.9, 4.5) * (disk * visible)) * (1.0 - cloud);
}
