package dev.auram.photon.compat.lpv;

import net.irisshaders.iris.gl.uniform.UniformHolder;
import net.irisshaders.iris.shaderpack.materialmap.NamespacedId;
import net.irisshaders.iris.shaderpack.materialmap.WorldRenderingSettings;
import net.irisshaders.iris.uniforms.CameraUniforms;
import net.irisshaders.iris.uniforms.CapturedRenderingState;
import net.irisshaders.iris.uniforms.SystemTimeUniforms;
import net.minecraft.client.Minecraft;
import net.minecraft.client.multiplayer.ClientLevel;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.BlockItem;
import net.minecraft.world.item.ItemStack;
import net.minecraftforge.registries.ForgeRegistries;
import org.joml.Vector3d;
import org.joml.Vector3i;
import org.joml.Vector4f;

import java.lang.ref.WeakReference;

import static net.irisshaders.iris.gl.uniform.UniformUpdateFrequency.PER_FRAME;

public final class HeldLightSources {
    // Match the eight entries and 11-bit palette IDs in lpv_held_light.glsl.
    private static final int MAX_SOURCES = 8;
    private static final int PALETTE_SIZE = 2048;
    private static final int BLOCK_LIGHT_1 = 200;
    private static final int ITEM_LIGHT_SOURCES = 1000;
    private static final double RANGE_SQUARED = 32.0 * 32.0;
    private static final Vector4f[] SOURCES = new Vector4f[MAX_SOURCES];
    private static final Vector4f LOCAL = new Vector4f();
    private static final Vector4f MIN = new Vector4f();
    private static final Vector4f MAX = new Vector4f();
    private static WeakReference<ClientLevel> lastLevel = new WeakReference<>(null);
    private static int lastFrame = -1;

    static {
        for (int index = 0; index < SOURCES.length; index++) {
            SOURCES[index] = new Vector4f();
        }
    }

    private HeldLightSources() {}

    public static void addUniforms(UniformHolder uniforms) {
        uniforms.uniform4f(PER_FRAME, "blissLocalHand", () -> {
            prepare();
            return LOCAL;
        });
        uniforms.uniform4f(PER_FRAME, "blissHeldLightMin", () -> {
            prepare();
            return MIN;
        });
        uniforms.uniform4f(PER_FRAME, "blissHeldLightMax", () -> {
            prepare();
            return MAX;
        });
        for (int index = 0; index < SOURCES.length; index++) {
            final int source = index;
            uniforms.uniform4f(PER_FRAME, "blissHeldLight" + index, () -> {
                prepare();
                return SOURCES[source];
            });
        }
    }

    private static void prepare() {
        Minecraft client = Minecraft.m_91087_();
        ClientLevel level = client.f_91073_;
        int frame = SystemTimeUniforms.COUNTER.getAsInt();
        if (level == lastLevel.get() && frame == lastFrame) return;
        if (level != lastLevel.get()) lastLevel = new WeakReference<>(level);
        lastFrame = frame;

        MIN.set(Float.POSITIVE_INFINITY, Float.POSITIVE_INFINITY, Float.POSITIVE_INFINITY, 0);
        MAX.set(Float.NEGATIVE_INFINITY, Float.NEGATIVE_INFINITY, Float.NEGATIVE_INFINITY, 0);
        LOCAL.zero();
        if (level == null) return;

        var camera = new Vector3d(CameraUniforms.getUnshiftedCameraPosition());
        boolean folded = PlanetFieldView.project(level, camera) != 0;
        var cameraBlock = CameraUniforms.getCameraPositionInt(camera);
        float partialTick = CapturedRenderingState.INSTANCE.getTickDelta();
        Player local = client.f_91074_;
        if (local != null && !local.m_5833_()) {
            var eye = local.m_20299_(partialTick);
            var hand = new Vector3d(eye.f_82479_, eye.f_82480_ - 0.45, eye.f_82481_);
            if (folded) PlanetFieldView.project(level, hand);
            LOCAL.set((float) (hand.x - cameraBlock.x), (float) (hand.y - cameraBlock.y),
                    (float) (hand.z - cameraBlock.z),
                    paletteId(local.m_21205_()) + PALETTE_SIZE * paletteId(local.m_21206_()));
        }
        // The clients already know what tracked players are holding through normal equipment sync.
        for (Player player : level.m_6907_()) {
            if (MIN.w == SOURCES.length) break;
            if (player != local) addPlayer(level, player, camera, cameraBlock, partialTick, folded);
        }
        if (MIN.w == 0) {
            MIN.zero();
            MAX.zero();
        }
    }

    private static void addPlayer(ClientLevel level, Player player, Vector3d camera, Vector3i cameraBlock, float partialTick, boolean folded) {
        if (player.m_5833_()) return;
        var eye = player.m_20299_(partialTick);
        var point = new Vector3d(eye.f_82479_, eye.f_82480_, eye.f_82481_);
        if (folded && PlanetFieldView.project(level, point) == 0) return;
        if (point.distanceSquared(camera) > RANGE_SQUARED) return;
        int main = paletteId(player.m_21205_());
        int off = paletteId(player.m_21206_());
        if (main == 0 && off == 0) return;

        int slot = (int) MIN.w;
        point.set(eye.f_82479_, eye.f_82480_ - 0.45, eye.f_82481_);
        if (folded) PlanetFieldView.project(level, point);
        float x = (int) Math.floor(point.x) - cameraBlock.x;
        float y = (int) Math.floor(point.y) - cameraBlock.y;
        float z = (int) Math.floor(point.z) - cameraBlock.z;
        SOURCES[slot].set(x, y, z, main + off * PALETTE_SIZE);
        MIN.set(Math.min(MIN.x, x), Math.min(MIN.y, y), Math.min(MIN.z, z), slot + 1);
        MAX.set(Math.max(MAX.x, x), Math.max(MAX.y, y), Math.max(MAX.z, z), 0);
    }

    private static int paletteId(ItemStack stack) {
        if (stack.m_41619_()) return 0;
        var item = stack.m_41720_();
        var itemIds = WorldRenderingSettings.INSTANCE.getItemIds();
        var key = ForgeRegistries.ITEMS.getKey(item);
        if (itemIds != null && key != null) {
            int mapped = itemIds.getInt(new NamespacedId(key.m_135827_(), key.m_135815_()));
            if (mapped > 0 && mapped != ITEM_LIGHT_SOURCES && mapped < PALETTE_SIZE) return mapped;
        }
        if (item instanceof BlockItem block) {
            int light = block.m_40614_().m_49966_().m_60791_();
            if (light > 0) return BLOCK_LIGHT_1 + Math.min(light, 15) - 1;
        }
        return 0;
    }
}
