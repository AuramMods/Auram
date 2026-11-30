package dev.auram.bliss.test;

import dev.auram.bliss.qa.FieldFixture;
import java.nio.ByteBuffer;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Pseudo;
import org.spongepowered.asm.mixin.Shadow;
import org.spongepowered.asm.mixin.Unique;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Pseudo
@Mixin(targets = "art.arcane.auram.vapor.client.VaporTexture", remap = false)
abstract class VaporUploadProbe {
    @Shadow private static ByteBuffer staging;
    @Unique private static long qaPackStart;
    @Unique private static long qaPacked;
    @Unique private static long qaBytes;

    @Inject(method = "upload", at = @At("HEAD"))
    private static void qaStartPack(CallbackInfo callback) {
        qaPackStart = System.nanoTime();
    }

    @Inject(method = "upload", at = @At(value = "INVOKE", target =
            "Lart/arcane/auram/field/client/VoxelTextureUpload;withUnpackState(ILjava/lang/Runnable;)V"))
    private static void qaPacked(CallbackInfo callback) {
        qaPacked = System.nanoTime();
        qaBytes = staging.remaining();
    }

    @Inject(method = "upload", at = @At("RETURN"))
    private static void qaUploaded(CallbackInfo callback) {
        FieldFixture.addVaporUpload(qaBytes, qaPacked - qaPackStart, System.nanoTime() - qaPacked);
    }
}
