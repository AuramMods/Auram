package art.arcane.aurambench.mixin;

import art.arcane.adapt.client.server.ClientUiService;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.Constant;
import org.spongepowered.asm.mixin.injection.ModifyConstant;

@Mixin(value = ClientUiService.class, remap = false)
abstract class AdaptJoinMixin {
    @ModifyConstant(method = "on(Lart/arcane/adapt/platform/event/player/PlayerJoinEvent;)V",
            constant = @Constant(intValue = 600), require = 0)
    private int aurambench$joinDeadline(int original) {
        return System.getProperty("aurambench.player") == null ? original : 3600;
    }
}
