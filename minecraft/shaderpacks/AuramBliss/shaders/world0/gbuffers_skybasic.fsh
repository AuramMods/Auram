#version 120

/* RENDERTARGETS:10 */

varying vec3 backdropColor;
uniform int renderStage;
uniform int auramCubeViewFace;

void main() {
    // Cubism submits the backdrop after Oculus leaves its sky rendering phase.
    if (renderStage != MC_RENDER_STAGE_NONE || auramCubeViewFace != 7) discard;
    gl_FragData[0] = vec4(backdropColor, 1.0);
}
