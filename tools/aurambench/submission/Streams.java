import java.nio.ByteBuffer;
import java.util.Locale;
import static org.lwjgl.opengl.GL46C.*;

final class Streams {
    private static final int SIZE = 8 * 1024 * 1024;
    private static final int WORD = 0x41555241;
    private static int upload, download, scratch;
    private static ByteBuffer read, write;

    static void setup() {
        upload = glCreateBuffers();
        glNamedBufferStorage(upload, SIZE, GL_CLIENT_STORAGE_BIT | GL_MAP_PERSISTENT_BIT | GL_MAP_WRITE_BIT);
        write = glMapNamedBufferRange(upload, 0, SIZE,
                GL_MAP_WRITE_BIT | GL_MAP_PERSISTENT_BIT | GL_MAP_UNSYNCHRONIZED_BIT
                        | GL_MAP_FLUSH_EXPLICIT_BIT);
        download = glCreateBuffers();
        glNamedBufferStorage(download, SIZE, GL_MAP_PERSISTENT_BIT | GL_MAP_READ_BIT);
        read = glMapNamedBufferRange(download, 0, SIZE, GL_MAP_READ_BIT | GL_MAP_PERSISTENT_BIT);
        scratch = glCreateBuffers();
        glNamedBufferStorage(scratch, SIZE, 0);
        for (int offset = 0; offset < SIZE; offset += 4) write.putInt(offset, offset ^ WORD);
        glFlushMappedNamedBufferRange(upload, 0, SIZE);
        Replay.check("stream setup");
    }

    private static void copies(String kind, int pieces) {
        int size = SIZE / pieces;
        int offset = kind.equals("roundtrip") ? SIZE / 2 : 0;
        glMemoryBarrier(GL_BUFFER_UPDATE_BARRIER_BIT);
        for (int index = 0; index < pieces; index++) {
            int from = size * index;
            glCopyNamedBufferSubData(upload, scratch, from, from, size);
        }
        glMemoryBarrier(GL_BUFFER_UPDATE_BARRIER_BIT);
        for (int index = 0; index < pieces; index++) {
            int from = size * index;
            glCopyNamedBufferSubData(kind.equals("roundtrip") ? scratch : FenceCopy.source, download,
                    (from + offset) % SIZE, from, size);
        }
        glMemoryBarrier(GL_CLIENT_MAPPED_BUFFER_BARRIER_BIT | GL_BUFFER_UPDATE_BARRIER_BIT);
    }

    private static int poll(long sync, String api) {
        return switch (api) {
            case "status" -> glGetSynci(sync, GL_SYNC_STATUS, null);
            case "wait" -> glClientWaitSync(sync, 0, 0);
            case "flush" -> glClientWaitSync(sync, GL_SYNC_FLUSH_COMMANDS_BIT, 0);
            default -> -1;
        };
    }

    static void trial(String kind, int pieces, String order, String api, int repeat) {
        int marker = 0x20000000 + FenceCopy.sequence;
        write.putInt(0, marker);
        glFlushMappedNamedBufferRange(upload, 0, 4);
        long sync = glFenceSync(GL_SYNC_GPU_COMMANDS_COMPLETE, 0);
        glFlush();
        long deadline = System.nanoTime() + 1_000_000_000L;
        while (glGetSynci(sync, GL_SYNC_STATUS, null) != GL_SIGNALED) {
            if (System.nanoTime() > deadline)
                throw new AssertionError("old fence");
        }
        long start = System.nanoTime();
        if (!order.equals("first")) {
            FenceCopy.burst(8);
            copies(kind, pieces);
        }
        if (order.equals("new")) {
            glDeleteSync(sync);
            sync = glFenceSync(GL_SYNC_GPU_COMMANDS_COMPLETE, 0);
        }
        long before = System.nanoTime();
        int status = poll(sync, api);
        long after = System.nanoTime();
        if (order.equals("first")) {
            FenceCopy.burst(8);
            copies(kind, pieces);
        }
        long issued = System.nanoTime();
        long completion = glFenceSync(GL_SYNC_GPU_COMMANDS_COMPLETE, 0);
        int result = glClientWaitSync(completion, GL_SYNC_FLUSH_COMMANDS_BIT, 2_000_000_000L);
        long end = System.nanoTime();
        if (status == GL_WAIT_FAILED || (result != GL_ALREADY_SIGNALED && result != GL_CONDITION_SATISFIED))
            throw new AssertionError("wait " + result);
        if (!order.equals("new") && status != -1 && status != GL_ALREADY_SIGNALED
                && status != GL_CONDITION_SATISFIED && status != GL_SIGNALED)
            throw new AssertionError("old fence status " + status);
        glDeleteSync(sync);
        glDeleteSync(completion);
        for (int offset : new int[] {0, SIZE / 2 - 4, SIZE / 2, SIZE - 4}) {
            int shifted = (offset + SIZE / 2) % SIZE;
            int expected = kind.equals("roundtrip") ? (shifted == 0 ? marker : shifted ^ WORD)
                                                    : (offset / 4) ^ FenceCopy.sequence;
            if (read.getInt(offset) != expected)
                throw new AssertionError("stream " + kind + " @" + offset + " read " + read.getInt(offset)
                        + " expected " + expected);
        }
        FenceCopy.verify(8);
        if (repeat >= 0)
            System.out.printf(Locale.ROOT, "%s,%d,%s,%s,%d,%d,%d,%d,%d,%d%n", kind, pieces, api, order,
                    repeat, status, after - before, issued - start - (after - before), end - issued,
                    end - start);
    }

    static void run() {
        setup();
        System.out.println("kind,pieces,api,order,repeat,status,poll_ns,issue_ns,drain_ns,total_ns");
        String[] apis = {"none", "status", "wait", "flush"};
        for (int repeat = -3; repeat < 16; ++repeat)
            for (String kind : new String[] {"roundtrip", "compute"})
                for (int pieces : new int[] {2, 32, 512})
                    for (int index = 0; index < apis.length; index++)
                        for (String order : new String[] {"first", "last", "new"})
                            trial(kind, pieces, order, apis[Math.floorMod(index + repeat, apis.length)],
                                    repeat);
        if (!glUnmapNamedBuffer(download) || !glUnmapNamedBuffer(upload))
            throw new AssertionError("unmap");
        glDeleteBuffers(download);
        glDeleteBuffers(upload);
        glDeleteBuffers(scratch);
        Replay.check("stream close");
    }
}
