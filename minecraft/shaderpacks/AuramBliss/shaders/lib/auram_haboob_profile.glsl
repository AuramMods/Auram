const float auramHaboobBase = 48.0;
#ifdef MARS_SHADER
const float auramDustHeightScale = 2.0;
#else
const float auramDustHeightScale = 1.0;
#endif
const float auramHaboobCrestMin = 56.0 * auramDustHeightScale;
const float auramHaboobCrestRelief = 112.0 * auramDustHeightScale;
const float auramHaboobTop = auramHaboobBase + auramHaboobCrestMin + auramHaboobCrestRelief;

struct AuramHaboobProfile {
    vec2 billow;
    float broad;
    float crestHeight;
    float depth;
};

float auramDustStormStrength(float amount) {
    return smoothstep(0.035, 0.54, amount);
}

AuramHaboobProfile auramHaboobProfile(vec3 position, vec2 wind) {
    float height = position.y - auramHaboobBase;
    vec2 billow = position.xz - wind * (height * 0.48);
    float broad = densityAtPosFog(vec3(billow.x * 0.46, height * (0.56 / auramDustHeightScale) + auramWeatherTime * 0.45, billow.y * 0.46));
    float crestHeight = height / (auramHaboobCrestMin + auramHaboobCrestRelief * broad);
    float depth = smoothstep(0.0, 10.0 * auramDustHeightScale, height) * (1.0 - smoothstep(0.54, 1.0, crestHeight));
    return AuramHaboobProfile(billow, broad, crestHeight, depth);
}
