#include "/lib/settings.glsl"
#include "/lib/auram_weather.glsl"

varying vec2 texcoord;

uniform sampler2D colortex4;
#ifdef AURAM_LOCAL_WEATHER
flat varying vec2 auramVisualRainWind;
#elif defined AURAM_ATUM_WEATHER
flat varying vec3 auramSandDrift;
#endif

flat varying vec4 exposure;
flat varying vec2 rodExposureDepth;

//////////////////////////////VOID MAIN//////////////////////////////
//////////////////////////////VOID MAIN//////////////////////////////
//////////////////////////////VOID MAIN//////////////////////////////
//////////////////////////////VOID MAIN//////////////////////////////
//////////////////////////////VOID MAIN//////////////////////////////

void main() {

	gl_Position = ftransform();
	texcoord = gl_MultiTexCoord0.xy;
    #ifdef AURAM_LOCAL_WEATHER
        vec3 windStart = texelFetch2D(colortex4, auramRainWindStartPixel, 0).rgb;
        vec2 windTarget = texelFetch2D(colortex4, auramRainWindTargetPixel, 0).rg;
        auramVisualRainWind = auramBlendRainWind(windStart, windTarget);
    #elif defined AURAM_ATUM_WEATHER
        auramSandDrift = texelFetch2D(colortex4, auramSandDriftPixel, 0).rgb
                       + texelFetch2D(colortex4, auramSandDriftFractionPixel, 0).rgb;
    #endif

	exposure = vec4(vec3(texelFetch2D(colortex4,ivec2(10,37),0).r),texelFetch2D(colortex4,ivec2(10,37),0).r);
	rodExposureDepth = texelFetch2D(colortex4,ivec2(14,37),0).rg;
	rodExposureDepth.y = sqrt(rodExposureDepth.y/65000.0);
}
