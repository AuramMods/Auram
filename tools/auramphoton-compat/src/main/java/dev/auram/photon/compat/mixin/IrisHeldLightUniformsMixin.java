package dev.auram.photon.compat.mixin;

import dev.auram.photon.compat.lpv.HeldLightSources;
import dev.auram.photon.compat.lpv.PlanetFieldView;
import dev.auram.photon.compat.lpv.RasterLightVolume;
import net.irisshaders.iris.gl.state.FogMode;
import net.irisshaders.iris.gl.uniform.DynamicUniformHolder;
import net.irisshaders.iris.uniforms.CommonUniforms;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(value = CommonUniforms.class, remap = false)
abstract class IrisHeldLightUniformsMixin {
    @Inject(method = "addDynamicUniforms", at = @At("TAIL"))
    private static void auramBliss$addHeldLights(DynamicUniformHolder uniforms, FogMode mode, CallbackInfo callback) {
        HeldLightSources.addUniforms(uniforms);
        PlanetFieldView.addUniforms(uniforms);
        RasterLightVolume.addUniforms(uniforms);
    }
}
