package art.arcane.aurambench;

import mezz.jei.api.IModPlugin;
import mezz.jei.api.JeiPlugin;
import mezz.jei.api.runtime.IJeiRuntime;
import net.minecraft.resources.ResourceLocation;

import java.lang.reflect.Method;

@JeiPlugin
public final class JeiReady implements IModPlugin {
    private static volatile boolean available;
    private static Method pending;

    @Override public ResourceLocation getPluginUid() { return new ResourceLocation("aurambench", "ready"); }
    @Override public void onRuntimeAvailable(IJeiRuntime runtime) { available = true; }
    @Override public void onRuntimeUnavailable() { available = false; }

    static boolean ready() { return available && !busy(); }

    static String prepare() {
        if (!busy()) return available ? null : "Waiting for JEI runtime";
        try {
            method("requestFastMode").invoke(null);
            return "Finishing deferred JEI work";
        } catch (ReflectiveOperationException failure) {
            throw new IllegalStateException("Cannot accelerate JEI startup", failure);
        }
    }

    private static Method method(String name) throws ReflectiveOperationException {
        Method method = Class.forName("art.arcane.auram.client.jei.JeiStartWork").getDeclaredMethod(name);
        method.setAccessible(true);
        return method;
    }

    private static boolean busy() {
        try {
            if (pending == null) pending = method("hasPendingStartup");
            return (boolean) pending.invoke(null);
        } catch (ReflectiveOperationException failure) {
            throw new IllegalStateException("Cannot inspect AuramCore's deferred JEI startup", failure);
        }
    }
}
