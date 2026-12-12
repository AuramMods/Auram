#ifndef AURAM_CUBE_CLOUDS
#define AURAM_CUBE_CLOUDS

#include "/lib/auram_cube_axes.glsl"

#ifdef AETHER_SHADER
const float auramProfileCloudBase = AETHER_CLOUD_BASE;
const float auramProfileLowCloudTop = AETHER_CLOUD_BASE + AETHER_CLOUD_THICKNESS;
#else
const float auramProfileCloudBase = CloudLayer0_height;
const float auramProfileLowCloudTop = CloudLayer0_height + 100.0;
#endif
const float auramProfileMiddleCloudTop = max(CloudLayer1_height, auramProfileLowCloudTop) + 100.0;
const float auramProfileCloudTop = max(CloudLayer2_height, auramProfileMiddleCloudTop) + 2.5;

// The planet's surface is at storage Y=64 and its atmosphere ends near Y=320.
const float auramCubeCloudBase = 112.0;
const float auramCubeCloudTop = 272.0;
const float auramCubeCloudHeightScale =
    (auramCubeCloudTop - auramCubeCloudBase) / (auramProfileCloudTop - auramProfileCloudBase);

float auramCloudPhysicalHeight(float profileHeight) {
    return auramCubeCloudBase + (profileHeight - auramProfileCloudBase) * auramCubeCloudHeightScale;
}

float auramCloudProfileHeight(float physicalHeight) {
    return auramProfileCloudBase + (physicalHeight - auramCubeCloudBase) / auramCubeCloudHeightScale;
}

// The shared field puts block centers at half-integers. Cloud shells use the geometric center.
vec3 cloudCubeCamera() {
    return vec3(auramCubeCameraCell) + (auramCubeCameraFraction - 0.5);
}

float auramCloudCenterHeight(float cameraY, vec3 cubeCamera) {
    return cameraY - dot(cubeCamera, cubeFieldDirection(vec3(0.0, 1.0, 0.0)));
}

bool auramCloudShellSlab(float p, float d, float radius, inout vec2 span) {
    if (d == 0.0) return abs(p) <= radius;
    vec2 times = (vec2(-radius, radius) - p) / d;
    span.x = max(span.x, min(times.x, times.y));
    span.y = min(span.y, max(times.x, times.y));
    return span.y >= max(span.x, 0.0);
}

bool auramCloudShellInterval(vec3 origin, vec3 direction, float radius, out vec2 span) {
    span = vec2(-1e20, 1e20);
    return radius > 0.0 && auramCloudShellSlab(origin.x, direction.x, radius, span)
        && auramCloudShellSlab(origin.y, direction.y, radius, span)
        && auramCloudShellSlab(origin.z, direction.z, radius, span);
}

#endif
