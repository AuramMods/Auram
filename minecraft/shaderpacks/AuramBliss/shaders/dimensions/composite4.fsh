#include "/lib/settings.glsl"
#include "/lib/res_params.glsl"
#include "/lib/optics_portal_view.glsl"

uniform sampler2D colortex3;
uniform float viewWidth;
uniform float viewHeight;
// Compute 3x3 min max for TAA

//////////////////////////////VOID MAIN//////////////////////////////
//////////////////////////////VOID MAIN//////////////////////////////
//////////////////////////////VOID MAIN//////////////////////////////
//////////////////////////////VOID MAIN//////////////////////////////
//////////////////////////////VOID MAIN//////////////////////////////

vec3 taaNeighbor(ivec2 pixel, int owner, vec3 center) {
  #ifdef AURAM_OPTICS_PORTALS
    if (owner >= 0) return opticsPortalClampSample(colortex3, pixel, owner, center);
  #endif
  return texelFetch(colortex3, pixel, 0).rgb;
}

void main() {
/* DRAWBUFFERS:06 */
  ivec2 center = ivec2(gl_FragCoord.xy);
  ivec2 low = max(center - 1, ivec2(0));
  ivec2 high = min(center + 1, ivec2(TAA_VIEWPORT_SIZE(vec2(viewWidth, viewHeight))) - 1);

  vec3 col0 = texelFetch2D(colortex3, center, 0).rgb;
  int owner = -1;
  #ifdef AURAM_OPTICS_PORTALS
    if (opticsPortalDataReady && opticsPortalInBounds(center, opticsPortalBounds, 1.0)) {
      owner = opticsPortalViewAt(center);
    }
  #endif
  vec3 col1 = taaNeighbor(high, owner, col0);
  vec3 col2 = taaNeighbor(ivec2(high.x, low.y), owner, col0);
  vec3 col3 = taaNeighbor(low, owner, col0);
  vec3 col4 = taaNeighbor(ivec2(low.x, high.y), owner, col0);
  vec3 col5 = taaNeighbor(ivec2(center.x, high.y), owner, col0);
  vec3 col6 = taaNeighbor(ivec2(center.x, low.y), owner, col0);
  vec3 col7 = taaNeighbor(ivec2(low.x, center.y), owner, col0);
  vec3 col8 = taaNeighbor(ivec2(high.x, center.y), owner, col0);

	vec3 colMax = max(col0,max(col1,max(col2,max(col3, max(col4, max(col5, max(col6, max(col7, col8))))))));
	vec3 colMin = min(col0,min(col1,min(col2,min(col3, min(col4, min(col5, min(col6, min(col7, col8))))))));

	vec3 colMax5 = max(col0,max(col5,max(col6,max(col7,col8))));
	vec3 colMin5 = min(col0,min(col5,min(col6,min(col7,col8))));

	colMin = 0.5 * (colMin + colMin5);
	colMax = 0.5 * (colMax + colMax5);

  gl_FragData[0].rgb = colMax;
  gl_FragData[1].rgb = colMin;
}
