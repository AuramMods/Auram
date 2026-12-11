package dev.auram.bliss.qa;

import java.awt.image.BufferedImage;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;
import java.util.Optional;
import java.util.concurrent.CompletableFuture;
import java.util.concurrent.CompletionException;
import java.util.concurrent.Executor;
import javax.imageio.ImageIO;
import net.minecraft.client.Minecraft;
import net.minecraft.util.RandomSource;
import net.minecraft.world.level.Level;
import org.lwjgl.glfw.GLFW;
import org.lwjgl.glfw.GLFWVidMode;
import org.lwjgl.system.MemoryStack;
import org.lwjgl.system.MemoryUtil;

import static org.lwjgl.opengl.GL41C.*;

public final class SceneChecks {
    private static final int[] PACK_FIELDS = {
        GL_PACK_ALIGNMENT, GL_PACK_ROW_LENGTH, GL_PACK_SKIP_ROWS, GL_PACK_SKIP_PIXELS
    };
    private static PortalCapture portalCapture;

    private SceneChecks() {}

    private static Object client() throws ReflectiveOperationException {
        return Class.forName("net.minecraft.client.Minecraft").getMethod("m_91087_").invoke(null);
    }

    public static String dimension() throws ReflectiveOperationException {
        var client = client();
        var level = client.getClass().getField("f_91073_").get(client);
        if (level == null) return "none";
        var key = level.getClass().getMethod("m_46472_").invoke(level);
        return key.getClass().getMethod("m_135782_").invoke(key).toString();
    }

    public static void movePlayer(String position) {
        String[] coordinates = position.split("\\s+");
        if (coordinates.length != 3) throw new IllegalArgumentException("Expected X Y Z");
        var player = Minecraft.m_91087_().f_91074_;
        player.m_7678_(Double.parseDouble(coordinates[0]), Double.parseDouble(coordinates[1]),
            Double.parseDouble(coordinates[2]), player.m_146908_(), player.m_146909_());
    }

    /** Send the fixture's movement in this presentation, including immediately after changing dimensions. */
    public static void portalStep(String position) {
        var client = Minecraft.m_91087_();
        var player = client.f_91074_;
        System.out.println("QA_PORTAL_STEP dimension=" + player.m_9236_().m_46472_().m_135782_()
            + " from=" + player.m_20182_() + " to=" + position);
        movePlayer(position);
        player.f_108617_.m_104955_(new net.minecraft.network.protocol.game.ServerboundMovePlayerPacket.Pos(
            player.m_20185_(), player.m_20186_(), player.m_20189_(), player.m_20096_()));
    }

    public static void watchPortalFrame(String argument) throws ReflectiveOperationException {
        String[] settings = argument.split("\\s+");
        if (settings.length != 2 || !List.of("open", "steady", "close", "idle").contains(settings[1])) {
            throw new IllegalArgumentException("Expected capture label and open, steady, close or idle");
        }
        var lighting = Class.forName("art.arcane.portalforge.BlissPortalLighting");
        portalCapture = new PortalCapture(settings[0], settings[1], lighting);
    }

    public static void pollPortalFrame() throws Exception {
        if (portalCapture == null) return;
        var request = portalCapture;
        var lighting = request.lighting();
        boolean present = (boolean) lighting.getMethod("available").invoke(null);
        boolean previous = (boolean) lighting.getMethod("historyAvailable").invoke(null);
        String state = present ? (previous ? "steady" : "open") : (previous ? "close" : "idle");
        if (!state.equals(request.state())) return;
        portalCapture = null;
        int owners = present ? (int) lighting.getMethod("ownerTexture").invoke(null) : 0;
        int history = previous ? (int) lighting.getMethod("previousOwnerTexture").invoke(null) : 0;
        if ((present && !glIsTexture(owners)) || (previous && !glIsTexture(history)) || (present && owners == history)) {
            throw new IllegalStateException("Invalid portal ownership textures for " + request.label());
        }
        capture(request.label());
        System.out.printf("QA_PORTAL_FRAME %s state=%s owners=%d previous=%d%n", request.label(), state, owners, history);
    }

    private record PortalCapture(String label, String state, Class<?> lighting) {}

    public static void portalLayer(String argument) throws ReflectiveOperationException {
        String[] settings = argument.split("\\s+");
        if (settings.length != 3 && settings.length != 5) {
            throw new IllegalArgumentException("Expected capture label and framebuffer X Y, with optional width and height");
        }
        int x = Integer.parseInt(settings[1]), y = Integer.parseInt(settings[2]);
        int width = settings.length == 5 ? Integer.parseInt(settings[3]) : 1;
        int height = settings.length == 5 ? Integer.parseInt(settings[4]) : 1;
        if (width <= 0 || height <= 0 || (long) width * height > 2048) {
            throw new IllegalArgumentException("Sample rectangle must contain 1 to 2048 pixels");
        }
        int size = width * height;
        var lighting = Class.forName("art.arcane.portalforge.BlissPortalLighting");
        int owners = (int) lighting.getMethod("ownerTexture").invoke(null);
        int opticalDepth = (int) lighting.getMethod("translucentOpticalDepth").invoke(null);
        if (!glIsTexture(owners) || !glIsTexture(opticalDepth)) {
            throw new IllegalStateException("Portal layer textures are unavailable");
        }
        int previousFramebuffer = glGetInteger(GL_READ_FRAMEBUFFER_BINDING);
        int previousBuffer = glGetInteger(GL_PIXEL_PACK_BUFFER_BINDING);
        int framebuffer = glGenFramebuffers();
        int[] pack = new int[PACK_FIELDS.length];
        for (int i = 0; i < pack.length; i++) {
            pack[i] = glGetInteger(PACK_FIELDS[i]);
            glPixelStorei(PACK_FIELDS[i], i == 0 ? 1 : 0);
        }
        try (var stack = MemoryStack.stackPush()) {
            glBindBuffer(GL_PIXEL_PACK_BUFFER, 0);
            glBindFramebuffer(GL_READ_FRAMEBUFFER, framebuffer);
            glReadBuffer(GL_COLOR_ATTACHMENT0);
            var owner = stack.callocInt(size);
            var layer = stack.callocFloat(size * 4);
            glFramebufferTexture2D(GL_READ_FRAMEBUFFER, GL_COLOR_ATTACHMENT0, GL_TEXTURE_2D, owners, 0);
            glReadPixels(x, y, width, height, GL_RED_INTEGER, GL_UNSIGNED_INT, owner);
            glFramebufferTexture2D(GL_READ_FRAMEBUFFER, GL_COLOR_ATTACHMENT0, GL_TEXTURE_2D, opticalDepth, 0);
            glReadPixels(x, y, width, height, GL_RGBA, GL_FLOAT, layer);
            int covered = 0;
            int wet = 0;
            float water = 0.0F;
            float tau = 0.0F;
            for (int pixel = 0; pixel < size; pixel++) {
                if (owner.get(pixel) == 0) continue;
                covered++;
                float thickness = layer.get(pixel * 4 + 3);
                if (thickness > 0.01F) wet++;
                water = Math.max(water, thickness);
                tau = Math.max(tau, layer.get(pixel * 4));
            }
            System.out.printf(java.util.Locale.ROOT,
                "QA_PORTAL_LAYER %s covered=%d wet=%d opticalDepth=%.6f water=%.6f gl=%d%n",
                settings[0], covered, wet, tau, water, glGetError());
        } finally {
            glBindFramebuffer(GL_READ_FRAMEBUFFER, previousFramebuffer);
            glBindBuffer(GL_PIXEL_PACK_BUFFER, previousBuffer);
            glDeleteFramebuffers(framebuffer);
            for (int i = 0; i < pack.length; i++) glPixelStorei(PACK_FIELDS[i], pack[i]);
        }
    }

    public static CompletableFuture<Void> command(String statement) throws ReflectiveOperationException {
        return commands(List.of(statement));
    }

    public static CompletableFuture<Void> commands(List<String> statements) throws ReflectiveOperationException {
        var client = client();
        var server = client.getClass().getMethod("m_91092_").invoke(client);
        return CompletableFuture.runAsync(() -> {
            try {
                var commands = server.getClass().getMethod("m_129892_").invoke(server);
                var source = server.getClass().getMethod("m_129893_").invoke(server);
                var execute = commands.getClass().getMethod("m_230957_", source.getClass(), String.class);
                for (String statement : statements) {
                    if (statement.isBlank() || statement.startsWith("#")) continue;
                    int result = (int) execute.invoke(commands, source, statement);
                    if (result == 0 && (statement.contains("tp @p") || statement.startsWith("execute if ")
                            || statement.startsWith("execute unless "))) {
                        throw new IllegalStateException("Command failed: " + statement);
                    }
                }
            } catch (ReflectiveOperationException error) {
                throw new CompletionException(error);
            }
        }, (Executor) server);
    }

    public static void world(String action) throws ReflectiveOperationException {
        var client = client();
        var screen = Class.forName("net.minecraft.client.gui.screens.Screen");
        var title = Class.forName("net.minecraft.client.gui.screens.TitleScreen").getConstructor().newInstance();
        if (action.equals("enter")) {
            var opener = client.getClass().getMethod("m_231466_").invoke(client);
            opener.getClass().getMethod("m_233133_", screen, String.class).invoke(opener, title, "ShaderLab");
        } else {
            var level = client.getClass().getField("f_91073_").get(client);
            level.getClass().getMethod("m_7462_").invoke(level);
            client.getClass().getMethod("m_91320_", screen).invoke(client, title);
            client.getClass().getMethod("m_91152_", screen).invoke(client, title);
        }
    }

    public static void mist(String setting) throws ReflectiveOperationException {
        var modState = Class.forName("com.leclowndu93150.thaumaturge.client.warp.WarpFogState");
        modState.getMethod(setting.equals("on") ? "startMist" : "reset").invoke(null);
    }

    public static CompletableFuture<Void> eclipse(String kind) throws ReflectiveOperationException {
        var level = Minecraft.m_91087_().f_91073_;
        var sky = Class.forName("hellfirepvp.astralsorcery.common.constellation.level.LevelSkyHandler");
        var context = ((Optional<?>) sky.getMethod("getContext", Level.class).invoke(null, level)).orElseThrow();
        var handler = context.getClass().getMethod("getCelestialEventHandler").invoke(context);
        boolean solar = kind.equals("solar");
        var event = handler.getClass().getMethod(solar ? "getSolarEclipse" : "getLunarEclipse").invoke(handler);
        var tick = event.getClass().getMethod("tick", Level.class, RandomSource.class, context.getClass());
        var active = event.getClass().getMethod("isActiveNow");
        var seed = (long) event.getClass().getMethod("getSeedModifier").invoke(event);
        var random = context.getClass().getMethod("getRandom", long.class);
        long previous = level.m_46468_();
        long selected = 0;
        try {
            for (int day = 2; day <= 70; day++) {
                long time = day * 24000L + (solar ? 6000 : 18000);
                level.m_104746_(time);
                tick.invoke(event, level, random.invoke(context, seed), context);
                if ((boolean) active.invoke(event)) {
                    selected = time;
                    break;
                }
            }
        } finally {
            level.m_104746_(previous);
        }
        if (selected == 0) throw new IllegalStateException("No " + kind + " eclipse found in Astral's calendar");
        return command("time set " + selected);
    }

    public static void fullscreen(String display) throws ReflectiveOperationException {
        var client = client();
        var window = client.getClass().getMethod("m_91268_").invoke(client);
        var type = window.getClass();
        if (!display.equals("off")) {
            var monitors = GLFW.glfwGetMonitors();
            long selected = 0;
            for (int i = 0; monitors != null && i < monitors.limit(); i++) {
                long monitor = monitors.get(i);
                if (display.equals(GLFW.glfwGetMonitorName(monitor))) selected = monitor;
            }
            if (selected == 0) throw new IllegalStateException("QA display unavailable: " + display);
            var mode = GLFW.glfwGetVideoMode(selected);
            int[] x = new int[1], y = new int[1];
            GLFW.glfwGetMonitorPos(selected, x, y);
            GLFW.glfwSetWindowPos(GLFW.glfwGetCurrentContext(), x[0], y[0]);
            var videoMode = Class.forName("com.mojang.blaze3d.platform.VideoMode");
            type.getMethod("m_85405_", Optional.class).invoke(window,
                    Optional.of(videoMode.getConstructor(GLFWVidMode.class).newInstance(mode)));
        }
        type.getMethod("m_85438_").invoke(window);
    }

    public static void capture(String label) throws Exception {
        if (!label.matches("[a-zA-Z0-9_-]+")) throw new IllegalArgumentException("Invalid capture name: " + label);
        var client = client();
        var target = client.getClass().getMethod("m_91385_").invoke(client);
        var type = target.getClass();
        int framebuffer = type.getField("f_83920_").getInt(target);
        int width = type.getField("f_83915_").getInt(target);
        int height = type.getField("f_83916_").getInt(target);
        int previousFramebuffer = glGetInteger(GL_READ_FRAMEBUFFER_BINDING);
        int previousBuffer = glGetInteger(GL_PIXEL_PACK_BUFFER_BINDING);
        int[] pack = new int[PACK_FIELDS.length];
        for (int i = 0; i < pack.length; i++) {
            pack[i] = glGetInteger(PACK_FIELDS[i]);
            glPixelStorei(PACK_FIELDS[i], i == 0 ? 1 : 0);
        }
        var pixels = MemoryUtil.memAlloc(Math.multiplyExact(Math.multiplyExact(width, height), 4));
        try {
            glBindBuffer(GL_PIXEL_PACK_BUFFER, 0);
            glBindFramebuffer(GL_READ_FRAMEBUFFER, framebuffer);
            glReadPixels(0, 0, width, height, GL_RGBA, GL_UNSIGNED_BYTE, pixels);
            var image = new BufferedImage(width, height, BufferedImage.TYPE_INT_RGB);
            int[] row = new int[width];
            for (int y = 0; y < height; y++) {
                for (int x = 0; x < width; x++) {
                    int index = (y * width + x) * 4;
                    row[x] = (Byte.toUnsignedInt(pixels.get(index)) << 16)
                            | (Byte.toUnsignedInt(pixels.get(index + 1)) << 8)
                            | Byte.toUnsignedInt(pixels.get(index + 2));
                }
                image.setRGB(0, height - 1 - y, width, 1, row, 0, width);
            }
            var directory = Path.of("bliss-frames");
            Files.createDirectories(directory);
            if (!ImageIO.write(image, "png", directory.resolve(label + ".png").toFile())) {
                throw new IllegalStateException("PNG writer unavailable");
            }
        } finally {
            MemoryUtil.memFree(pixels);
            glBindFramebuffer(GL_READ_FRAMEBUFFER, previousFramebuffer);
            glBindBuffer(GL_PIXEL_PACK_BUFFER, previousBuffer);
            for (int i = 0; i < pack.length; i++) glPixelStorei(PACK_FIELDS[i], pack[i]);
        }
    }
}
