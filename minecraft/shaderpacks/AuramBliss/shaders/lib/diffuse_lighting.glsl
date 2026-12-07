#include "/lib/block_light.glsl"

vec3 doBlockLightLighting(
    vec3 lightColor, float lightmap, float exposureValue,
    vec3 lpvPos, bool preserveLodBlockLight
){

    float lightmapCurve = blockLightCurve(lightmap);
    
    vec3 blockLight = lightColor * lightmapCurve; //;
    
    #ifdef IS_LPV_ENABLED
        vec4 lpvSample = SampleLpvLinear(lpvPos);
        vec3 lpvBlockLight = GetLpvBlockLight(lpvSample) / 5.0;
        if (preserveLodBlockLight) {
            // The volume can cover cached terrain whose emitters were never voxelized.
            const vec3 brightnessWeights = vec3(0.299, 0.587, 0.114);
            float missingLight = max(dot(blockLight - lpvBlockLight, brightnessWeights), 0.0);
            lpvBlockLight += lightColor * (missingLight / max(dot(lightColor, brightnessWeights), 1e-6));
        }

        // create a smooth falloff at the edges of the voxel volume.
        float fadeLength = 10.0; // in meters
        vec3 cubicRadius = clamp( min(((LpvSize3-1.0) - lpvPos)/fadeLength,      lpvPos/fadeLength) ,0.0,1.0);
        float voxelRangeFalloff = cubicRadius.x*cubicRadius.y*cubicRadius.z;
        voxelRangeFalloff = 1.0 - pow(1.0-pow(voxelRangeFalloff,1.5),3.0);
        
        // outside the voxel volume, lerp to vanilla lighting as a fallback
        blockLight = mix(blockLight, lpvBlockLight, voxelRangeFalloff);
    #endif

    // try to make blocklight have consistent visiblity in different light levels.
    blockLight *= blockLightExposureBoost(exposureValue);
    
    #ifdef TWILIGHT_SHADER
        blockLight *= 1.22;
    #endif
    return blockLight * TORCH_AMOUNT;
}

vec3 doBlockLightLighting(vec3 lightColor, float lightmap, float exposureValue, vec3 lpvPos) {
    return doBlockLightLighting(lightColor, lightmap, exposureValue, lpvPos, false);
}

vec3 doIndirectLighting(
    vec3 lightColor, vec3 minimumLightColor, float lightmap
){
    float lightmapCurve = (pow(lightmap,15.0)*2.0 + pow(lightmap,2.5))*0.5;

    vec3 indirectLight = lightColor * lightmapCurve * ambient_brightness * 0.7; 

    float minimumLight = MIN_LIGHT_AMOUNT * 0.01;
    #ifdef MOON_SHADER
        minimumLight *= 0.20;
    #elif defined TWILIGHT_SHADER
        minimumLight *= 0.28;
    #endif
    indirectLight += minimumLightColor * max(minimumLight, nightVision * 0.1);

    return indirectLight;
}
