#include "/lib/lpv_surface.glsl"

bool auramSmallTerrainEmitter(int blockId) {
    return blockId == BLOCK_TORCH || blockId == BLOCK_SOUL_TORCH || blockId == BLOCK_REDSTONE_TORCH_LIT ||
        blockId == BLOCK_LANTERN || blockId == BLOCK_SOUL_LANTERN || blockId == BLOCK_END_ROD ||
        blockId == BLOCK_FIRE || blockId == BLOCK_SOUL_FIRE || blockId == BLOCK_GLOW_LICHEN ||
        blockId == BLOCK_CAVE_VINE_BERRIES || blockId == BLOCK_BREWING_STAND ||
        (blockId >= BLOCK_CANDLES_PLAIN_LIT_1 && blockId <= BLOCK_CANDLES_LIT_4) ||
        (blockId >= BLOCK_AMETHYST_BUD_LARGE && blockId <= BLOCK_AMETHYST_CLUSTER) ||
        (blockId >= BLOCK_SEA_PICKLE_WET_1 && blockId <= BLOCK_SEA_PICKLE_WET_4) ||
        (blockId >= BLOCK_THAUMATURGE_CRYSTAL_AER && blockId <= BLOCK_THAUMATURGE_CRYSTAL_VITIUM) ||
        (blockId >= BLOCK_MIDNIGHT_LIGHT_CUTOUT_FIRST && blockId <= BLOCK_MIDNIGHT_LIGHT_LAST) ||
        (blockId > BLOCK_ROSE_QUARTZ_BLOCK && blockId <= BLOCK_ROSE_QUARTZ_BUD_SMALL) ||
        blockId == BLOCK_YELLOW_BIOSHROOM_PLANT || blockId == BLOCK_TWILIGHT_FIREFLY || blockId == BLOCK_TWILIGHT_MOONWORM;
}

float auramTerrainMaterialMask(int blockId) {
    if (auramSmallTerrainEmitter(blockId)) return auramLpvEmitterMask;
    if (blockId == BLOCK_AIR_WAVING) return 0.55;
    if (blockId == BLOCK_GROUND_WAVING_VERTICAL || blockId == BLOCK_GRASS_SHORT ||
        blockId == BLOCK_GRASS_TALL_LOWER || blockId == BLOCK_GRASS_TALL_UPPER) return 0.60;
    return 1.0;
}

float auramTerrainScattering(int blockId) {
    if (blockId == BLOCK_SSS_WEAK || blockId == BLOCK_SSS_WEAK_2 ||
        blockId == BLOCK_GLOW_LICHEN || blockId == BLOCK_SNOW_LAYERS || blockId == BLOCK_CARPET ||
        blockId == BLOCK_AMETHYST_BUD_MEDIUM || blockId == BLOCK_AMETHYST_BUD_LARGE ||
        blockId == BLOCK_AMETHYST_CLUSTER || blockId == BLOCK_BAMBOO ||
        blockId == BLOCK_SAPLING || blockId == BLOCK_VINE) {
        return 0.75;
    }
    if (blockId == BLOCK_GROUND_WAVING || blockId == BLOCK_GROUND_WAVING_VERTICAL ||
        blockId == BLOCK_AIR_WAVING || blockId == BLOCK_GRASS_SHORT ||
        blockId == BLOCK_GRASS_TALL_UPPER || blockId == BLOCK_GRASS_TALL_LOWER ||
        blockId == BLOCK_SSS_STRONG) {
        return 1.0;
    }
    #ifdef MISC_BLOCK_SSS
        if (blockId == BLOCK_SSS_WEIRD || blockId == BLOCK_GRASS) return 0.5;
    #endif
    return 0.0;
}
