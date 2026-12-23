#include "/lib/auram_cube_clouds.glsl"
#include "/lib/auram_sky_up.glsl"
#include "/lib/auram_tent.glsl"
#include "/lib/auram_weather.glsl"
#include "/lib/auram_radiation.glsl"
#include "/lib/auram_storm.glsl"
#ifdef ATUM_SHADER
    #include "/lib/atum_atmosphere.glsl"
#endif

vec3 auramAtmosphericCloudLighting(vec3 light, vec3 position) {
    #ifdef ATUM_SHADER
        light = tintAtumAtmosphere(light);
    #endif
    #ifdef AURAM_FLUX_BACKEND
        light += auramFluxCloudGlow(position) + auramRadiationCloudGlow(position);
    #endif
    return light;
}

#ifdef HQ_CLOUDS
	int maxIT_clouds = minRayMarchSteps;
	int maxIT = maxRayMarchSteps;

	const int cloudLoD = cloud_LevelOfDetail;
	const int cloudShadowLoD = cloud_ShadowLevelOfDetail;
#else
	int maxIT_clouds = minRayMarchStepsLQ;
	int maxIT = maxRayMarchStepsLQ;

	const int cloudLoD = cloud_LevelOfDetailLQ;
	const int cloudShadowLoD = cloud_ShadowLevelOfDetailLQ;
#endif

uniform int worldTime;
#define WEATHERCLOUDS
#include "/lib/climate_settings.glsl"

#if defined Daily_Weather
	flat varying vec4 dailyWeatherParams0;
	flat varying vec4 dailyWeatherParams1;
#else
	vec4 dailyWeatherParams0 = vec4(CloudLayer0_coverage, CloudLayer1_coverage, CloudLayer2_coverage, 0.0);
	vec4 dailyWeatherParams1 = vec4(CloudLayer0_density, CloudLayer1_density, CloudLayer2_density, 0.0);
#endif

#ifdef AETHER_SHADER
	const float LAYER0_minHEIGHT = AETHER_CLOUD_BASE;
	const float LAYER0_maxHEIGHT = AETHER_CLOUD_BASE + AETHER_CLOUD_THICKNESS;
	// Compress the cumulus profile into the Aether's low cloud layer.
	const float aetherCloudHeightScale = 100.0 / (LAYER0_maxHEIGHT - LAYER0_minHEIGHT);
	const float lowCloudDensityScale = AETHER_CLOUD_DENSITY;
#else
	float LAYER0_minHEIGHT = auramProfileCloudBase;
	float LAYER0_maxHEIGHT = auramProfileLowCloudTop;
	const float lowCloudDensityScale = 1.0;
#endif

float LAYER1_minHEIGHT = max(CloudLayer1_height, LAYER0_maxHEIGHT); 
float LAYER1_maxHEIGHT = auramProfileMiddleCloudTop;

float LAYER2_HEIGHT = max(CloudLayer2_height, LAYER1_maxHEIGHT); 

#ifdef AURAM_LOCAL_WEATHER
    // Local storms affect the cloud samples, so the camera cannot switch the deck's geometry.
    float cloudRainStrength = auramWeatherActive ? 0.0 : rainStrength;
#else
    #define cloudRainStrength rainStrength
#endif

float LAYER0_COVERAGE = mix(dailyWeatherParams0.x, Rain_coverage, cloudRainStrength);
float LAYER1_COVERAGE = mix(dailyWeatherParams0.y, 0.0, cloudRainStrength);
// Keep texture in the high cloud layer during precipitation.
float LAYER2_COVERAGE = mix(dailyWeatherParams0.z, 0.9, cloudRainStrength);

float LAYER0_DENSITY = mix(dailyWeatherParams1.x, 1.0, cloudRainStrength) * lowCloudDensityScale;
// Full precipitation makes the second cumulus layer transparent.
float LAYER1_DENSITY = mix(dailyWeatherParams1.y,0.0,cloudRainStrength);
float LAYER2_DENSITY = mix(dailyWeatherParams1.z,0.05,cloudRainStrength);

uniform int worldDay;

float cloud_movement = (worldTime  + mod(worldDay,100)*24000.0) / 24.0 * Cloud_Speed;

//3D noise from 2d texture
float densityAtPos(in vec3 pos){
	pos /= 18.;
	pos.xz *= 0.5;
	vec3 p = floor(pos);
	vec3 f = fract(pos);
	vec2 uv =  p.xz + f.xz + p.y * vec2(0.0,193.0);
	vec2 coord =  uv / 512.0;
	
	//The y channel has an offset to avoid using two textures fetches
	vec2 xy = texture2D(noisetex, coord).yx;

	return mix(xy.r,xy.g, f.y);
}


// Humidity, precipitation, and low pressure at this cloud column.
vec3 cloudWeather(vec2 worldPosition) {
    #ifdef AURAM_LOCAL_WEATHER
        if (auramWeatherActive) {
            AuramWeatherSample weather = auramSampleWeather(worldPosition, true);
            float humidity = smoothstep(0.22, 0.90, weather.field.z);
            return vec3(humidity, weather.field.w, weather.detail.x);
        }
    #endif
    return vec3(0.0);
}

// Raise coverage through the same erosion as clear-weather cumulus. Three-dimensional
// billows and narrow wisps break up the weather footprint and taper its height.
float extendStormCoverage(float coverage, float rain, float smallNoise, float largeNoise,
                          vec3 position, float base, float top) {
    if (rain <= 0.0) return coverage;
    vec3 field = position - vec3(cloud_movement, 0.0, cloud_movement);
    // Tilt the noise planes at different angles so the extra volume has no shared horizontal bands.
    vec3 broad = field * vec3(8.0, 1.25, 8.0);
    broad.y += dot(field.xz, vec2(0.25, -0.22));
    float roll = 2.0 * densityAtPos(broad);
    vec3 warped = field + vec3(35.0, 17.0, -27.0) * (roll - 0.5);
    vec3 billowCoord = warped * vec3(14.0, 1.75, 14.0) + vec3(261.0, 36.0, 503.0);
    billowCoord.y += dot(warped.xz, vec2(-0.31, 0.39));
    float billow = 2.0 * densityAtPos(billowCoord);
    vec3 wispCoord = warped * vec3(23.0, 3.1, 31.0) + vec3(-293.0, 67.0, 161.0);
    wispCoord.y += dot(warped.xz, vec2(0.55, 0.60));
    float wisp = 2.0 * densityAtPos(wispCoord);
    float body = smoothstep(0.22, 0.76, mix(billow, wisp, 0.32));

    float shape = smoothstep(0.18, 0.85, mix(smallNoise, largeNoise, 0.28));
    float h = (position.y - base) / (top - base) + (roll - 0.5) * 0.17;
    float skirt = mix(0.23, 0.02, shape);
    float crown = mix(0.70, 1.02, shape);
    float profile = smoothstep(skirt - 0.08, skirt + 0.19, h) * (1.0 - smoothstep(crown - 0.27, crown, h));
    float stormCoverage = body * profile * mix(0.78, 1.17, shape);
    return mix(coverage, max(coverage, stormCoverage), rain);
}

float GetAltostratusDensity(vec3 pos) {
    float large = 1.0 - texture2D(noisetex, (pos.xz + cloud_movement) / 100000.0).b;
    large = max(large + LAYER2_COVERAGE - 0.7, 0.0);
    float medium = 1.0 - texture2D(noisetex, (pos.xz - cloud_movement) / 7500.0 + vec2(-large, 1.0-large) / 5.0).b;
    float shape = max(large - medium * 0.4 * clamp(1.5 - large, 0.0, 1.0), 0.0);
    float density = shape * shape;
    return auramGlacioDimension ? density * glacioCloudDensity(cloudWeather(pos.xz).y) : density;
}

float cloudCov(int layer, in vec3 pos, vec3 samplePos, float maxHeight, float storm){
	float FinalCloudCoverage = 0.0;
	float coverage = 0.0;
	float Topshape = 0.0;
	float Baseshape = 0.0;

	float LAYER0_minHEIGHT_FOG = LAYER0_minHEIGHT;
	#ifdef AETHER_SHADER
		float LAYER0_maxHEIGHT_FOG = maxHeight;
	#else
		float LAYER0_maxHEIGHT_FOG = LAYER0_maxHEIGHT;
	#endif

	float LAYER1_minHEIGHT_FOG = max(CloudLayer1_height, LAYER0_maxHEIGHT); 
	float LAYER1_maxHEIGHT_FOG = 100 + LAYER1_minHEIGHT_FOG;
	LAYER1_minHEIGHT_FOG = LAYER1_minHEIGHT;
	LAYER1_maxHEIGHT_FOG = LAYER1_maxHEIGHT;


	vec2 SampleCoords0 = vec2(0.0); vec2 SampleCoords1 = vec2(0.0);

	float CloudSmall = 0.0;
	if(layer == 0){
		SampleCoords0 = (samplePos.xz + cloud_movement) / 5000 ;
		SampleCoords1 = (samplePos.xz - cloud_movement) / 500 ;
		CloudSmall = texture2D(noisetex, SampleCoords1 ).r;
	}

	if(layer == 1){
		SampleCoords0 = -( (samplePos.zx + cloud_movement*2) / 10000);
		SampleCoords1 = -( (samplePos.zx - cloud_movement*2) / 2500);
		CloudSmall = texture2D(noisetex, SampleCoords1 ).b;
	}

	if(layer == -1){
		float otherlayer = max(pos.y - (LAYER0_minHEIGHT_FOG+99.5), 0.0) > 0 ? 0.0 : 1.0;
		if(otherlayer > 0.0){
			SampleCoords0 = (samplePos.xz + cloud_movement) / 5000 ;
			SampleCoords1 = (samplePos.xz - cloud_movement) / 500 ;
			CloudSmall = texture2D(noisetex, SampleCoords1 ).r;
		}else{
			SampleCoords0 = -( (samplePos.zx + cloud_movement*2) / 10000);
			SampleCoords1 = -( (samplePos.zx - cloud_movement*2) / 2500);
			CloudSmall = texture2D(noisetex, SampleCoords1 ).b;
		}
	}

	float CloudLarge = texture2D(noisetex, SampleCoords0).b;

	if(layer == 0){
		coverage = abs(CloudLarge*2.0 - 1.2)*0.5 - (1.0-CloudSmall);

		float layerCoverage = extendStormCoverage(coverage + LAYER0_COVERAGE, storm, CloudSmall, CloudLarge, pos,
				LAYER0_minHEIGHT_FOG, LAYER0_maxHEIGHT_FOG);
		float layer0 = min(min(layerCoverage, clamp(LAYER0_maxHEIGHT_FOG - pos.y,0,1)), 1.0 - clamp(LAYER0_minHEIGHT_FOG - pos.y,0,1));

		Topshape = max(pos.y - (LAYER0_maxHEIGHT_FOG - 75),0.0) / 200.0;
		Topshape += max(pos.y - (LAYER0_maxHEIGHT_FOG - 10),0.0) / 15.0;
		Baseshape = max(LAYER0_minHEIGHT_FOG + 12.5 - pos.y, 0.0) / 50.0;

		FinalCloudCoverage = max(layer0 - Topshape - Baseshape * (1.0-cloudRainStrength),0.0);
	}

	if(layer == 1){
		
		coverage = abs(CloudLarge-0.8) - CloudSmall;

		float layer1 = min(min(coverage + LAYER1_COVERAGE - 0.5,clamp(LAYER1_maxHEIGHT_FOG - pos.y,0,1)), 1.0 - clamp(LAYER1_minHEIGHT_FOG - pos.y,0,1));

		Topshape = max(pos.y - (LAYER1_maxHEIGHT_FOG - 75),0.0) / 200.0;
		Topshape += max(pos.y - (LAYER1_maxHEIGHT_FOG - 10), 0.0) / 15.0;
		Baseshape = max(LAYER1_minHEIGHT_FOG + 15.5 - pos.y, 0.0) / 50.0;

		FinalCloudCoverage = max(layer1 - Topshape*Topshape - Baseshape * (1.0-cloudRainStrength), 0.0);
	}


	if(layer == -1){
	
		#ifdef CloudLayer0 
			float layer0_coverage =  abs(CloudLarge*2.0 - 1.2)*0.5 - (1.0-CloudSmall);
			float layerCoverage = extendStormCoverage(layer0_coverage + LAYER0_COVERAGE, storm, CloudSmall, CloudLarge, pos,
					LAYER0_minHEIGHT_FOG, LAYER0_maxHEIGHT_FOG);
			float layer0 = min(min(layerCoverage, clamp(LAYER0_maxHEIGHT_FOG - pos.y,0,1)), 1.0 - clamp(LAYER0_minHEIGHT_FOG - pos.y,0,1));

			Topshape = max(pos.y - (LAYER0_maxHEIGHT_FOG - 75),0.0) / 200.0;
			Topshape += max(pos.y - (LAYER0_maxHEIGHT_FOG - 10),0.0) / 15.0;
			Baseshape = max(LAYER0_minHEIGHT_FOG + 12.5 - pos.y, 0.0) / 50.0;

			FinalCloudCoverage = max(layer0 - Topshape - Baseshape * (1.0-cloudRainStrength),0.0);
		#endif
		
		#ifdef CloudLayer1
			float layer1_coverage = abs(CloudLarge-0.8) - CloudSmall;
			float layer1 = min(min(layer1_coverage + LAYER1_COVERAGE - 0.5,clamp(LAYER1_maxHEIGHT_FOG - pos.y,0,1)), 1.0 - clamp(LAYER1_minHEIGHT_FOG - pos.y,0,1));

			Topshape = max(pos.y - (LAYER1_maxHEIGHT_FOG - 75), 0.0) / 200;
			Topshape += max(pos.y - (LAYER1_maxHEIGHT_FOG - 10 ), 0.0) / 50;
			Baseshape = max(LAYER1_minHEIGHT_FOG + 12.5 - pos.y, 0.0) / 50.0;

			FinalCloudCoverage += max(layer1 - Topshape*Topshape - Baseshape * (1.0-cloudRainStrength), 0.0);
		#endif
	}

	return min(FinalCloudCoverage, 1.0);
}

//Erode cloud with 3d Perlin-worley noise, actual cloud value
float cloudVol(int layer, in vec3 pos, in vec3 samplePos, in float cov, in int LoD, float minHeight, float maxHeight, float erosion){
	
	// float curvature = 1-exp(-25*pow(clamp(1.0 - length(pos - cameraPosition)/(32*80),0.0,1.0),2));
	// curvature = clamp(1.0 - length(pos - cameraPosition)/(32*128),0.0,1.0);

	float otherlayer = max(pos.y - (CloudLayer0_height+99.5), 0.0) > 0 ? 0.0 : 1.0;
	float upperPlane = otherlayer;

	float noise = 0.0 ;
	float totalWeights = 0.0;
	float pw =  log(fbmPower1);
	float pw2 = log(fbmPower2);

	samplePos.xz -= cloud_movement/4;

	samplePos.xz += pow( max(pos.y - (minHeight+20), 0.0) / 20.0,1.50) ;

	noise += (1.0-densityAtPos(samplePos * mix(100.0,200.0,upperPlane)) ) * sqrt(1.0-cov);

	if (LoD > 0){
		noise += abs( densityAtPos(samplePos * mix(450.0,600.0,upperPlane) ) - (1.0-clamp(((maxHeight - pos.y) / 100.0),0.0,1.0))) * 0.75 * (1.0-cov);
	}

	noise = noise*noise;
	float cloud = max(cov - noise * noise * erosion, 0.0);

	return cloud;
}

float GetCumulusDensity(int layer, in vec3 pos, in int LoD, float minHeight, float maxHeight, out vec2 cloudLight){
    cloudLight = vec2(1.0, 0.0);

	#ifdef AETHER_SHADER
		if (pos.y <= LAYER0_minHEIGHT || pos.y >= LAYER0_maxHEIGHT) return 0.0;
		pos.y = LAYER0_minHEIGHT + (pos.y - LAYER0_minHEIGHT) * aetherCloudHeightScale;
		maxHeight = LAYER0_minHEIGHT + 100.0;
	#endif
	vec3 samplePos = pos * vec3(1.0, 1.0 / 48.0, 1.0) / 4.0;
	
	bool lowDeck = layer == 0 || (layer == -1 && pos.y <= LAYER0_maxHEIGHT);
	vec3 weather = lowDeck && pos.y >= LAYER0_minHEIGHT && pos.y <= LAYER0_maxHEIGHT
			? cloudWeather(pos.xz) : vec3(0.0);
	float rain = smoothstep(0.025, 0.80, weather.y);
	// Build cloud cover in moderate rain before the downpour shading and density kick in.
	float stormCoverage = smoothstep(0.015, 0.48, weather.y);
	float coverageSP = cloudCov(layer, pos, samplePos, maxHeight, stormCoverage);

	if (coverageSP <= 0.001) return 0.0;
	float erosion = fbmAmount * mix(1.0, 0.86, rain);
	float density = LoD < 0 ? max(coverageSP - 0.27 * erosion, 0.0)
			: cloudVol(layer, pos, samplePos, coverageSP, LoD, minHeight, maxHeight, erosion);
    // Keep thin edges translucent. Storm color and density build up in the lower deck's billows.
    float body = smoothstep(0.045, 0.42, density);
    float downpour = smoothstep(0.48, 0.94, weather.y);
    float shade = smoothstep(0.012, mix(0.24, 0.14, downpour), density);
    float lightMultiplier = (1.0 - 0.24 * weather.z) * (1.0 - 0.80 * rain) * (1.0 - 0.45 * downpour);
    cloudLight = vec2(mix(1.0, lightMultiplier, shade), weather.y);
    float denseStorm = 0.22 * smoothstep(0.55, 0.98, rain);
    float weatherDensity = density * (1.0 + 0.30 * weather.x + (0.70 * rain + denseStorm) * body);
    if (!auramGlacioDimension) return weatherDensity;
    float snow = lowDeck ? weather.y : cloudWeather(pos.xz).y;
    return weatherDensity * glacioCloudDensity(snow);
}

float GetCumulusDensity(int layer, in vec3 pos, in int LoD, float minHeight, float maxHeight) {
    vec2 cloudLight;
    return GetCumulusDensity(layer, pos, LoD, minHeight, maxHeight, cloudLight);
}

float cloudShadowElevationWeight(vec3 lightDirection) {
	return smoothstep(0.08, 0.34, abs(lightDirection.y));
}

vec3 projectCloudShadow(vec3 position, vec3 lightDirection, float layerHeight) {
	// Limit horizontal travel at grazing angles while sampling the same height in the deck.
	float heightGap = max(layerHeight - position.y, 0.0);
	vec2 horizontalOffset = lightDirection.xz * (heightGap / max(abs(lightDirection.y), 0.28));
	return position + vec3(horizontalOffset.x, heightGap * sign(lightDirection.y), horizontalOffset.y);
}

// The two noise channels are consecutive 3D slices. Match their vertical
// spacing to the horizontal billow size so clouds also curl around the sides.
float planetCloudNoise(vec3 p) {
    return 2.0 * densityAtPos(p * vec3(1080.0, 18.0, 1080.0));
}

float planetCloudStripWeight(vec3 point) {
    vec3 up = cubeFieldDirection(vec3(0.0, 1.0, 0.0));
    float height = dot(point, up);
    vec3 across = abs(point - up * height);
    return smoothstep(0.0, 16.0, height - max(max(across.x, across.y), across.z));
}

// The next strip's weather arrives only when the camera crosses. Thin the deck to
// nothing at the fold and bring it back on the new face as the eased sky up settles,
// so the storm does not switch sides in one frame.
float planetCloudStripArrival() {
    vec3 up = cubeFieldDirection(vec3(0.0, 1.0, 0.0));
    vec3 camera = cloudCubeCamera();
    float height = dot(camera, up);
    vec3 across = abs(camera - up * height);
    float fold = smoothstep(0.0, 24.0, height - max(max(across.x, across.y), across.z));
    return min(fold, smoothstep(0.7071, 0.95, auramSkyUp.y));
}

// Project the rounded deck onto the 32-block rain shell. Only the camera's
// strip has a local weather texture, so taper its influence at the fold.
float planetCloudRain(int layer, vec3 point, vec3 normal) {
    #ifdef AURAM_LOCAL_WEATHER
        if (auramWeatherActive && !auramWeatherDry && layer == 0) {
            float weight = planetCloudStripWeight(point) * planetCloudStripArrival();
            if (weight > 0.0) {
                vec3 offset = point - normal + 32.0 * normalize(normal) - cloudCubeCamera();
                vec2 column = cameraPosition.xz + vec2(dot(offset, cubeFieldDirection(vec3(1, 0, 0))),
                                                       dot(offset, cubeFieldDirection(vec3(0, 0, 1))));
                return weight * min(cloudWeather(column).y, 1.0);
            }
        }
    #endif
    return 0.0;
}

float planetCloudDensity(int layer, vec3 point, float h, float localRain) {
    if (h <= 0.0 || h >= 1.0) return 0.0;
    float cover = layer == 0 ? mix(LAYER0_COVERAGE, Rain_coverage, localRain)
                : layer == 1 ? LAYER1_COVERAGE : LAYER2_COVERAGE;
    vec3 wind = vec3(cloud_movement, 0.0, cloud_movement);
    vec3 p = (point - wind) / (layer == 0 ? 46.0 : 78.0);
    float front = planetCloudNoise(p + vec3(5.4, 11.7, 2.9));
    float roll = planetCloudNoise(p.zxy * 3.1 + front * 0.65);
    float detail = planetCloudNoise(p.yzx * 8.0 + roll * 0.75);
    float shape = mix(front, roll, 0.36) + (detail - 0.5) * (0.38 * fbmAmount);
    // Increasing coverage in a downpour should still leave gaps between banks.
    float threshold = 0.79 - 0.23 * min(cover, 1.0) - 0.12 * max(cover - 1.0, 0.0);
    if (layer == 2) {
        float wisp = smoothstep(threshold - 0.14, threshold + 0.26, shape);
        return 0.30 * wisp * (4.0 * h * (1.0 - h));
    }
    float edge = abs(h - 0.48 + 0.18 * (roll - 0.5));
    float bank = smoothstep(threshold - 0.08, threshold + 0.30, shape - 1.25 * edge * edge);
    return bank * smoothstep(0.0, 0.19, h) * (1.0 - smoothstep(0.70, 1.0, h));
}

#ifndef CLOUDSHADOWSONLY
uniform sampler2D colortex4; //Skybox

//Mie phase function
float phaseg(float x, float g){
    float gg = g * g;
    return (gg * -0.25 + 0.25) * pow(-2.0 * (g * x) + (gg + 1.0), -1.5) / 3.14;
}

vec3 DoCloudLighting(
	float density,
	
	vec3 skyLightCol,
	float skyScatter,

	float sunShadows,
	vec3 sunScatter,
	vec3 sunMultiScatter,
	float distantfog
){
	float powder = 1.0 - exp(-10.0 * density);
	vec3 directLight = sunScatter * exp(-10.0 * sunShadows) + sunMultiScatter * exp(-3.0 * sunShadows) * powder;

	vec3 indirectLight = skyLightCol * mix(1.0,  2.0 * (1.0 - sqrt(min((skyScatter*skyScatter*skyScatter)*density, 1.0))) , pow(distantfog,1.0 - cloudRainStrength*0.5));
	
	// return directLight;
	// #ifndef TEST
	// return indirectLight;
	// #endif
	return directLight + indirectLight;
}

#ifdef AETHER_SHADER
	const float maxCloudTraceDistance = 3072.0;
#else
	const float maxCloudTraceDistance = 16384.0;
#endif

// Intersect the forward ray with the cloud layer before dividing it into steps.
vec2 cloudRayInterval(float origin, float rayY, float minHeight, float maxHeight, float traceDistance) {
	if (abs(rayY) < 1e-6) {
		return origin >= minHeight && origin <= maxHeight ? vec2(0.0, traceDistance) : vec2(0.0);
	}

	vec2 intersections = (vec2(minHeight, maxHeight) - origin) / rayY;
	return vec2(max(min(intersections.x, intersections.y), 0.0),
		min(max(intersections.x, intersections.y), traceDistance));
}

// Integral of the squared fade at the bottom of the deck, in units of its fade height.
float cloudBaseIntegral(float height) {
    float ramp = clamp(height, 0.0, 1.0);
    return ramp * ramp * ramp / 3.0 + max(height - 1.0, 0.0);
}

float cloudBaseFade(float start, float end) {
    float heightChange = end - start;
    if (abs(heightChange) < 0.005) {
        float ramp = clamp((start + end) * 0.5, 0.0, 1.0);
        return ramp * ramp;
    }
    return clamp((cloudBaseIntegral(end) - cloudBaseIntegral(start)) / heightChange, 0.0, 1.0);
}

vec4 renderLayer(
	int layer,
	vec3 cloudOrigin,
	vec3 rayDirection,
	float traceDistance,
	vec2 interval,
	vec2 dither,
	int quality,
	float minHeight,
	float maxHeight,
	vec3 dV_Sun,
	float cloudDensity,
	vec3 skyLightCol,
	vec3 sunScatter,
	vec3 sunMultiScatter,
	float distantfog,
	bool notVisible,
	out float layerDistance
){
	layerDistance = traceDistance;
	vec3 COLOR = vec3(0.0);
	float TOTAL_EXTINCTION = 1.0;
	if (notVisible || cloudDensity == 0.0) return vec4(COLOR, TOTAL_EXTINCTION);

	float projectedShadowWeight = cloudShadowElevationWeight(dV_Sun);

	float rayEnd = min(interval.y, traceDistance);
	float rayLength = rayEnd - interval.x;
	if (rayLength <= 0.0) return vec4(COLOR, TOTAL_EXTINCTION);

	int steps = layer == 2 ? 1 : quality;
	float mult = rayLength / float(steps);
	float firstSampleOffset = dither.y;
	#ifdef BLISS_STABLE_VIEW_CLOUDS
		// A large march step can jump across the entire cloud edge as the dither changes.
		// Use a stable sequence along long rays, fading it in as the sample spacing grows.
		float stableSamples = 0.92 * smoothstep(8.0, 40.0, mult);
		float spatialPhase = texelFetch2D(noisetex, ivec2(gl_FragCoord.xy) % 512, 0).a;
		firstSampleOffset = mix(dither.y, mix(0.5, spatialPhase, 0.35), stableSamples);
		dither.x = mix(dither.x, 0.5, stableSamples);
	#endif
	vec3 rayProgress = cloudOrigin + rayDirection * (interval.x + mult * firstSampleOffset);

	if (layer == 2) {
		float altostratus = GetAltostratusDensity(rayProgress);

		float AltoWithDensity = altostratus * cloudDensity;
		
		if(altostratus > 1e-5){
			float directLight = 0.0;
			for (int j = 0; j < 2; j++){
				
				// lower the step size as the sun gets higher in the sky
				vec3 shadowSamplePos_high = rayProgress + dV_Sun * (1.0 + j * dither.x) / (pow(abs(dV_Sun.y*0.5),3.0) * 0.995 + 0.005);

				// lower density as the sun gets higher in the sky to simulate.... multiscattering or something idk it looks better this way
				directLight += GetAltostratusDensity(shadowSamplePos_high) * cloudDensity * (1.0-abs(dV_Sun.y));
			}

			vec3 lighting = DoCloudLighting(AltoWithDensity, skyLightCol, 0.5, directLight, sunScatter, sunMultiScatter, distantfog);
			lighting = auramAtmosphericCloudLighting(lighting, rayProgress);

			// Fade the distant cloud into the sky before the ray limit can produce a hard edge.
			float fadeStart = mix(0.5, 0.0, cloudRainStrength) * maxCloudTraceDistance;
			float visibility = 1.0 - smoothstep(fadeStart, maxCloudTraceDistance, interval.x);
			float opacity = (1.0 - exp(-mult * AltoWithDensity)) * visibility;
			layerDistance = interval.x + mult * firstSampleOffset;
			return vec4(max(lighting * opacity, 0.0), 1.0 - opacity);
		}
		return vec4(COLOR, TOTAL_EXTINCTION);
	}

	// Keep grazing rays dense near the viewer, then grow the spacing into the distance.
	// Terrain clips the last segment of the nearby march without moving the earlier samples.
	float openLength = interval.y - interval.x;
	float deckGap = max(max(minHeight - cloudOrigin.y, cloudOrigin.y - maxHeight), 0.0);
	float nearDeck = 1.0 - smoothstep(32.0, 128.0, deckGap);
	float nearMarch = nearDeck * (1.0 - smoothstep(192.0, 896.0, interval.x))
                               * smoothstep(144.0, 640.0, openLength);
	float sampleRange = mix(rayLength, openLength, nearMarch);
	float growth = log2(1.0 + sampleRange / 8.0) * nearMarch;
	float stepRatio = exp2(growth / float(steps));
	float stepSize = growth > 0.002
			? sampleRange * (stepRatio - 1.0) / (exp2(growth) - 1.0)
			: sampleRange / float(steps);
	float boundary = interval.x + stepSize;
	rayProgress = cloudOrigin + rayDirection * mix(interval.x, min(boundary, rayEnd), firstSampleOffset);

	float skylightOcclusion = 1.0;
	#if defined CloudLayer1 && defined CloudLayer0
		if (layer == 0 && LAYER1_DENSITY > 0.0) {
			vec3 upperSample = rayProgress + vec3(0.0, 1.0, 0.0) * max((LAYER1_minHEIGHT + 70.0 * dither.x) - rayProgress.y, 0.0);
			float upperLayerOcclusion = GetCumulusDensity(1, upperSample, 0, LAYER1_minHEIGHT, LAYER1_maxHEIGHT);
			skylightOcclusion = mix(1.0, (1.0 - LAYER1_DENSITY)*0.8 + 0.2, (1.0 - exp2(-5.0 * (upperLayerOcclusion*upperLayerOcclusion))) * distantfog);
		}
	#endif

	float depthMoment = 0.0;
	float stepStart = interval.x;
	float inverseFadeHeight = 4.0 / (maxHeight - minHeight);
	float fadeStart = (cloudOrigin.y - minHeight + rayDirection.y * interval.x) * inverseFadeHeight;
	for (int i = 0; i < steps && stepStart < rayEnd; i++) {
		float stepEnd = i == steps - 1 ? rayEnd : min(rayEnd, boundary);
		float stepLength = stepEnd - stepStart;
		float sampleSequence = float(i) * 0.6180339887;
		float sampleOffset = fract(dither.y + sampleSequence);
		#ifdef BLISS_STABLE_VIEW_CLOUDS
			// Full blue-noise jitter near the camera breaks up visible sampling planes.
			// Retain the steadier sampling at the horizon, where distant clouds cover few pixels.
			float stableOffset = mix(fract(0.5 + sampleSequence), fract(spatialPhase + sampleSequence), 0.35);
			sampleOffset = mix(sampleOffset, stableOffset, stableSamples * (1.0 - nearMarch));
		#endif
		float sampleDistance = stepStart + stepLength * sampleOffset;
		rayProgress = cloudOrigin + rayDirection * sampleDistance;
		vec2 cloudLight;
		float cumulus = GetCumulusDensity(layer, rayProgress, 1, minHeight, maxHeight, cloudLight);
		float heightInLayer = (rayProgress.y - minHeight) / (maxHeight - minHeight);
		float fadeEnd = (cloudOrigin.y - minHeight + rayDirection.y * stepEnd) * inverseFadeHeight;
		float fadedDensity = cloudDensity * cloudBaseFade(fadeStart, fadeEnd);
		float CumulusWithDensity = cloudDensity * cumulus;

		
		if(CumulusWithDensity > 1e-5 ){ // make sure no work is done on pixels with no densities
			float muE =	cumulus * fadedDensity;

			float directLight = 0.0;
			for (int j=0; j < 3; j++){
				float shadowStep = 20.0 + j * (20.0 + dither.x * 20.0);
				#ifdef AETHER_SHADER
					shadowStep /= aetherCloudHeightScale;
				#endif
				vec3 shadowSamplePos = rayProgress + dV_Sun * shadowStep;
				directLight += GetCumulusDensity(layer, shadowSamplePos, 0, minHeight, maxHeight) * cloudDensity;
			}

			/// shadows cast from one layer to another
			/// large cumulus -> small cumulus
			#if defined CloudLayer1 && defined CloudLayer0
				if (layer == 0 && LAYER1_DENSITY > 0.0 && projectedShadowWeight > 0.0) {
					vec3 shadowPosition = projectCloudShadow(rayProgress, dV_Sun, LAYER1_minHEIGHT + 70.0 * dither.x);
					directLight += projectedShadowWeight * LAYER1_DENSITY * 2.0 * GetCumulusDensity(1, shadowPosition, 0, LAYER1_minHEIGHT, LAYER1_maxHEIGHT);
				}
			#endif
			// altostratus -> cumulus
			#ifdef CloudLayer2
				if (projectedShadowWeight > 0.0) {
					vec3 shadowPosition = projectCloudShadow(rayProgress, dV_Sun, LAYER2_HEIGHT);
					directLight += projectedShadowWeight * GetAltostratusDensity(shadowPosition) * CloudLayer2_density * (1.0 - abs(dV_Sun.y));
				}
			#endif

			float skyScatter = clamp(1.0 - heightInLayer, 0.0, 1.0);
			vec3 lighting = DoCloudLighting(CumulusWithDensity, skyLightCol * skylightOcclusion, skyScatter, directLight, sunScatter, sunMultiScatter, distantfog) * cloudLight.x;
			#if defined AURAM_LOCAL_WEATHER && defined VOLUMETRIC_CLOUDS && defined CloudLayer0
				if (layer == 0) {
					lighting += auramStormFlash(rayProgress, minHeight, maxHeight, cumulus, cloudLight.y);
				}
			#endif

			lighting = auramAtmosphericCloudLighting(lighting, rayProgress);
			float opticalDepth = stepLength * muE;
			float transmittance = exp(-opticalDepth);
			float stepOpacity = 1.0 - transmittance;
			float opacity = stepOpacity * TOTAL_EXTINCTION;
			COLOR += max(lighting * opacity, 0.0);
			// Center the opacity within the segment, weighted toward its near end when dense.
			float center = opticalDepth < 0.08 ? 0.5 - opticalDepth / 12.0
					: 1.0 / opticalDepth - transmittance / stepOpacity;
			depthMoment += mix(stepStart, stepEnd, center) * opacity;
			TOTAL_EXTINCTION *= transmittance;

			if (TOTAL_EXTINCTION < 1e-5) break;
		}
		stepStart = stepEnd;
		fadeStart = fadeEnd;
		stepSize *= stepRatio;
		boundary += stepSize;
	}

	if (TOTAL_EXTINCTION < 1.0) layerDistance = depthMoment / (1.0 - TOTAL_EXTINCTION);
	return vec4(COLOR, TOTAL_EXTINCTION);
}

vec4 renderFlatClouds(
	vec3 viewPos, vec3 cloudOrigin, vec3 worldSunDirection, float skySunY,
	float surfaceDistance,
	vec2 Dither,
	vec3 LightColor,
	vec3 SkyColor,
	out float cloudDistance
){
	cloudDistance = maxCloudTraceDistance;

	float total_extinction = 1.0;
	vec4 scattering = vec4(0.0);

	float heightRelativeToClouds = clamp(1.0 - max(cloudOrigin.y - LAYER0_minHEIGHT,0.0) / 100.0 ,0.0,1.0);

//////////////////////////////////////////
////// Raymarching stuff 
//////////////////////////////////////////


	#ifdef AETHER_SHADER
		// Keep the low cloud slab at its real world height even near the void.
		vec3 dV_view = viewPos;
	#else
		// Retain cloud curvature while keeping ray distances in world units.
		vec3 dV_view = normalize(viewPos + vec3(0.0, 0.025 * heightRelativeToClouds, 0.0));
	#endif
	float traceDistance = maxCloudTraceDistance;
	#ifdef CLOUDS_INTERSECT_TERRAIN
		if (surfaceDistance >= 0.0) traceDistance = min(traceDistance, surfaceDistance);
	#endif

	// Test the active slabs before evaluating shared scattering.
	float MinHeight = LAYER0_minHEIGHT;
	float MaxHeight = LAYER0_maxHEIGHT;

	float MinHeight1 = LAYER1_minHEIGHT;
	float MaxHeight1 = LAYER1_maxHEIGHT;

	float Height2 = LAYER2_HEIGHT;

	bool hitsCloud = false;
	#ifdef CloudLayer0
		vec2 interval0 = cloudRayInterval(cloudOrigin.y, dV_view.y, MinHeight, MaxHeight, maxCloudTraceDistance);
		hitsCloud = LAYER0_DENSITY != 0.0 && min(interval0.y, traceDistance) > interval0.x;
	#endif
	#ifdef CloudLayer1
		vec2 interval1 = cloudRayInterval(cloudOrigin.y, dV_view.y, MinHeight1, MaxHeight1, maxCloudTraceDistance);
		hitsCloud = hitsCloud || (LAYER1_DENSITY != 0.0 && min(interval1.y, traceDistance) > interval1.x);
	#endif
	#ifdef CloudLayer2
		// Altostratus contributes across its five-block slab.
		vec2 interval2 = cloudRayInterval(cloudOrigin.y, dV_view.y, Height2 - 2.5, Height2 + 2.5, maxCloudTraceDistance);
		hitsCloud = hitsCloud || (LAYER2_DENSITY != 0.0 && min(interval2.y, traceDistance) > interval2.x);
	#endif
	if (!hitsCloud) return vec4(0.0, 0.0, 0.0, 1.0);

	float viewQuality = float(maxIT_clouds) / sqrt(exp2(viewPos.y));
	#ifdef BLISS_STABLE_VIEW_CLOUDS
		// Near a deck the step count must be consistent across the horizon.
		float deckDistance = maxCloudTraceDistance;
		#ifdef CloudLayer0
			deckDistance = max(max(LAYER0_minHEIGHT - cloudOrigin.y, cloudOrigin.y - LAYER0_maxHEIGHT), 0.0);
		#endif
		#ifdef CloudLayer1
			float upperDistance = max(max(LAYER1_minHEIGHT - cloudOrigin.y, cloudOrigin.y - LAYER1_maxHEIGHT), 0.0);
			deckDistance = min(deckDistance, upperDistance);
		#endif
		viewQuality = mix(float(maxIT_clouds), viewQuality, smoothstep(32.0, 144.0, deckDistance));
	#endif
	int viewSteps = max(1, int(min(viewQuality, float(maxIT))));

//////////////////////////////////////////
////// lighting stuff 
//////////////////////////////////////////

	// sunVec always points toward the sun, regardless of the pass's WsunVec convention.

	vec3 dV_Sun = worldSunDirection * (sunElevation > 1e-5 ? 1.0 : -1.0);
	float SdotV = clamp(dot(dV_Sun, viewPos), -1.0, 1.0);

	float mieDay = phaseg(SdotV, 0.85) + phaseg(SdotV, 0.75);
	#if defined AETHER_SHADER || defined TWILIGHT_SHADER
		// Soften the forward-scattering peak when looking toward the light.
		mieDay /= 1.0 + 0.6 * mieDay;
	#endif
	float mieDayMulti = (phaseg(SdotV, 0.35) + phaseg(-SdotV, 0.35) * 0.5) ;

	vec3 directScattering = LightColor * mieDay * 3.14 ;
	vec3 directMultiScattering = LightColor * mieDayMulti * 3.14 * 2.0;

	// Fade out the ground-view horizon lighting as the camera enters the cloud.
	float horizonFadeStrength = heightRelativeToClouds;
	#ifdef CloudLayer0
		float heightAboveCloudBase = cloudOrigin.y - LAYER0_minHEIGHT;
		horizonFadeStrength = 1.0 - smoothstep(-8.0, 12.0, heightAboveCloudBase);
	#endif
	vec3 approxdistance = dV_view;
	#ifdef SKY_GROUND
		float distantfog = mix(1.0, max(1.0 - clamp(exp2(pow(abs(approxdistance.y),mix(1.5, 4.0, cloudRainStrength)) * -mix(100.0, 35.0, cloudRainStrength)),0.0,1.0),0.0), horizonFadeStrength);
	#else
		float distantfog = 1.0;
		float distantfog2 = mix(1.0, max(1.0 - clamp(exp(pow(abs(approxdistance.y),1.5) * -35.0),0.0,1.0),0.0), horizonFadeStrength);
	#endif
	
	// terrible fake rayleigh scattering
	vec3 rC = vec3(sky_coefficientRayleighR*1e-6, sky_coefficientRayleighG*1e-5, sky_coefficientRayleighB*1e-5)*3.0;
	#ifdef TWILIGHT_SHADER
		// Preserve the cool moonlight tint as clouds approach the horizon.
		rC = vec3(dot(rC, vec3(0.21, 0.72, 0.07)));
	#endif
	float atmosphere = exp(abs(approxdistance.y) * -5.0);
	vec3 scatter = distantfog * exp(-10000.0 * rC * atmosphere);

	directScattering *= scatter;
	directMultiScattering *= scatter;

	SkyColor *= mix(1.0* Sky_Brightness, 1.0-pow(1.0-clamp(skySunY,0.0,1.0),5.0) * 0.75 + 0.25, distantfog);

//////////////////////////////////////////
////// render Cloud layers and do blending orders
//////////////////////////////////////////


	// int above_Layer0 = int(clamp(cloudOrigin.y - MaxHeight,0.0,1.0));
	int below_Layer0 = int(clamp(MaxHeight - cloudOrigin.y,0.0,1.0));
	int above_Layer1 = int(clamp(MaxHeight1 - cloudOrigin.y,0.0,1.0));
	bool below_Layer1 = clamp(cloudOrigin.y - MinHeight1,0.0,1.0) < 1.0;
	bool below_Layer2 = clamp(cloudOrigin.y - Height2,0.0,1.0) < 1.0;
	// bool layer1_below_layer0 = MinHeight1 < MinHeight;
	
	bool altoNotVisible = false;
	

	#ifdef CloudLayer0
		float distance0;
		vec4 layer0 = renderLayer(0, cloudOrigin, dV_view, traceDistance, interval0, Dither, viewSteps, MinHeight, MaxHeight, dV_Sun, LAYER0_DENSITY, SkyColor, directScattering, directMultiScattering, distantfog, false, distance0);
		#ifdef AETHER_SHADER
			// Fade premultiplied cloud color and opacity together into the sky beyond the deck.
			float deckVisibility = 1.0 - smoothstep(512.0, maxCloudTraceDistance, interval0.x);
			layer0 = mix(vec4(0.0, 0.0, 0.0, 1.0), layer0, deckVisibility);
		#endif
		vec4 scattering0 = vec4(layer0.rgb, distance0 * (1.0 - layer0.a));
		total_extinction *= layer0.a;

		// stop overdraw.
		bool notVisible = layer0.a < 1e-5 && below_Layer1;
		altoNotVisible = notVisible;
	#else
		// stop overdraw.
		bool notVisible = false;
	#endif

	#ifdef CloudLayer1
		float distance1;
		vec4 layer1 = renderLayer(1, cloudOrigin, dV_view, traceDistance, interval1, Dither, viewSteps, MinHeight1, MaxHeight1, dV_Sun, LAYER1_DENSITY, SkyColor, directScattering, directMultiScattering, distantfog, notVisible, distance1);
		vec4 scattering1 = vec4(layer1.rgb, distance1 * (1.0 - layer1.a));
		total_extinction *= layer1.a;

		// stop overdraw.
		altoNotVisible = (layer1.a < 1e-5  || notVisible) && below_Layer1;	
	#endif

	#ifdef CloudLayer2
		float distance2;
		vec4 layer2 = renderLayer(2, cloudOrigin, dV_view, traceDistance, interval2, Dither, viewSteps, Height2, Height2, dV_Sun, LAYER2_DENSITY, SkyColor, directScattering * (1.0 + cloudRainStrength*3), directMultiScattering * (1.0 + cloudRainStrength*3), distantfog, altoNotVisible, distance2);
		vec4 scattering2 = vec4(layer2.rgb, distance2 * (1.0 - layer2.a));
		total_extinction *= layer2.a;
	#endif
	
	/// i know this looks confusing
	/// it is changing blending order based on the players position relative to the clouds.
	/// to keep it simple for myself, it all revolves around layer0, the lowest cloud layer.
	/// for layer1, swap between back to front and front to back blending if you are above or below layer0
	/// for layer2, swap between back to front and front to back blending if you are above or below layer1
	

	/// blend the altostratus clouds first, so it is BEHIND all the cumulus clouds, if the player postion is below the cumulus clouds.
	/// handle the case if one of the cloud layers is disabled.
	#if !defined CloudLayer1 && defined CloudLayer2
		if(below_Layer2) scattering = scattering * layer2.a + scattering2;
	#endif
	#if defined CloudLayer1 && defined CloudLayer2 
		if(below_Layer2) scattering1 = scattering2 * layer1.a + scattering1;
	#endif

	/// blend the cumulus clouds together. swap the blending order from (BACK TO FRONT -> FRONT TO BACK) depending on the player position relative to the lowest cloud layer.
	#if defined CloudLayer0 && defined CloudLayer1
		scattering = mix(scattering0, scattering1, float(below_Layer0));
		scattering = mix(scattering * layer1.a + scattering1, scattering * layer0.a + scattering0, float(below_Layer0));
	#endif

	/// handle the case of one of the cloud layers being disabled.
	#if defined CloudLayer0 && !defined CloudLayer1
		scattering = scattering * layer0.a + scattering0;
	#endif
	#if !defined CloudLayer0 && defined CloudLayer1
		scattering = scattering * layer1.a + scattering1;
	#endif

	/// blend the altostratus clouds last, so it is IN FRONT of all the cumulus clouds when the player position is above them.
	#ifdef CloudLayer2
		if(!below_Layer2) scattering = scattering * layer2.a + scattering2;
	#endif

	// The opacity-weighted distance places the accumulated cloud layer between foreground and background fog.
	if (total_extinction < 1.0) cloudDistance = scattering.a / (1.0 - total_extinction);

	#ifndef SKY_GROUND
		
		// return mix(fogcolor, vec4(scattering.rgb, total_extinction), clamp(distantfog2,0.0,1.0));
		return mix(vec4(vec3(0.0),1.0), vec4(scattering.rgb, total_extinction), clamp(distantfog2,0.0,1.0));
	#else
		return vec4(scattering.rgb, total_extinction);
	#endif
	
}

// Subtract the inner rounded box from the outer one. A ray grazing the
// limb has one uninterrupted span, while a ray through the deck has two.
void planetCloudSpans(vec3 origin, vec3 direction, float core, vec2 radii, float limit,
                      out vec2 front, out vec2 back) {
    front = back = vec2(0.0);
    vec2 outer, inner;
    if (!auramCloudShellInterval(origin, direction, core, radii.y, outer)) return;
    outer = vec2(max(outer.x, 0.0), min(outer.y, limit));
    if (outer.y <= outer.x) return;
    if (auramCloudShellInterval(origin, direction, core, radii.x, inner)) {
        front = vec2(outer.x, min(outer.y, inner.x));
        back = vec2(max(outer.x, inner.y), outer.y);
    } else {
        front = outer;
    }
}

vec4 renderClouds(vec3 viewDirection, float surfaceDistance, vec2 dither,
                  vec3 light, vec3 sky, out float cloudDistance) {
    cloudDistance = maxCloudTraceDistance;
	#ifdef AURAM_WATER_REPLACES_AIR
		if (auramTentInterior || isEyeInWater == 1) return vec4(0.0, 0.0, 0.0, 1.0);
	#else
		if (auramTentInterior) return vec4(0.0, 0.0, 0.0, 1.0);
	#endif
	#ifndef VOLUMETRIC_CLOUDS
		return vec4(0.0,0.0,0.0,1.0);
	#endif

    vec3 view = mat3(gbufferModelViewInverse) * viewDirection;
    vec3 sun = mat3(gbufferModelViewInverse) * sunVec;
    if (auramCubeViewFace == 0)
        return renderFlatClouds(view, cameraPosition, sun, WsunVec.y, surfaceDistance, dither, light, sky, cloudDistance);

    vec3 origin = cloudCubeCamera();
    vec3 direction = normalize(cubeFieldDirection(view));
    vec3 toLight = cubeFieldDirection(sun) * (sunElevation > 1e-5 ? 1.0 : -1.0);
    float centerHeight = auramCloudCenterHeight(cameraPosition.y, origin);
    float core = auramCloudCore(centerHeight);
    float limit = surfaceDistance < 0.0 ? maxCloudTraceDistance : min(maxCloudTraceDistance, surfaceDistance);
    vec3 density = vec3(0.0);
    #ifdef CloudLayer0
        density.x = LAYER0_DENSITY;
    #endif
    #ifdef CloudLayer1
        density.y = LAYER1_DENSITY;
    #endif
    #ifdef CloudLayer2
        density.z = LAYER2_DENSITY;
    #endif
    bvec3 enabled = greaterThan(density, vec3(0.0));
    #if defined CloudLayer0 && defined AURAM_LOCAL_WEATHER
        // A storm can fill the low deck even on days with zero fair-weather density.
        enabled.x = enabled.x || (auramWeatherActive && !auramWeatherDry);
    #endif
    vec3 bases = vec3(LAYER0_minHEIGHT, LAYER1_minHEIGHT, LAYER2_HEIGHT - 2.5);
    vec3 tops = vec3(LAYER0_maxHEIGHT, LAYER1_maxHEIGHT, LAYER2_HEIGHT + 2.5);
    vec2 spans[6];
    vec2 radii[3];
    for (int layer = 0; layer < 3; ++layer) {
        radii[layer] = vec2(auramCloudPhysicalHeight(bases[layer]), auramCloudPhysicalHeight(tops[layer])) - centerHeight;
        if (enabled[layer])
            planetCloudSpans(origin, direction, core, radii[layer], limit, spans[2-layer], spans[3+layer]);
    }

    float mu = clamp(dot(toLight, direction), -1.0, 1.0);
    vec3 direct = light * (phaseg(mu, 0.85) + phaseg(mu, 0.75)) * 3.14;
    vec3 multiple = light * (phaseg(mu, 0.35) + 0.5 * phaseg(-mu, 0.35)) * 6.28;
    vec4 result = vec4(0.0, 0.0, 0.0, 1.0);
    float moment = 0.0;
    // The shells are nested. Visit high to low on entry, low to high on exit.
    for (int i = 0; i < 6 && result.a > 0.001; ++i) {
        int layer = i < 3 ? 2-i : i-3;
        if (!enabled[layer]) continue;
        vec2 span = spans[i];
        if (span.y <= span.x) continue;
        float bottom = radii[layer].x - core;
        float thickness = radii[layer].y - radii[layer].x;
        int steps = layer == 2 ? 1 : min(maxIT, maxIT_clouds);
        float stride = (span.y - span.x) / float(steps);
        for (int j = 0; j < steps && result.a > 0.001; ++j) {
            float t = span.x + (float(j) + fract(dither.y + float(j) * 0.61803399)) * stride;
            vec3 point = origin + direction * t;
            vec3 normal = auramCloudNormalVector(point, core);
            float h = (length(normal) - bottom) / thickness;
            float localRain = planetCloudRain(layer, point, normal);
            float extinction = mix(density[layer], lowCloudDensityScale, localRain);
            float body = planetCloudDensity(layer, point, h, localRain) * extinction;
            if (body <= 1e-5) continue;
            float shadow = 0.0;
            for (int k = 0; k < 3; ++k) {
                vec3 samplePoint = point + toLight * ((float(k) + 0.5 + dither.x) * thickness * 0.36);
                float sampleHeight = (length(auramCloudNormalVector(samplePoint, core)) - bottom) / thickness;
                shadow += planetCloudDensity(layer, samplePoint, sampleHeight, localRain) * extinction;
            }
            float daylight = smoothstep(-0.32, 0.22, dot(normalize(normal), toLight));
            vec3 lighting = DoCloudLighting(body, sky, 1.0 - h, shadow, direct * daylight, multiple * daylight, 1.0);
            lighting *= 1.0 - 0.52 * max(cloudRainStrength, localRain) * smoothstep(0.0, 0.65, body);
            #ifdef AURAM_FLUX_BACKEND
                // The weather texture belongs to the current storage strip. Fade
                // its glow at the fold before a ray reaches the opposite face.
                if (auramFluxActive || auramRadiationActive) {
                    float weight = planetCloudStripWeight(point);
                    lighting += weight * auramAtmosphericCloudLighting(vec3(0.0), cameraPosition + view * t);
                }
            #endif
            float opacity = result.a * (1.0 - exp(-stride * body * 0.23));
            moment += t * opacity;
            result.rgb += max(lighting, 0.0) * opacity;
            result.a -= opacity;
        }
    }
    if (result.a < 1.0) cloudDistance = moment / (1.0 - result.a);
    return result;
}

#endif

#ifdef CLOUDS_SHADOWS
// The cloud sample height defines a rounded shell. A ray outside can hit both its near and far sides.
float cubeShadowLayer(int layer, vec3 origin, vec3 light, float centerHeight, float height) {
    float radius = auramCloudPhysicalHeight(height) - centerHeight;
    vec2 span;
    float core = auramCloudCore(centerHeight);
    if (!auramCloudShellInterval(origin, light, core, radius, span)) return 0.0;
    float density = 0.0;
    for (int i = 0; i < 2; ++i) {
        float t = span[i];
        if (t < 0.0 || (i == 1 && t == span.x)) continue;
        vec3 hit = origin + t * light;
        vec3 normal = auramCloudNormalVector(hit, core);
        float elevation = abs(dot(normalize(normal), light));
        float h = layer == 0 ? (height - LAYER0_minHEIGHT) / (LAYER0_maxHEIGHT - LAYER0_minHEIGHT)
                : layer == 1 ? (height - LAYER1_minHEIGHT) / (LAYER1_maxHEIGHT - LAYER1_minHEIGHT) : 0.5;
        float localRain = planetCloudRain(layer, hit, normal);
        float sampleDensity = planetCloudDensity(layer, hit, h, localRain);
        if (layer == 0) sampleDensity *= mix(LAYER0_DENSITY, lowCloudDensityScale, localRain);
        if (layer == 2) sampleDensity *= 1.0 - elevation;
        density += sampleDensity * sqrt(smoothstep(0.08, 0.34, elevation));
    }
    return density;
}

float cubeCloudShadowDensity(vec3 relativePos, vec3 light, float midOffset, float highDensity) {
    vec3 camera = cloudCubeCamera();
    float centerHeight = auramCloudCenterHeight(cameraPosition.y, camera);
    vec3 origin = camera + cubeFieldDirection(relativePos);
    vec3 direction = cubeFieldDirection(light);
    if (dot(direction, direction) < 1e-8) return 0.0;
    float density = 0.0;
    #ifdef CloudLayer0
        density += cubeShadowLayer(0, origin, direction, centerHeight, LAYER0_minHEIGHT + 30.0);
    #endif
    #ifdef CloudLayer1
        if (LAYER1_DENSITY > 0.0)
            density += LAYER1_DENSITY * cubeShadowLayer(1, origin, direction, centerHeight, LAYER1_minHEIGHT + midOffset);
    #endif
    #ifdef CloudLayer2
        density += highDensity * cubeShadowLayer(2, origin, direction, centerHeight, LAYER2_HEIGHT);
    #endif
    return clamp(density, 0.0, 1.0);
}

#ifdef CloudLayer0
float getLowCloudShadowDensity(vec3 worldPos, vec3 lightDirection) {
	#ifdef AETHER_SHADER
		if (lightDirection.y <= 0.0 || worldPos.y >= LAYER0_maxHEIGHT) return 0.0;
		float layerHeight = mix(LAYER0_minHEIGHT, LAYER0_maxHEIGHT, 0.3);
	#else
		float layerHeight = LAYER0_minHEIGHT + 30.0;
	#endif
	vec3 samplePos = projectCloudShadow(worldPos, lightDirection, layerHeight);
	return GetCumulusDensity(0, samplePos, 0, LAYER0_minHEIGHT, LAYER0_maxHEIGHT) * LAYER0_DENSITY;
}
#endif

float projectedCloudShadowDensity(vec3 worldPos, vec3 lightDirection, float midLayerOffset, float highLayerDensity) {
	float shadow = 0.0;
	#ifdef CloudLayer0
		shadow += getLowCloudShadowDensity(worldPos, lightDirection);
	#endif
	#ifdef CloudLayer1
		if (LAYER1_DENSITY > 0.0) {
			vec3 samplePos = projectCloudShadow(worldPos, lightDirection, CloudLayer1_height + midLayerOffset);
			shadow += GetCumulusDensity(1, samplePos, 0, CloudLayer1_height, CloudLayer1_height + 100.0) * LAYER1_DENSITY;
		}
	#endif
	#ifdef CloudLayer2
		vec3 samplePos = projectCloudShadow(worldPos, lightDirection, CloudLayer2_height);
		shadow += GetAltostratusDensity(samplePos) * highLayerDensity * (1.0 - abs(lightDirection.y));
	#endif
	return clamp(shadow, 0.0, 1.0);
}
#endif

float GetCloudShadow(vec3 feetPlayerPos) {
	#ifdef CLOUDS_SHADOWS
		if (auramCubeViewFace != 0 && !auramTentInterior) {
            float density = cubeCloudShadowDensity(feetPlayerPos, WsunVec, 50.0, CloudLayer2_density);
            return mix(1.0, exp2(-100.0 * density * density), CLOUD_SHADOW_STRENGTH);
        }
        float weight = cloudShadowElevationWeight(WsunVec);
		if (!auramTentInterior && weight > 0.0) {
			float density = projectedCloudShadowDensity(feetPlayerPos + cameraPosition, WsunVec, 50.0, CloudLayer2_density);
			return mix(1.0, exp2(-100.0 * density * density), CLOUD_SHADOW_STRENGTH * weight);
		}
	#endif
	return 1.0;
}

float GetCloudShadow_VLFOG(vec3 worldPos, vec3 lightDirection) {
	#ifdef CLOUDS_SHADOWS
		if (auramCubeViewFace != 0 && !auramTentInterior) {
            float density = cubeCloudShadowDensity(worldPos - cameraPosition, lightDirection, 30.0, LAYER2_DENSITY);
            return mix(1.0, exp(-100.0 * density * density), CLOUD_SHADOW_STRENGTH);
        }
        float weight = cloudShadowElevationWeight(lightDirection);
		if (!auramTentInterior && weight > 0.0) {
			float density = projectedCloudShadowDensity(worldPos, lightDirection, 30.0, LAYER2_DENSITY);
			return mix(1.0, exp(-100.0 * density * density), CLOUD_SHADOW_STRENGTH * weight);
		}
	#endif
	return 1.0;
}
