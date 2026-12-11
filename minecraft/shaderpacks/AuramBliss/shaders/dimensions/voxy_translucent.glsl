// Uses the Voxy fragment contract from Bliss Unstable, based on sixthsurge's Photon patch.
#define ANTIALIASING_RELATED_SETTINGS
#define WATER_RELATED_SETTINGS
#include "/lib/settings.glsl"
#include "/lib/res_params.glsl"
#include "/lib/blocks.glsl"
#include "/lib/thaumaturge_flux_light.glsl"
#include "/lib/waterBump.glsl"
#define AURAM_VOXY_WATER
#include "/lib/auram_cube_water.glsl"
#include "/lib/water_cloud_reflection.glsl"
#ifdef MOON_SHADER
    #include "/lib/block_light.glsl"
#endif

layout(location = 0) out vec4 FORWARD_RENDERED_COLOR;
layout(location = 1) out vec4 TINT_AND_MASK;
layout(location = 2) out vec4 REFRACTION_DATA;

float voxyPackChannels(vec2 value) {
    return dot(floor(clamp(value, 0.0, 1.0) * 255.0), vec2(1.0, 256.0)) / 65535.0;
}

vec3 voxyViewPosition() {
    vec2 uv = gl_FragCoord.xy * texelSize / RENDER_SCALE;
    vec4 position = vxProjInv * vec4(vec3(uv, gl_FragCoord.z) * 2.0 - 1.0, 1.0);
    return position.xyz / position.w;
}

#ifdef DH_OVERDRAW_PREVENTION
bool voxy_inFrontOfNearDepth(float nearDepth) {
    if (nearDepth >= 1.0 - 1e-5) return true;
    vec4 nearClip = gbufferProjection * vec4(voxyViewPosition(), 1.0);
    return nearClip.z / nearClip.w * 0.5 + 0.5 < nearDepth;
}
#endif

vec3 voxyLinearColor(vec3 srgb) {
    return srgb * (srgb * (srgb * 0.305306011 + 0.682171111) + 0.012522878);
}

vec3 voxySkyReflection(vec3 direction) {
    const float PI = 3.141592653589793;
    vec2 uv = vec2(atan(-direction.x, -direction.z) * (0.5 / PI) + 0.5,
                   direction.y * 0.5 + 0.5);
    return texture(colortex4, (clamp(uv, 0.0, 1.0) * 256.0 + vec2(275.5, 1.5)) * texelSize).rgb / 30.0;
}

float voxySunReflection(vec3 normal, vec3 eye, vec3 light) {
    vec3 halfVector = normalize(light - eye);
    float normalHalf = clamp(dot(normal, halfVector), 0.0, 1.0);
    float normalLight = clamp(dot(normal, light), 0.0, 1.0);
    float roughness = 0.035;
    float roughnessSquared = roughness * roughness;
    float denominator = normalHalf * normalHalf * (roughnessSquared - 1.0) + 1.0;
    return normalLight * roughnessSquared * 0.02 / max(3.14159265 * denominator * denominator, 0.0001);
}

#ifdef VOXY_PORTAL_TRANSLUCENCY
layout(binding = 3) uniform sampler2D voxyPortalContexts;
uniform uint voxyPortalTranslucentId;
uniform float voxyPortalDepthProjection;

uint voxyPortalOwner() {
    return voxyPortalTranslucentId;
}

#ifdef VOXY_PORTAL_ANCESTORS
float voxyPortalSegmentEnd(uint owner, uint winner, vec3 position, float distance) {
    int view = int(owner);
    int child = int(winner);
    while (child > view) {
        int parent = int(texelFetch(voxyPortalContexts, ivec2(10, child), 0).z);
        if (parent == view) {
            vec4 plane = texelFetch(voxyPortalContexts, ivec2(11, child), 0);
            mat3 toDestination = mat3(texelFetch(voxyPortalContexts, ivec2(12, view), 0).xyz,
                texelFetch(voxyPortalContexts, ivec2(13, view), 0).xyz,
                texelFetch(voxyPortalContexts, ivec2(14, view), 0).xyz);
            float alignment = dot(toDestination * plane.xyz, position / distance);
            float scale = texelFetch(voxyPortalContexts, ivec2(3, view), 0).y;
            return abs(alignment) > 1e-6 ? plane.w * scale / alignment : -1.0;
        }
        if (parent >= child) break;
        child = parent;
    }
    return -1.0;
}
#endif

void voxy_emitPortalTranslucent(VoxyFragmentParameters parameters, uint owner, vec3 position,
                               float lodDistance) {
    int view = int(owner);
    vec4 environment = texelFetch(voxyPortalContexts, ivec2(3, view), 0);
    if (environment.a != 1.0) discard;

    float distance = length(position);
    bool water = parameters.customId == 8u;
    vec3 normal = vec3(uint((parameters.face >> 1) == 2), uint((parameters.face >> 1) == 0),
                      uint((parameters.face >> 1) == 1)) * (float(parameters.face & 1u) * 2.0 - 1.0);
    float facing = dot(normal, normalize(position));
    bool entering = facing < 0.0;
    if (!water && !entering) discard;

    float thickness = 0.0;
    vec4 color = parameters.sampledColour * parameters.tinting;
    float alpha = clamp(color.a, 0.0, 0.98);
    if (water) {
#ifdef VOXY_PORTAL_CROP_COORDS
        ivec2 pixel = voxyPortalSourcePixel();
#else
        ivec2 pixel = ivec2(gl_FragCoord.xy);
#endif
        float opaqueDistance = lodDistance;
        #ifdef VOXY_PORTAL_ANCESTORS
        if (!voxyPortalAncestorSurface)
        #endif
        {
            float nearDepth = texelFetch(voxyPortalNearDepth, pixel, 0).r;
            opaqueDistance = texelFetch(voxyPortalContexts, ivec2(0, view), 0).a;
            if (nearDepth < 1.0) {
                vec4 clip = voxyPortalNearClip * vec4(position, 1.0);
                opaqueDistance = distance * (clip.z / clip.w + voxyPortalDepthProjection)
                    / (nearDepth * 2.0 - 1.0 + voxyPortalDepthProjection);
            }
            if (lodDistance > 0.0) opaqueDistance = min(opaqueDistance, lodDistance);
        }
        thickness = (entering ? 1.0 : -1.0) * max(0.0, opaqueDistance - distance);
        alpha = entering ? 0.02 + 0.32 * pow(1.0 - abs(facing), 5.0) : 0.0;
    } else if (alpha < 0.004) {
        discard;
    }

    vec4 sky = texelFetch(voxyPortalContexts, ivec2(1, view), 0);
    vec3 blockTint = texelFetch(voxyPortalContexts, ivec2(4, view), 0).rgb;
    vec2 light = clamp((parameters.lightMap * 16.0 - 0.5) / 15.0, vec2(0.0), vec2(1.0));
    vec3 illumination = vec3(max(environment.r, 0.035))
        + sky.rgb * sky.a * light.y * light.y
        + blockTint * light.x * light.x;
    float tau = -log(1.0 - alpha);
    float weight = tau / (1.0 + 0.0125 * distance / environment.y);
    FORWARD_RENDERED_COLOR = vec4(vec3(tau), thickness);
    TINT_AND_MASK = vec4(voxyLinearColor(color.rgb) * illumination * weight, weight);
}
#endif

void voxy_emitFragment(VoxyFragmentParameters parameters) {
    #ifdef AURAM_RENDER_FLUX_GAS_AS_VAPOR
        if (parameters.customId == uint(BLOCK_THAUMATURGE_FLUX_GAS)) discard;
    #endif
    bool water = parameters.customId == 8;
    bool plainGlass = auramPlainGlass(int(parameters.customId));
    #ifdef AETHER_SHADER
        bool reflective = water || (parameters.customId >= uint(BLOCK_HONEY) && parameters.customId <= uint(BLOCK_SLIME));
    #else
        bool reflective = !plainGlass;
    #endif
    #ifdef OVERWORLD_SHADER
        float skyLight = clamp((parameters.lightMap.y * 16.0 - 0.5) / 15.0, 0.0, 1.0);
    #endif
    vec3 worldNormal = vec3(uint((parameters.face >> 1) == 2),
                            uint((parameters.face >> 1) == 0),
                            uint((parameters.face >> 1) == 1))
                    * (float(int(parameters.face) & 1) * 2.0 - 1.0);
    vec3 viewPosition = voxyViewPosition();
    vec3 playerPosition = (vxModelViewInv * vec4(viewPosition, 1.0)).xyz;

    vec2 tangentBump = vec2(0);
    if (water && auramCubeViewFace != 0) {
        mat3 toCamera = mat3(gbufferModelViewInverse) * mat3(vxModelView);
        vec3 relative = (gbufferModelViewInverse * vec4(viewPosition, 1.0)).xyz;
        worldNormal = auramCubeWaterNormal(relative, toCamera * worldNormal, tangentBump) * toCamera;
    } else if (water && abs(worldNormal.y) > 0.1) {
        vec3 bump = auramWaterSurfaceBump(playerPosition + cameraPosition);
        worldNormal = bump.xzy * sign(worldNormal.y);
    }
    worldNormal = normalize(worldNormal);

    vec4 color = parameters.sampledColour * parameters.tinting;
    float inputAlpha = color.a;
    #ifdef WhiteWorld
        color = vec4(vec3(0.5), 1.0);
    #elif !defined Vanilla_like_water
        if (water) color = vec4(0.0, 0.0, 0.0, 1.0 / 255.0);
    #endif

    vec3 albedo = voxyLinearColor(color.rgb);
    if (plainGlass && color.a == 0.0) discard;
    // The direct Voxy pass uses the red channel of colortex3 until deferred3.
    float material = water ? 10.0 : (reflective ? 7.0 : 6.0);
    #ifdef DISTANT_HORIZONS
        TINT_AND_MASK = vec4(albedo, material * 0.1);
    #else
        TINT_AND_MASK = vec4(material, 0.0, 0.0, 0.0);
    #endif
    REFRACTION_DATA = vec4(0);
    if (auramCubeViewFace != 0) {
        vec3 tint = albedo;
        #ifdef BIOME_TINT_WATER
            if (water) tint = voxyLinearColor(parameters.tinting.rgb);
        #endif
        REFRACTION_DATA = vec4(voxyPackChannels(tangentBump / 6.0 + 0.5),
            voxyPackChannels(tint.rg), voxyPackChannels(vec2(tint.b, inputAlpha)), 1.0);
    }
    float alpha = color.a;

    vec3 direct = vec3(0.0);
    vec3 ambient = vec3(0.5);
    #ifdef OVERWORLD_SHADER
        vec3 worldSun = normalize(mat3(vxModelViewInv) * sunPosition);
        vec3 sun = worldSun * (sunElevation > 0.0 ? 1.0 : -1.0);
        float normalLight = clamp((-15.0 + max(dot(worldNormal, sun), 0.0) * 255.0) / 240.0, 0.0, 1.0);
        direct = texelFetch(colortex4, ivec2(6, 37), 0).rgb / 80.0 * normalLight;
        #ifdef MOON_SHADER
            direct *= step(0.96, skyLight);
            float blockLight = (parameters.lightMap.x * 16.0 - 0.5) / 15.0;
            float exposure = texelFetch(colortex4, ivec2(10, 37), 0).r;
            ambient = vec3(TORCH_R, TORCH_G, TORCH_B) * blockLightCurve(blockLight) * blockLightExposureBoost(exposure) * TORCH_AMOUNT;
        #else
            vec3 normalWeights = worldNormal / dot(abs(worldNormal), vec3(1.0));
            float skylight = max(pow(worldNormal.y * 0.5 + 0.5, 0.1) + normalWeights.y * 1.5, 0.2);
            ambient = texelFetch(colortex4, ivec2(0, 37), 0).rgb / 30.0 * skylight;
            #ifdef AETHER_SHADER
                // Match the skylight response of the nearby translucent pass.
                float skyCurve = (pow(skyLight, 15.0) * 2.0 + pow(skyLight, 2.5)) * 0.5;
                ambient = ambient * skyCurve * ambient_brightness * 0.7 + vec3(MIN_LIGHT_AMOUNT * 0.01);
            #endif
        #endif
    #endif

    vec3 shaded = (ambient + direct) * albedo;

    #ifdef WATER_REFLECTIONS
        if (reflective) {
            vec3 eye = normalize(viewPosition);
            vec3 normal = mat3(vxModelView) * worldNormal;
            bool underwater = water && isEyeInWater == 1;
            float normalDotEye = dot(normal, eye);
            if (water) normalDotEye = -abs(normalDotEye);
            float fresnelFactor = pow(clamp(1.0 + normalDotEye, 0.0, 1.0), 5.0);
            #ifdef SNELLS_WINDOW
                if (underwater) fresnelFactor = pow(clamp(1.5 + normalDotEye, 0.0, 1.0), 25.0);
            #endif
            float fresnel = mix(0.02, 1.0, fresnelFactor);
            vec3 reflection = shaded;
            #if defined OVERWORLD_SHADER && defined WATER_BACKGROUND_SPECULAR
                if (!underwater) {
                    vec3 reflected = mat3(vxModelViewInv) * reflect(eye, normal);
                    if (water) {
                        reflected = auramWaterSkyDirection(reflected, playerPosition, cameraPosition.y);
                        float skyExposure = pow(1.0 - sqrt(1.0 - clamp((skyLight - 0.6) * 3.0, 0.0, 1.0)), 2.0);
                        reflection = mix(shaded, voxySkyReflection(reflected), skyExposure);
                    } else {
                        reflection = voxySkyReflection(reflected);
                    }
                }
            #endif
            #if defined OVERWORLD_SHADER && !defined MOON_SHADER
                if (underwater) {
                    reflection = exp(-8.0 * vec3(Water_Absorb_R, Water_Absorb_G, Water_Absorb_B)) * max(worldSun.y, 0.0);
                }
            #endif
            reflection *= fresnel;
            #if defined OVERWORLD_SHADER && defined WATER_SUN_SPECULAR
                if (!underwater) reflection += direct * voxySunReflection(worldNormal, normalize(playerPosition), sun);
            #endif
            float outputAlpha = mix(alpha, 1.0, fresnel);
            shaded = (shaded * alpha * (1.0 - fresnel) + reflection) / max(outputAlpha, 1.0 / 255.0);
            alpha = outputAlpha;
        }
    #endif

#ifdef VOXY_LOD_DEBUG_TINT
    shaded = voxy_applyLodDebugTint(shaded);
#endif
    FORWARD_RENDERED_COLOR = vec4(clamp(shaded * 0.1, 0.0, 65000.0), alpha);
    #if DEBUG_VIEW == debug_NORMALS
        FORWARD_RENDERED_COLOR = vec4(worldNormal * 0.1, 1.0);
    #endif
}
