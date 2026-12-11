#include "/lib/taa_option.glsl"
#include "/lib/res_params.glsl"

void main() {
    gl_Position = ftransform();
    gl_Position.xy = (gl_Position.xy + 1.0) * RENDER_SCALE - 1.0;
}
