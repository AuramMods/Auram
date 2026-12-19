package entry;

import art.arcane.auram.client.launch.ClientLoadingProgress;
import art.arcane.auram.origin.OriginApi;
import art.arcane.auram.origin.OriginNetwork;
import java.io.IOException;
import java.io.PrintWriter;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Arrays;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.locks.LockSupport;
import net.minecraft.client.Minecraft;
import net.minecraft.client.gui.components.Button;
import net.minecraft.client.gui.screens.*;
import net.minecraft.client.gui.screens.worldselection.CreateWorldScreen;
import net.minecraft.client.multiplayer.ServerData;
import net.minecraft.client.multiplayer.resolver.ServerAddress;
import net.minecraft.network.chat.Component;
import net.minecraftforge.client.event.RenderLevelStageEvent;
import net.minecraftforge.client.event.ScreenEvent;
import net.minecraftforge.event.TickEvent;
import net.minecraftforge.eventbus.api.SubscribeEvent;
import net.minecraftforge.fml.common.Mod;
import org.lwjgl.glfw.GLFW;
import org.lwjgl.opengl.GL30C;
import org.lwjgl.system.MemoryStack;

@Mod("entryprobe")
@Mod.EventBusSubscriber(modid = "entryprobe")
public final class EntryProbe {
    private record Frame(int attempt, long number, float value, boolean playable) {}
    private static final String[] steps = System.getProperty("entry.steps", "open").split(",");
    private static final ConcurrentHashMap<Long, Frame> submitted = new ConcurrentHashMap<>();
    private static final ThreadLocal<Frame> swapping = new ThreadLocal<>();
    private static PrintWriter trace;
    private static volatile Object currentSampler;
    private static volatile boolean active;
    private static volatile long last, finished;
    private static long frameId, resume, choosing, nextPixels, heartbeatStart;
    private static int attempt, stepIndex, width, retries;
    private static boolean driving, prepared;
    private static float previous;
    private static Frame pending;
    private static Thread render;

    private static synchronized void event(String kind, Object data) {
        trace.println(System.nanoTime() + " " + attempt + " " + kind + " " + data);
    }

    private static void watchdog() {
        int samples = 0;
        while (true) {
            LockSupport.parkNanos(200_000_000L);
            if (active && samples < 6000 && System.nanoTime() - last > 400_000_000L) {
                samples++;
                StringBuilder stack = new StringBuilder(render.getState().name());
                Arrays.stream(render.getStackTrace()).limit(65).forEach(frame -> stack.append(' ').append(frame));
                if (active) event("stack", stack);
            }
            trace.flush();
        }
    }

    public static void sampler(Object sampler) { currentSampler = sampler; }
    public static void heartbeat() { if (active) heartbeatStart = System.nanoTime(); }
    public static void cost(boolean shown) {
        if (active) event("heartbeat", shown + " " + (System.nanoTime() - heartbeatStart));
    }
    @SubscribeEvent public static void screen(ScreenEvent.Opening event) {
        if (active) event("screen", event.getNewScreen() == null ? "none" : event.getNewScreen().getClass().getName());
    }
    public static void phase(Object phase) { if (active) event("phase", phase); }
    public static void published(Object sampler, float value) {
        if (active && sampler == currentSampler && value != previous) {
            previous = value;
            event("publish", value);
        }
    }

    public static void bar(float value) {
        if (active) pending = new Frame(attempt, ++frameId, value, false);
    }

    @SubscribeEvent public static void world(RenderLevelStageEvent event) {
        if (!active || event.getStage() != RenderLevelStageEvent.Stage.AFTER_LEVEL) return;
        var game = Minecraft.getInstance();
        if (game.screen == null && game.getOverlay() == null && game.player != null && game.level != null
                && game.level.hasChunkAt(game.player.blockPosition())) {
            pending = new Frame(attempt, ++frameId, 1, true);
        }
    }

    public static void submit(long sequence) {
        if (!active || pending == null) return;
        submitted.put(sequence, pending);
        pending = null;
    }

    public static void beforeSwap(Object kind, long sequence) {
        if (!active || !kind.toString().equals("REAL")) return;
        Frame frame = submitted.remove(sequence);
        if (Boolean.getBoolean("auramflow.disable")) {
            frame = pending;
            pending = null;
        }
        capture(frame);
    }

    public static void direct(float progress) {
        if (active) capture(new Frame(attempt, ++frameId, progress, false));
    }

    private static void capture(Frame frame) {
        if (frame == null || frame.attempt != attempt) return;
        swapping.set(frame);
        if (frame.playable || System.nanoTime() < nextPixels) return;
        long start = System.nanoTime();
        nextPixels = start + 500_000_000L;
        int read = GL30C.glGetInteger(GL30C.GL_READ_FRAMEBUFFER_BINDING);
        try (var stack = MemoryStack.stackPush()) {
            var row = stack.malloc(width * 4);
            GL30C.glBindFramebuffer(GL30C.GL_READ_FRAMEBUFFER, 0);
            GL30C.glReadPixels(0, 0, width, 1, GL30C.GL_RGBA, GL30C.GL_UNSIGNED_BYTE, row);
            int white = 0, gray = 0;
            for (int pos = 0; pos < width; pos++) {
                int rgb = row.getInt(pos * 4) & 0xffffff;
                if (rgb == 0xffffff) white++;
                if (rgb == 0x505050) gray++;
            }
            event("pixels", frame.number + " " + white + " " + gray + " " + width);
        } finally {
            GL30C.glBindFramebuffer(GL30C.GL_READ_FRAMEBUFFER, read);
            event("readback", System.nanoTime() - start);
        }
    }

    public static void directDone() { if (active) swapped(GLFW.glfwGetError(null) == 0); }

    public static void swapped(boolean success) {
        if (!active) return;
        Frame frame = swapping.get();
        swapping.remove();
        if (!success || frame == null || frame.attempt != attempt) return;
        last = System.nanoTime();
        event(frame.playable ? "play" : "frame", frame.number + " " + frame.value);
        if (frame.playable) {
            active = false;
            finished = last;
            trace.flush();
        }
    }

    private static void begin(String step) {
        submitted.clear();
        pending = null;
        currentSampler = null;
        previous = 0;
        choosing = 0;
        retries = 0;
        attempt++;
        last = System.nanoTime();
        event("start", step);
        active = true;
    }

    private static Button button(Screen screen) {
        return screen.children().stream().filter(Button.class::isInstance).map(Button.class::cast)
                .filter(button -> button.active).findFirst().orElseThrow();
    }

    private static void drive(Minecraft game, long now) throws IOException {
        if (game.getOverlay() != null || now < resume) return;
        if (active) {
            if (game.screen instanceof DisconnectedScreen screen) {
                event("failed", screen.getTitle().getString());
                active = false;
                game.setScreen(new TitleScreen());
                resume = now + 3_000_000_000L;
            } else if (game.screen instanceof ConfirmScreen screen) {
                event("confirm", screen.getTitle().getString());
                button(screen).onPress();
            } else if (game.screen != null && game.screen.getClass().getSimpleName().equals("OriginScreen")) {
                var connection = game.getConnection().getConnection();
                var state = OriginNetwork.clientState(connection);
                if (choosing == Long.MAX_VALUE && state != null && state.status() == OriginNetwork.Status.TRY_AGAIN && retries < 3) {
                    event("origin", "retry " + ++retries);
                    choosing = 0;
                }
                if (choosing == 0) {
                    choosing = now;
                    event("origin", "begin");
                    OriginNetwork.choose(connection, OriginNetwork.Action.BEGIN, OriginApi.KITCHEN_SINK);
                } else if (now - choosing > 2_400_000_000L) {
                    choosing = Long.MAX_VALUE;
                    event("origin", "confirm");
                    OriginNetwork.choose(connection, OriginNetwork.Action.CONFIRM, OriginApi.KITCHEN_SINK);
                }
            }
            return;
        }
        if (finished != 0) {
            if (now - finished < 4_000_000_000L) return;
            Path cache = Path.of("config/auram/emc/cache/economy.json.gz");
            if (game.hasSingleplayerServer() && Files.isRegularFile(cache)) {
                Files.copy(cache, Path.of("../mapping-" + attempt + ".json.gz"));
            }
            finished = 0;
            if (game.level == null) {
                event("lost", "level closed before driver disconnect");
            } else {
                game.level.disconnect();
                game.clearLevel();
            }
            game.setScreen(new TitleScreen());
            resume = System.nanoTime() + 3_000_000_000L;
            return;
        }
        if (prepared && game.screen instanceof CreateWorldScreen screen) {
            prepared = false;
            screen.getUiState().setSeed("104729");
            begin("create");
            screen.keyPressed(GLFW.GLFW_KEY_ENTER, 0, 0);
            return;
        }
        if (!(game.screen instanceof TitleScreen)) return;
        if (trace == null) {
            trace = new PrintWriter(Files.newBufferedWriter(Path.of("../entry.log")));
            render = Thread.currentThread();
            width = game.getWindow().getWidth();
            var watchdog = new Thread(EntryProbe::watchdog, "Entry watchdog");
            watchdog.setDaemon(true);
            watchdog.start();
            resume = now + 3_000_000_000L;
            return;
        }
        if (stepIndex == steps.length) {
            event("done", ClientLoadingProgress.current() == null);
            trace.flush();
            game.stop();
            return;
        }
        String step = steps[stepIndex++];
        if (step.equals("create")) {
            begin("prepare");
            prepared = true;
            CreateWorldScreen.openFresh(game, new TitleScreen());
            event("prepared", game.screen.getClass().getName());
            active = false;
            return;
        }
        begin(step);
        if (step.equals("open") || step.equals("warm")) {
            ClientLoadingProgress.loadWorld();
            game.forceSetScreen(new GenericDirtMessageScreen(Component.translatable("selectWorld.data_read")));
            game.createWorldOpenFlows().loadLevel(new TitleScreen(), "ShaderLab");
        } else {
            String remote = "127.0.0.1:" + (step.equals("fail") ? "1" : System.getProperty("entry.port"));
            ConnectScreen.startConnecting(new TitleScreen(), game, ServerAddress.parseString(remote),
                    new ServerData("Entry test", remote, false), false);
            if (step.equals("cancel")) {
                button(game.screen).onPress();
                event("cancel", ClientLoadingProgress.current() == null);
                active = false;
                resume = now + 3_000_000_000L;
            }
        }
    }

    @SubscribeEvent public static void tick(TickEvent.ClientTickEvent tick) throws IOException {
        if (driving || tick.phase != TickEvent.Phase.END) return;
        driving = true;
        try { drive(Minecraft.getInstance(), System.nanoTime()); }
        finally { driving = false; }
    }
}
