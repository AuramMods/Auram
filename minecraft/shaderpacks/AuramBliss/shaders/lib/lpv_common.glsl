#include "/lib/auram_cube_field.glsl"
// How far light propagates (block, sky)
const vec2 LpvBlockSkyRange = vec2(15.0, 24.0);

const uint LpvSize = uint(exp2(LPV_SIZE));
const uvec3 LpvSize3 = uvec3(LpvSize);

#ifdef BLISS_RASTER_LPV
// Blocks the camera has moved since the volume was flooded around it.
uniform ivec3 auramLightShift;
#else
const ivec3 auramLightShift = ivec3(0);
#endif

vec3 lpvCameraBlock() {
	return vec3(ivec3(LpvSize3/2u) + auramLightShift);
}

vec3 GetLpvPosition(const in vec3 playerPos) {
	return fieldRelativePosition(playerPos, cameraPosition) + lpvCameraBlock();
}
