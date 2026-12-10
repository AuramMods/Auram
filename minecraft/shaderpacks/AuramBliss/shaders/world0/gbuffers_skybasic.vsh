#version 120
#include "/lib/settings.glsl"
#include "/lib/res_params.glsl"
#include "/lib/TAA_jitter.glsl"

varying vec3 backdropColor;
uniform vec2 texelSize;
uniform int framemod8;

void main() {
    gl_Position = ftransform();
    #ifdef TAA_UPSCALING
        gl_Position.xy = gl_Position.xy * RENDER_SCALE + (RENDER_SCALE - 1.0) * gl_Position.w;
    #endif
    #ifdef TAA
        gl_Position.xy += offsets[framemod8] * gl_Position.w * texelSize;
    #endif
    backdropColor = gl_Color.rgb;
}
