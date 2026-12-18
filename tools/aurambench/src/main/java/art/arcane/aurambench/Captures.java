package art.arcane.aurambench;

import art.arcane.auramflow.FrameMeter;
import org.lwjgl.system.MemoryUtil;

import javax.imageio.ImageIO;
import java.awt.image.BufferedImage;
import java.io.IOException;
import java.io.UncheckedIOException;
import java.nio.ByteBuffer;
import java.nio.file.Path;
import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Map;
import java.util.concurrent.CompletableFuture;
import java.util.concurrent.TimeUnit;

import static org.lwjgl.opengl.GL32C.*;

public final class Captures {
    private record Shot(String file, String label, long markerMs, long timeNs, long sourceNs, Pose routePose,
                        long frameId, FrameMeter.Kind kind, float phase) {}
    private record Read(int buffer, long fence, Shot shot) {}
    private static volatile Captures active;
    private final ArrayDeque<Read> pending = new ArrayDeque<>();
    private final ArrayList<CompletableFuture<Shot>> writes = new ArrayList<>();
    private final Bench bench;
    private final Scene scene;
    private final Window window;
    private final Path folder;
    private final int width, height, bytes;
    private int marker, dropped;
    private long pair = -1, interpolation = -1;

    private Captures(Bench bench, Window window, int width, int height) {
        this.bench = bench;
        this.scene = bench.scene();
        this.window = window;
        this.folder = bench.file(bench.local(""));
        this.width = width;
        this.height = height;
        bytes = Math.multiplyExact(Math.multiplyExact(width, height), 4);
    }

    static void open(Bench bench, Window window, int width, int height) {
        active = new Captures(bench, window, width, height);
    }

    public static void beforeSwap(FrameMeter.Kind kind, long id, long renderStart, float phase) {
        var current = active;
        if (current != null) current.copy(kind, id, renderStart, phase);
    }

    private synchronized void copy(FrameMeter.Kind kind, long id, long renderStart, float phase) {
        if (active != this) return;
        while (!pending.isEmpty()) {
            var read = pending.peek();
            int status = glClientWaitSync(read.fence, 0, 0);
            if (status == GL_TIMEOUT_EXPIRED) break;
            pending.remove();
            try {
                if (status == GL_WAIT_FAILED) { dropped++; continue; }
                var pixels = MemoryUtil.memAlloc(bytes);
                int old = glGetInteger(GL_PIXEL_PACK_BUFFER_BINDING);
                glBindBuffer(GL_PIXEL_PACK_BUFFER, read.buffer);
                glGetBufferSubData(GL_PIXEL_PACK_BUFFER, 0, pixels);
                glBindBuffer(GL_PIXEL_PACK_BUFFER, old);
                writes.add(CompletableFuture.supplyAsync(() -> save(read.shot, pixels)));
            } finally {
                release(read);
            }
        }
        long now = bench.now();
        if (!window.contains(now) || kind == FrameMeter.Kind.REPEAT) return;
        boolean real = kind == FrameMeter.Kind.REAL;
        int index;
        if (!real && id == pair && marker > 0) {
            index = marker - 1;
            pair = -1;
        } else {
            if (marker == scene.captures().size() || now - window.startNs() < scene.captures().get(marker).atMs() * 1_000_000) return;
            index = marker;
            if (real) {
                pair = id == interpolation ? -1 : id;
                interpolation = -1;
                marker++;
            } else {
                if (phase >= 0 || interpolation != -1) return;
                interpolation = id;
            }
        }
        if (bytes > 128 * 1024 * 1024 || pending.size() + writes.stream().filter(task -> !task.isDone()).count() >= 4) {
            dropped++;
            return;
        }
        var cue = scene.captures().get(index);
        long source = bench.align(renderStart);
        var shot = new Shot((index + 1) + "-" + cue.label() + "-" + kind + ".png", cue.label(), cue.atMs(), now, source,
                scene.at(Math.max(0, source - window.startNs())), id, kind, phase);
        int old = glGetInteger(GL_PIXEL_PACK_BUFFER_BINDING);
        int read = glGetInteger(GL_READ_FRAMEBUFFER_BINDING);
        int buffer = glGenBuffers();
        glBindFramebuffer(GL_READ_FRAMEBUFFER, 0);
        int prior = glGetInteger(GL_READ_BUFFER);
        int alignment = glGetInteger(GL_PACK_ALIGNMENT);
        int rowLength = glGetInteger(GL_PACK_ROW_LENGTH);
        glPixelStorei(GL_PACK_ALIGNMENT, 4);
        glPixelStorei(GL_PACK_ROW_LENGTH, 0);
        glReadBuffer(GL_BACK);
        glBindBuffer(GL_PIXEL_PACK_BUFFER, buffer);
        glBufferData(GL_PIXEL_PACK_BUFFER, bytes, GL_STREAM_READ);
        glReadPixels(0, 0, width, height, GL_RGBA, GL_UNSIGNED_BYTE, 0L);
        pending.add(new Read(buffer, glFenceSync(GL_SYNC_GPU_COMMANDS_COMPLETE, 0), shot));
        glBindBuffer(GL_PIXEL_PACK_BUFFER, old);
        glReadBuffer(prior);
        glPixelStorei(GL_PACK_ALIGNMENT, alignment);
        glPixelStorei(GL_PACK_ROW_LENGTH, rowLength);
        glBindFramebuffer(GL_READ_FRAMEBUFFER, read);
    }

    private Shot save(Shot shot, ByteBuffer pixels) {
        try {
            var image = new BufferedImage(width, height, BufferedImage.TYPE_INT_RGB);
            int[] row = new int[width];
            for (int line = height - 1; line >= 0; line--) {
                for (int column = 0; column < width; column++) {
                    row[column] = (pixels.get() & 255) << 16 | (pixels.get() & 255) << 8 | (pixels.get() & 255);
                    pixels.get();
                }
                image.setRGB(0, line, width, 1, row, 0, width);
            }
            if (!ImageIO.write(image, "png", folder.resolve(shot.file).toFile())) throw new IOException("No PNG writer");
            return shot;
        } catch (IOException failure) {
            throw new UncheckedIOException(failure);
        } finally {
            MemoryUtil.memFree(pixels);
        }
    }

    private static void release(Read read) {
        glDeleteSync(read.fence);
        glDeleteBuffers(read.buffer);
    }

    static void close() {
        var current = active;
        active = null;
        if (current != null) current.flush();
    }

    private synchronized void flush() {
        pending.forEach(Captures::release);
        var shots = writes.stream().map(task -> task.orTimeout(30, TimeUnit.SECONDS).join()).toList();
        long expected = scene.captures().stream().filter(cue -> cue.atMs() < bench.take().durationMs()).count();
        bench.write(bench.local("captures"), Map.of("shots", shots, "expected", expected, "lost", dropped + pending.size()));
    }
}
