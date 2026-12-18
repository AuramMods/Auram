package art.arcane.aurambench.mixin;

import art.arcane.aurambench.Captures;
import art.arcane.auramflow.FrameMeter;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(targets = "art.arcane.auramflow.display.Output", remap = false)
abstract class OutputMixin {
    @Inject(method = "present", at = @At(value = "INVOKE", target = "Lorg/lwjgl/glfw/GLFW;glfwSwapBuffers(J)V"))
    private static void aurambench$copy(long window, FrameMeter.Kind kind, long id, long submitted, long start, float phase, CallbackInfo callback) {
        Captures.beforeSwap(kind, id, start, phase);
    }
}
