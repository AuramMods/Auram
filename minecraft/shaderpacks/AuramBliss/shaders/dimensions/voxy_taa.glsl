#include "/lib/taa_option.glsl"
#include "/lib/res_params.glsl"

{
#ifdef TAA
    #include "/lib/TAA_jitter.glsl"
    // Voxy applies jitter inside its own viewport. Match the near terrain's pixel displacement.
    #ifdef TAA_UPSCALING
        return offsets[framemod8] / TAA_VIEWPORT_SIZE(round(1.0 / texelSize));
    #else
        return offsets[framemod8] * texelSize;
    #endif
#else
    return vec2(0.0);
#endif
}
