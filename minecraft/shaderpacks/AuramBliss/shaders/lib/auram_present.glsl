#include "/lib/settings.glsl"
#include "/lib/res_params.glsl"

vec3 auramPresentV1(vec2 point) {
    return texture(mergedWorld, point).rgb;
}
