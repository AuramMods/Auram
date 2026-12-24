package dev.auram.photon.compat.lpv;

import com.mojang.datafixers.util.Pair;
import java.lang.ref.WeakReference;
import java.util.List;
import java.util.function.Function;
import net.irisshaders.iris.gl.uniform.UniformHolder;
import net.irisshaders.iris.uniforms.CameraUniforms;
import net.irisshaders.iris.uniforms.SystemTimeUniforms;
import net.minecraft.client.Minecraft;
import net.minecraft.client.multiplayer.ClientLevel;
import net.minecraft.world.phys.AABB;
import net.minecraftforge.api.distmarker.Dist;
import net.minecraftforge.eventbus.api.SubscribeEvent;
import net.minecraftforge.fml.common.Mod;
import net.minecraftforge.fml.event.lifecycle.InterModProcessEvent;
import org.joml.Matrix4dc;
import org.joml.Vector3d;
import org.joml.Vector3f;
import org.joml.Vector3i;

import static net.irisshaders.iris.gl.uniform.UniformUpdateFrequency.PER_FRAME;
import static org.lwjgl.opengl.GL41C.*;

@Mod.EventBusSubscriber(modid = "auramphoton_compat", value = Dist.CLIENT, bus = Mod.EventBusSubscriber.Bus.MOD)
public final class PlanetFieldView {
    private static Function<ClientLevel, List<Pair<AABB, Matrix4dc>>> layouts = level -> List.of();
    private static WeakReference<ClientLevel> previousLevel = new WeakReference<>(null);
    private static int frame = -1;
    private static int face;
    private static int historyFace;
    private static final Vector3f cameraDelta = new Vector3f();
    private static final Vector3i cell = new Vector3i();
    private static final Vector3i movement = new Vector3i();
    private static final Vector3f fraction = new Vector3f();

    private PlanetFieldView() {}

    @SubscribeEvent
    @SuppressWarnings("unchecked")
    public static void connect(InterModProcessEvent event) {
        event.getIMCStream("cubism_storage_frames_v1"::equals)
                .filter(message -> "cubism".equals(message.senderModId()))
                .forEach(message -> layouts = (Function<ClientLevel, List<Pair<AABB, Matrix4dc>>>) message.messageSupplier().get());
    }

    public static void addUniforms(UniformHolder uniforms) {
        uniforms.uniform1i(PER_FRAME, "auramCubeViewFace", () -> { prepare(); return face; });
        uniforms.uniform1i(PER_FRAME, "auramCubeHistoryFace", () -> { prepare(); return historyFace; });
        uniforms.uniform3f(PER_FRAME, "auramCubeCameraDelta", () -> { prepare(); return cameraDelta; });
        uniforms.uniform3i(PER_FRAME, "auramCubeCameraCell", () -> { prepare(); return cell; });
        uniforms.uniform3i(PER_FRAME, "auramCubeCameraStep", () -> { prepare(); return movement; });
        uniforms.uniform3f(PER_FRAME, "auramCubeCameraFraction", () -> { prepare(); return fraction; });
    }

    record Replay(int faceLocation, int fractionLocation) {
        static Replay of(int program) {
            return new Replay(glGetUniformLocation(program, "auramCubeViewFace"),
                    glGetUniformLocation(program, "auramCubeCameraFraction"));
        }

        void upload(int program) {
            prepare();
            glProgramUniform1i(program, faceLocation, face);
            glProgramUniform3f(program, fractionLocation, fraction.x, fraction.y, fraction.z);
        }
    }

    /** The camera's block in the grid that light volumes are stored in. True when a planet folds that grid. */
    static boolean cameraCell(Vector3i destination) {
        prepare();
        if (face != 0) {
            destination.set(cell);
            return true;
        }
        Vector3d eye = CameraUniforms.getUnshiftedCameraPosition();
        destination.set((int) Math.floor(eye.x), (int) Math.floor(eye.y), (int) Math.floor(eye.z));
        return false;
    }

    static int project(ClientLevel level, Vector3d point) {
        var frames = layouts.apply(level);
        for (int i = 0; i < frames.size(); i++) {
            var entry = frames.get(i);
            var box = entry.getFirst();
            if (point.x < box.f_82288_ || point.x >= box.f_82291_ || point.z < box.f_82290_ || point.z >= box.f_82293_) continue;
            entry.getSecond().transformPosition(point).add(0.5, 0.5, 0.5);
            return i + 1;
        }
        return 0;
    }

    private static void prepare() {
        var level = Minecraft.m_91087_().f_91073_;
        int nextFrame = SystemTimeUniforms.COUNTER.getAsInt();
        boolean sameLevel = level == previousLevel.get();
        if (sameLevel && frame == nextFrame) return;
        if (!sameLevel) previousLevel = new WeakReference<>(level);
        int previousFace = face;
        historyFace = sameLevel && nextFrame == frame + 1 ? previousFace : 0;
        cameraDelta.zero();
        frame = nextFrame;
        face = 0;
        movement.zero();
        if (level == null) return;
        var eye = new Vector3d(CameraUniforms.getUnshiftedCameraPosition());
        face = project(level, eye);
        if (face == 0) return;
        int x = (int) Math.floor(eye.x), y = (int) Math.floor(eye.y), z = (int) Math.floor(eye.z);
        if (sameLevel && previousFace != 0) movement.set(x - cell.x, y - cell.y, z - cell.z);
        if (historyFace != 0) cameraDelta.set(eye.x - cell.x - fraction.x,
                eye.y - cell.y - fraction.y, eye.z - cell.z - fraction.z);
        cell.set(x, y, z);
        fraction.set(eye.x - x, eye.y - y, eye.z - z);
    }
}
