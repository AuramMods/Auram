#include "/lib/settings.glsl"

uniform sampler2D colortex7;
uniform sampler2D colortex14;
uniform sampler2D depthtex0;
uniform sampler2D noisetex;

varying vec2 texcoord;
uniform vec2 texelSize;
uniform float frameTimeCounter;
uniform float viewHeight;
uniform float viewWidth;
uniform float aspectRatio;

uniform int hideGUI;

#include "/lib/color_transforms.glsl"
#include "/lib/color_dither.glsl"
#include "/lib/res_params.glsl"


float interleaved_gradientNoise(){
	vec2 coord = gl_FragCoord.xy;
	float noise = fract(52.9829189*fract(0.06711056*coord.x + 0.00583715*coord.y));
	return noise;
}

#include "/lib/gameplay_effects.glsl"

void doCameraGridLines(inout vec3 color, vec2 UV){

  float lineThicknessY = 0.001;
  float lineThicknessX = lineThicknessY/aspectRatio;
  
  float horizontalLines = abs(UV.x-0.33);
  horizontalLines = min(abs(UV.x-0.66), horizontalLines);

  float verticalLines = abs(UV.y-0.33);
  verticalLines = min(abs(UV.y-0.66), verticalLines);

  float gridLines = horizontalLines < lineThicknessX || verticalLines < lineThicknessY ? 1.0 : 0.0;

  if(hideGUI > 0.0) gridLines = 0.0;
  color = mix(color, vec3(1.0),  gridLines);
}

uniform vec3 previousCameraPosition;
// uniform vec3 cameraPosition;
uniform mat4 gbufferPreviousModelView;
// uniform mat4 gbufferModelViewInverse;
// uniform mat4 gbufferModelView;

#include "/lib/util.glsl"
#include "/lib/projections.glsl"
#include "/lib/optics_portal_temporal.glsl"

#if defined AURAM_OPTICS_PORTALS && defined MOTION_BLUR
    #ifdef TAA
        uniform int framemod8;
        #include "/lib/TAA_jitter.glsl"
    #endif

vec4 portalMotionSample(vec2 uv, vec2 jitter, int owner) {
    ivec2 center = opticsPortalPixel(uv, jitter);
    if (!opticsPortalInBounds(center, opticsPortalBounds, 2.0)) {
        return owner == 0 ? vec4(texture2D(colortex7, uv).rgb, 1.0) : vec4(0.0);
    }
    vec2 p = uv / texelSize - 0.5;
    ivec2 first = ivec2(floor(p));
    ivec2 last = ivec2(1.0 / texelSize + 0.5) - 1;
    vec2 frac = fract(p);
    vec4 result = vec4(0.0);
    for (int i = 0; i < 4; ++i) {
        ivec2 step = ivec2(i & 1, i >> 1);
        ivec2 pixel = clamp(first + step, ivec2(0), last);
        ivec2 ownerPixel = opticsPortalPixel((vec2(pixel) + 0.5) * texelSize, jitter);
        if (opticsPortalViewAt(ownerPixel) != owner) continue;
        vec2 weight = mix(1.0 - frac, frac, vec2(step));
        result += vec4(texelFetch(colortex7, pixel, 0).rgb, 1.0) * weight.x * weight.y;
    }
    return result;
}
#endif

vec3 doMotionBlur(vec2 texcoord, float depth, float noise){
  
  float samples = 4.0;
  vec4 color = vec4(0.0);

  float blurMult = 1.0;
  if(depth < 0.56) blurMult = 0.0;

	vec3 viewPos = toScreenSpace(vec3(texcoord, depth));
	viewPos = mat3(gbufferModelViewInverse) * viewPos + gbufferModelViewInverse[3].xyz + (cameraPosition - previousCameraPosition);

	vec3 previousPosition = mat3(gbufferPreviousModelView) * viewPos + gbufferPreviousModelView[3].xyz;
  previousPosition = toClipSpace3(previousPosition);

  #if defined AURAM_OPTICS_PORTALS && defined MOTION_BLUR
    vec2 jitter = vec2(0.0);
    vec2 previousJitter = vec2(0.0);
    #ifdef TAA
      jitter = offsets[framemod8] * texelSize * 0.5;
      previousJitter = offsets[(framemod8 + 7) & 7] * texelSize * 0.5;
    #endif
    int owner = -1;
    if (opticsPortalDataReady && depth >= 0.56) {
      ivec2 pixel = opticsPortalPixel(texcoord, jitter);
      owner = opticsPortalViewAt(pixel);
      if (owner != 0 && !opticsPortalCycle(owner)) {
        vec2 currentSample = ((vec2(pixel) + 0.5) * texelSize - jitter) / RENDER_SCALE;
        float portalDepth = texelFetch(depthtex0, pixel, 0).r;
        vec4 projected = opticsPortalPreviousClip(currentSample, pixel, owner, portalDepth);
        previousPosition.xy = texcoord;
        if (projected.w > 0.0) {
          vec2 previousUv = texcoord + projected.xy / projected.w * 0.5 + 0.5 - currentSample;
          int previousOwner = opticsPortalPreviousViewAt(opticsPortalPixel(previousUv, previousJitter));
          if (opticsPortalSamePath(owner, previousOwner)) previousPosition.xy = previousUv;
        }
      }
    }
  #endif

	vec2 velocity = texcoord - previousPosition.xy;
  
  // thank you Capt Tatsu for letting me use these
  velocity = (velocity / (1.0 + length(velocity))) * 0.05 * blurMult * MOTION_BLUR_STRENGTH;
  vec2 centerUv = texcoord;
  texcoord = texcoord - velocity*(samples*0.5 + noise);
  vec2 screenEdges = texelSize * 0.5;

	for (int i = 0; i < int(samples); i++) {

    texcoord += velocity;
    vec2 uv = clamp(texcoord, screenEdges, 1.0 - screenEdges);
    #if defined AURAM_OPTICS_PORTALS && defined MOTION_BLUR
      if (owner >= 0) color += portalMotionSample(uv, jitter, owner);
      else
    #endif
    color += vec4(texture2D(colortex7, uv).rgb, 1.0);

  }
  // return vec3(texcoord,0.0);
  return color.a > 0.0 ? color.rgb / color.a : texture2D(colortex7, centerUv).rgb;
}

uniform sampler2D shadowcolor1;

void main() {
  
  float depth = texture2D(depthtex0,texcoord*RENDER_SCALE).r;
  float noise = interleaved_gradientNoise();

  #ifdef MOTION_BLUR
    vec3 COLOR = doMotionBlur(texcoord, depth, noise);
  #else
    vec3 COLOR = texture2D(colortex7,texcoord).rgb;
  #endif

  #ifdef AURAM_OPTICS_PORTALS
    ivec2 portalPixel = ivec2(texcoord * RENDER_SCALE / texelSize);
    if (opticsPortalCycleAt(portalPixel)
        && texelFetch(depthtex0, portalPixel, 0).r >= texelFetch(opticsPortalEntryDepth, portalPixel, 0).r) {
      COLOR = vec3(0.0);
    }
  #endif

  #if defined LOW_HEALTH_EFFECT || defined DAMAGE_TAKEN_EFFECT || defined WATER_ON_CAMERA_EFFECT  
    // for making the fun, more fun
    applyGameplayEffects(COLOR, texcoord, noise);
  #endif
  
  #ifdef CAMERA_GRIDLINES
    doCameraGridLines(COLOR, texcoord);
  #endif

  #if DEBUG_VIEW == debug_SHADOWMAP

  vec2 shadowUV = texcoord * vec2(2.0, 1.0);

  if(shadowUV.x < 1.0 && shadowUV.y < 1.0 && hideGUI == 1)COLOR = texture2D(shadowcolor1,shadowUV).rgb;
  #endif


  gl_FragColor.rgb = COLOR;
}
