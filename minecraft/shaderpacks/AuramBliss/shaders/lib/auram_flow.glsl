uniform sampler2D colortex2;
uniform sampler2D colortex11;
vec4 auramFlowSurfaceV1 = vec4(0.0);

vec4 auramFlowSample(vec2 screen, vec2 scaled, vec2 backward, bool hand, int owner) {
    #ifdef AURAM_OPTICS_PORTALS
        if (owner > 0) {
            vec2 prior = screen + backward;
            if (all(lessThan(abs(prior - 0.5), vec2(0.5))) && all(lessThan(abs(backward), vec2(0.5)))) {
                vec2 jitter = vec2(0.0);
                #ifdef TAA
                    jitter = offsets[(framemod8 + 7) & 7] * texelSize * 0.5;
                #endif
                int previous = opticsPortalPreviousViewAt(opticsPortalPixel(prior, jitter));
                if (opticsPortalSamePath(owner, previous)) return vec4(backward, float(owner), 9.0);
            }
            return vec4(0.0, 0.0, 0.0, 9.0);
        }
    #endif
    if (hand) return vec4(0.0, 0.0, 0.0, 8.0);
    if (!all(lessThan(abs(backward), vec2(0.5)))) return vec4(0.0);

    ivec2 pixel = ivec2(scaled / texelSize);
    float front = texelFetch2D(depthtex0, pixel, 0).r;
    float opaque = texelFetch2D(depthtex1, pixel, 0).r;
    float material = decodeVec2(texelFetch2D(colortex1, pixel, 0).a).y;
    float particles = texelFetch2D(colortex2, pixel, 0).a;
    float surface = 1.0;
    float eyeDepth = -toScreenSpace(vec3(screen, front)).z;
    if (front >= 1.0) {
        surface = 2.0;
        eyeDepth = 65000.0;
        #ifdef AURAM_LOD_DEPTH
            float distant = sampleLodDepth(dhDepthTex, scaled).r;
            #if defined AURAM_VOXY_DEPTH && defined BLISS_PACKED_GBUFFER
                vec2 lodPair = texelFetch2D(colortex12, pixel, 0).gb;
                if (lodPair.y > 0.0 && lodPair.y < 1.0) distant = lodPair.y;
                else if (lodPair.x > 0.0 && lodPair.x < 1.0) distant = lodPair.x;
            #endif
            if (distant > 0.0 && distant < 1.0) {
                surface = 3.0;
                eyeDepth = -toScreenSpace_DH_special(vec3(screen, distant), true).z;
            }
        #endif
    } else if (abs(material - 0.45) < 0.01) {
        surface = 4.0;
    } else if (material > 0.78 && material < 0.87) {
        surface = 5.0;
    }
    if (front < opaque || particles > 0.005) {
        float translucent = texelFetch2D(colortex11, pixel, 0).a;
        surface = particles > 0.005 && translucent < 0.5 ? 7.0 : 6.0;
    }
    return vec4(backward, clamp(eyeDepth, 0.001, 65000.0), surface);
}
