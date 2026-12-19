#include "/lib/settings.glsl"

#if defined AURAM_FLOW_POST_V1 && DEBUG_VIEW != debug_SHADOWMAP
const int auramPresentationV1 = 1;
#ifdef AURAM_FLOW_CAMERA_V1
const int auramInputCleanV1 = 1;
const int auramGradeV1 = 1;
#endif
#ifdef AETHER_SHADER
const bool auramPresentationAether = true;
#endif
#endif
#if 0
#include "/lib/auram_present.glsl"
#endif

varying vec2 texcoord;
uniform vec2 texelSize;

uniform sampler2D colortex7;
uniform sampler2D colortex14;
uniform sampler2D depthtex0;
uniform sampler2D noisetex;

uniform float viewHeight;
uniform float viewWidth;
uniform float aspectRatio;

uniform float frameTimeCounter;

uniform int hideGUI;

#include "/lib/color_transforms.glsl"
#include "/lib/color_dither.glsl"
#include "/lib/res_params.glsl"

#ifdef AURAM_FLOW_CAMERA_V1
    #ifdef TAA_UPSCALING
        const float auramRenderScale = SCALE_FACTOR;
    #else
        const float auramRenderScale = 1.0;
    #endif
#endif

#include "/lib/auram_grade.glsl"

void main() {
    /* DRAWBUFFERS:7 */
    #ifdef AETHER_SHADER
        gl_FragData[0].rgb = auramGrade(colortex7, texcoord, true);
    #else
        gl_FragData[0].rgb = auramGrade(colortex7, texcoord, false);
    #endif
}
