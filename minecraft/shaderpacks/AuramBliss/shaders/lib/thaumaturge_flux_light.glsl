#ifndef AURAM_THAUMATURGE_FLUX_LIGHT
#define AURAM_THAUMATURGE_FLUX_LIGHT
const vec3 thaumaturgeFluxLight = vec3(0.79, 0.07, 1.0);

#if defined AURAM_FLUX_GAS_VAPOR && defined VOLUMETRIC_VAPOR && defined TOGGLE_VL_FOG
    #define AURAM_RENDER_FLUX_GAS_AS_VAPOR
#endif
#endif
