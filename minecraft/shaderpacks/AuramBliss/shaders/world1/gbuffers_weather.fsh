#version 120


varying vec4 lmtexcoord;
varying vec4 color;

uniform sampler2D texture;
uniform sampler2D gaux1;
uniform vec4 lightCol;
uniform vec3 sunVec;

uniform vec2 texelSize;
uniform float skyIntensityNight;
uniform float skyIntensity;
uniform float rainStrength;

uniform mat4 gbufferProjectionInverse;
#ifdef AURAM_FLUX_BACKEND
    #include "/lib/auram_radiation.glsl"
    uniform mat4 gbufferModelViewInverse;
    uniform vec3 cameraPosition;
#endif

#define diagonal3(m) vec3((m)[0].x, (m)[1].y, m[2].z)
#define  projMAD(m, v) (diagonal3(m) * (v) + (m)[3].xyz)
vec3 toLinear(vec3 sRGB){
	return sRGB * (sRGB * (sRGB * 0.305306011 + 0.682171111) + 0.012522878);
}


vec3 toScreenSpace(vec3 p) {
	vec4 iProjDiag = vec4(gbufferProjectionInverse[0].x, gbufferProjectionInverse[1].y, gbufferProjectionInverse[2].zw);
    vec3 p3 = p * 2. - 1.;
    vec4 fragposition = iProjDiag * p3.xyzz + gbufferProjectionInverse[3];
    return fragposition.xyz / fragposition.w;
}
//////////////////////////////VOID MAIN//////////////////////////////
//////////////////////////////VOID MAIN//////////////////////////////
//////////////////////////////VOID MAIN//////////////////////////////
//////////////////////////////VOID MAIN//////////////////////////////
//////////////////////////////VOID MAIN//////////////////////////////

void main() {
/* DRAWBUFFERS:2 */
    vec4 particleColor = color;
    #ifdef AURAM_FLUX_BACKEND
        bool radioactiveRainPlate = color.r + 0.002 < color.g;
        if (radioactiveRainPlate) particleColor.r = particleColor.g;
    #endif
	gl_FragData[0] = texture2D(texture, lmtexcoord.xy)*particleColor;
		gl_FragData[0].a = clamp(gl_FragData[0].a -0.1,0.0,1.0)*0.5;
		vec3 albedo = toLinear(gl_FragData[0].rgb*particleColor.rgb);
		vec3 ambient = texture2D(gaux1,(lmtexcoord.zw*15.+0.5)*texelSize).rgb;

		gl_FragData[0].rgb = dot(albedo,vec3(1.0))*ambient*10./3.0/150.*0.1;
    #ifdef AURAM_FLUX_BACKEND
        if (radioactiveRainPlate) {
            vec3 viewPos = toScreenSpace(gl_FragCoord.xyz * vec3(texelSize, 1.0));
            vec2 worldXZ = ((gbufferModelViewInverse * vec4(viewPos, 1.0)).xyz + cameraPosition).xz;
            gl_FragData[0].rgb = auramTintRadioactiveRain(gl_FragData[0].rgb, auramSampleRadiation(worldXZ));
        }
    #endif



}
