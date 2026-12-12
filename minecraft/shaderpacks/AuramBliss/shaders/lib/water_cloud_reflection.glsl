#include "/lib/auram_cube_clouds.glsl"

vec3 auramWaterSkyDirection(vec3 reflected, vec3 surfaceOffset, float cameraAltitude) {
    #if defined VOLUMETRIC_CLOUDS && defined CloudLayer0
        #ifdef AETHER_SHADER
            float cloudHeight = AETHER_CLOUD_BASE + AETHER_CLOUD_THICKNESS * 0.5;
        #else
            float cloudHeight = CloudLayer0_height + 50.0;
        #endif
        if (auramCubeViewFace != 0) {
            float up = dot(reflected, auramSurfaceUp(surfaceOffset));
            vec3 camera = cloudCubeCamera();
            vec3 surface = camera + cubeFieldDirection(surfaceOffset);
            float radius = auramCloudPhysicalHeight(cloudHeight) - auramCloudCenterHeight(cameraAltitude, camera);
            vec2 span;
            if (up > 0.002 && max(max(abs(surface.x), abs(surface.y)), abs(surface.z)) < radius
                    && auramCloudShellInterval(surface, cubeFieldDirection(reflected), radius, span)) {
                // The sky atlas is centered on the camera, so aim at the same point on the cloud shell.
                vec3 cameraToCloud = surfaceOffset + reflected * span.y;
                return normalize(mix(reflected, normalize(cameraToCloud), smoothstep(0.002, 0.018, up)));
            }
            return reflected;
        }
        float heightAboveWater = cloudHeight - (cameraAltitude + surfaceOffset.y);
        if (heightAboveWater > 0.0 && reflected.y > 0.002) {
            // The sky atlas was rendered from the camera. Aim its lookup at the
            // cloud point hit by the ray that starts at the water surface.
            vec3 cameraToCloud = surfaceOffset + reflected * (heightAboveWater / reflected.y);
            return normalize(mix(reflected, normalize(cameraToCloud), smoothstep(0.002, 0.018, reflected.y)));
        }
    #endif
    return reflected;
}
