package dev.auram.photon.compat.mixin;

import dev.auram.photon.compat.lpv.RasterLightVolume;
import me.jellysquid.mods.sodium.client.gl.device.MultiDrawBatch;
import me.jellysquid.mods.sodium.client.render.chunk.DefaultChunkRenderer;
import me.jellysquid.mods.sodium.client.render.chunk.data.SectionRenderDataStorage;
import me.jellysquid.mods.sodium.client.render.chunk.lists.ChunkRenderList;
import me.jellysquid.mods.sodium.client.render.chunk.region.RenderRegion;
import me.jellysquid.mods.sodium.client.render.chunk.terrain.TerrainRenderPass;
import me.jellysquid.mods.sodium.client.render.viewport.CameraTransform;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Shadow;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.Redirect;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(value = DefaultChunkRenderer.class, remap = false)
abstract class EmbeddiumTerrainSectionsMixin {
    @Inject(method = "render", at = @At("HEAD"))
    private void beginPass(CallbackInfo ci) {
        RasterLightVolume.enterTerrainPass();
    }

    @Inject(method = "render", at = @At(value = "INVOKE", target =
            "Lme/jellysquid/mods/sodium/client/render/chunk/ShaderChunkRenderer;end(Lme/jellysquid/mods/sodium/client/render/chunk/terrain/TerrainRenderPass;)V"))
    private void endPass(CallbackInfo ci) {
        RasterLightVolume.leaveTerrainPass();
    }

    @Shadow
    private static void addDrawCommands(MultiDrawBatch batch, long section, int faces, int indexMask) {
        throw new AssertionError();
    }

    @Inject(method = "fillCommandBuffer", at = @At("HEAD"), require = 0)
    private static void beginReplayBatch(MultiDrawBatch batch, RenderRegion region, SectionRenderDataStorage storage,
            ChunkRenderList list, CameraTransform camera, TerrainRenderPass pass, boolean blockFaceCulling,
            CallbackInfo callback) {
        RasterLightVolume.beginTerrainBatch(batch, storage);
    }

    @Redirect(method = "fillCommandBuffer", at = @At(value = "INVOKE", target =
            "Lme/jellysquid/mods/sodium/client/render/chunk/DefaultChunkRenderer;addDrawCommands(Lme/jellysquid/mods/sodium/client/gl/device/MultiDrawBatch;JII)V"),
            require = 0)
    private static void recordReplaySection(MultiDrawBatch batch, long section, int faces, int indexMask) {
        int first = batch.size;
        addDrawCommands(batch, section, faces, indexMask);
        RasterLightVolume.recordTerrainSection(batch, section, first);
    }
}
