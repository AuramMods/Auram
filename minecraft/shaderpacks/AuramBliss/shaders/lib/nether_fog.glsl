#include "/lib/fog_noise.glsl"
#include "/lib/vapor.glsl"
#include "/lib/auram_flux.glsl"

#include "/lib/nether_ambient.glsl"
#include "/lib/nether_smoke.glsl"

vec4 GetVolumetricFog(
	vec3 viewPosition,
	float surfaceDistance,
	float dither,
	float dither2
){
	#ifndef TOGGLE_VL_FOG
		return vec4(0.0,0.0,0.0,1.0);
	#endif

	const int sampleCount = 16;
	const float expFactor = 11.0;
	vec3 origin = gbufferModelViewInverse[3].xyz;
	vec3 direction = normalize(mat3(gbufferModelViewInverse) * viewPosition);
	float fogEnd = min(length(viewPosition), min(far, 192.0));
	vec3 smokeCenter = vaporCenter();
	vec3 cameraFromSmokeCenter = origin - smokeCenter;
	vec2 smokeInterval = vaporCubeInterval(origin, direction, smokeCenter, surfaceDistance);
	float marchEnd = max(fogEnd, smokeInterval.y);
	if (marchEnd <= 0.0) return vec4(0.0, 0.0, 0.0, 1.0);
	float stepStart = 0.0;
	float stepRatio = pow(expFactor, 1.0 / float(sampleCount));
	float stepScale = marchEnd / (expFactor - 1.0);

	vec3 color = vec3(0.0);
	float absorbance = 1.0;

	vec3 ambient = auramNetherAmbientColor();
	float hazeDensity = 0.001;
	#ifndef ReflectedFog
		hazeDensity *= NETHER_HAZE_DENSITY;
	#endif

	#if defined LPV_VL_FOG_ILLUMINATION && defined IS_LPV_ENABLED && defined EXCLUDE_WRITE_TO_LUT
		float torchBrightness = mix(1.0, 30.0, clamp(exp(-10.0 * exposure), 0.0, 1.0)) / 5.0;
	#endif

	for (int i = 0; i < sampleCount; i++) {
		float stepEnd = i == sampleCount - 1 ? marchEnd : (stepStart + stepScale) * stepRatio - stepScale;
		float smokeStart = max(stepStart, smokeInterval.x);
		float smokeLength = min(stepEnd, smokeInterval.y) - smokeStart;
		float fogLength = max(min(stepEnd, fogEnd) - stepStart, 0.0);
		float fogDistance = stepStart + fogLength * dither;
		float sampleDistance = fogDistance;
		float hazeDepth = hazeDensity * fogLength;
		float smokeDepth = 0.0;
		vec3 smokeScattering = vec3(0.0);

		if (smokeLength > 0.0) {
			sampleDistance = smokeStart + smokeLength * dither;
			vec3 progressW = origin + cameraPosition + sampleDistance * direction;
			float smokeWeight = smokeLength * vaporEdgeFade(cameraFromSmokeCenter + sampleDistance * direction);

			float densityVol = netherSmokeField(progressW, 1.0, frameTimeCounter * 10.0);
			float plumeDepth = netherSmokePlumeDensity(densityVol, progressW.y) * NETHER_PLUME_DENSITY * smokeWeight;
			float ceilingDepth = netherSmokeUpperDensity(progressW.y) * NETHER_CEILING_SMOKE_DENSITY * smokeWeight;
			float clearArea = smoothstep(0.0, 24.0, sampleDistance);
			float plumeShade = mix(0.22, 0.72, netherSmokePlumeLight(densityVol)) * mix(0.65, 1.0, clearArea);
			float ceilingShade = mix(0.48, 0.88, exp(-densityVol));
			smokeDepth = plumeDepth + ceilingDepth;
			smokeScattering = ambient * (plumeDepth * plumeShade + ceilingDepth * ceilingShade);
			#ifdef AURAM_FLUX_BACKEND
				float flux = auramSampleFlux(progressW.xz);
				float tint = 0.74 * auramFluxFogStrength(flux) * auramFluxFogTintScale;
				vec3 glow = auramFluxCloudGlow(progressW, flux) * auramFluxFogTintScale;
				smokeScattering = auramTintFluxLight(smokeScattering, tint) + glow * smokeDepth;
			#endif
		}

		vec3 hazeLighting = ambient;
		#ifdef AURAM_FLUX_BACKEND
			if (fogLength > 0.0) {
				vec3 fogPosition = origin + cameraPosition + fogDistance * direction;
				float fluxFog = auramFluxFogStrength(auramSampleFlux(fogPosition.xz));
				hazeLighting = auramTintFluxLight(hazeLighting, 0.74 * fluxFog * auramFluxFogTintScale);
				auramCompositeFluxMist(fluxFog, fogLength, color, absorbance);
			}
		#endif

		float opticalDepth = smokeDepth + hazeDepth;
		float transmission = exp(-opticalDepth);
		// Integrate scattering from the whole step through the same smoke and haze that dim the scene.
		float visibility = opticalDepth > 0.001
			? (1.0 - transmission) / opticalDepth
			: 1.0 - 0.5 * opticalDepth;
		vec3 scattering = smokeScattering + hazeLighting * hazeDepth;
		#if defined LPV_VL_FOG_ILLUMINATION && defined IS_LPV_ENABLED && defined EXCLUDE_WRITE_TO_LUT
			float lightStart = smokeLength > fogLength ? smokeStart : stepStart;
			scattering += traceLpvFog(origin, direction, lightStart, max(fogLength, smokeLength), 1.0, dither) * torchBrightness;
		#endif
		color += scattering * visibility * absorbance;
		absorbance *= transmission;
		if (absorbance < 1e-4) break;
		stepStart = stepEnd;
	}

	#ifdef AURAM_RENDER_VAPOR
		if (auramVaporActive) {
			VaporRay vaporRay = vaporRayInterval(origin, direction, surfaceDistance);
			float vaporTransmission = 1.0;
			VaporScattering vapor = traceVapor(origin, direction, vaporRay, 0.0, vaporRay.visible.y, ambient * 0.13, vaporTransmission);
			color = color * vapor.transmission + vapor.ambient + vapor.blockLight;
			absorbance *= vapor.transmission;
		}
	#endif
	return vec4(color, absorbance);
}