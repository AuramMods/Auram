// colortex11.a is unblended. Zero is empty, one is ordinary translucency.
// A transmitting pane preserves its color but tracks the scene behind it.
uniform sampler2D colortex11;

bool auramThroughGlass(vec2 uv) {
    return abs(texelFetch(colortex11, ivec2(uv / texelSize), 0).a - 0.75) < 0.001;
}
