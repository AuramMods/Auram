package art.arcane.aurambench.mixin;

import art.arcane.aurambench.FlowEvents;
import art.arcane.auramflow.FrameMeter;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Shadow;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(value = FrameMeter.class, remap = false)
abstract class FrameMeterMixin {
    @Shadow private volatile int target;
    @Shadow private volatile int refresh;

    @Inject(method = "presented", at = @At("HEAD"))
    private void aurambench$present(long now, FrameMeter.Kind kind, long id, long submitted, long camera, float phase, CallbackInfo callback) {
        FlowEvents.presented(now, kind, id, submitted, camera, phase, target, refresh);
    }

    @Inject(method = "produce", at = @At("RETURN"))
    private void aurambench$produce(CallbackInfo callback) { FlowEvents.event(3, 0); }

    @Inject(method = "drop", at = @At("RETURN"))
    private void aurambench$drop(CallbackInfo callback) { FlowEvents.event(4, 0); }

    @Inject(method = "failure", at = @At("RETURN"))
    private void aurambench$failure(CallbackInfo callback) { FlowEvents.event(5, 0); }

    @Inject(method = "late", at = @At("RETURN"))
    private void aurambench$late(CallbackInfo callback) { FlowEvents.event(6, 0); }

    @Inject(method = "load", at = @At("RETURN"))
    private void aurambench$load(String tier, long elapsed, CallbackInfo callback) {
        if (elapsed > 0) FlowEvents.event(7, elapsed);
    }
}
