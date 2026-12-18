package art.arcane.aurambench.mixin;

import art.arcane.aurambench.Sampling;
import me.lucko.spark.common.SparkPlatform;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(value = SparkPlatform.class, remap = false)
abstract class SparkMixin {
    @Inject(method = "enable", at = @At("RETURN"))
    private void aurambench$platform(CallbackInfo callback) {
        Sampling.register((SparkPlatform) (Object) this);
    }
}
