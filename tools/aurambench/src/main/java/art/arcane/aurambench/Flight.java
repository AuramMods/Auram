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
    private Window warm;
    private Window.Trace frames;
    private Sampling sampling;
    private LodCoverage coverage;
    private long joined, ready, begin, nextCheck, confirmAfter;
    private long missedWarmEnd;
    private boolean finished, warmed, announced, closing;
    private int defaultFov, warmFrames, moving, previews, handFrames, stormFrames, shipFrames;
    private Pose last;
    private long portalViews, nestedViews, geometryViews, destinationNs;
    private boolean measuring;

    Flight(Bench bench) {
        this.bench = bench;
        MinecraftForge.EVENT_BUS.addListener(this::render);
    }

    private void display(Minecraft game) {
        var window = game.getWindow();
        bench.write(bench.local("display"), Map.ofEntries(
                Map.entry("renderer", GL11.glGetString(GL11.GL_RENDERER)),
                Map.entry("vendor", GL11.glGetString(GL11.GL_VENDOR)),
                Map.entry("driver", GL11.glGetString(GL11.GL_VERSION)),
                Map.entry("shader", Iris.getCurrentPackName()),
                Map.entry("shaderActive", Iris.isPackInUseQuick()),
                Map.entry("pipeline", Iris.getPipelineManager().getPipeline().map(value -> value.getClass().getName()).orElse("none")),
                Map.entry("refreshHz", window.getRefreshRate()),
                Map.entry("focused", GLFW.glfwGetWindowAttrib(window.getWindow(), GLFW.GLFW_FOCUSED) != 0),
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
            if (window != null && window.contains(begin)) {
                frames.add(begin, time);
                if (bench.scene().crossing() && destinationNs == 0) {
                    var game = Minecraft.getInstance();
                    if (game.level != null && game.level.dimension() == Level.NETHER && game.player != null
                            && game.screen == null && game.getOverlay() == null && game.level.hasChunkAt(game.player.blockPosition())
                            && game.levelRenderer.countRenderedChunks() > 0) destinationNs = time;
                }
            }
            return;
        }
        begin = time;
        Minecraft game = Minecraft.getInstance();
        if (bench.cancelled()) {
            finished = true;
            if (frames != null) frames.finish();
            if (sampling != null) sampling.cancel();
            Captures.close();
            FlowEvents.close();
            game.stop();
            return;
        }
        var player = game.player;
        if (closing && !bench.exists(bench.local("server-done"))) return;
        if (closing || bench.plan.author() != null && bench.exists("authored")) {
            finished = true;
            bench.write("client-done", Map.of("timeNs", time));
            game.stop();
            return;
        }
        Scene scene = bench.plan.author() == null ? bench.scene() : null;
        if (window == null) {
            if (time < nextCheck && warm == null) return;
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
            if (scene == null) {
                bench.stage("Authoring: use /bench pose 0 to begin");
                return;
            }
            if (player == null || game.level == null || !game.level.dimension().location().toString().equals(scene.dimension())
                    || (scene.fixture().equals("whiplash") ? !player.isCreative() : !player.isSpectator())
                    || !announced && !bench.exists(bench.local("prepared"))) {
                bench.stage("Connecting" + (game.screen == null ? "" : ": " + game.screen.getClass().getSimpleName()));
                return;
            }
            if (joined == 0) {
                joined = time;
                defaultFov = game.options.fov().get();
            }
            if (!announced) {
                Pose start = scene.at(0);
                if (player.distanceToSqr(start.posX(), start.posY(), start.posZ()) > 4) {
                    bench.stage("Waiting for start pose");
                    return;
                }
                game.options.fov().set(scene.fov() == null ? defaultFov : scene.fov());
            }
            if (warm != null && warm.contains(time)) {
                position(game, scene.warmPose(time - warm.startNs()));
                warmFrames++;
                return;
            }
            if (warm != null && time >= warm.endNs()) position(game, scene.at(0));
            String startup = JeiReady.prepare();
            if (game.screen != null || game.getOverlay() != null || !game.level.hasChunkAt(player.blockPosition())
                    || game.levelRenderer.countRenderedChunks() == 0) {
                ready = 0;
                bench.stage(game.screen != null ? "Waiting for terrain: " + game.screen.getClass().getSimpleName()
                        : game.getOverlay() != null ? "Waiting for resource overlay"
                        : !game.level.hasChunkAt(player.blockPosition()) ? "Waiting for start chunk" : "Waiting for visible meshes");
                return;
            }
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
            if (scene.requires().contains("portalViews") && PortalDraws.views == portalViews) {
                bench.stage("Waiting for Optics portal draws");
                return;
            }
            if (scene.requires().contains("lod")) {
                if (coverage == null) coverage = new LodCoverage(scene);
                String reason = coverage.prepare(game.level, time);
                if (reason != null) { bench.stage(reason); return; }
            }
            if (scene.fixture().equals("miniature") && Miniatures.previews(game.level) < 28) {
                bench.stage("Receiving MiniScaled previews");
                return;
            }
            if (scene.fixture().equals("airship") && !shipPresent(game)) {
                bench.stage("Receiving airship");
                return;
            }
            if (scene.fixture().equals("whiplash") && (player.getMainHandItem().isEmpty() || !player.getAbilities().flying)) {
                bench.stage("Equipping benchmark player");
                return;
            }
            if (sampling == null) sampling = new Sampling(bench);
            if (!sampling.ready()) { bench.stage("Preparing sampler"); return; }
            if (ready == 0) ready = time;
            if (time - joined < bench.plan.warmupMs() * 1_000_000 || time - ready < 2_000_000_000L) {
                bench.stage("Warming up");
                return;
            }
            if (!announced) {
                bench.write(bench.local("ready"), Map.of("timeNs", time));
                announced = true;
            }
            if (warm == null) {
                if (!bench.exists(bench.local("warm"))) return;
                warm = bench.read(bench.local("warm"), Window.class);
                if (warm.endNs() == missedWarmEnd) { warm = null; return; }
                bench.stage("Warming route");
                if (warm.contains(time)) {
                    position(game, scene.warmPose(time - warm.startNs()));
                    warmFrames++;
                }
            }
            if (time < warm.endNs()) return;
            if (warmFrames == 0) {
                missedWarmEnd = warm.endNs();
                bench.stage("Repeating missed route warm-up");
                bench.write(bench.local("missed-" + missedWarmEnd), warm);
                warm = null;
                return;
            }
            if (!warmed) {
                display(game);
                bench.write(bench.local("lod"), coverage != null ? coverage.report() : Map.of(
                        "cache", bench.local("").equals("take-1/") ? "cold-process" : "shared-process",
                        "scope", me.cortex.voxy.client.network.ClientLodStream.hasScope(),
                        "received", me.cortex.voxy.client.network.ClientLodStream.getReceivedSectionCount()));
                frames = new Window.Trace(bench.file(bench.local("frames.csv")));
                bench.write(bench.local("warmed"), Map.of("joinedNs", joined, "readyNs", ready, "timeNs", time, "warmFrames", warmFrames,
                        "width", game.getWindow().getWidth(), "height", game.getWindow().getHeight(),
                        "focused", game.isWindowActive(), "vsync", game.options.enableVsync().get(),
                        "cap", game.options.framerateLimit().get(), "meshes", game.levelRenderer.countRenderedChunks()));
                warmed = true;
            }
            if (!bench.exists(bench.local("window"))) return;
            window = bench.read(bench.local("window"), Window.class);
            sampling.schedule(window);
            FlowEvents.open(bench, window);
            if (bench.plan.screenshots()) Captures.open(bench, window, game.getWindow().getWidth(), game.getWindow().getHeight());
            bench.stage("Measuring");
        }
        if (time < window.startNs()) return;
        if (time >= window.endNs()) {
            if (!sampling.finished()) { bench.stage("Flushing profiler"); return; }
            long flowLost = FlowEvents.close();
            Captures.close();
            sampling = null;
            bench.write(bench.local("client-done"), Map.of("lost", frames.finish(), "flowLost", flowLost, "timeNs", time,
                    "counters", Map.of("motion", moving, "views", PortalDraws.views - portalViews,
                            "nested", PortalDraws.nested - nestedViews, "geometry", PortalDraws.geometry - geometryViews,
                            "destinationns", destinationNs, "previews", previews, "handframes", handFrames,
                            "stormframes", stormFrames, "shipframes", shipFrames)));
            if (bench.advance()) {
                ready = warmFrames = moving = 0;
                previews = handFrames = stormFrames = shipFrames = 0;
                window = warm = null;
                frames = null;
                coverage = null;
                last = null;
                announced = warmed = measuring = false;
                destinationNs = 0;
                portalViews = PortalDraws.views;
                bench.stage("Preparing next scene");
            } else {
                closing = true;
                frames = null;
                window = null;
                bench.stage("Waiting for final server tick");
            }
            return;
        }
        if (!measuring) {
            measuring = true;
            portalViews = PortalDraws.views;
            nestedViews = PortalDraws.nested;
            geometryViews = PortalDraws.geometry;
        }
        if (scene.crossing() && (player == null || game.level == null || game.level.dimension() != Level.OVERWORLD)) return;
        if (player == null || game.level == null || game.getOverlay() != null || !JeiReady.ready()) {
            bench.stage("Lost world or JEI during capture");
            finished = true;
            game.stop();
            return;
        }
        Pose pose = scene.at(time - window.startNs());
        if (time >= nextCheck) {
            sampling.chunks = game.level.getChunkSource().getLoadedChunksCount();
            sampling.entities = game.level.getEntityCount();
            sampling.meshes = game.levelRenderer.countRenderedChunks();
            nextCheck = time + scene.sampleMs() * 1_000_000;
        }
        switch (scene.fixture()) {
            case "miniature" -> { if (previews < 28) previews = Miniatures.previews(game.level); }
            case "whiplash" -> {
                if (player.swinging && !player.getMainHandItem().isEmpty() && game.options.getCameraType().isFirstPerson()
                        && !game.options.hideGui) handFrames++;
            }
            case "airship" -> { if (shipPresent(game)) shipFrames++; }
            case "storm" -> { if (game.level.isRaining()) stormFrames++; }
        }
        if (last != null && !last.equals(pose)) moving++;
        last = pose;
        position(game, pose);
    }

    private boolean shipPresent(Minecraft game) {
        var container = dev.ryanhcode.sable.api.sublevel.SubLevelContainer.getContainer(game.level);
        return container != null && !container.getAllSubLevels().isEmpty();
    }

    private void position(Minecraft game, Pose pose) {
        var player = game.player;
        player.setPos(pose.posX(), pose.posY(), pose.posZ());
        player.setYRot(pose.yaw());
        player.setXRot(pose.pitch());
        player.setOldPosAndRot();
    }
}
