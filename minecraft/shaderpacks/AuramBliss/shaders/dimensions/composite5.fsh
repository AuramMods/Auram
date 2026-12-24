#include "/lib/settings.glsl"
#include "/lib/auram_lod_depth.glsl"
#include "/lib/res_params.glsl"

/*
const int colortex0Format = RGBA16F;				// low res clouds (deferred->composite2) + low res VL (composite5->composite15)
const int colortex1Format = RGBA16;					// terrain gbuffer (gbuffer->composite2)
const int colortex2Format = RGBA16F;				// forward + transparencies (gbuffer->composite4)
const int colortex3Format = R11F_G11F_B10F;			// frame buffer + bloom (deferred6->final)
const int colortex4Format = RGBA16F;				// light values and skyboxes (everything)
const int colortex6Format = R11F_G11F_B10F;			// additionnal buffer for bloom (composite3->final)
const int colortex7Format = RGBA8;					// Final output, transparencies id (gbuffer->composite4)
const int colortex8Format = RGBA8;					// Specular Texture
const int colortex9Format = RGBA8;					// rain in alpha
const int colortex10Format = RGBA16;				// resourcepack Skies
const int colortex11Format = RGBA16; 				// unchanged translucents albedo, alpha and tangent normals
*/
#ifdef BLISS_PACKED_GBUFFER
/*
const int colortex12Format = RGBA32F;              // Visible near opaque, LoD opaque, LoD translucent and mixed depth.
*/
#else
/*
const int colortex12Format = RGBA16F;              // Distant Horizons + vanilla mixed depth.
*/
#endif
/*

const int colortex13Format = RGBA16F;				// low res VL (composite5->composite15)
*/
#ifdef BLISS_PACKED_GBUFFER
/*
const int colortex14Format = RGBA32F;             // SSAO and SS-SSS in RG, signed front depth in B, translucent skylight in A.
const int colortex15Format = RGBA16;              // Packed 8-bit normals, AO and specular data.
*/
#else
/*
const int colortex14Format = RGBA16;              // SSAO and SS-SSS in RG, translucent skylight in A.
const int colortex15Format = RGBA8;               // Flat normals and vanilla AO.
*/
#endif

//no need to clear the buffers, saves a few fps
const bool colortex0Clear = false;
const bool colortex1Clear = false;
const bool colortex2Clear = true;
const bool colortex4Clear = false;
const bool colortex5Clear = false;
const bool colortex6Clear = false;
#ifdef AURAM_VOXY_DEPTH
// Before deferred3, Voxy uses 3 for material and 13 for premultiplied color.
const bool colortex3Clear = true;
const bool colortex13Clear = true;
const vec4 colortex3ClearColor = vec4(0.0, 0.0, 0.0, 0.0);
const vec4 colortex13ClearColor = vec4(0.0, 0.0, 0.0, 0.0);
const bool colortex7Clear = true;
const vec4 colortex7ClearColor = vec4(0.0, 0.0, 0.0, 0.0);
#else
const bool colortex3Clear = false;
const bool colortex13Clear = false;
const bool colortex7Clear = false;
#endif
const bool colortex8Clear = false;
const bool colortex9Clear = true;
const bool colortex10Clear = true;
const vec4 colortex10ClearColor = vec4(0.0, 0.0, 0.0, 0.0);
const bool colortex11Clear = true;
const bool colortex12Clear = false;
const bool colortex14Clear = true;
const bool colortex15Clear = false;
#ifdef AURAM_VOXY_DEPTH
/*
const int colortex16Format = R32F;                  // Opaque Voxy depth written with its material.
*/
const bool colortex16Clear = true;
const vec4 colortex16ClearColor = vec4(0.0, 0.0, 0.0, 0.0);
#endif


#ifdef SCREENSHOT_MODE
	/*
	const int colortex5Format = RGBA32F;// TAA buffer (everything)
	*/
#else
	/*
	const int colortex5Format = R11F_G11F_B10F;	// TAA buffer (everything)
	*/
#endif


varying vec2 texcoord;
flat varying float tempOffsets;
uniform sampler2D colortex0;
uniform sampler2D colortex1;
uniform sampler2D colortex3;
uniform sampler2D colortex5;
uniform sampler2D colortex6;
uniform sampler2D colortex10;
uniform sampler2D colortex12;
uniform sampler2D colortex14;
uniform sampler2D depthtex0;
uniform sampler2D depthtex1;

uniform vec2 texelSize;
uniform float frameTimeCounter;
uniform float viewHeight;
uniform float viewWidth;
uniform vec3 previousCameraPosition;
uniform mat4 gbufferPreviousModelView;

uniform int hideGUI;

#ifdef DAMAGE_TAKEN_EFFECT
	uniform float CriticalDamageTaken;
#endif

#include "/lib/util.glsl"
#include "/lib/projections.glsl"
#include "/lib/auram_cube_field.glsl"
#include "/lib/auram_glass_motion.glsl"


uniform int framemod8;
#include "/lib/TAA_jitter.glsl"
#include "/lib/optics_portal_temporal.glsl"

vec2 decodeVec2(float a){
    const vec2 constant1 = 65535. / vec2( 256., 65536.);
    const float constant2 = 256. / 255.;
    return fract( a * constant1 ) * constant2 ;
}

float luma(vec3 color) {
	return dot(color,vec3(0.21, 0.72, 0.07));
}
float interleaved_gradientNoise(){
	return fract(52.9829189*fract(0.06711056*gl_FragCoord.x + 0.00583715*gl_FragCoord.y)+tempOffsets);
}
float triangularize(float dither)
{
    float center = dither*2.0-1.0;
    dither = center*inversesqrt(abs(center));
    return clamp(dither-fsign(center),0.0,1.0);
}
vec4 fp10Dither(vec4 color ,float dither){
	const vec3 mantissaBits = vec3(6.,6.,5.);
	vec3 exponent = floor(log2(color.rgb));
	return vec4(color.rgb + dither*exp2(-mantissaBits)*exp2(exponent), color.a);
}

vec3 toClipSpace3Prev(vec3 viewSpacePosition) {
    return projMAD(gbufferPreviousProjection, viewSpacePosition) / -viewSpacePosition.z * 0.5 + 0.5;
}
vec3 tonemap(vec3 col){
	return col/(1+luma(col));
}
vec3 invTonemap(vec3 col){
	return col/(1-luma(col));
}
void convertHandDepth(inout float depth) {
    float ndcDepth = depth * 2.0 - 1.0;
    ndcDepth /= MC_HAND_DEPTH;
    depth = ndcDepth * 0.5 + 0.5;
}
float convertHandDepth2( float depth) {
    float ndcDepth = depth * 2.0 - 1.0;
    ndcDepth /= MC_HAND_DEPTH;
    return ndcDepth * 0.5 + 0.5;
}


#ifdef AURAM_LOD_DEPTH
uniform sampler2D dhDepthTex;
#endif
uniform float near;
uniform float far;
uniform float dhFarPlane;
uniform float dhNearPlane;

#include "/lib/DistantHorizons_projections.glsl"


float ld(float dist) {
    return (2.0 * near) / (far + near - dist * (far - near));
}
float DH_ld(float dist) {
    return (2.0 * dhNearPlane) / (dhFarPlane + dhNearPlane - dist * (dhFarPlane - dhNearPlane));
}
float DH_inv_ld (float lindepth){
	return -((2.0*dhNearPlane/lindepth)-dhFarPlane-dhNearPlane)/(dhFarPlane-dhNearPlane);
}

float linearizeDepthFast(const in float depth, const in float near, const in float far) {
    return (near * far) / (depth * (near - far) + far);
}
float invertlinearDepthFast(const in float depth, const in float near, const in float far) {
	return ((2.0*near/depth)-far-near)/(far-near);
}

vec3 toClipSpace3Prev_DH( vec3 viewSpacePosition, bool depthCheck ) {

	#ifdef AURAM_LOD_DEPTH
		mat4 projectionMatrix = depthCheck ? dhPreviousProjection : gbufferPreviousProjection;
   		return projMAD(projectionMatrix, viewSpacePosition) / -viewSpacePosition.z * 0.5 + 0.5;
	#else
    	return projMAD(gbufferPreviousProjection, viewSpacePosition) / -viewSpacePosition.z * 0.5 + 0.5;
	#endif
}

vec3 toScreenSpace_DH_special(vec3 POS, bool depthCheck ) {

	vec4 viewPos = vec4(0.0);
	vec3 feetPlayerPos = vec3(0.0);
	vec4 iProjDiag = vec4(0.0);
	#ifdef AURAM_LOD_DEPTH
    	if (depthCheck) {
			iProjDiag = vec4(dhProjectionInverse[0].x, dhProjectionInverse[1].y, dhProjectionInverse[2].zw);

    		feetPlayerPos = POS * 2.0 - 1.0;
    		viewPos = iProjDiag * feetPlayerPos.xyzz + dhProjectionInverse[3];
			viewPos.xyz /= viewPos.w;

		} else {
	#endif
			iProjDiag = vec4(gbufferProjectionInverse[0].x, gbufferProjectionInverse[1].y, gbufferProjectionInverse[2].zw);

    		feetPlayerPos = POS * 2.0 - 1.0;
    		viewPos = iProjDiag * feetPlayerPos.xyzz + gbufferProjectionInverse[3];
			viewPos.xyz /= viewPos.w;
			
	#ifdef AURAM_LOD_DEPTH
		}
	#endif

    return viewPos.xyz;
}

//Modified texture interpolation from inigo quilez
vec4 smoothfilter(in sampler2D tex, in vec2 uv, vec2 lastCenter, int owner)
{
	vec2 textureResolution = vec2(viewWidth,viewHeight);
    ivec2 nearest = ivec2(clamp(uv, texelSize * 0.5, lastCenter) / texelSize);
	uv = uv*textureResolution + 0.5;
	vec2 iuv = floor( uv );
	vec2 fuv = fract( uv );

	#ifndef SMOOTHESTSTEP_INTERPOLATION
		uv = iuv + (fuv*fuv)*(3.0-2.0*fuv);
	#endif
	#ifdef SMOOTHESTSTEP_INTERPOLATION
		uv = iuv + fuv*fuv*fuv*(fuv*(fuv*6.0-15.0)+10.0);
	#endif

	uv = (uv - 0.5)/textureResolution;
	
	uv = clamp(uv, texelSize * 0.5, lastCenter);
    #ifdef AURAM_OPTICS_PORTALS
        if (owner >= 0) {
            vec2 p = uv / texelSize - 0.5;
            ivec2 first = ivec2(floor(p));
            ivec2 edge = ivec2(lastCenter / texelSize);
            vec2 frac = fract(p);
            vec4 color = vec4(0.0);
            float sum = 0.0;
            for (int i = 0; i < 4; ++i) {
                ivec2 offset = ivec2(i & 1, i >> 1);
                ivec2 pixel = clamp(first + offset, ivec2(0), edge);
                if (opticsPortalViewAt(pixel) != owner) continue;
                vec2 weight = mix(1.0 - frac, frac, vec2(offset));
                color += texelFetch(tex, pixel, 0) * weight.x * weight.y;
                sum += weight.x * weight.y;
            }
            return sum > 0.0 ? color / sum : texelFetch(tex, nearest, 0);
        }
    #endif
    return texture2D(tex, uv);
}
//approximation from SMAA presentation from siggraph 2016
vec3 FastCatmulRom(sampler2D colorTex, vec2 texcoord, vec4 rtMetrics, float sharpenAmount)
{
    vec2 position = rtMetrics.zw * texcoord;
    vec2 centerPosition = floor(position - 0.5) + 0.5;
    vec2 f = position - centerPosition;
    vec2 f2 = f * f;
    vec2 f3 = f * f2;

    float c = sharpenAmount;
    vec2 w0 =        -c  * f3 +  2.0 * c         * f2 - c * f;
    vec2 w1 =  (2.0 - c) * f3 - (3.0 - c)        * f2         + 1.0;
    vec2 w2 = -(2.0 - c) * f3 + (3.0 -  2.0 * c) * f2 + c * f;
    vec2 w3 =         c  * f3 -                c * f2;

    vec2 w12 = w1 + w2;
    vec2 tc12 = rtMetrics.xy * (centerPosition + w2 / w12);
    vec3 centerColor = texture2D(colorTex, vec2(tc12.x, tc12.y)).rgb;

    vec2 tc0 = rtMetrics.xy * (centerPosition - 1.0);
    vec2 tc3 = rtMetrics.xy * (centerPosition + 2.0);
    vec4 color = vec4(texture2D(colorTex, vec2(tc12.x, tc0.y )).rgb, 1.0) * (w12.x * w0.y ) +
                   vec4(texture2D(colorTex, vec2(tc0.x,  tc12.y)).rgb, 1.0) * (w0.x  * w12.y) +
                   vec4(centerColor,                                      1.0) * (w12.x * w12.y) +
                   vec4(texture2D(colorTex, vec2(tc3.x,  tc12.y)).rgb, 1.0) * (w3.x  * w12.y) +
                   vec4(texture2D(colorTex, vec2(tc12.x, tc3.y )).rgb, 1.0) * (w12.x * w3.y );
	
	return color.rgb/color.a;

}

vec3 closestToCamera5taps(vec2 uv, sampler2D depth, bool hand, vec2 lastCenter, vec2 uvScale, int owner)
{
	vec2 firstCenter = texelSize * 0.5;
	vec2 low = max(uv - texelSize * 2.0, firstCenter);
	vec2 high = min(uv + texelSize * 2.0, lastCenter);

	vec3 dtl = vec3(uv - texelSize, texture2D(depth, low * uvScale).x);
	vec3 dtr = vec3(uv + vec2(texelSize.x, -texelSize.y), texture2D(depth, vec2(high.x, low.y) * uvScale).x);
	vec3 dmc = vec3(uv, texture2D(depth, uv * uvScale).x);
	vec3 dbl = vec3(uv + vec2(-texelSize.x, texelSize.y), texture2D(depth, vec2(low.x, high.y) * uvScale).x);
	vec3 dbr = vec3(uv + texelSize, texture2D(depth, high * uvScale).x);

    #ifdef AURAM_OPTICS_PORTALS
        if (owner >= 0) {
            if (opticsPortalViewAt(ivec2(low / texelSize)) != owner) dtl.z = dmc.z;
            if (opticsPortalViewAt(ivec2(vec2(high.x, low.y) / texelSize)) != owner) dtr.z = dmc.z;
            if (opticsPortalViewAt(ivec2(vec2(low.x, high.y) / texelSize)) != owner) dbl.z = dmc.z;
            if (opticsPortalViewAt(ivec2(high / texelSize)) != owner) dbr.z = dmc.z;
        }
    #endif
    if(hand){
        convertHandDepth(dtl.z);
		convertHandDepth(dtr.z);
		convertHandDepth(dmc.z);
		convertHandDepth(dbl.z);
		convertHandDepth(dbr.z);
	}

	vec3 dmin = dmc;
	dmin = dmin.z > dtr.z ? dtr : dmin;
	dmin = dmin.z > dtl.z ? dtl : dmin;
	dmin = dmin.z > dbl.z ? dbl : dmin;
	dmin = dmin.z > dbr.z ? dbr : dmin;
	dmin.xy = clamp(dmin.xy, firstCenter, lastCenter) / RENDER_SCALE;

	return dmin;
}

vec3 taaNeighbor(vec2 uv, vec2 lastCenter, int owner, vec3 center) {
    #ifdef AURAM_OPTICS_PORTALS
        if (owner >= 0) {
            ivec2 pixel = ivec2(clamp(uv, texelSize * 0.5, lastCenter) / texelSize);
            return opticsPortalClampSample(colortex3, pixel, owner, center);
        }
    #endif
    return texture2D(colortex3, uv).rgb;
}

#ifdef AURAM_OPTICS_PORTALS
vec4 samplePortalHistory(vec2 uv, vec2 jitter, int previousView, vec3 current) {
    vec2 p = uv / texelSize - 0.5;
    ivec2 lo = ivec2(floor(p));
    ivec2 hi = ivec2(1.0 / texelSize + 0.5) - 1;
    vec2 frac = fract(p);
    vec4 color = vec4(0.0);
    float sum = 0.0;
    for (int i = 0; i < 4; ++i) {
        ivec2 step = ivec2(i & 1, i >> 1);
        ivec2 pixel = clamp(lo + step, ivec2(0), hi);
        ivec2 ownerPixel = opticsPortalPixel((vec2(pixel) + 0.5) * texelSize, jitter);
        if (opticsPortalPreviousViewAt(ownerPixel) != previousView) continue;
        vec2 weight = mix(1.0 - frac, frac, vec2(step));
        color += texelFetch(colortex5, pixel, 0) * (weight.x * weight.y);
        sum += weight.x * weight.y;
    }
    return sum > 0.0 ? color / sum : vec4(current, 1.0);
}
#endif

#if defined AURAM_FLOW_V1 && (defined TAA || defined AURAM_FLOW_CAMERA_V1)
    #include "/lib/auram_flow.glsl"
#endif

vec4 computeTAA(vec2 texcoord, vec2 adjTC, vec2 lastCenter, bool hand){

    vec2 jitter = vec2(0.0);
    #ifdef TAA
        jitter = offsets[framemod8] * texelSize * 0.5;
    #endif
	int owner = -1;
    #ifdef AURAM_OPTICS_PORTALS
        ivec2 portalPixel = opticsPortalPixel(texcoord, jitter);
        if (!hand && opticsPortalDataReady && opticsPortalInBounds(portalPixel, opticsPortalBounds, 2.0)) {
            owner = opticsPortalViewAt(portalPixel);
        }
    #endif
    #ifdef TAA
        vec3 currentFrame = smoothfilter(colortex3, texcoord * RENDER_SCALE + jitter, lastCenter, owner).rgb;
    #else
        vec3 currentFrame = texture2D(colortex3, texcoord).rgb;
    #endif

	bool glass = !hand && owner <= 0 && auramThroughGlass(adjTC);
    // The pane still colors this pixel. Its distance would move the landscape
    // with the window when strafing, especially within a block of the glass.
    float motionDepth = glass ? texture2D(depthtex1, adjTC).x : texture2D(depthtex0, adjTC).x;
    bool noNearSurface = motionDepth >= 1.0;
	bool sky = noNearSurface;
    float lodDepth = 1.0;
	#ifdef AURAM_LOD_DEPTH
		if (noNearSurface) {
			lodDepth = sampleLodDepth(dhDepthTex, adjTC).x;
            #if defined AURAM_VOXY_DEPTH && defined BLISS_PACKED_GBUFFER
                if (glass) {
                    vec2 pair = texelFetch(colortex12, ivec2(adjTC / texelSize), 0).gb;
                    if (pair.y > 0.0 && pair.y < 1.0) lodDepth = pair.y;
                    else if (pair.x > 0.0 && pair.x < 1.0) lodDepth = pair.x;
                }
            #endif
			sky = lodDepth <= 0.0 || lodDepth >= 1.0;
		}
	#endif

	if (!auramHistoryAvailable()) return vec4(currentFrame, 1.0);
    vec2 previousUV;
    #ifdef AURAM_OPTICS_PORTALS
        if (owner > 0) {
            vec2 currentSample = ((vec2(portalPixel) + 0.5) * texelSize - jitter) / RENDER_SCALE;
            float depth = texelFetch(depthtex0, portalPixel, 0).r;
            vec4 projected = opticsPortalPreviousClip(currentSample, portalPixel, owner, depth);
            if (!(projected.w > 0.0)) return vec4(currentFrame, 1.0);
            previousUV = texcoord + projected.xy / projected.w * 0.5 + 0.5 - currentSample;
        } else
    #endif
    if (sky) {
		// Empty depth represents a direction, with no camera translation or LOD projection.
		vec3 viewRay = toScreenSpaceVector(vec3(texcoord, 0.5));
		vec3 worldRay = mat3(gbufferModelViewInverse) * viewRay;
		if (auramCubeViewFace != 0) worldRay = previousFaceDirection(cubeFieldDirection(worldRay));
		vec4 previousClip = gbufferPreviousProjection * vec4(mat3(gbufferPreviousModelView) * worldRay, 0.0);
		if (previousClip.w <= 0.0) return vec4(currentFrame, 1.0);
		previousUV = previousClip.xy / previousClip.w * 0.5 + 0.5;
	} else {
        // Do not pull a pane or its frame back into the background velocity.
        vec3 closestToCamera;
        if (glass) closestToCamera = vec3(texcoord, noNearSurface ? lodDepth : motionDepth);
        #ifdef AURAM_LOD_DEPTH
            else if (noNearSurface) closestToCamera = closestToCamera5taps(adjTC, dhDepthTex, hand, lastCenter, AURAM_LOD_UV_SCALE, owner);
        #endif
        else closestToCamera = closestToCamera5taps(adjTC, depthtex0, hand, lastCenter, vec2(1.0), owner);
        #ifdef AURAM_LOD_DEPTH
            vec3 viewPos = toScreenSpace_DH_special(closestToCamera, noNearSurface);
        #else
            vec3 viewPos = toScreenSpace(closestToCamera);
        #endif
		vec3 playerPos = mat3(gbufferModelViewInverse) * viewPos + gbufferModelViewInverse[3].xyz;
		playerPos = auramPreviousPlayerPosition(playerPos, cameraPosition - previousCameraPosition);
		vec3 previousPosition = mat3(gbufferPreviousModelView) * playerPos + gbufferPreviousModelView[3].xyz;
		#ifdef AURAM_LOD_DEPTH
			previousPosition = toClipSpace3Prev_DH(previousPosition, noNearSurface);
		#else
			previousPosition = toClipSpace3Prev(previousPosition);
		#endif
		previousUV = texcoord + (previousPosition.xy - closestToCamera.xy);
	}
	#ifdef DAMAGE_TAKEN_EFFECT
        if(CriticalDamageTaken > 0.01) previousUV = texcoord;
    #endif
    vec2 velocity = previousUV - texcoord;
    #if defined AURAM_FLOW_V1 && (defined TAA || defined AURAM_FLOW_CAMERA_V1)
        auramFlowSurfaceV1 = auramFlowSample(texcoord, adjTC, velocity, hand, owner, glass, motionDepth, lodDepth);
    #endif
    #ifndef TAA
        return vec4(currentFrame, 1.0);
    #endif

	//reject history if off-screen and early exit
	if (any(lessThan(previousUV, vec2(0.0))) || any(greaterThan(previousUV, vec2(1.0)))) return vec4(currentFrame, 1.0);
    #ifdef AURAM_OPTICS_PORTALS
        vec2 previousJitter = offsets[(framemod8 + 7) & 7] * texelSize * 0.5;
        ivec2 previousPixel = opticsPortalPixel(previousUV, previousJitter);
        int previousOwner = opticsPortalPreviousViewAt(previousPixel);
        if (!hand && !opticsPortalSamePath(max(owner, 0), previousOwner)) return vec4(currentFrame, 1.0);
        bool filterHistory = !hand && opticsPortalHistoryReady
            && opticsPortalInBounds(previousPixel, opticsPortalPreviousBounds, 2.0);
    #endif

	#ifdef TAA_UPSCALING
		// Interpolating neighboorhood clampling boundaries between pixels
		vec3 colMax = texture2D(colortex0, adjTC).rgb;
		vec3 colMin = texture2D(colortex6, adjTC).rgb;
        #ifdef AURAM_OPTICS_PORTALS
            // composite4 already computed owner-matched bounds for this jittered sample.
            // Blending bounds from another pixel can admit its HDR history at a silhouette.
            if (owner >= 0) {
                colMax = texelFetch(colortex0, portalPixel, 0).rgb;
                colMin = texelFetch(colortex6, portalPixel, 0).rgb;
            }
        #endif
	#else
		//Assuming the history color is a blend of the 3x3 neighborhood, we clamp the history to the min and max of each channel in the 3x3 neighborhood
		vec3 col0 = currentFrame; // can use this because its the center sample.
		vec3 col1 = taaNeighbor(adjTC + vec2( texelSize.x,	 texelSize.y), lastCenter, owner, col0);
		vec3 col2 = taaNeighbor(adjTC + vec2( texelSize.x,	-texelSize.y), lastCenter, owner, col0);
		vec3 col3 = taaNeighbor(adjTC + vec2(-texelSize.x,	-texelSize.y), lastCenter, owner, col0);
		vec3 col4 = taaNeighbor(adjTC + vec2(-texelSize.x,	 texelSize.y), lastCenter, owner, col0);
		vec3 col5 = taaNeighbor(adjTC + vec2( 0.0,			 texelSize.y), lastCenter, owner, col0);
		vec3 col6 = taaNeighbor(adjTC + vec2( 0.0,			-texelSize.y), lastCenter, owner, col0);
		vec3 col7 = taaNeighbor(adjTC + vec2(-texelSize.x,	 		 0.0), lastCenter, owner, col0);
		vec3 col8 = taaNeighbor(adjTC + vec2( texelSize.x,	 		 0.0), lastCenter, owner, col0);

		vec3 colMax = max(col0,max(col1,max(col2,max(col3, max(col4, max(col5, max(col6, max(col7, col8))))))));
		vec3 colMin = min(col0,min(col1,min(col2,min(col3, min(col4, min(col5, min(col6, min(col7, col8))))))));
		
		vec3 colMax5 = max(col0,max(col5,max(col6,max(col7,col8))));
		vec3 colMin5 = min(col0,min(col5,min(col6,min(col7,col8))));

		colMin = 0.5 * (colMin + colMin5);
		colMax = 0.5 * (colMax + colMax5);
	#endif

    vec4 history;
    #ifdef AURAM_OPTICS_PORTALS
        if (filterHistory) history = samplePortalHistory(previousUV, previousJitter, previousOwner, currentFrame);
        else
    #endif
    history = vec4(FastCatmulRom(colortex5, previousUV, vec4(texelSize, 1.0/texelSize), 0.75), 1.0);
    vec3 frameHistory = max(history.rgb, 0.0);
	vec3 clampedframeHistory = clamp(frameHistory, colMin, colMax);

	float blendingFactor = BLEND_FACTOR;
	if(hand) blendingFactor = clamp(length(velocity/texelSize),blendingFactor,1.0);
	
	//Increases blending factor when far from AABB, reduces ghosting
	blendingFactor = min(blendingFactor + luma(min(max(clampedframeHistory - frameHistory,0.0) / frameHistory, 1.0)),1.0);
	
	// Blend current pixel with clamped history, apply fast tonemap beforehand to reduce flickering
	vec3 finalResult = invTonemap(mix(tonemap(clampedframeHistory), tonemap(currentFrame), blendingFactor));
   
    #ifdef DAMAGE_TAKEN_EFFECT
		// when this triggers, do a funny trailing effect.
		if(CriticalDamageTaken > 0.01) finalResult = mix(finalResult, frameHistory, sqrt(CriticalDamageTaken)*0.8);
	#endif
	#ifdef SCREENSHOT_MODE
		// when this is on, do "infinite frame accumulation	"
		if (hideGUI == 0) return vec4(finalResult, 1.0);

		vec4 superSampledHistory = texture2D(colortex5, previousUV);
        #ifdef AURAM_OPTICS_PORTALS
            if (filterHistory) superSampledHistory = history;
        #endif
		vec3 superSampledResult = superSampledHistory.rgb * superSampledHistory.a + currentFrame;

		return vec4(superSampledResult/(superSampledHistory.a+1.0), superSampledHistory.a+1.0);
	#endif

	return vec4(finalResult, 1.0);
}



void main() {
#if defined AURAM_FLOW_V1 && (defined TAA || defined AURAM_FLOW_CAMERA_V1)
/* DRAWBUFFERS:52 */
#else
/* DRAWBUFFERS:5 */
#endif
	#if defined TAA || defined AURAM_FLOW_CAMERA_V1
		vec2 lastCenter = (TAA_VIEWPORT_SIZE(vec2(viewWidth, viewHeight)) - 0.5) * texelSize;
		vec2 taauTC = clamp(texcoord * RENDER_SCALE, texelSize * 0.5, lastCenter);
		
		float dataUnpacked = decodeVec2(texelFetch2D(colortex1,ivec2(taauTC / texelSize),0).w).y;
		bool hand = abs(dataUnpacked-0.75) < 0.01 && texture2D(depthtex1,taauTC).x < 1.0;
		
		// vec4 color = TAA_hq(hand);
		
		vec4 color = computeTAA(texcoord, taauTC, lastCenter, hand);
        #ifdef AURAM_FLOW_V1
            #if defined AURAM_FLOW_CAMERA_V1 && defined AURAM_OPTICS_PORTALS
                ivec2 portalPixel = ivec2(texcoord * RENDER_SCALE / texelSize);
                if (opticsPortalCycleAt(portalPixel)
                    && texelFetch(depthtex0, portalPixel, 0).r >= texelFetch(opticsPortalEntryDepth, portalPixel, 0).r)
                    auramFlowSurfaceV1 = vec4(0.0, 0.0, -1.0, 9.0);
            #endif
            gl_FragData[1] = auramFlowSurfaceV1;
        #endif

		// gl_FragData[0] = clamp(color, 0.0, 65000.0);

		#if DEBUG_VIEW == debug_TEMPORAL_REPROJECTION
			color.rgb = texture2D(colortex3, taauTC).rgb;
		#endif

		#if defined SCREENSHOT_MODE && defined TAA
			gl_FragData[0] = clamp(color, 0.0, 65000.0);
		#else
			gl_FragData[0] = clamp(fp10Dither(color, triangularize(interleaved_gradientNoise())), 0.0, 65000.0);
		#endif
	#else
		vec3 color = clamp(fp10Dither(vec4(texture2D(colortex3,texcoord).rgb,1.0), triangularize(interleaved_gradientNoise())).rgb,0.0,65000.);
		gl_FragData[0].rgb = color;
	#endif
}
