package dev.auram.bliss.test;

import dev.auram.bliss.qa.PassMetrics;
import dev.auram.bliss.qa.TerrainReplayFixture;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Pseudo;
import org.spongepowered.asm.mixin.Unique;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

@Pseudo
@Mixin(targets = "dev.auram.photon.compat.lpv.RasterLightVolume", remap = false)
abstract class TerrainReplayProbe {
    @Unique private PassMetrics.Span auramTerrainGpu;

    @Inject(method = "terrainSectionOutside", at = @At("HEAD"), cancellable = true, require = 0)
    private void qaTerrainRegion(float x, float y, float z, CallbackInfoReturnable<Boolean> callback) {
        if (TerrainReplayFixture.disableCull()) callback.setReturnValue(false);
    }

    @Inject(method = "replayTerrain", at = @At(value = "INVOKE", target =
            "Ldev/auram/photon/compat/lpv/TerrainReplayBatch;filter(Ldev/auram/photon/compat/lpv/RasterLightVolume;JJIJ)Lme/jellysquid/mods/sodium/client/gl/device/MultiDrawBatch;"),
            require = 0)
    private static void qaTerrainAttempt(long counts, int type, long indices, int draws, long baseVertices,
            CallbackInfo callback) {
        TerrainReplayFixture.attempt(draws);
    }

    @Inject(method = "replay", at = @At("HEAD"))
    private void qaTerrainBegin(long counts, int type, long indices, int draws, long baseVertices,
            CallbackInfo callback) {
        TerrainReplayFixture.submission(draws);
        auramTerrainGpu = PassMetrics.begin("stage/lpv-occupancy-terrain");
    }

    @Inject(method = "replay", at = @At("RETURN"))
    private void qaTerrainEnd(long counts, int type, long indices, int draws, long baseVertices,
            CallbackInfo callback) {
        PassMetrics.end(auramTerrainGpu);
    }
}
