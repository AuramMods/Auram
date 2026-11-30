#ifndef AURAM_HABOOB_LIGHTING
#define AURAM_HABOOB_LIGHTING

const vec3 auramHaboobSandColor = vec3(1.0, 0.69, 0.38);

float auramHaboobDaylight(int dayTime) {
    // Atum follows the dimension clock. Dust stays lit under its overcast sky.
    float sunHeight = cos((float(dayTime) - 6000.0) * (6.28318530718 / 24000.0));
    return smoothstep(-0.18, 0.16, sunHeight);
}

#endif
