package art.arcane.aurambench;

import art.arcane.auram.origin.OriginApi;
import art.arcane.auram.origin.OriginNetwork;
import art.arcane.auram.origin.OriginStart;
import net.irisshaders.iris.Iris;
import net.irisshaders.iris.pipeline.IrisRenderingPipeline;
import net.minecraft.client.Minecraft;
import net.minecraft.client.gui.screens.DisconnectedScreen;
import net.minecraft.world.level.Level;
import net.minecraftforge.common.MinecraftForge;
import net.minecraftforge.event.TickEvent;
import org.lwjgl.glfw.GLFW;
import org.lwjgl.opengl.GL11;

import java.util.Map;

final class Flight {
    private final Bench bench;
    private Window window;
    private Window.Trace frames;
    private long joined, ready, begin, nextCheck, confirmAfter;
    private boolean finished, warmed;

    Flight(Bench bench) {
        this.bench = bench;
        MinecraftForge.EVENT_BUS.addListener(this::render);
    }

    private void display(Minecraft game) {
        var window = game.getWindow();
        bench.write("display", Map.ofEntries(
                Map.entry("renderer", GL11.glGetString(GL11.GL_RENDERER)),
                Map.entry("vendor", GL11.glGetString(GL11.GL_VENDOR)),
                Map.entry("driver", GL11.glGetString(GL11.GL_VERSION)),
                Map.entry("shader", Iris.getCurrentPackName()),
                Map.entry("shaderActive", Iris.isPackInUseQuick()),
                Map.entry("pipeline", Iris.getPipelineManager().getPipeline().map(value -> value.getClass().getName()).orElse("none")),
                Map.entry("refreshHz", window.getRefreshRate()),
                Map.entry("visible", GLFW.glfwGetWindowAttrib(window.getWindow(), GLFW.GLFW_VISIBLE) != 0),
                Map.entry("fullscreen", window.isFullscreen()),
                Map.entry("renderDistance", game.options.renderDistance().get()),
                Map.entry("effectiveDistance", game.options.getEffectiveRenderDistance()),
                Map.entry("simulationDistance", game.options.simulationDistance().get()),
                Map.entry("fov", game.options.fov().get()),
                Map.entry("graphics", game.options.graphicsMode().get().name())));
    }

    private void render(TickEvent.RenderTickEvent event) {
        if (finished) return;
        long time = bench.now();
        if (event.phase == TickEvent.Phase.END) {
            if (window != null && window.contains(begin)) frames.add(begin, time);
            return;
        }
        begin = time;
        Minecraft game = Minecraft.getInstance();
        if (bench.cancelled()) {
            finished = true;
            if (frames != null) frames.finish();
            game.stop();
            return;
        }
        var player = game.player;
        if (window == null) {
            if (time < nextCheck) return;
            nextCheck = time + 100_000_000;
            if (game.screen instanceof DisconnectedScreen || game.screen instanceof net.minecraftforge.client.gui.ModMismatchDisconnectedScreen) {
                bench.stage("Join failed: " + game.screen.getClass().getSimpleName());
                finished = true;
                game.stop();
                return;
            }
            if (player != null && game.level != null && game.level.dimension().location().toString().equals("auram:zero")) {
                var connection = player.connection.getConnection();
                var state = OriginNetwork.clientState(connection);
                bench.stage("Selecting Kitchen Sink origin");
                if (state == null || state.choices().stream().noneMatch(card -> card.id().equals(OriginApi.KITCHEN_SINK))) return;
                if (state.status() == OriginNetwork.Status.HOLDING) {
                    if (confirmAfter == 0) confirmAfter = time + (OriginStart.HOLD_MILLIS + 100L) * 1_000_000;
                    if (time >= confirmAfter) {
                        OriginNetwork.choose(connection, OriginNetwork.Action.CONFIRM, OriginApi.KITCHEN_SINK);
                        confirmAfter = Long.MAX_VALUE;
                    }
                } else if (state.status() != OriginNetwork.Status.PREPARING) {
                    OriginNetwork.choose(connection, OriginNetwork.Action.BEGIN, OriginApi.KITCHEN_SINK);
                    confirmAfter = 0;
                }
                return;
            }
            if (player == null || game.level == null || game.level.dimension() != Level.OVERWORLD || !player.isSpectator()) {
                bench.stage("Connecting" + (game.screen == null ? "" : ": " + game.screen.getClass().getSimpleName()));
                return;
            }
            if (joined == 0) joined = time;
            if (game.screen != null || game.getOverlay() != null || !game.level.hasChunkAt(player.blockPosition())
                    || game.levelRenderer.countRenderedChunks() == 0) {
                ready = 0;
                bench.stage("Waiting for terrain" + (game.screen == null ? "" : ": " + game.screen.getClass().getSimpleName()));
                return;
            }
            String startup = JeiReady.prepare();
            if (startup != null) {
                ready = 0;
                bench.stage(startup);
                return;
            }
            if (Iris.getCurrentPack().isPresent() && !(Iris.getPipelineManager().getPipelineNullable() instanceof IrisRenderingPipeline)) {
                ready = 0;
                bench.stage("Waiting for shader pipeline");
                return;
            }
            if (ready == 0) ready = time;
            if (time - joined < bench.plan.warmupMs() * 1_000_000 || time - ready < 2_000_000_000L) {
                bench.stage("Warming up");
                return;
            }
            if (!warmed) {
                display(game);
                frames = new Window.Trace(bench.file("frames.csv"));
                bench.write("warmed", Map.of("joinedNs", joined, "readyNs", ready, "timeNs", time,
                        "width", game.getWindow().getWidth(), "height", game.getWindow().getHeight(),
                        "focused", game.isWindowActive(), "vsync", game.options.enableVsync().get(),
                        "cap", game.options.framerateLimit().get(), "meshes", game.levelRenderer.countRenderedChunks()));
                warmed = true;
            }
            if (!bench.exists("window")) return;
            window = bench.read("window", Window.class);
            bench.stage("Measuring");
        }
        if (time < window.startNs()) return;
        if (time >= window.endNs()) {
            finished = true;
            bench.write("client-done", Map.of("lost", frames.finish()));
            game.stop();
            return;
        }
        if (player == null || game.level == null || !JeiReady.ready()) {
            bench.stage("Lost world or JEI during capture");
            finished = true;
            game.stop();
            return;
        }
        Pose pose = Pose.flyby(time - window.startNs());
        player.setPos(pose.posX(), pose.posY(), pose.posZ());
        player.setYRot(pose.yaw());
        player.setXRot(pose.pitch());
        player.setOldPosAndRot();
    }
}
