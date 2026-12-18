package art.arcane.aurambench.mixin;

import art.arcane.aurambench.PortalDraws;
import org.lwjgl.system.MemoryStack;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Coerce;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

@Mixin(targets = "art.arcane.portalforge.BlissPortalTerrain", remap = false)
abstract class PortalDrawMixin {
    @Inject(method = "drawView", at = @At("RETURN"))
    private void aurambench$draw(@Coerce Object view, @Coerce Object destination, float first, float second, float third,
                                 MemoryStack stack, boolean near, boolean far, CallbackInfoReturnable<Integer> callback) {
        PortalDraws.record(view, callback.getReturnValueI());
    }
}
