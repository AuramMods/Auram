#ifndef AURAM_RF_STREAKS_GLSL
#define AURAM_RF_STREAKS_GLSL

#include "/lib/rf_field.glsl"

#include "/lib/rf_pulse.glsl"

#include "/lib/rf_routes.glsl"

#ifdef AURAM_OPTICS_PORTALS
    #include "/lib/optics_portal_view.glsl"
    uniform usampler3D opticsPortalRfVolume;
    uniform bool opticsPortalRfReady;
#endif

#ifdef AURAM_BLISS_RF_PREPARED
    #include "/lib/rf_prepared.glsl"
    uniform bool auramRfPrepared;
#endif

vec3 rfCell(usampler3D volume, int layer, vec3 phaseOrigin, bool home, vec3 ro, vec3 rd,
            vec2 interval, ivec3 cell, uvec4 data, float phase) {
    vec3 light = vec3(0.0);
    #ifdef AURAM_BLISS_RF_PREPARED
        if (home && auramRfPrepared) {
            uint indexWord = rfPreparedCells[rfPreparedCellIndex(cell)];
            if (indexWord != rfPreparedOverflow) {
                uint first = indexWord >> 4u;
                uint count = indexWord & 15u;
                for (uint i = 0u; i < count; i++) {
                    light = max(light, rfTracePulse(ro, rd, interval, cell, rfPreparedPulses[first + i], true, phaseOrigin));
                }
                return light;
            }
        }
    #endif
    ivec4 routes[12];
    int count = rfFindRoutes(data.rgb, routes);
    uint clock = data.a - 1u;
    float circuitPhase = data.a == 0u ? phase
        : uintBitsToFloat(texelFetch(volume, ivec3(clock % 64u, clock / 64u, uint(layer + 64)), 0).r);
    for (int i = 0; i < count; i++) {
        ivec4 route = routes[i];
        light = max(light, rfPulse(ro, rd, interval, cell, circuitPhase, route.x, uint(route.y), route.z, uint(route.w), phaseOrigin));
    }
    return light;
}

vec3 rfUnproject(vec2 uv, float depth) {
    vec4 scene = gbufferProjectionInverse * vec4(uv * 2.0 - 1.0, depth * 2.0 - 1.0, 1.0);
    return scene.xyz / scene.w;
}

vec3 rfTraceField(usampler3D volume, int layer, vec3 phaseOrigin, bool home, vec3 ro, vec3 rd,
                   vec3 minimum, vec3 maximum, float rayStart, float rayStop) {
    vec3 signRd = mix(vec3(-1.0), vec3(1.0), step(vec3(0.0), rd));
    vec3 rdInverse = signRd / max(abs(rd), vec3(1e-6));
    vec3 a = (minimum - ro) * rdInverse;
    vec3 b = (maximum - ro) * rdInverse;
    vec3 enter = min(a, b), leave = max(a, b);
    float first = max(max(enter.x, enter.y), max(enter.z, rayStart));
    float last = min(min(leave.x, leave.y), min(leave.z, rayStop));
    if (last <= first) return vec3(0.0);

    vec3 point = ro + rd * (first + 0.0001);
    ivec3 cell = ivec3(floor(point));
    ivec3 stepDir = ivec3(signRd);
    vec3 cellExit = (vec3(cell) + max(signRd, vec3(0.0)) - ro) * rdInverse;
    vec3 advance = abs(rdInverse);
    ivec3 low = ivec3(minimum);
    ivec3 high = ivec3(maximum);

    vec3 light = vec3(0.0);
    float phase = rfTravelPhase();
    for (int i = 0; i < RF_TRACE_CELLS; i++) {
        if (first >= last || any(lessThan(cell, low)) || any(greaterThanEqual(cell, high))) break;
        int axis = cellExit.x <= cellExit.y && cellExit.x <= cellExit.z ? 0 : (cellExit.y <= cellExit.z ? 1 : 2);
        float stop = min(cellExit[axis], last);
        uvec4 data = texelFetch(volume, cell + ivec3(0, 0, layer), 0);
        if (stop > first && any(notEqual(data.rgb, uvec3(0u)))) {
            light += rfCell(volume, layer, phaseOrigin, home, ro, rd, vec2(first, stop), cell, data, phase);
        }
        first = stop;
        cell[axis] += stepDir[axis];
        cellExit[axis] += advance[axis];
    }
    return light * RF_STREAK_INTENSITY;
}
#ifdef AURAM_OPTICS_PORTALS
float opticsRfEntry(int view, vec3 worldRay, float root) {
    vec4 entryPlane = texelFetch(opticsPortalContexts, ivec2(11, view), 0);
    float facing = dot(entryPlane.xyz, worldRay);
    return abs(facing) > 1e-6 ? max(root, entryPlane.w / facing) : root;
}

vec3 opticsRfTrace(int view, float entry, float stop, vec3 worldRay) {
    vec4 origin = texelFetch(opticsPortalContexts, ivec2(16, view), 0);
    if (origin.w < 1.0) return vec3(0.0);
    mat3 rotation = mat3(
        texelFetch(opticsPortalContexts, ivec2(12, view), 0).xyz,
        texelFetch(opticsPortalContexts, ivec2(13, view), 0).xyz,
        texelFetch(opticsPortalContexts, ivec2(14, view), 0).xyz);
    vec3 minimum = texelFetch(opticsPortalContexts, ivec2(17, view), 0).xyz;
    vec3 maximum = texelFetch(opticsPortalContexts, ivec2(18, view), 0).xyz;
    vec3 phase = texelFetch(opticsPortalContexts, ivec2(19, view), 0).xyz;
    float scale = texelFetch(opticsPortalContexts, ivec2(3, view), 0).y;
    vec3 eye = origin.xyz + rotation * opticsViewEyeOffset(view, gbufferModelViewInverse[3].xyz) * scale;
    return rfTraceField(opticsPortalRfVolume, int(origin.w) - 1, phase, false, eye, rotation * worldRay,
        minimum, maximum, entry * scale, min(stop * scale, entry * scale + float(RF_RENDER_RANGE)));
}
#endif

vec3 rfStreakLight(vec2 uv) {
    #ifdef AURAM_OPTICS_PORTALS
        if (!auramRfActive && !opticsPortalRfReady) return vec3(0.0);
    #else
        if (!auramRfActive) return vec3(0.0);
    #endif
    vec2 screenUV = uv * RENDER_SCALE;
    float sceneDepth = texture2D(depthtex0, screenUV).r;
    vec3 viewRay = rfUnproject(uv, 0.9);
    vec3 rd = normalize(mat3(gbufferModelViewInverse) * viewRay);
    float rayStop = float(RF_RENDER_RANGE);
    if (sceneDepth < 1.0) rayStop = min(rayStop, length(rfUnproject(uv, sceneDepth)));
    #ifdef DISTANT_HORIZONS
        float lodDepth = texture2D(dhDepthTex, uv * RENDER_SCALE).r;
        if (lodDepth < 1.0) {
            float lodDistance = (dhNearPlane * dhFarPlane) / (lodDepth * (dhNearPlane - dhFarPlane) + dhFarPlane);
            rayStop = min(rayStop, lodDistance * length(viewRay) / max(abs(viewRay.z), 1e-4));
        }
    #endif

    vec3 light = vec3(0.0);
    #ifdef AURAM_OPTICS_PORTALS
        ivec2 pixel = ivec2(screenUV * vec2(textureSize(depthtex0, 0)));
        int view = opticsPortalViewAt(pixel);
        if (view != 0) {
            float root = length(rfUnproject(uv, texelFetch(opticsPortalEntryDepth, pixel, 0).r));
            rayStop = min(rayStop, root);
            if (opticsPortalRfReady && !opticsPortalCycle(view) && textureSize(opticsPortalContexts, 0).x >= 20) {
                float depth = length(rfUnproject(uv, sceneDepth));
                float lod = opticsPortalLodDistance(pixel);
                if (lod > 0.0) depth = lod / (texelFetch(opticsPortalContexts, ivec2(3, view), 0).y * length(opticsRayCorrection(view) * rd));
                for (int path = view; path != 0;) {
                    int parent = int(texelFetch(opticsPortalContexts, ivec2(10, path), 0).z);
                    float entry = parent == 0 ? root : opticsRfEntry(path, rd, opticsCameraScreen(parent) == 0 ? root : 0.0);
                    vec3 mappedRay = opticsRayCorrection(path) * rd;
                    float rayScale = length(mappedRay);
                    float start = opticsCameraLens(path) ? 0.0 : entry * rayScale;
                    light += opticsRfTrace(path, start, depth * rayScale, mappedRay / rayScale);
                    depth = entry;
                    path = parent > 0 && parent < path ? parent : 0;
                }
            }
        }
    #endif
    if (auramRfActive) {
        vec3 ro = gbufferModelViewInverse[3].xyz - auramRfOrigin;
        light += rfTraceField(auramRfVolume, 0, auramRfPhaseOrigin, true, ro, rd,
            auramRfMinimum, auramRfMaximum, 0.0, rayStop);
    }
    return light;
}
#endif
