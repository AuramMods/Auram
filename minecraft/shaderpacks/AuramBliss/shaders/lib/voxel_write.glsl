#include "/lib/auram_cube_field.glsl"
#ifdef BLISS_RASTER_LPV
    ivec4 auram_photon_voxel = ivec4(0);
    #include "/lib/lpv_unpack.glsl"
#endif

ivec3 GetVoxelIndex(const in vec3 playerPos) {
	return ivec3(floor(fieldRelativePosition(playerPos, cameraPosition)) + VoxelSize3/2u);
}

void SetVoxelBlock(const in vec3 playerPos, const in uint blockId) {
	ivec3 voxelPos = GetVoxelIndex(playerPos);
	if (clamp(voxelPos, ivec3(0), ivec3(VoxelSize-1u)) != voxelPos) return;

    #ifdef BLISS_RASTER_LPV
        auram_photon_voxel = ivec4(voxelPos, int(blockId));
    #else
        imageStore(imgVoxelMask, voxelPos, uvec4(blockId));
    #endif
}

void PopulateShadowVoxel(const in vec3 playerPos) {
	uint voxelId = 0u;
	vec3 originPos = playerPos;

	if (
		renderStage == MC_RENDER_STAGE_TERRAIN_SOLID || renderStage == MC_RENDER_STAGE_TERRAIN_TRANSLUCENT ||
		renderStage == MC_RENDER_STAGE_TERRAIN_CUTOUT || renderStage == MC_RENDER_STAGE_TERRAIN_CUTOUT_MIPPED
	) {
		voxelId = uint(max(mc_Entity.x, 0.0) + 0.5);

		#ifdef IRIS_FEATURE_BLOCK_EMISSION_ATTRIBUTE
			if (voxelId == 0u && at_midBlock.w > 0) voxelId = uint(BLOCK_LIGHT_1 + at_midBlock.w - 1);
		#endif

		// Unmapped cutout and translucent terrain should not fill an opaque lighting voxel.
		if (voxelId == 0u) {
			voxelId = renderStage == MC_RENDER_STAGE_TERRAIN_SOLID ? BLOCK_LPV_SOLID : BLOCK_LPV_IGNORE;
		}

		vec3 toCenter = at_midBlock.xyz/64.0;
        #ifndef BLISS_RASTER_ENTITY_PASS
            if (auramCubeViewFace != 0) toCenter = mat3(shadowModelViewInverse) * mat3(gl_ModelViewMatrix) * toCenter;
        #endif
        originPos += toCenter;
	}
	
	// Raster entity lighting runs in its own pass with a dedicated integer palette.
	#if defined LPV_ENTITY_LIGHTS && (!defined BLISS_RASTER_LPV || defined BLISS_RASTER_ENTITY_PASS)
		if (
			((renderStage == MC_RENDER_STAGE_ENTITIES && (currentRenderedItemId > 0 || entityId > 0)) || renderStage == MC_RENDER_STAGE_BLOCK_ENTITIES)
		) {
			if (renderStage == MC_RENDER_STAGE_BLOCK_ENTITIES) {
				// Iris/Oculus assigns ID 1 to rendered block items.
				// Their miniatures must not occupy an entire lighting voxel.
				if (blockEntityId > 1 && blockEntityId < 500)
					voxelId = uint(blockEntityId);
			}
			else if (currentRenderedItemId > 0 && currentRenderedItemId < 1200) {
				// Oculus gives block items their placed block's ID. These drops were unlit
				// before their blocks were mapped, so keep them unlit.
				if (entityId != ENTITY_ITEM_FRAME && entityId != ENTITY_PLAYER &&
					currentRenderedItemId != BLOCK_GLISTERING_IVY && currentRenderedItemId != BLOCK_HANGING_EARLIGHT &&
					currentRenderedItemId != BLOCK_REACTOR_FUEL_ROD) {
                    #ifdef BLISS_RASTER_LPV
                        uint blockDataR = texelFetch(auram_bliss_palette, ivec2(currentRenderedItemId, 0), 0).r;
                        float lightRange = blissUnpackMaterial(blockDataR).a * 255.0;
                    #else
                        uint blockDataR = texelFetch(texBlockData, currentRenderedItemId, 0).r;
                        float lightRange = unpackUnorm4x8(blockDataR).a * 255.0;
                    #endif

		            if (lightRange > 0.0)
						voxelId = uint(currentRenderedItemId);
				}
			}
			else {
				switch (entityId) {
					case ENTITY_BLAZE:
					case ENTITY_END_CRYSTAL:
					// case ENTITY_FIREBALL_SMALL:
					case ENTITY_GLOW_SQUID:
					case ENTITY_MAGMA_CUBE:
					case ENTITY_SPECTRAL_ARROW:
					case ENTITY_TNT:
						voxelId = uint(entityId);
						break;
				}
			}
		}
	#endif

	if (voxelId > 0u)
		SetVoxelBlock(originPos, voxelId);
}
