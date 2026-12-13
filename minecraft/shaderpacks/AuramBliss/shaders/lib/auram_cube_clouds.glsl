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

// The shared field puts block centers at half-integers. Cloud shells use the geometric center.
vec3 cloudCubeCamera() {
    return vec3(auramCubeCameraCell) + (auramCubeCameraFraction - 0.5);
}

float auramCloudCenterHeight(float cameraY, vec3 cubeCamera) {
    return cameraY - dot(cubeCamera, cubeFieldDirection(vec3(0.0, 1.0, 0.0)));
}

// Use the same 32-block inset as PlanetTime and the slanted rain columns. The
// face center is at storage Y=64.5, including the half-block grid offset.
float auramCloudCore(float centerHeight) {
    return max(32.5 - centerHeight, 0.0);
}

vec3 auramCloudNormalVector(vec3 point, float core) {
    return point - clamp(point, -core, core);
}

// A plane tangent to the rounded box clips only empty space. Start at the
// bounding box and converge from outside, including at a curved silhouette.
bool auramCloudBoundary(vec3 origin, vec3 direction, float core, float rounding, inout float t) {
    for (int i = 0; i < 10; ++i) {
        vec3 normal = auramCloudNormalVector(origin + direction * t, core);
        float dist = length(normal);
        if (dist - rounding <= 0.002) return true;
        float approach = -dot(normal, direction);
        if (approach <= 0.0) return false;
        t += (dist - rounding) * dist / approach;
    }
    return false;
}

bool auramCloudShellInterval(vec3 origin, vec3 direction, float core, float radius, out vec2 span) {
    vec3 inverseRay = 1.0 / mix(direction, vec3(1e-12), lessThan(abs(direction), vec3(1e-12)));
    vec3 a = (-radius - origin) * inverseRay;
    vec3 b = (radius - origin) * inverseRay;
    vec3 nearHit = min(a, b), farHit = max(a, b);
    span = vec2(max(max(nearHit.x, nearHit.y), nearHit.z), min(min(farHit.x, farHit.y), farHit.z));
    if (span.y < max(0.0, span.x)) return false;
    float rounding = radius - core;
    // From below the deck only the forward exit is visible. Keep the
    // negative entry behind the eye so it cannot cast another shadow.
    if (span.x >= 0.0 || length(auramCloudNormalVector(origin, core)) > rounding) {
        if (!auramCloudBoundary(origin, direction, core, rounding, span.x)) return false;
    }
    float reverseHit = -span.y;
    if (!auramCloudBoundary(origin, -direction, core, rounding, reverseHit)) return false;
    span.y = -reverseHit;
    return span.y >= max(0.0, span.x);
}

#endif
