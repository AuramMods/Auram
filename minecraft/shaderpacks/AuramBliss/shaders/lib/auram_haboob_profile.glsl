const float auramHaboobBase = 48.0;
const float auramHaboobCrestMin = 56.0;
const float auramHaboobCrestRelief = 112.0;
const float auramHaboobTop = auramHaboobBase + auramHaboobCrestMin + auramHaboobCrestRelief;

struct AuramHaboobProfile {
    vec2 billow;
    float broad;
    float crestHeight;
    float depth;
};

AuramHaboobProfile auramHaboobProfile(vec3 position, vec2 wind) {
    float height = position.y - auramHaboobBase;
    vec2 billow = position.xz - wind * (height * 0.48);
    float broad = densityAtPosFog(vec3(billow.x * 0.46, height * 0.56 + auramWeatherTime * 0.45, billow.y * 0.46));
    float crestHeight = height / (auramHaboobCrestMin + auramHaboobCrestRelief * broad);
    float depth = smoothstep(0.0, 10.0, height) * (1.0 - smoothstep(0.54, 1.0, crestHeight));
    return AuramHaboobProfile(billow, broad, crestHeight, depth);
}
