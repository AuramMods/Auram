// Voxy draws during the chunk cutout pass. Interactive Foliage draws after it.
// Resolve the distant layer against the completed opaque depth before nearby translucency.
#include "/lib/optics_portal_view.glsl"

/* RENDERTARGETS:2,7 */
uniform sampler2D colortex2;
uniform sampler2D colortex7;
uniform sampler2D colortex13;
uniform sampler2D colortex3;
uniform sampler2D depthtex1;
uniform sampler2D vxDepthTexTrans;
uniform mat4 gbufferProjectionInverse;
uniform mat4 vxProj;

void main() {
    ivec2 pixel = ivec2(gl_FragCoord.xy);
    vec4 nearColor = texelFetch(colortex2, pixel, 0);
    vec4 nearMaterial = texelFetch(colortex7, pixel, 0);
    gl_FragData[0] = nearColor;
    gl_FragData[1] = nearMaterial;

    float lodMaterial = texelFetch(colortex3, pixel, 0).r;
    if (lodMaterial == 0.0) return;

    float nearDepth = texelFetch(depthtex1, pixel, 0).r;
#ifdef AURAM_OPTICS_PORTALS
    // Optics has replaced the scene depth inside the aperture with destination terrain.
    // Source-world water and glass stop at the original entrance, including over destination sky.
    if (opticsPortalCoversPixel(pixel)) nearDepth = texelFetch(opticsPortalEntryDepth, pixel, 0).r;
#endif
    if (nearDepth < 1.0) {
        // Color and Voxy depth were written by the same fragment at this framebuffer pixel.
        float lodDepth = texelFetch(vxDepthTexTrans, pixel, 0).r;
        vec4 nearInLodClip = vxProj * (gbufferProjectionInverse * vec4(0.0, 0.0, nearDepth * 2.0 - 1.0, 1.0));
        if (nearInLodClip.z <= (lodDepth * 2.0 - 1.0) * nearInLodClip.w) return;
    }

    vec4 lodColor = texelFetch(colortex13, pixel, 0);
    gl_FragData[0] = nearColor + (1.0 - nearColor.a) * lodColor;
    gl_FragData[1].a = nearMaterial.a + (1.0 - nearMaterial.a) * lodMaterial * 0.1;
}
