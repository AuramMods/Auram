#ifdef AURAM_OPTICS_FRAME_CACHE
  #extension GL_ARB_shader_image_load_store : enable
#endif
#include "/lib/settings.glsl"
#include "/lib/auram_lod_depth.glsl"
#include "/lib/auram_weather.glsl"
#include "/lib/optics_portal_view.glsl"
#include "/lib/optics_portal_capture.glsl"
#ifdef MIDNIGHT_SHADER
  #include "/lib/midnight_atmosphere.glsl"
#endif

flat varying vec3 zMults;

flat varying vec2 TAA_Offset;
#include "/lib/optics_portal_sampling.glsl"
flat varying vec3 WsunVec;

#ifdef OVERWORLD_SHADER
  flat varying vec3 skyGroundColor;
#endif

uniform sampler2D noisetex;
uniform sampler2D depthtex0;
uniform sampler2D depthtex1;

#if defined AURAM_DRACONIC_TOOL_CAPTURE && defined IRIS_FEATURE_CUSTOM_IMAGES
  uniform sampler2D auramDraconicToolColor;
  uniform usampler2D auramDraconicToolDepth;
#endif

#ifdef AURAM_LOD_DEPTH
uniform sampler2D dhDepthTex;
uniform sampler2D dhDepthTex1;
#endif

uniform sampler2D colortex0;
uniform sampler2D colortex1;
uniform sampler2D colortex2;
uniform sampler2D colortex3;
uniform sampler2D colortex5;
uniform sampler2D colortex6;
uniform sampler2D colortex7;
uniform sampler2D colortex8;
uniform sampler2D colortex9;
uniform sampler2D colortex10;
uniform sampler2D colortex11;
uniform sampler2D colortex12;
uniform sampler2D colortex13;
uniform sampler2D colortex14;
uniform sampler2D colortex15;
uniform vec2 texelSize;

uniform sampler2D colortex4;


uniform vec3 sunVec;
uniform float frameTimeCounter;
uniform int frameCounter;
uniform float far;
uniform float near;
uniform float farPlane;
uniform float dhNearPlane;
uniform float dhFarPlane;

uniform mat4 gbufferModelViewInverse;
uniform mat4 gbufferModelView;
uniform mat4 gbufferPreviousModelView;
uniform mat4 gbufferProjectionInverse;
uniform mat4 gbufferProjection;
uniform mat4 gbufferPreviousProjection;
uniform vec3 cameraPosition;
uniform vec3 previousCameraPosition;

uniform int isEyeInWater;
#ifdef AURAM_VOXY_DEPTH
  uniform float vxNearRenderDistance;
#endif
uniform ivec2 eyeBrightnessSmooth;
uniform ivec2 eyeBrightness;
uniform float rainStrength;
uniform float blindness;
uniform float darknessFactor;
uniform float darknessLightFactor;
uniform float caveDetection;

#include "/lib/waterBump.glsl"
#include "/lib/res_params.glsl"

#ifdef OVERWORLD_SHADER
  #include "/lib/sky_gradient.glsl"
  #include "/lib/lightning_stuff.glsl"
  #include "/lib/climate_settings.glsl"
	// #define CLOUDSHADOWSONLY
  // #include "/lib/volumetricClouds.glsl"
#endif



#define diagonal3(m) vec3((m)[0].x, (m)[1].y, m[2].z)
#define  projMAD(m, v) (diagonal3(m) * (v) + (m)[3].xyz)

float ld(float depth) {
    return 1.0 / (zMults.y - depth * zMults.z);		// (-depth * (far - near)) = (2.0 * near)/ld - far - near
}
float luma(vec3 color) {
	return dot(color,vec3(0.21, 0.72, 0.07));
}
vec3 toLinear(vec3 sRGB){
	return sRGB * (sRGB * (sRGB * 0.305306011 + 0.682171111) + 0.012522878);
}
vec3 toScreenSpace(vec3 p) {
	vec4 iProjDiag = vec4(gbufferProjectionInverse[0].x, gbufferProjectionInverse[1].y, gbufferProjectionInverse[2].zw);
    vec3 p3 = p * 2. - 1.;
    vec4 fragposition = iProjDiag * p3.xyzz + gbufferProjectionInverse[3];
    return fragposition.xyz / fragposition.w;
}

#include "/lib/DistantHorizons_projections.glsl"

float blueNoise(){
  return fract(texelFetch2D(noisetex, ivec2(gl_FragCoord.xy)%512, 0).a + 1.0/1.6180339887 * frameCounter);
}
vec4 blueNoise(vec2 coord){
  return texelFetch2D(colortex6, ivec2(coord )%512  , 0);
}
vec3 normVec (vec3 vec){
	return vec*inversesqrt(dot(vec,vec));
}

float interleaved_gradientNoise(){
	vec2 coord = gl_FragCoord.xy;
	float noise = fract(52.9829189*fract(0.06711056*coord.x + 0.00583715*coord.y));
	return noise;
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
vec2 decodeVec2(float a){
    const vec2 constant1 = 65535. / vec2( 256., 65536.);
    const float constant2 = 256. / 255.;
    return fract( a * constant1 ) * constant2 ;
}
#if defined AURAM_VOXY_DEPTH && defined OVERWORLD_SHADER && defined CLOUDS_INTERSECT_TERRAIN
    #if defined AURAM_VAPOR_BACKEND && defined VOLUMETRIC_VAPOR
        #define AURAM_VAPOR_EDGE_TAPS
        #include "/lib/vapor_active.glsl"
    #endif
#ifdef AURAM_DUST_WEATHER
    uniform int worldTime;
    #include "/lib/fog_noise.glsl"
    #include "/lib/auram_haboob_fog.glsl"
#endif
vec2 frontFogDepths(ivec2 pixel, vec2 uv) {
    float nearDepth = texelFetch2D(depthtex0, pixel, 0).x;
    float lodDepth = sampleLodDepth(dhDepthTex, uv).x;
    float nearOpaque = texelFetch2D(depthtex1, pixel, 0).r;
    #ifdef AURAM_DUST_WEATHER
        if (isEyeInWater == 0 && auramWeatherActive && !auramWeatherDry) {
            float material = texelFetch2D(colortex7, pixel, 0).a;
            float particleAlpha = texelFetch2D(colortex2, pixel, 0).a;
            nearDepth = auramDustFogNearDepth(nearDepth, nearOpaque, material, particleAlpha);
        }
    #endif
    float lodOpaque = sampleLodOpaqueDepth(dhDepthTex1, uv);
    return auramVoxyFogSurface(uv / RENDER_SCALE, nearDepth, nearOpaque, lodDepth, lodOpaque);
}

float frontViewDepth(ivec2 pixel) {
    vec2 uv = (vec2(pixel) + 0.5) * texelSize;
    vec2 depths = frontFogDepths(pixel, uv);
    if (depths.x >= 1.0 && !auramHasVoxyDepth(depths.y)) return -1.0;
    return -auramFrontViewPosition(uv / RENDER_SCALE, depths.x, depths.y).z;
}
#endif

vec4 BilateralUpscale(sampler2D tex, sampler2D tex2, sampler2D depth, vec2 coord, float referenceDepth, inout float CLOUDALPHA, out vec2 sandColor){
    sandColor = vec2(0.0);
	ivec2 scaling = ivec2(1.0/VL_RENDER_RESOLUTION);
	ivec2 posDepth  = ivec2(coord*VL_RENDER_RESOLUTION) * scaling;
	ivec2 posColor  = ivec2(coord*VL_RENDER_RESOLUTION);
 	ivec2 pos = ivec2(gl_FragCoord.xy*texelSize + 1);

	ivec2 getRadius[5] = ivec2[](
    ivec2(-1,-1),
	 	ivec2( 1, 1),
		ivec2(-1, 1),
		ivec2( 1,-1),
		ivec2( 0, 0)
  );

    #if defined AURAM_VOXY_DEPTH && defined OVERWORLD_SHADER && defined CLOUDS_INTERSECT_TERRAIN
        // Match the first surface that stopped the cloud ray, including Voxy water.
        referenceDepth = frontViewDepth(ivec2(gl_FragCoord.xy));
        float diffThreshold = max(1.5, referenceDepth * 0.03);
    #elif defined AURAM_LOD_DEPTH
        float diffThreshold = 0.01;
    #else
        float diffThreshold = zMults.x;
    #endif

	vec4 RESULT = vec4(0.0);
	float SUM = 0.0;
    #if defined AURAM_DUST_WEATHER
        bool foregroundHasVolume = isEyeInWater == 0;
    #elif defined AURAM_VAPOR_EDGE_TAPS
        bool foregroundHasVolume = vaporActive();
    #else
        const bool foregroundHasVolume = false;
    #endif
    #ifdef AURAM_OPTICS_PORTALS
        // This branch shades the local scene. The low-resolution fog ray was traced
        // at depthPixel and may belong to the world visible through the opening.
        bool excludedPortalRay = false;
        bool nearPortal = opticsPortalDataReady && opticsPortalInBounds(ivec2(gl_FragCoord.xy), opticsPortalBounds, 3.0 * scaling.x);
    #endif
    float foregroundDepth = -1.0;
    ivec2 foregroundTap = ivec2(0);

	for (int i = 0; i < 5; i++) {
		
		ivec2 radius = getRadius[i];

        ivec2 colorPixel = posColor + radius + pos;
        ivec2 depthPixel = posDepth + (radius + pos) * scaling;
        #ifdef AURAM_OPTICS_PORTALS
            if (nearPortal && opticsPortalViewAt(depthPixel) != 0) {
                excludedPortalRay = true;
                continue;
            }
        #endif
        #if defined AURAM_DUST_WEATHER || (defined OVERWORLD_SHADER && defined CLOUDS_INTERSECT_TERRAIN)
            vec4 fogGuide = texelFetch2D(tex2, colorPixel, 0);
        #endif
        #if defined AURAM_VOXY_DEPTH && defined OVERWORLD_SHADER && defined CLOUDS_INTERSECT_TERRAIN
            ivec2 lastPixel = ivec2(TAA_VIEWPORT_SIZE(1.0 / texelSize)) - 1;
            if (any(lessThan(depthPixel, ivec2(0))) || any(greaterThan(depthPixel, lastPixel))) continue;
            #ifdef BLISS_COMPAT
                float offsetDepth = fogGuide.g;
            #else
                float offsetDepth = frontViewDepth(depthPixel);
            #endif
            float depthDifference = abs(offsetDepth - referenceDepth);
            if ((offsetDepth < 0.0) != (referenceDepth < 0.0) || depthDifference >= diffThreshold) {
                // An earlier stopping point can fill a gap without borrowing fog behind the surface.
                if (foregroundHasVolume && offsetDepth > foregroundDepth && offsetDepth >= 0.0
                        && (referenceDepth < 0.0 || offsetDepth <= referenceDepth)) {
                    foregroundDepth = offsetDepth;
                    foregroundTap = colorPixel;
                }
                continue;
            }
            #ifdef AURAM_DUST_WEATHER
                float EDGES = 1.0 - smoothstep(0.35, 1.0, depthDifference / diffThreshold);
            #else
                float EDGES = 1.0;
            #endif
        #else
            #ifdef AURAM_LOD_DEPTH
                float offsetDepth = sqrt(texelFetch2D(depth, depthPixel, 0).a / 65000.0);
            #else
                float offsetDepth = ld(texelFetch2D(depth, depthPixel, 0).r);
            #endif
            float EDGES = abs(offsetDepth - referenceDepth) < diffThreshold ? 1.0 : 1e-5;
        #endif
		
		RESULT += texelFetch2D(tex, colorPixel, 0) * EDGES;
        #if defined OVERWORLD_SHADER && defined CLOUDS_INTERSECT_TERRAIN
            CLOUDALPHA += fogGuide.r * EDGES;
        #endif
        #ifdef AURAM_DUST_WEATHER
            sandColor += fogGuide.ba * EDGES;
        #endif
		
    SUM += EDGES;
	}

    #if defined AURAM_VOXY_DEPTH && defined OVERWORLD_SHADER && defined CLOUDS_INTERSECT_TERRAIN
        #ifdef AURAM_DUST_WEATHER
            const float minimumFogSupport = 0.25;
        #else
            const float minimumFogSupport = 0.0;
        #endif
        // A thin foreground surface can have no matching low-resolution tap.
        if (SUM <= minimumFogSupport) {
            vec4 fallback = vec4(0.0, 0.0, 0.0, 1.0);
            float fallbackCloud = 1.0;
            #ifdef AURAM_DUST_WEATHER
                vec2 fallbackSand = vec2(0.0);
                if (isEyeInWater == 0 && auramWeatherActive && !auramWeatherDry) {
                    vec2 uv = gl_FragCoord.xy * texelSize;
                    vec2 depths = frontFogDepths(ivec2(gl_FragCoord.xy), uv);
                    vec4 ray = volumeViewRay(uv / RENDER_SCALE, depths.x, depths.y);
                    ray.xyz = mat3(gbufferModelViewInverse) * ray.xyz;
                    vec3 origin = cameraPosition + gbufferModelViewInverse[3].xyz;
                    fallback.a = auramTraceHaboob(origin, ray, auramHaboobDaylight(worldTime), fallbackSand);
                }
            #endif
            if (foregroundDepth >= 0.0) {
                // A shorter ray can already contain a dense plume in front of the dust.
                vec4 foreground = texelFetch2D(tex, foregroundTap, 0);
                vec4 foregroundGuide = texelFetch2D(tex2, foregroundTap, 0);
                if (foreground.a * foregroundGuide.r <= fallback.a) {
                    fallback = foreground;
                    fallbackCloud = foregroundGuide.r;
                    #ifdef AURAM_DUST_WEATHER
                        fallbackSand = foregroundGuide.ba;
                    #endif
                }
            }
            #ifdef AURAM_DUST_WEATHER
                if (SUM > 0.0) {
                    vec4 filtered = RESULT / SUM;
                    filtered.a *= CLOUDALPHA / SUM;
                    fallback.a *= fallbackCloud;
                    CLOUDALPHA = 1.0;
                    float support = smoothstep(0.0, minimumFogSupport, SUM);
                    sandColor = mix(fallbackSand, sandColor / SUM, support);
                    return mix(fallback, filtered, support);
                }
                sandColor = fallbackSand;
            #endif
            CLOUDALPHA = fallbackCloud;
            return fallback;
        }
    #endif
    #ifdef AURAM_OPTICS_PORTALS
        if (excludedPortalRay && SUM <= 5e-5) {
            CLOUDALPHA = 1.0;
            sandColor = vec2(0.0);
            return vec4(0.0, 0.0, 0.0, 1.0);
        }
    #endif
    #if defined OVERWORLD_SHADER && defined CLOUDS_INTERSECT_TERRAIN
        CLOUDALPHA /= SUM;
    #endif

    #ifdef AURAM_DUST_WEATHER
        sandColor /= SUM;
    #endif
	return RESULT / SUM;
}

vec3 decode (vec2 encn){
    vec3 n = vec3(0.0);
    encn = encn * 2.0 - 1.0;
    n.xy = abs(encn);
    n.z = 1.0 - n.x - n.y;
    n.xy = n.z <= 0.0 ? (1.0 - n.yx) * sign(encn) : encn;
    return clamp(normalize(n.xyz),-1.0,1.0);
}


vec3 worldToView(vec3 worldPos) {
    vec4 pos = vec4(worldPos, 0.0);
    pos = gbufferModelView * pos;
    return pos.xyz;
}
vec3 viewToWorld(vec3 viewPosition) {
    vec4 pos;
    pos.xyz = viewPosition;
    pos.w = 0.0;
    pos = gbufferModelViewInverse * pos;
    return pos.xyz;
}

/// thanks stackoverflow https://stackoverflow.com/questions/944713/help-with-pixel-shader-effect-for-brightness-and-contrast#3027595
void applyContrast(inout vec3 color, float contrast){
  color = ((color - 0.5) * max(contrast, 0.0)) + 0.5;
}

void ApplyDistortion(inout vec2 Texcoord, vec2 TangentNormals, float lineardistance, bool isTranslucentEntity){

  vec2 UnalteredTexcoord = Texcoord;
  
  float refractionStrength = isTranslucentEntity ? 0.25 : 1.0 ;

  // Texcoord = abs(Texcoord + (TangentNormals * clamp((ld(depths.x) - ld(depths.y)) * 0.5,0.0,0.15)) * RENDER_SCALE * refractionStrength );
  Texcoord += TangentNormals * mix(0.01, 0.1, pow(clamp(1.0-lineardistance/(32*4),0.0,1.0),2))
               * RENDER_SCALE * refractionStrength;
  vec2 firstCenter = 0.5 * texelSize;
  vec2 lastCenter = (TAA_VIEWPORT_SIZE(1.0 / texelSize) - 0.5) * texelSize;
  if (any(lessThan(Texcoord, firstCenter)) || any(greaterThan(Texcoord, lastCenter))) {
    Texcoord = UnalteredTexcoord;
    return;
  }

  float DistortedAlpha = decodeVec2(texture2D(colortex11,Texcoord).b).g;
  // float DistortedAlpha = decodeVec2(texelFetch2D(colortex11,ivec2(Texcoord/texelSize),0).b).g;
  // float DistortedAlpha = texelFetch2D(colortex2,ivec2(Texcoord/texelSize),0).a;
  
  Texcoord = mix(Texcoord, UnalteredTexcoord,  min(max(0.1-DistortedAlpha,0.0) * 1000.0,1.0)); // remove distortion on non-translucents
}

uniform int dhRenderDistance;
uniform float eyeAltitude;

#ifdef AURAM_OPTICS_PORTALS
uniform bool opticsPortalTranslucencyReady;
uniform sampler2D opticsPortalTranslucentOpticalDepth;
uniform sampler2D opticsPortalTranslucentScattering;

vec3 opticsCompositeDestinationLayers(vec3 opaque, ivec2 pixel, int view) {
    vec4 opticalDepth = texelFetch(opticsPortalTranslucentOpticalDepth, pixel, 0);
    vec4 scattering = texelFetch(opticsPortalTranslucentScattering, pixel, 0);
    vec3 waterAbsorption = vec3(Water_Absorb_R, Water_Absorb_G, Water_Absorb_B)
        + vec3(Dirt_Absorb_R, Dirt_Absorb_G, Dirt_Absorb_B) * (Dirt_Amount + 0.01);
    vec3 transmission = exp(-waterAbsorption * max(opticalDepth.a, 0.0));
    vec4 sky = texelFetch(opticsPortalContexts, ivec2(1, view), 0);
    vec3 waterScatter = sky.rgb * sky.a * exp(-waterAbsorption * 8.0) * 0.12;
    vec3 behindGlass = opaque * transmission + waterScatter * (1.0 - transmission);
    vec3 surfaceTransmission = exp(-opticalDepth.rgb);
    return behindGlass * surfaceTransmission
        + scattering.rgb / max(scattering.a, 0.0001) * (1.0 - surfaceTransmission);
}

vec3 opticsLitSample(ivec2 pixel, int owner, vec4 policy) {
    ivec2 samplePixel = opticsLightSample(pixel, owner, policy);
    vec3 lit = texelFetch(colortex3, samplePixel, 0).rgb;
    return opticsPortalTranslucencyReady ? opticsCompositeDestinationLayers(lit, samplePixel, owner) : lit;
}

vec3 opticsGridBilinear(ivec2 pixel, int owner, vec4 policy, vec3 fallback) {
    vec2 uv;
    mat3 fromUv;
    uint face;
    if (!opticsGridFrame(pixel, owner, uv, fromUv, face)) return fallback;
    vec2 grid = uv * policy.xy - 0.5;
    vec2 weights = fract(grid);
    vec3 sum = vec3(0.0);
    float total = 0.0;
    for (int i = 0; i < 4; ++i) {
        vec2 corner = vec2(i % 2, i / 2);
        vec3 h = fromUv * vec3((floor(grid) + corner + 0.5) / policy.xy, 1.0);
        if (h.z <= 0.0) continue;
        ivec2 tap = opticsCellPixel(h, owner);
        if (!opticsGridTap(tap, owner, face, floor(grid) + corner, policy.xy)) continue;
        vec2 w = mix(1.0 - weights, weights, corner);
        sum += w.x * w.y * opticsLitSample(tap, owner, policy);
        total += w.x * w.y;
    }
    return total > 0.0001 ? sum / total : fallback;
}

// Reconstruct neighboring lit grid cells in aperture UV, or sample the screen-space image for a density style.
vec3 opticsGaussianProjection(ivec2 pixel, int owner, vec4 policy, vec3 center) {
    vec2 uv;
    mat3 fromUv;
    uint face;
    bool grid = policy.x > 0.0;
    if (grid && !opticsGridFrame(pixel, owner, uv, fromUv, face)) return center;
    vec2 coord = grid ? uv * policy.xy - 0.5 : vec2(pixel);
    float sigma = max(grid ? 0.8 : 1.2, policy.w);
    float stride = max(1.0, floor(sigma + 0.5));
    vec2 base = floor(coord + 0.5);
    vec3 sum = vec3(0);
    float total = 0.0;
    for (int y = -2; y <= 2; ++y) for (int x = -2; x <= 2; ++x) {
        vec2 sampleCoord = base + vec2(x,y) * stride;
        ivec2 tap;
        if (grid) {
            vec3 h = fromUv * vec3((sampleCoord + 0.5) / policy.xy, 1.0);
            if (h.z <= 0.0) continue;
            tap = opticsCellPixel(h, owner);
            if (!opticsGridTap(tap, owner, face, sampleCoord, policy.xy)) continue;
        } else {
            tap = ivec2(sampleCoord);
            if (opticsPortalViewAt(tap) != owner) continue;
        }
        vec2 delta = (sampleCoord - coord) / sigma;
        float weight = exp(-0.5 * dot(delta, delta));
        sum += weight * opticsLitSample(tap, owner, policy);
        total += weight;
    }
    return total > 0.0 ? sum / total : center;
}

vec3 opticsFilteredProjection(ivec2 pixel, int owner) {
    vec4 policy = opticsImagePolicy(owner);
    vec3 center = opticsLitSample(pixel, owner, policy);
    vec4 filterMode = textureSize(opticsPortalContexts, 0).x >= 46
        ? texelFetch(opticsPortalContexts, ivec2(45, owner), 0) : vec4(0);
    if (filterMode.z > 0.5) return opticsGaussianProjection(pixel, owner, policy, center);
    if (policy.x > 0.0 && filterMode.x == 0.0)
        center = opticsGridBilinear(pixel, owner, policy, center);
    if (policy.w <= 0.01) return center;
    // Bounded tent reconstruction. Every tap resolves its own shading representative.
    int radius = int(clamp(ceil(policy.w), 1.0, 8.0));
    float tapWeight = min(policy.w / float(radius), 1.0) * 0.5;
    vec3 sum = center;
    float total = 1.0;
    for (int i = 0; i < 4; i++) {
        ivec2 axis = i < 2 ? ivec2(radius, 0) : ivec2(0, radius);
        ivec2 tap = pixel + (i % 2 == 0 ? axis : -axis);
        if (opticsPortalViewAt(tap) == owner) {
            sum += tapWeight * opticsLitSample(tap, owner, policy);
            total += tapWeight;
        }
    }
    return sum / total;
}
#endif

#include "/lib/auram_tent.glsl"
#include "/lib/auram_warp_mist.glsl"
#include "/lib/optics_portal_atmosphere.glsl"
#include "/lib/optics_portal_vapor.glsl"
#include "/lib/optics_portal_surface.glsl"
#include "/lib/optics_portal_effect_history.glsl"
#include "/lib/optics_portal_projection.glsl"
#ifdef AURAM_OPTICS_PORTALS
vec4 opticsForegroundVolume(ivec2 pixel, float frontDepth, out float bloomTransmission, out vec2 sand) {
    vec2 grid = vec2(pixel) * VL_RENDER_RESOLUTION;
    ivec2 base = ivec2(grid);
    vec2 phase = fract(grid);
    ivec2 lastCell = ivec2((TAA_VIEWPORT_SIZE(1.0 / texelSize) - 1.0) * VL_RENDER_RESOLUTION);
    float depthScale = 1.0 / max(0.25, frontDepth * 0.04);
    const int tapCount = VL_RENDER_RESOLUTION == 1.0 ? 1 : 4;
    vec4 volume = vec4(0.0);
    float support = 0.0;
    bloomTransmission = 0.0;
    sand = vec2(0.0);
    for (int tap = 0; tap < tapCount; ++tap) {
        ivec2 offset = ivec2(tap & 1, tap >> 1);
        vec2 weights = mix(1.0 - phase, phase, vec2(offset));
        ivec2 cell = min(base + offset, lastCell);
        #if defined AURAM_DUST_WEATHER || (defined OVERWORLD_SHADER && defined CLOUDS_INTERSECT_TERRAIN)
            vec4 guide = texelFetch(colortex14, cell, 0);
            #ifdef BLISS_COMPAT
                float sampleDepth = -1.0 - guide.g;
            #else
                float sampleDepth = guide.g * far;
            #endif
        #else
            ivec2 source = cell * int(1.0 / VL_RENDER_RESOLUTION);
            float entry = texelFetch(opticsPortalEntryDepth, source, 0).r;
            float sampleDepth = entry < 1.0 ? -toScreenSpace(vec3(0.5, 0.5, entry)).z : 0.0;
        #endif
        float depthError = abs(sampleDepth - frontDepth) * depthScale;
        float nearerFallback = sampleDepth <= frontDepth ? 0.001 : 0.0;
        float depthWeight = clamp(2.0 - 2.0 * depthError, nearerFallback, 1.0);
        float weight = sampleDepth > 0.0 ? weights.x * weights.y * depthWeight : 0.0;
        vec4 fog = texelFetch(colortex0, cell, 0);
        bloomTransmission += fog.a * weight;
        #if defined OVERWORLD_SHADER && defined CLOUDS_INTERSECT_TERRAIN
            fog.a *= guide.r;
        #endif
        #ifdef AURAM_DUST_WEATHER
            sand += guide.ba * weight;
        #endif
        volume += fog * weight;
        support += weight;
    }
    if (support <= 0.0) {
        bloomTransmission = 1.0;
        return vec4(0.0, 0.0, 0.0, 1.0);
    }
    bloomTransmission /= support;
    sand /= support;
    return volume / support;
}
#endif

#ifdef AURAM_OPTICS_DISCONNECTED_SURFACE
uniform usampler2D opticsDisconnectedSurface;

uvec2 opticsShimmerAt(ivec2 pixel) {
    // Optics binds a one-texel zero texture in frames with no disconnected surfaces.
    if (textureSize(opticsDisconnectedSurface, 0).x <= 1) return uvec2(0u);
    return texelFetch(opticsDisconnectedSurface, pixel, 0).rg;
}

vec3 opticsShimmer(vec3 scene, uvec2 surface, int parent) {
    if (surface.x == 0u || int(surface.x >> 8u) != parent) return scene;
    float ripple = float((surface.x & 255u) - 1u) / 254.0;
    float luminance = luma(scene);
    // A cool film follows the light behind it. Keep the exposure meter on that same scene.
    vec3 pearl = luminance * vec3(0.68, 1.055, 1.38);
    return mix(scene, pearl, 0.06 + 0.28 * ripple) * (0.985 + 0.08 * ripple);
}
#endif

void main() {
  /* DRAWBUFFERS:73 */

	////// --------------- SETUP STUFF --------------- //////
  vec2 texcoord = gl_FragCoord.xy*texelSize;

  float z = texture2D(depthtex0,texcoord).x;
  float z2 = texture2D(depthtex1,texcoord).x;
  float frDepth = ld(z);

	float swappedDepth = z;

	#ifdef AURAM_LOD_DEPTH
    float DH_depth0 = sampleLodDepth(dhDepthTex,texcoord).x;
    float DH_depth1 = sampleLodOpaqueDepth(dhDepthTex1, texcoord);
    #ifdef AURAM_VOXY_DEPTH
        DH_depth0 = auramVoxyFrontDepth(DH_depth0, DH_depth1);
    #endif

		float depthOpaque = z;
		float depthOpaqueL = linearizeDepthFast(depthOpaque, near, farPlane);
		
		float dhDepthOpaque = DH_depth0;
		float dhDepthOpaqueL = linearizeDepthFast(dhDepthOpaque, dhNearPlane, dhFarPlane);
	  if (depthOpaque >= 1.0 || (dhDepthOpaqueL < depthOpaqueL && dhDepthOpaque > 0.0)){
		  depthOpaque = dhDepthOpaque;
		  depthOpaqueL = dhDepthOpaqueL;
		}

		swappedDepth = depthOpaque;

	#else
		float DH_depth0 = 0.0;
    float DH_depth1 = 0.0;
	#endif

	vec3 fragpos = auramFrontViewPosition(texcoord/RENDER_SCALE-vec2(TAA_Offset)*texelSize*0.5, z, DH_depth0);
  
	// vec3 fragpos = toScreenSpace(vec3(texcoord/RENDER_SCALE-vec2(TAA_Offset)*texelSize*0.5,z));
	vec3 p3 = mat3(gbufferModelViewInverse) * fragpos + gbufferModelViewInverse[3].xyz;
	vec3 np3 = normVec(p3);

  float linearDistance = length(p3);
  float linearDistance_cylinder = length(p3.xz);

	float lightleakfix = clamp(pow(eyeBrightnessSmooth.y/240.,2) ,0.0,1.0);
	float lightleakfixfast = clamp(eyeBrightness.y/240.,0.0,1.0);

	////// --------------- UNPACK OPAQUE GBUFFERS --------------- //////
	// float opaqueMasks = decodeVec2(texture2D(colortex1,texcoord).a).y;
	// bool isOpaque_entity = abs(opaqueMasks-0.45) < 0.01;

	////// --------------- UNPACK TRANSLUCENT GBUFFERS --------------- //////
	vec4 data = texelFetch2D(colortex11,ivec2(gl_FragCoord.xy),0);
	vec4 unpack0 = vec4(decodeVec2(data.r),decodeVec2(data.g));
	vec4 unpack1 = vec4(decodeVec2(data.b),0,0) ;
	
	vec4 albedo = vec4(unpack0.ba,unpack1.rg);
	vec2 tangentNormals = unpack0.xy*2.0-1.0;
  if(albedo.a < 0.01) tangentNormals = vec2(0.0);

  vec4 TranslucentShader = texture2D(colortex2, texcoord);

  #ifdef AURAM_OPTICS_PORTALS
    ivec2 portalPixel = ivec2(gl_FragCoord.xy);
    #ifdef AURAM_OPTICS_DISCONNECTED_SURFACE
      uvec2 shimmer = opticsShimmerAt(portalPixel);
    #endif
    int portalView = opticsPortalViewAt(portalPixel);
    if (portalView != 0) {
      // Portal lighting already supplies the destination sky and surface fog.
      bool cycle = opticsPortalCycle(portalView);
      vec3 destination = vec3(0.0);
      float frontDepth = 0.0;
      #ifdef AURAM_OPTICS_FRAME_CACHE
        vec4 cacheInfo = opticsCaptureInfo(portalView);
        bool held = cacheInfo.x >= 2.0;
      #else
        const bool held = false;
      #endif
      ivec2 displayPixel = portalPixel;
      if (!held && !cycle) {
        displayPixel = opticsWarpPixel(portalPixel, portalView, frameTimeCounter);
        destination = opticsFilteredProjection(displayPixel, portalView);
      }
      if (textureSize(opticsPortalContexts, 0).x >= 12) {
        vec2 uv = (texcoord - TAA_Offset * texelSize * 0.5) / RENDER_SCALE;
        float entryDepth = texelFetch(opticsPortalEntryDepth, portalPixel, 0).r;
        vec3 entry = toScreenSpace(vec3(uv, entryDepth));
        frontDepth = -entry.z;
        #if defined AURAM_DUST_WEATHER || (defined OVERWORLD_SHADER && defined CLOUDS_INTERSECT_TERRAIN)
          if (z < entryDepth && z < z2 && texelFetch(colortex7, portalPixel, 0).a > 0.0)
            frontDepth = -toScreenSpace(vec3(uv, z)).z;
        #endif
        vec3 ray = normalize(mat3(gbufferModelViewInverse) * entry);
        float distance = length(entry);
        float surface = length(toScreenSpace(vec3(uv, z2)));
        float lod = opticsPortalLodDistance(portalPixel);
        if (lod > 0.0) surface = lod / (texelFetch(opticsPortalContexts, ivec2(3, portalView), 0).y
            * length(opticsRayCorrection(portalView) * ray));
        float hit = lod > 0.0 || z2 < 1.0 ? surface : -1.0;
        int hitKind = cycle ? OPTICS_CYCLE : lod > 0.0 ? OPTICS_LOD : hit > 0.0 ? OPTICS_NEAR : OPTICS_SKY;
        uvec4 deepestKey = uvec4(0u);
#ifdef AURAM_OPTICS_HISTORY_FX
        deepestKey = opticsPathKey(portalView);
#endif
        #ifdef AURAM_OPTICS_FRAME_CACHE
          if (held) {
            ivec2 address;
            vec4 stored = opticsReadCapture(portalView, portalPixel, ray, cacheInfo, address);
#ifdef AURAM_OPTICS_HISTORY_FX
            if (stored.a != 0.0) {
                OPTICS_TRAFFIC(3, 1u);
                deepestKey = imageLoad(opticsCaptureKeys, address);
            }
#endif
            destination = stored.rgb;
            hitKind = opticsHitKind(stored.a);
            cycle = hitKind == OPTICS_CYCLE;
            hit = opticsHitDistance(stored.a) > 0.0 ? opticsHitDistance(stored.a) / texelFetch(opticsPortalContexts, ivec2(3, portalView), 0).y : stored.a;
          }
        #endif
#ifdef AURAM_OPTICS_HISTORY_FX
        vec4 deepestHistory = texelFetch(opticsPortalContexts, ivec2(50, portalView), 0);
        if (!held && !cycle && deepestHistory.z > 0.0 && deepestHistory.w > 0.0) {
            float scale = texelFetch(opticsPortalContexts, ivec2(3, portalView), 0).y;
            destination = opticsShutter(destination, portalView, displayPixel, ray, hit * scale, deepestHistory.z);
        }
#endif
        vec3 volumeNormal = cross(dFdx(entry), dFdy(entry));
        for (int path = portalView; path != 0; path = opticsPortalParent(path)) {
          float first = opticsPortalEntryDistance(path, ray, distance);
          if (!cycle && !(held && path == portalView)) {
            mat3 correction = opticsRayCorrection(path);
            vec3 mappedRay = correction * ray;
            float rayScale = length(mappedRay);
            vec3 direction = mappedRay / rayScale;
            float start = opticsCameraLens(path) ? 0.0 : first * rayScale;
            float end = surface * rayScale;
            #if defined VOLUMETRIC_VAPOR && defined AURAM_VAPOR_BACKEND
              if (opticsPortalVaporReady) destination = opticsPortalVapor(destination, path, direction, start, end);
            #endif
            if (path != portalView) {
              vec4 environment = texelFetch(opticsPortalContexts, ivec2(3, path), 0);
              vec2 weather = opticsPortalWeatherAt(path, opticsViewEyeOffset(path, gbufferModelViewInverse[3].xyz) + direction * (0.5 * (start + end)), environment);
              destination = opticsPortalFog(destination, path, max(0.0, end - start), weather, direction);
            }
            destination = opticsPortalGrade(destination, path);
          }
          #ifdef AURAM_OPTICS_DISCONNECTED_SURFACE
            destination = opticsShimmer(destination, shimmer, path);
          #endif
          #ifdef AURAM_OPTICS_FRAME_CACHE
            vec4 writer = opticsCaptureInfo(path);
#ifdef AURAM_OPTICS_HISTORY_FX
            vec4 history = texelFetch(opticsPortalContexts, ivec2(50, path), 0);
            vec4 prior = vec4(0.0);
            if (!cycle && writer.x > 0.0 && history.w > 0.0 && (history.x > 0.0 || history.y > 0.0)) {
                prior = opticsPriorRadiance(path, writer, portalPixel, deepestKey);
                if (opticsHitKind(prior.a) != hitKind) prior = vec4(0.0);
                if (prior.a != 0.0 && writer.x == 1.0 && history.y > 0.0)
                    destination = mix(destination, prior.rgb, exp2(-history.w / history.y));
            }
#endif
            if (writer.x == 1.0) {
              float scaleToDestination = texelFetch(opticsPortalContexts, ivec2(3, path), 0).y;
              opticsWriteCapture(path, portalPixel, writer, destination, opticsEncodeHit(hitKind, max(hit, 0.0) * scaleToDestination), deepestKey);
            }
#ifdef AURAM_OPTICS_HISTORY_FX
            if (prior.a != 0.0 && history.x > 0.0) {
                // Publish raw/trail radiance, then fade the displayed image over one capture interval at most.
                float fade = min(history.x, history.w);
                float weight = 1.0 - clamp(writer.w / max(0.00001, fade), 0.0, 1.0);
                destination = mix(destination, prior.rgb, weight);
            }
#endif
          #endif
          if (!cycle) {
#ifdef OPTICS_BUILTIN_PROJECTION_SAMPLE
            if (textureSize(opticsPortalContexts, 0).x >= 62 && texelFetch(opticsPortalContexts, ivec2(26, path), 0).w > 0.0)
#endif
                destination = OPTICS_PROJECTION_SAMPLE(destination, opticsProjectionAt(path, portalPixel, deepestKey,
                    hitKind, hit, first, entryDepth, volumeNormal));
          }
          if (!cycle) destination = opticsCoatedSurface(destination, path, ray, first, volumeNormal);
          surface = first;
        }
      }
      #ifdef AURAM_OPTICS_DISCONNECTED_SURFACE
        destination = opticsShimmer(destination, shimmer, 0);
      #endif
      #ifdef Glass_Tint
        if (TranslucentShader.a > 0.0 && albedo.a > 0.1 && texelFetch(colortex7, portalPixel, 0).a <= 0.99) {
          destination *= normalize(albedo.rgb + 0.0001) * 0.9 + 0.1;
        }
      #endif
      vec3 composite = destination * (1.0 - TranslucentShader.a) + TranslucentShader.rgb * 10.0;
      float bloomTransmission = 1.0;
      vec2 sand = vec2(0.0);
      vec4 foreground = vec4(0.0, 0.0, 0.0, 1.0);
      if (!cycle && frontDepth > 0.0)
        foreground = opticsForegroundVolume(portalPixel, frontDepth, bloomTransmission, sand);
      float bloom = cycle ? 0.0 : mix(bloomTransmission, bloomTransmission * 0.5 + 0.5, rainStrength);
      gl_FragData[0] = vec4(bloom, foreground.a, sand);
      gl_FragData[1].rgb = composite * foreground.a + foreground.rgb;
      return;
    }
  #endif

	////// --------------- UNPACK MISC --------------- //////
	// 1.0 = water mask
	// 0.9 = entity mask
	// 0.8 = reflective entities
	// 0.7 = reflective blocks
  float translucentMasks = texture2D(colortex7, texcoord).a;

	bool isWater = translucentMasks > 0.99;
	bool isReflectiveEntity = abs(translucentMasks - 0.8) < 0.01;
	bool isReflective = abs(translucentMasks - 0.7) < 0.01 || isWater || isReflectiveEntity;
	bool isEntity = abs(translucentMasks - 0.9) < 0.01 || isReflectiveEntity;

  ////// --------------- get volumetrics


  #if defined OVERWORLD_SHADER && defined CLOUDS_INTERSECT_TERRAIN 
    float cloudAlpha = 0.0;
  #else
    float cloudAlpha = 1.0;
  #endif

  vec2 sandColor;
  #ifdef AURAM_LOD_DEPTH
    vec4 vl = BilateralUpscale(colortex0, colortex14, colortex12, gl_FragCoord.xy - 1.5, sqrt(texture2D(colortex12,texcoord).a/65000.0), cloudAlpha, sandColor);
  #else
    vec4 vl = BilateralUpscale(colortex0, colortex14, depthtex0, gl_FragCoord.xy - 1.5, frDepth, cloudAlpha, sandColor);
  #endif

  float bloomyFogMult = 1.0;

  ////// --------------- distort texcoords as a refraction effect
  vec2 refractedCoord = texcoord;

  #ifdef Refraction
    ApplyDistortion(refractedCoord, tangentNormals, linearDistance, isEntity);
  #endif
  
  ////// --------------- MAIN COLOR BUFFER
  #ifdef AURAM_OPTICS_PORTALS
    // Refraction in the home scene can reach the edge of a remote shading lattice.
    if (opticsPortalCoversPixel(ivec2(refractedCoord / texelSize))) refractedCoord = texcoord;
  #endif
  vec3 color = texture2D(colortex3, refractedCoord).rgb;
  #if defined AURAM_DRACONIC_TOOL_CAPTURE && defined IRIS_FEATURE_CUSTOM_IMAGES
    ivec2 toolPixel = ivec2(gl_FragCoord.xy);
    uint packedToolDepth = texelFetch(auramDraconicToolDepth, toolPixel, 0).r;
    float toolDepth = (float(packedToolDepth) - 1.0) / 16777214.0;
    bool toolInFront = toolDepth <= z + 0.0000002;
    vec4 toolColor = vec4(0.0);
    if (packedToolDepth != 0u && toolDepth <= z2 + 0.0000002) {
      toolColor = texelFetch(auramDraconicToolColor, toolPixel, 0);
      if (toolColor.a > 0.0) {
        toolColor.rgb = toLinear(max(toolColor.rgb / toolColor.a, vec3(0.0)));
        // Keep HDR traces colored while limiting their contribution to bloom.
        float peak = max(1.0, max(toolColor.r, max(toolColor.g, toolColor.b)));
        toolColor.rgb *= (1.0 + 0.8 * (peak - 1.0)) / peak;
        if (!toolInFront) color = mix(color, toolColor.rgb, toolColor.a);
      }
    }
  #endif

  // #if defined BorderFog && defined OVERWORLD_SHADER
    
  //   #ifdef AURAM_LOD_DEPTH
  //   	float fog = smoothstep(1.0, 0.0, min(max(1.0 - linearDistance_cylinder / dhRenderDistance,0.0)*3.0,1.0)   );
  //   #else
  //   	float fog = smoothstep(1.0, 0.0, min(max(1.0 - linearDistance_cylinder / far,0.0)*3.0,1.0)   );
  //   #endif

  //   fog *= exp(-10.0 * pow(clamp(np3.y,0.0,1.0)*4.0,2.0));

  //   fog *= (1.0-caveDetection);

  //   if(swappedDepth >= 1.0 || isEyeInWater != 0) fog = 0.0;

  //   #ifdef SKY_GROUND
  //     vec3 borderFogColor = skyGroundColor;
  //   #else
  //     vec3 borderFogColor = skyFromTex(np3, colortex4)/30.0;
  //   #endif

  //   color.rgb = mix(color.rgb, borderFogColor, fog);
  // #else
    float fog = 0.0;
  // #endif

  ////// --------------- BLEND TRANSLUCENT GBUFFERS 
  //////////// and do border fog on opaque and translucents
  // apply block breaking effect.
  if(albedo.a > 0.01 && !isWater && TranslucentShader.a <= 0.0 && !isEntity) color = mix(color*6.0, color, luma(albedo.rgb)) * albedo.rgb;

  #ifdef AURAM_BLISS_WARP_MIST
    vec3 mistColor = toLinear(max(fogColor, vec3(0.0)));
    #ifdef AURAM_LOD_DEPTH
      bool distantFront = DH_depth0 > 0.0 && DH_depth0 < 1.0
        && (z >= 1.0 || linearizeDepthFast(DH_depth0, dhNearPlane, dhFarPlane) < linearizeDepthFast(z, near, farPlane));
      bool distantOpaque = z2 >= 1.0
        || (DH_depth1 > 0.0 && DH_depth1 < 1.0
        && linearizeDepthFast(DH_depth1, dhNearPlane, dhFarPlane) < linearizeDepthFast(z2, near, farPlane));
      if (distantOpaque) color = mix(color, mistColor, auramWarpMist);
      if (distantFront) {
        TranslucentShader.rgb = mix(TranslucentShader.rgb, mistColor * TranslucentShader.a * 0.1, auramWarpMist);
      }
    #endif
  #endif

  #ifdef AURAM_OPTICS_DISCONNECTED_SURFACE
    bool shimmerInFront = false;
    if (shimmer.x != 0u) {
        float filmDepth = -toScreenSpace(vec3(0.5, 0.5, uintBitsToFloat(shimmer.y))).z;
        vec2 sceneUv = texcoord / RENDER_SCALE - vec2(TAA_Offset) * texelSize * 0.5;
        float opaqueDepth = -auramFrontViewPosition(sceneUv, z2, DH_depth1).z;
        shimmerInFront = filmDepth <= -fragpos.z;
        if (!shimmerInFront && filmDepth <= opaqueDepth) color = opticsShimmer(color, shimmer, 0);
    }
  #endif
  if (TranslucentShader.a > 0.0){
    #ifdef Glass_Tint
      if(!isWater) color *= mix(normalize(albedo.rgb+0.0001)*0.9+0.1, vec3(1.0), max(fog, min(max(0.1-albedo.a,0.0) * 1000.0,1.0))) ;
    #endif

    #ifdef BorderFog
      TranslucentShader = mix(TranslucentShader, vec4(0.0), fog);
    #endif
    
    color *= (1.0-TranslucentShader.a);
    color += TranslucentShader.rgb*10.0;
  }
  #ifdef AURAM_OPTICS_DISCONNECTED_SURFACE
    if (shimmerInFront) color = opticsShimmer(color, shimmer, 0);
  #endif


  #if defined AURAM_DRACONIC_TOOL_CAPTURE && defined IRIS_FEATURE_CUSTOM_IMAGES
    if (toolColor.a > 0.0 && toolInFront) color = mix(color, toolColor.rgb, toolColor.a);
  #endif

#ifdef AURAM_BLISS_WARP_MIST
  if (auramBlissNearWarpMist > 0.0 && z < 1.0 && isEyeInWater == 0) {
    float nearMist = mix(farPlane * 0.75, 2.0, auramBlissNearWarpMist);
    float farMist = mix(farPlane, 12.0, auramBlissNearWarpMist);
    color = mix(color, mistColor, smoothstep(nearMist, farMist, max(linearDistance_cylinder, abs(p3.y))));
  }
#endif

////// --------------- VARIOUS FOG EFFECTS (behind volumetric fog)
//////////// blindness, nightvision, liquid fogs and misc fogs

#if defined OVERWORLD_SHADER && defined CAVE_FOG
    if (!auramTentInterior && isEyeInWater == 0 && eyeAltitude < 1500){

      vec3 cavefogCol = vec3(CaveFogColor_R, CaveFogColor_G, CaveFogColor_B);

      #ifdef PER_BIOME_ENVIRONMENT
        BiomeFogColor(cavefogCol);
      #endif
      #ifdef MIDNIGHT_SHADER
        cavefogCol = midnightTint * 0.032;
      #endif

      cavefogCol *= 1.0-pow(1.0-pow(1.0 - max(1.0 - linearDistance/far,0.0),2.0),CaveFogFallOff);
      cavefogCol *= exp(-7.0*clamp(normalize(np3).y*0.5+0.5,0.0,1.0)) * 0.999 + 0.001;

      float caveFogAmount = caveDetection;
      #ifdef DIMENSION_FOG_DENSITY_SCALE
        caveFogAmount = min(caveFogAmount * DIMENSION_FOG_DENSITY_SCALE, 1.0);
      #endif

      #ifdef CAVE_FOG_DARKEN_SKY 
  	    float skyhole = pow(clamp(1.0-pow(max(np3.y - 0.6,0.0)*5.0,2.0),0.0,1.0),2);
        color.rgb = mix(color.rgb + cavefogCol * caveFogAmount, cavefogCol, z >= 1.0 ? skyhole * caveFogAmount : 0.0);
      #else
        color.rgb += cavefogCol * caveFogAmount;
      #endif
    }
#endif

#ifdef END_SHADER
  // create a point that "glows" but in worldspace.
  
  // this is not correct but whatever
	float CenterdotV = dot(normalize(vec3(0.0,400.0,0.0) - cameraPosition), normalize(p3 + cameraPosition));

  float distanceFadeOff = pow(min(max(length(cameraPosition)-300.0,0.0)/100.0,1.0),2.0);

  color.rgb += vec3(0.1,0.5,1.0) * (exp2(-10.0 * max(-CenterdotV*0.5+0.5,0.0)) + exp(-150.0 * max(-CenterdotV*0.5+0.5,0.0))) * distanceFadeOff;
#endif


////// --------------- underwater fog
  if (isEyeInWater == 1){
    float dirtAmount = Dirt_Amount + 0.01;
    vec3 waterEpsilon = vec3(Water_Absorb_R, Water_Absorb_G, Water_Absorb_B);
    vec3 dirtEpsilon = vec3(Dirt_Absorb_R, Dirt_Absorb_G, Dirt_Absorb_B);
    vec3 totEpsilon = dirtEpsilon*dirtAmount + waterEpsilon;

    vec3 absorbColor = exp(-totEpsilon*linearDistance);
    vec3 maxAbsorb = exp(-8.0 * totEpsilon);

    #ifdef OVERWORLD_SHADER
    
      linearDistance = length(vec3(p3.x,max(-p3.y,0.0),p3.z));
      float fogfade = exp(-0.001 * linearDistance * linearDistance);
      #ifdef AURAM_VOXY_DEPTH
        // Use one continuous visibility curve for near and LoD terrain.
        // Begin fading beyond the terrain overlap, then let the seabed recede into haze.
        if (vxNearRenderDistance > 0.0) {
          float fadeStart = max(vxNearRenderDistance, 48.0);
          fogfade = 1.0 - smoothstep(fadeStart, fadeStart + max(96.0, fadeStart * 0.5), linearDistance);
        }
      #endif
      vec3 thresholdAbsorbedColor = mix(maxAbsorb, absorbColor, clamp(dot(absorbColor,vec3(0.33333)),0.0,1.0));
      #ifdef AURAM_VOXY_DEPTH
        // The volumetric pass adds water scattering below. Only attenuate the scene here.
        color.rgb *= thresholdAbsorbedColor * fogfade;
      #else
        color.rgb = mix(vec3(1.0) * clamp(WsunVec.y,0,1) * pow(normalize(np3).y*0.3+0.7,1.5) * maxAbsorb, color.rgb * thresholdAbsorbedColor, clamp(fogfade,0.0,1.0));
      #endif
    
    #else
   
      color.rgb *= absorbColor;
      
    #endif
    
    bloomyFogMult *= 0.4;
  }

////// --------------- BLEND FOG INTO SCENE
//////////// apply VL fog over opaque and translucents

  float volumeTransmission = vl.a * cloudAlpha;
  color *= volumeTransmission;
  color += vl.rgb;

  bloomyFogMult *= mix(vl.a,vl.a*0.5 + 0.5, rainStrength);
  
////// --------------- VARIOUS FOG EFFECTS (in front of volumetric fog)
//////////// blindness, nightvision, liquid fogs and misc fogs

////// --------------- bloomy rain effect
  #ifdef OVERWORLD_SHADER
    float rainDrops =  clamp(texture2D(colortex9,texcoord).a,  0.0,1.0); 
    if(rainDrops > 0.0) bloomyFogMult *= clamp(1.0 - pow(rainDrops*5.0,2),0.0,1.0);
  #endif
  
////// --------------- lava.
  if (isEyeInWater == 2){
    color.rgb = vec3(4.0,0.5,0.1);
  }

///////// --------------- powdered snow
  if (isEyeInWater == 3){
    color.rgb = mix(color.rgb,vec3(10,15,20),clamp(linearDistance*0.5,0.,1.));
    bloomyFogMult = 0.0;
  }

////// --------------- blidnesss
  float visibility = mix(1.0, clamp(exp(-5.0 * pow(linearDistance * (blindness * 0.2), 2.0)), 0.0, 1.0), blindness);

//////// --------------- darkness effect
  visibility *= mix(1.0, (1.0 - darknessLightFactor * 2.0) * clamp(1.0 - pow(length(fragpos) * (darknessFactor * 0.07), 2.0), 0.0, 1.0), darknessFactor);
  color.rgb *= visibility;
  
////// --------------- FINALIZE
  #ifdef display_LUT
    vec3 thingy = texelFetch2D(colortex4,ivec2(gl_FragCoord.xy),0).rgb / 30;

    if(luma(thingy) > 0.0){
      color.rgb =  thingy;
      vl.a = 1.0;
    }
  #endif
  
  // if(texcoord.x > 0.5 )color.rgb = skyCloudsFromTex(np3, colortex4).rgb/30.0;

  gl_FragData[0].r = bloomyFogMult; // pass fog alpha so bloom can do bloomy fog
  #ifdef AURAM_DUST_WEATHER
    gl_FragData[0].g = volumeTransmission;
    gl_FragData[0].ba = sandColor * clamp(visibility, 0.0, 1.0);
  #endif
  gl_FragData[1].rgb = clamp(color.rgb, 0.0,68000.0);
  // gl_FragData[1].rgb =  vec3(tangentNormals.xy,0.0)  ;
  // gl_FragData[1].rgb =  vec3(1.0) * ld(    (data.a > 0.0 ? data.a : texture2D(depthtex0, texcoord).x   )              )   ;
  // gl_FragData[1].rgb = gl_FragData[1].rgb * (1.0-TranslucentShader.a) + TranslucentShader.rgb*10.0;
  // gl_FragData[1].rgb = 1-(texcoord.x > 0.5 ? vec3(TranslucentShader.a) : vec3(data.a));

}
