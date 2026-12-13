#ifndef AURAM_BLISS_OPTICS_PORTAL_VAPOR
#define AURAM_BLISS_OPTICS_PORTAL_VAPOR

#if defined AURAM_OPTICS_PORTALS && defined AURAM_VAPOR_BACKEND && defined VOLUMETRIC_VAPOR
#include "/lib/vapor_interval.glsl"
#include "/lib/vapor_noise.glsl"
#include "/lib/thaumaturge_flux_light.glsl"
#include "/lib/optics_portal_lpv.glsl"

uniform sampler3D opticsPortalVaporVolume;
uniform bool opticsPortalVaporReady;

vec3 opticsPortalVapor(vec3 color, int view, vec3 worldRay, float entry, float stop) {
    vec4 origin = texelFetch(opticsPortalContexts, ivec2(20, view), 0);
    if (origin.w < 1.0) return color;
    mat3 rotation = mat3(
        texelFetch(opticsPortalContexts, ivec2(12, view), 0).xyz,
        texelFetch(opticsPortalContexts, ivec2(13, view), 0).xyz,
        texelFetch(opticsPortalContexts, ivec2(14, view), 0).xyz);
    vec3 minimum = texelFetch(opticsPortalContexts, ivec2(21, view), 0).xyz;
    vec3 maximum = texelFetch(opticsPortalContexts, ivec2(22, view), 0).xyz;
    vec4 phase = texelFetch(opticsPortalContexts, ivec2(23, view), 0);
    float scale = texelFetch(opticsPortalContexts, ivec2(3, view), 0).y;
    vec3 eye = origin.xyz + rotation * opticsViewEyeOffset(view, gbufferModelViewInverse[3].xyz) * scale;
    vec3 direction = rotation * worldRay;
    float end = min(stop * scale, entry * scale + float(VAPOR_RENDER_RANGE));
    vec2 interval = vaporBoundsInterval(eye, direction, minimum, maximum, end);
    float first = max(interval.x, entry * scale);
    if (interval.y <= first) return color;

    vec3 bendFrequency, detailFrequency;
    vec3 bendOrigin = vaporWorldPhase(ivec3(phase.xyz), vaporBendScale, bendFrequency);
    vec3 detailOrigin = vaporWorldPhase(ivec3(phase.xyz), vaporDetailScale, detailFrequency);
    bendOrigin.y -= frameTimeCounter * 0.8 * bendFrequency.y;
    detailOrigin.y -= frameTimeCounter * 0.8 * detailFrequency.y;
    float length = interval.y - first;
    int samples = int(clamp(ceil(length / VAPOR_SAMPLE_SPACING), 1.0, float(VAPOR_MAX_SAMPLES)));
    float stepLength = length / float(samples);
    float extinction = 0.0;
    float fluxGlow = 0.0;
    #if defined IS_LPV_ENABLED && defined LPV_VL_FOG_ILLUMINATION
        vec4 lightOrigin = texelFetch(opticsPortalContexts, ivec2(15, view), 0);
        vec3 lightOffset = lightOrigin.xyz - origin.xyz;
        vec3 scattering = vec3(0.0);
        float blockScale = VAPOR_LIGHT_BRIGHTNESS * (LPV_VL_FOG_ILLUMINATION_BRIGHTNESS / 100.0);
        float remainingOpacity = VAPOR_MAX_OPACITY / 100.0;
    #endif
    ivec3 volumeSize = textureSize(opticsPortalVaporVolume, 0);
    ivec3 atlasOffset = ivec3(0, 0, int(origin.w) - 1);
    for (int i = 0; i < samples; i++) {
        vec3 position = eye + direction * (first + (float(i) + 0.5) * stepLength);
        ivec3 cell = ivec3(floor(position));
        if (texelFetch(opticsPortalVaporVolume, cell + atlasOffset, 0).b < 0.5) continue;
        vec3 samplePosition = clamp(position, minimum + 0.5, maximum - 0.5) + vec3(atlasOffset);
        vec4 sampleData = textureLod(opticsPortalVaporVolume, samplePosition / vec3(volumeSize), 0.0);
        float density = mix(sampleData.r, sampleData.g, phase.w);
        if (density <= 0.001) continue;
        float bend = vaporDetailNoise(bendOrigin + position * bendFrequency) - 0.5;
        float detail = vaporDetailNoise(detailOrigin + position * detailFrequency + bend * vec3(2.4, 0.75, -2.0));
        float wisps = smoothstep(0.27, 0.75, detail);
        density *= mix(1.0, mix(0.22, 1.45, wisps), 1.0 - smoothstep(0.1, 0.5, density));
        float absorption = VAPOR_EXTINCTION * density * stepLength;
        #if defined IS_LPV_ENABLED && defined LPV_VL_FOG_ILLUMINATION
            if (lightOrigin.w > 0.0 && remainingOpacity > 0.0) {
                float weight = min(remainingOpacity, exp(-extinction) * (1.0 - exp(-absorption)));
                remainingOpacity -= weight;
                vec3 lampPosition = position + lightOffset;
                vec3 border = opticsPortalLpvBorder(lampPosition, LPV_FOG_EDGE_FADE);
                float influence = border.x * border.y * border.z;
                if (influence > 0.0) {
                    vec3 light = opticsPortalLpvLight(lightOrigin, lampPosition) * blockScale * influence;
                    #if VAPOR_LIGHT_LIMIT > 0
                        light *= min(1.0, float(VAPOR_LIGHT_LIMIT) / max(max(light.r, max(light.g, light.b)), 1e-6));
                    #endif
                    #if VAPOR_LIGHT_SATURATION != 100
                        float neutral = dot(light, vec3(0.2126, 0.7152, 0.0722));
                        light = max(mix(vec3(neutral), light, VAPOR_LIGHT_SATURATION / 100.0), vec3(0.0));
                    #endif
                    scattering += light * weight;
                }
            }
        #endif
        #ifdef AURAM_FLUX_VAPOR_BACKEND
            fluxGlow += exp(-extinction) * (1.0 - exp(-absorption)) * min(1.0, sampleData.a / max(sampleData.g, 0.001));
        #endif
        extinction += absorption;
        if (extinction > 6.0) break;
    }
    vec4 fog = texelFetch(opticsPortalContexts, ivec2(0, view), 0);
    vec4 sky = texelFetch(opticsPortalContexts, ivec2(1, view), 0);
    float skylight = texelFetch(opticsPortalContexts, ivec2(2, view), 0).a;
    vec3 ambient = mix(toLinear(fog.rgb), toLinear(sky.rgb) * sky.a, skylight) * 0.8 + 0.045;
    float opacity = min(1.0 - exp(-extinction), VAPOR_MAX_OPACITY / 100.0);
    vec3 fogLight = ambient * opacity;
    #if defined IS_LPV_ENABLED && defined LPV_VL_FOG_ILLUMINATION
        float neutral = min(scattering.r, min(scattering.g, scattering.b));
        vec3 chroma = VAPOR_LIGHT_CHROMA * (scattering - neutral);
        float strength = max(chroma.r, max(chroma.g, chroma.b));
        float fogStrength = max(fogLight.r, max(fogLight.g, fogLight.b));
        fogLight *= 1.0 - VAPOR_AMBIENT_SUPPRESSION * strength / max(fogStrength + strength, 1e-6);
        fogLight += scattering + chroma;
    #endif
    vec3 result = color * (1.0 - opacity) + fogLight;
    #ifdef AURAM_FLUX_VAPOR_BACKEND
        result += fluxGlow * thaumaturgeFluxLight;
    #endif
    return result;
}
#endif
#endif
