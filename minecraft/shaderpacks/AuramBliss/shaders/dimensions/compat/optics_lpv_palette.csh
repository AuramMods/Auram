#include "/lib/settings.glsl"
#include "/lib/lpv_palette.glsl"

layout(local_size_x = 64) in;
layout(rg32ui, binding = 0) uniform writeonly uimage2D opticsPalette;

void main() {
    int index = int(gl_GlobalInvocationID.x);
    imageStore(opticsPalette, ivec2(index, 0), uvec4(blissLpvMaterial(index), 0u, 0u));
}
