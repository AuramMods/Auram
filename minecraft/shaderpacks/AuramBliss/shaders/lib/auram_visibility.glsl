#ifndef AURAM_VISIBILITY_GLSL
#define AURAM_VISIBILITY_GLSL

uniform int auramCutCount;
uniform vec4 auramCutStart[24];
uniform vec4 auramCutEnd[24];
uniform float auramSandSight;
uniform vec4 auramWakeStart, auramWakeEnd;

bool auramInsideLane(vec3 point, vec4 nozzle, vec4 tip) {
    vec3 axis = tip.xyz - nozzle.xyz;
    float squared = dot(axis, axis);
    if (squared < 1e-8) return false;
    vec3 offset = point - nozzle.xyz;
    float along = dot(offset, axis) / squared;
    if (along < 0.0 || along > 1.0) return false;
    float width = mix(abs(nozzle.w), tip.w, along);
    offset -= axis * along;
    return dot(offset, offset) <= width * width;
}

bool auramInsideCut(vec3 point, bool sand) {
    for (int slot = 0; slot < auramCutCount; slot++) {
        vec4 nozzle = auramCutStart[slot];
        if ((!sand || nozzle.w > 0.0) && auramInsideLane(point, nozzle, auramCutEnd[slot])) return true;
    }
    return false;
}

bool auramInJet(vec3 point) {
    return auramInsideCut(point, false);
}

bool auramSandClear(vec3 point) {
    return (auramSandSight > 0.0 && dot(point, point) <= auramSandSight * auramSandSight)
        || (auramWakeStart.w > 0.0 && auramInsideLane(point, auramWakeStart, auramWakeEnd))
        || auramInsideCut(point, true);
}

float auramFogLength(vec3 origin, vec3 direction, float first, float last, bool sand) {
    if (sand) first = max(first, auramSandSight);
    if (last <= first) return 0.0;
    if ((auramCutCount == 0 && (!sand || auramWakeStart.w == 0.0)) || first >= 64.0) return last - first;
    float stop = min(last, 64.0);
    int count = int(ceil((stop - first) * 4.0));
    float stride = (stop - first) / float(count);
    float remaining = last - stop;
    for (int index = 0; index < count; index++) {
        vec3 point = origin + direction * (first + (float(index) + 0.5) * stride);
        if (!auramInsideCut(point, sand) && !(sand && auramWakeStart.w > 0.0 && auramInsideLane(point, auramWakeStart, auramWakeEnd))) {
            remaining += stride;
        }
    }
    return remaining;
}

#endif
