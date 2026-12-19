float lowerCurve(float x) {
	float y = 16 * x * (0.5 - x) * 0.1;
	return clamp(y, 0.0, 1.0);
}

float upperCurve(float x) {
	float y = 16 * (0.5 - x) * (x - 1.0) * 0.1;
	return clamp(y, 0.0, 1.0);
}

vec3 luminanceCurve(vec3 color){
	color.r += LOWER_CURVE * lowerCurve(color.r) + UPPER_CURVE * upperCurve(color.r);
	color.g += LOWER_CURVE * lowerCurve(color.g) + UPPER_CURVE * upperCurve(color.g);
	color.b += LOWER_CURVE * lowerCurve(color.b) + UPPER_CURVE * upperCurve(color.b);
	return color;
}

vec3 colorGrading(vec3 color) {
	float grade_luma = dot(color, vec3(1.0 / 3.0));
  float shadows_amount = saturate(-6.0 * grade_luma + 2.75);
	float mids_amount = saturate(-abs(6.0 * grade_luma - 3.0) + 1.25);
	float highlights_amount = saturate(6.0 * grade_luma - 3.25);

	vec3 graded_shadows = color * SHADOWS_TARGET * SHADOWS_GRADE_MUL * 1.7320508076;
	vec3 graded_mids = color * MIDS_TARGET * MIDS_GRADE_MUL * 1.7320508076;
	vec3 graded_highlights = color * HIGHLIGHTS_TARGET * HIGHLIGHTS_GRADE_MUL * 1.7320508076;

	return saturate(graded_shadows * shadows_amount + graded_mids * mids_amount + graded_highlights * highlights_amount);
}

vec3 contrastAdaptiveSharpening(sampler2D scene, vec3 color, vec2 uv) {
    vec2 offset = texelSize * (0.5 / MC_RENDER_QUALITY);
    vec2 screenMin = 0.5 * texelSize;
    vec2 screenMax = 1.0 - screenMin;
    vec3 topRight = texture2D(scene, clamp(uv + offset, screenMin, screenMax)).rgb;
    vec3 bottomRight = texture2D(scene, clamp(uv + vec2(offset.x, -offset.y), screenMin, screenMax)).rgb;
    vec3 bottomLeft = texture2D(scene, clamp(uv - offset, screenMin, screenMax)).rgb;
    vec3 topLeft = texture2D(scene, clamp(uv + vec2(-offset.x, offset.y), screenMin, screenMax)).rgb;

    vec3 neighborSum = topRight + bottomRight + bottomLeft + topLeft;
    vec3 mean = (neighborSum - 0.5 * color) / 3.5;
    vec3 deviation = abs(color - mean) + abs(topRight - mean) + abs(bottomRight - mean)
                   + abs(bottomLeft - mean) + abs(topLeft - mean);
    float contrast = clamp(1.0 - luma(deviation) / 5.0, 0.0, 1.0);
    float strength = (SHARPENING + UPSCALING_SHARPNENING) * contrast;
    vec3 sharpened = color + (4.0 * color - neighborSum) * (strength / 3.0);

    // Prevent negative filter weights from drawing bright or dark rims at silhouettes.
    vec3 low = min(color, min(min(topRight, bottomRight), min(bottomLeft, topLeft)));
    vec3 high = max(color, max(max(topRight, bottomRight), max(bottomLeft, topLeft)));
    return clamp(sharpened, low, high);
}

vec3 saturationAndCrosstalk(vec3 color, bool aether){

	float luminance = luma(color);

	vec3 lumaColDiff = color - luminance;

	color = color + lumaColDiff*(-luminance*CROSSTALK + SATURATION);
	if (aether) {
		color = luminance + (color - luminance) * AETHER_SATURATION;
	}

  return color;
}

vec3 auramGrade(sampler2D scene, vec2 texcoord, bool aether) {

	vec3 color = texture2D(scene,texcoord).rgb;

	#ifdef CONTRAST_ADAPTATIVE_SHARPENING
    color = contrastAdaptiveSharpening(scene, color, texcoord);
	#endif

  color = saturationAndCrosstalk(color, aether);

  #ifdef LUMINANCE_CURVE
	  color = luminanceCurve(color);
  #endif

  #ifdef COLOR_GRADING_ENABLED
	  color = colorGrading(color);
  #endif

	if (aether) {
		// Keep the gold-green grade separate from the exposure boost.
		const vec3 aetherTint = vec3(AETHER_TINT_R, AETHER_TINT_G, AETHER_TINT_B);
		color *= aetherTint / luma(aetherTint);
	}

	return clamp(int8Dither(color, texcoord),0.0,1.0);
}
