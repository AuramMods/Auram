#include "/lib/settings.glsl"
#include "/lib/auram_weather.glsl"

varying vec2 texcoord;

uniform sampler2D colortex4;
#ifdef AURAM_LOCAL_WEATHER
flat varying vec2 auramVisualRainWind;
flat varying float auramNearbyPrecipitation;
uniform vec3 cameraPosition;
uniform mat4 gbufferModelViewInverse;

float auramCheckNearbyPrecipitation() {
    if (!auramWeatherActive || auramWeatherDry) return 0.0;
    vec2 origin = cameraPosition.xz + gbufferModelViewInverse[3].xz;
    mat3 inverseRows = transpose(mat3(gbufferModelViewInverse));
    float radius = auramRainStreakEnd * max(length(inverseRows[0]), length(inverseRows[2]));
    if (radius > 44.0 || any(greaterThan(abs(origin), vec2(4194304.0)))) return 1.0;
    int side = int(auramWeatherGrid.z);
    ivec2 center = ivec2(floor(origin / 16.0 - auramWeatherGrid.xy));
    if (any(lessThan(center, ivec2(4))) || any(greaterThanEqual(center, ivec2(side - 4)))) return 1.0;
    for (int row = -4; row <= 4; ++row) {
        for (int column = -4; column <= 4; ++column) {
            ivec2 cell = center + ivec2(column, row);
            float previous = texelFetch2D(auramWeather, cell, 0).a;
            float latest = texelFetch2D(auramWeather, cell + ivec2(0, side), 0).a;
            vec2 snow = texelFetch2D(auramWeather, cell + ivec2(0, 2 * side), 0).ba;
            if (max(max(previous, latest), max(snow.x, snow.y)) >= 0.03) return 1.0;
        }
    }
    return 0.0;
}
#elif defined AURAM_DUST_WEATHER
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
        auramNearbyPrecipitation = auramCheckNearbyPrecipitation();
    #elif defined AURAM_DUST_WEATHER
        auramSandDrift = texelFetch2D(colortex4, auramSandDriftPixel, 0).rgb
                       + texelFetch2D(colortex4, auramSandDriftFractionPixel, 0).rgb;
    #endif

	exposure = vec4(vec3(texelFetch2D(colortex4,ivec2(10,37),0).r),texelFetch2D(colortex4,ivec2(10,37),0).r);
	rodExposureDepth = texelFetch2D(colortex4,ivec2(14,37),0).rg;
	rodExposureDepth.y = sqrt(rodExposureDepth.y/65000.0);
}
