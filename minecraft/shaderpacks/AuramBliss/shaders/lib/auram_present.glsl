#include "/lib/settings.glsl"
#include "/lib/res_params.glsl"

#ifdef AURAM_FLOW_CAMERA_V1
uniform float frameTimeCounter;
uniform float aspectRatio;
uniform int hideGUI;
uniform sampler2D noisetex;

#define texture2D texture
#define colortex7 flowGradedWorld
#define AURAM_PRESENTING
#include "/lib/color_transforms.glsl"
#include "/lib/color_dither.glsl"
#include "/lib/auram_grade.glsl"
#include "/lib/auram_motion.glsl"
#include "/lib/auram_camera.glsl"

vec3 auramPresentV1(vec2 point) {
    float noise = interleaved_gradientNoise();
    vec3 result;
    if (flowUseGrade) {
        #ifdef MOTION_BLUR
            result = auramMotion(point, noise);
        #else
            result = texture(flowGradedWorld, point).rgb;
        #endif
    } else {
        result = auramGrade(mergedWorld, point, flowAether);
    }
    if (texture(surface, point).z < 0.0) result = vec3(0.0);
    #if defined LOW_HEALTH_EFFECT || defined DAMAGE_TAKEN_EFFECT || defined WATER_ON_CAMERA_EFFECT
        if (flowUseGrade) applyGameplayEffects(result, point, noise);
    #endif
    #ifdef CAMERA_GRIDLINES
        doCameraGridLines(result, point);
    #endif
    return result;
}
#else
vec3 auramPresentV1(vec2 point) {
    return texture(mergedWorld, point).rgb;
}
#endif
