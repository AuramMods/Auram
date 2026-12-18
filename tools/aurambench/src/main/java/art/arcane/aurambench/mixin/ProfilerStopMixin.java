package art.arcane.aurambench.mixin;

import art.arcane.aurambench.Sampling;
import me.lucko.spark.common.sampler.async.AsyncProfilerJob;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(value = AsyncProfilerJob.class, remap = false)
abstract class ProfilerStopMixin {
    @Inject(method = "stop", at = @At("RETURN"))
    private void aurambench$stopped(CallbackInfo callback) {
        Sampling.profilerStopped();
    }
}
