package dev.auram.bliss.test;

import dev.auram.bliss.qa.FieldFixture;
import java.util.function.BooleanSupplier;
import net.minecraft.server.level.ServerLevel;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(value = ServerLevel.class, remap = false)
abstract class FieldFixtureTick {
    @Inject(method = "m_8793_", at = @At("HEAD"))
    private void reportFixtureRf(BooleanSupplier haveTime, CallbackInfo callback) {
        FieldFixture.tick((ServerLevel) (Object) this);
    }
}
