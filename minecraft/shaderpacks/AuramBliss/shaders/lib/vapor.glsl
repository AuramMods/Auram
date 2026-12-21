#include "/lib/vapor_bounds.glsl"
#include "/lib/auram_cube_field.glsl"
#include "/lib/auram_visibility.glsl"

#ifdef VOLUMETRIC_VAPOR
#ifdef AURAM_VAPOR_BACKEND
#define AURAM_RENDER_VAPOR
#include "/lib/thaumaturge_flux_light.glsl"

uniform sampler3D auramVaporVolume;
uniform float auramVaporBlend;
uniform vec3 auramVaporOrigin;
uniform vec3 auramVaporMinimum;
uniform vec3 auramVaporMaximum;
uniform ivec3 cameraPositionInt;
uniform vec3 cameraPositionFract;
#include "/lib/vapor_noise.glsl"
#include "/lib/auram_ship_fields.glsl"
#ifdef VAPOR_BEHIND_TRANSLUCENT
float vaporTranslucentStart = 0.0;
#elif defined EXCLUDE_WRITE_TO_LUT
float vaporOpaqueDistance = -2.0;
#endif

// Keep the finest world grid near the eye. More detail extends that grid
// farther before the ray moves to wider cells.
const float vaporGridBandWidth = max(8.0, VAPOR_SAMPLE_SPACING * float(VAPOR_MAX_SAMPLES));

struct VaporRay {
    vec2 visible;
};

VaporRay vaporRayInterval(vec3 origin, vec3 direction, float surfaceDistance) {
    if (!vaporActive()) return VaporRay(vec2(0.0));
    // Configured range is an axis-aligned radius. The backend may be older and provide less data.
    #ifdef AURAM_VAPOR_RADIUS
        const vec3 halfExtent = vec3(float(min(VAPOR_RENDER_RANGE, AURAM_VAPOR_RADIUS)));
    #else
        const vec3 halfExtent = vec3(float(VAPOR_RENDER_RANGE));
    #endif
    vec3 viewOrigin = origin, viewDirection = direction;
    origin = cubeFieldDirection(origin);
    direction = cubeFieldDirection(direction);
    vec3 center = cubeFieldDirection(vaporCenter());
    float rayEnd = length(abs(origin - center) + halfExtent);
    vec2 cube = vaporBoundsInterval(origin, direction, center - halfExtent, center + halfExtent, rayEnd);
    if (cube.y <= cube.x) return VaporRay(vec2(0.0));
    vec2 interval = auramVaporActive
        ? vaporBoundsInterval(origin, direction, auramVaporMinimum, auramVaporMaximum, cube.y) : vec2(0.0);
    #ifdef AURAM_SHIP_FIELDS
        // Ship vapor moves with its ship. Its interval joins the world's, so one march covers both.
        vec2 ships = auramShipVaporInterval(viewOrigin, viewDirection, cube.y);
        if (ships.y > ships.x) {
            interval = interval.y > interval.x ? vec2(min(interval.x, ships.x), max(interval.y, ships.y)) : ships;
        }
    #endif
    if (interval.y <= interval.x) return VaporRay(vec2(0.0));
    float first = max(interval.x, cube.x);
    float last = interval.y;
    #ifdef VAPOR_BEHIND_TRANSLUCENT
        first = max(first, vaporTranslucentStart);
    #elif defined EXCLUDE_WRITE_TO_LUT
        if (vaporOpaqueDistance >= -1.0) surfaceDistance = vaporOpaqueDistance;
    #endif
    if (surfaceDistance >= 0.0) last = min(last, surfaceDistance);
    return VaporRay(last > first ? vec2(first, last) : vec2(0.0));
}

struct VaporGrid {
    float width;
    float end;
    float cellStart;
    vec3 nextPlanes;
    vec3 planeSpacing;
};

VaporGrid vaporWorldGrid(ivec3 worldOrigin, vec3 localOrigin, vec3 direction,
                        float first, float bandStart, float bandWidth) {
    vec3 frequency;
    float gridScale = bandWidth / vaporGridBandWidth;
    // Keep thin distant plumes sampleable after the adaptive bands widen.
    float planeSpacing = min(2.0 * VAPOR_SAMPLE_SPACING * gridScale, max(2.0, 2.0 * VAPOR_SAMPLE_SPACING));
    vec3 gridOrigin = fract(vaporWorldPhase(worldOrigin, vec3(1.0 / planeSpacing), frequency));
    vec3 raySign = mix(vec3(-1.0), vec3(1.0), greaterThanEqual(direction, vec3(0.0)));
    vec3 entry = localOrigin + direction * first;
    vec3 phase = fract(raySign * (gridOrigin + entry * frequency));
    vec3 speed = abs(direction) * frequency;
    bvec3 crosses = greaterThan(speed, vec3(1e-6));
    vec3 spacing = 1.0 / max(speed, vec3(1e-6));
    vec3 next = mix(vec3(1e6), first + (1.0 - phase) * spacing, crosses);
    vec3 previous = mix(vec3(-1e6), first - phase * spacing, crosses);
    float cellStart = max(bandStart, max(previous.x, max(previous.y, previous.z)));
    return VaporGrid(bandWidth, bandStart + bandWidth, cellStart, next, spacing);
}

float vaporDensity(vec3 position, vec3 local, vec3 bendPosition, vec3 detailPosition, out float fluxFraction) {
    fluxFraction = 0.0;
    float density = 0.0;
    float fluxDensity = 0.0;
    ivec3 size = textureSize(auramVaporVolume, 0);
    // Ship intervals can carry the ray outside the world volume.
    if (auramVaporActive && all(greaterThanEqual(local, vec3(0.0))) && all(lessThan(local, vec3(size)))) {
        ivec3 cell = ivec3(floor(local));
        // Full collision cells mask the trilinear filter at glass and walls.
        if (texelFetch(auramVaporVolume, cell, 0).b >= 0.5) {
            vec4 sampleData = textureLod(auramVaporVolume, local / vec3(size), 0.0);
            density = mix(sampleData.r, sampleData.g, auramVaporBlend);
            fluxDensity = density * min(1.0, sampleData.a / max(sampleData.g, 0.001));
        }
    }
    #ifdef AURAM_SHIP_FIELDS
        if (auramShipVaporActive) {
            vec3 shipPosition;
            float shipDensity = auramShipVaporDensity(position, fluxDensity, shipPosition);
            if (shipDensity > density) {
                shipPosition.y -= frameTimeCounter * 0.8;
                bendPosition = shipPosition * vaporBendScale;
                detailPosition = shipPosition * vaporDetailScale;
            }
            density += shipDensity;
        }
    #endif
    if (density > 0.001 && auramInJet(position)) density = min(density, fluxDensity);
    if (density <= 0.001) return 0.0;
    #ifdef AURAM_FLUX_VAPOR_BACKEND
        fluxFraction = min(1.0, fluxDensity / max(density, 0.001));
    #endif
    float bend = vaporDetailNoise(bendPosition) - 0.5;
    float detail = vaporDetailNoise(detailPosition + bend * vec3(2.4, 0.75, -2.0));
    float wisps = smoothstep(0.27, 0.75, detail);
    float edge = 1.0 - smoothstep(0.1, 0.5, density);
    return density * mix(1.0, mix(0.22, 1.45, wisps), edge);
}

#if (defined LPV_VL_FOG_ILLUMINATION && defined IS_LPV_ENABLED && defined EXCLUDE_WRITE_TO_LUT) || defined VAPOR_TRANSLUCENT_LPV
    #include "/lib/auram_ship_light.glsl"
#endif

struct VaporScattering {
    vec3 ambient;
    vec3 blockLight;
    float transmission;
};

VaporScattering traceVapor(vec3 origin, vec3 direction, VaporRay ray, float start, float stop, vec3 ambient, inout float rayTransmission) {
    vec2 interval = ray.visible;
    float first = max(start, interval.x);
    float last = min(stop, interval.y);
    if (last <= first) return VaporScattering(vec3(0.0), vec3(0.0), 1.0);

    #if VAPOR_MAX_OPACITY < 100
        float minimumTransmission = (1.0 - VAPOR_MAX_OPACITY / 100.0) / max(rayTransmission, 1e-6);
        if (minimumTransmission >= 1.0) return VaporScattering(vec3(0.0), vec3(0.0), 1.0);
    #endif
    // AuramCore publishes an integer world voxel origin relative to the camera.
    vec3 viewOrigin = origin, viewDirection = direction;
    origin = cubeFieldDirection(origin);
    direction = cubeFieldDirection(direction);
    ivec3 worldOrigin = auramCubeViewFace == 0 ? cameraPositionInt + ivec3(round(cameraPositionFract + auramVaporOrigin))
        : auramCubeCameraCell + ivec3(round(auramCubeCameraFraction + auramVaporOrigin));
    vec3 localOrigin = origin - auramVaporOrigin;
    float bandWidth = vaporGridBandWidth * exp2(floor(log2(1.0 + first / vaporGridBandWidth)));
    VaporGrid grid = vaporWorldGrid(worldOrigin, localOrigin, direction, first, bandWidth - vaporGridBandWidth, bandWidth);
    vec3 bendFrequency, detailFrequency;
    vec3 bendOrigin = vaporWorldPhase(worldOrigin, vaporBendScale, bendFrequency);
    vec3 detailOrigin = vaporWorldPhase(worldOrigin, vaporDetailScale, detailFrequency);
    bendOrigin.y -= frameTimeCounter * 0.8 * bendFrequency.y;
    detailOrigin.y -= frameTimeCounter * 0.8 * detailFrequency.y;
    float transmission = 1.0;
    vec3 scattering = vec3(0.0);
    float fluxGlow = 0.0;
    #if (defined LPV_VL_FOG_ILLUMINATION && defined IS_LPV_ENABLED && defined EXCLUDE_WRITE_TO_LUT) || defined VAPOR_TRANSLUCENT_LPV
        float blockLightScale = (LPV_VL_FOG_ILLUMINATION_BRIGHTNESS / 100.0) * VAPOR_LIGHT_BRIGHTNESS;
        #ifdef OVERWORLD_SHADER
            float night = smoothstep(0.0, 0.05, -sunElevation);
            blockLightScale *= mix(1.0, VAPOR_NIGHT_LIGHT, night);
            // Skylight also identifies dark interiors during the day.
            float skyExposure = smoothstep(64.0, 192.0, float(eyeBrightnessSmooth.y));
            float vaporDarkness = max(night, 1.0 - skyExposure);
        #else
            const float vaporDarkness = 1.0;
        #endif
    #endif
    while (grid.cellStart < last) {
        float cellStart = grid.cellStart;
        float cellEnd = min(grid.end, min(grid.nextPlanes.x, min(grid.nextPlanes.y, grid.nextPlanes.z)));
        if (cellEnd == grid.end && cellEnd < last) {
            grid = vaporWorldGrid(worldOrigin, localOrigin, direction, cellEnd, cellEnd, grid.width * 2.0);
        } else {
            // Advance all tied planes so edges and corners cannot stall the ray.
            grid.nextPlanes += mix(vec3(0.0), grid.planeSpacing, lessThanEqual(grid.nextPlanes, vec3(cellEnd)));
            grid.cellStart = cellEnd;
        }
        float cellNear = max(interval.x, cellStart);
        float cellFar = min(interval.y, cellEnd);
        float cellLength = cellFar - cellNear;
        if (cellLength <= 0.0) continue;

        // Integrate long chords at two Gauss points. A midpoint can miss
        // curved lighting gradients when looking along the face of a cell.
        // Use the same points when a fog step splits a cell.
        int samples = cellLength > 0.25 ? 2 : 1;
        float midpoint = 0.5 * (cellNear + cellFar);
        for (int i = 0; i < samples; i++) {
            float sampleNear = samples == 1 || i == 0 ? cellNear : midpoint;
            float sampleFar = samples == 1 || i == 1 ? cellFar : midpoint;
            float sampleLength = min(last, sampleFar) - max(first, sampleNear);
            if (sampleLength <= 0.0) continue;
            float sampleDistance = samples == 1 ? midpoint
                : midpoint + (i == 0 ? -0.28867513 : 0.28867513) * cellLength;
            vec3 position = viewOrigin + viewDirection * sampleDistance;
            vec3 local = localOrigin + direction * sampleDistance;
            float fluxFraction;
            float density = vaporDensity(position, local, bendOrigin + local * bendFrequency,
                detailOrigin + local * detailFrequency, fluxFraction);
            if (density <= 0.001) continue;
            float segmentTransmission = exp(-VAPOR_EXTINCTION * density * sampleLength);
            #if VAPOR_MAX_OPACITY < 100
                // Spend the remaining opacity budget before accumulating this sample's light.
                segmentTransmission = max(segmentTransmission, minimumTransmission / transmission);
            #endif
            #if (defined LPV_VL_FOG_ILLUMINATION && defined IS_LPV_ENABLED && defined EXCLUDE_WRITE_TO_LUT) || defined VAPOR_TRANSLUCENT_LPV
                vec3 lpv = GetLpvPosition(position);
                vec3 mediaLight = vec3(0.0);
                bool lit = false;
                if (all(greaterThanEqual(lpv, vec3(0.5))) && all(lessThan(lpv, LpvSize3 - 0.5))) {
                    mediaLight = GetLpvBlockLight(SampleLpvLinear(lpv));
                    lit = true;
                }
                #if defined AURAM_SHIP_FIELDS && defined IS_LPV_ENABLED
                    if (auramShipCount > 0) {
                        vec3 shipLight = auramShipMediaLight(position);
                        mediaLight = max(mediaLight, shipLight);
                        lit = lit || any(greaterThan(shipLight, vec3(0.0)));
                    }
                #endif
                if (lit) {
                    vec3 light = mediaLight * blockLightScale;
                    #if VAPOR_LIGHT_LIMIT > 0
                        float peak = max(max(light.r, light.g), light.b);
                        light *= min(1.0, float(VAPOR_LIGHT_LIMIT) / max(peak, 1e-6));
                    #endif
                    #if VAPOR_LIGHT_SATURATION != 100
                        float neutral = dot(light, vec3(0.2126, 0.7152, 0.0722));
                        light = max(mix(vec3(neutral), light, VAPOR_LIGHT_SATURATION / 100.0), vec3(0.0));
                    #endif
                    scattering += light * ((1.0 - segmentTransmission) * transmission);
                }
            #endif
            fluxGlow += fluxFraction * (1.0 - segmentTransmission) * transmission;
            transmission *= segmentTransmission;
            if (transmission < 0.002) break;
            #if VAPOR_MAX_OPACITY < 100
                if (transmission <= minimumTransmission) break;
            #endif
        }
        if (transmission < 0.002) break;
        #if VAPOR_MAX_OPACITY < 100
            if (transmission <= minimumTransmission) break;
        #endif
    }
    #if VAPOR_MAX_OPACITY < 100
        rayTransmission *= transmission;
    #endif
    vec3 ambientScattering = ambient * (1.0 - transmission);
    #if (defined LPV_VL_FOG_ILLUMINATION && defined IS_LPV_ENABLED && defined EXCLUDE_WRITE_TO_LUT) || defined VAPOR_TRANSLUCENT_LPV
        // Let nearby colored lights dominate the smoke without boosting the neutral part of the light.
        float neutral = min(min(scattering.r, scattering.g), scattering.b);
        vec3 extraColor = VAPOR_LIGHT_CHROMA * (scattering - neutral);
        float colorStrength = max(max(extraColor.r, extraColor.g), extraColor.b);
        float ambientStrength = max(max(ambientScattering.r, ambientScattering.g), ambientScattering.b);
        ambientScattering *= 1.0 - VAPOR_AMBIENT_SUPPRESSION * colorStrength / max(ambientStrength + colorStrength, 1e-6);
        scattering = (scattering + extraColor) * mix(1.0, VAPOR_DARK_GLOW, vaporDarkness);
    #endif
    return VaporScattering(ambientScattering, scattering + thaumaturgeFluxLight * (0.16 * fluxGlow), transmission);
}
#endif
#endif
