import java.nio.ByteBuffer;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;
import static org.lwjgl.opengl.GL46C.*;

public final class Transfer {
    private static final int SIZE = 8 * 1024 * 1024;
    private static final int UPLOAD_SEED = 0x2b5f4000;
    private static int upload, download, scratch;
    private static ByteBuffer write, read;
    private enum Path { DSA, BIND, MERGE }
    private enum Direction { UPLOAD, DOWNLOAD, LOCAL }

    private static void copy(Path path, int from, int to, int size, int pieces, boolean scatter) {
        glMemoryBarrier(GL_BUFFER_UPDATE_BARRIER_BIT);
        if (path == Path.BIND) {
            glBindBuffer(GL_COPY_READ_BUFFER, from);
            glBindBuffer(GL_COPY_WRITE_BUFFER, to);
        }
        int block = size / pieces;
        for (int index = 0; index < pieces;) {
            int source = index * block;
            int start = scatter ? (index ^ 1) * block : source;
            int count = 1;
            if (path == Path.MERGE) {
                while (index + count < pieces) {
                    int next = index + count;
                    if ((scatter ? (next ^ 1) : next) * block != start + count * block)
                        break;
                    ++count;
                }
            }
            if (path == Path.BIND)
                glCopyBufferSubData(GL_COPY_READ_BUFFER, GL_COPY_WRITE_BUFFER, source, start, count * block);
            else
                glCopyNamedBufferSubData(from, to, source, start, count * block);
            index += count;
        }
        if (path == Path.BIND) {
            glBindBuffer(GL_COPY_READ_BUFFER, FenceCopy.source);
            glBindBuffer(GL_COPY_WRITE_BUFFER, FenceCopy.target);
        }
        glMemoryBarrier(
                GL_BUFFER_UPDATE_BARRIER_BIT | (to == download ? GL_CLIENT_MAPPED_BUFFER_BARRIER_BIT : 0));
    }

    private static void trial(
            Path path, Direction direction, int size, int pieces, boolean scatter, int round) {
        int from = direction == Direction.UPLOAD ? upload : FenceCopy.source;
        int to = direction == Direction.DOWNLOAD ? download : scratch;
        int marker = UPLOAD_SEED + FenceCopy.sequence;
        int block = size / pieces;
        if (from == upload) {
            for (int offset = 0; offset < size; offset += block) write.putInt(offset, marker ^ offset);
            glFlushMappedNamedBufferRange(upload, 0, size);
        }
        long start = System.nanoTime();
        FenceCopy.burst(0);
        long before = System.nanoTime();
        copy(path, from, to, size, pieces, scatter);
        long issued = System.nanoTime();
        long fence = glFenceSync(GL_SYNC_GPU_COMMANDS_COMPLETE, 0);
        int result = glClientWaitSync(fence, GL_SYNC_FLUSH_COMMANDS_BIT, 2_000_000_000L);
        long end = System.nanoTime();
        if (result != GL_ALREADY_SIGNALED && result != GL_CONDITION_SATISFIED)
            throw new AssertionError("failed " + result);
        glDeleteSync(fence);
        if (to != download) {
            glCopyNamedBufferSubData(to, download, 0, 0, size);
            glMemoryBarrier(GL_CLIENT_MAPPED_BUFFER_BARRIER_BIT);
            glFinish();
        }
        for (int index = 0; index < pieces; ++index) {
            int source = index * block;
            int dest = (scatter ? index ^ 1 : index) * block;
            for (int delta : new int[] {0, block - 4}) {
                int expected = from == upload ? (delta == 0 ? marker : UPLOAD_SEED) ^ (source + delta)
                                              : (source + delta) / 4 ^ FenceCopy.sequence;
                if (read.getInt(dest + delta) != expected)
                    throw new AssertionError(direction + " " + path + " " + index + " " + delta);
            }
        }
        FenceCopy.verify(0);
        if (round >= 0)
            System.out.printf("%d,%s,%s,%d,%d,%b,%d,%d,%d%n", round, direction, path, size, pieces, scatter,
                    issued - before, end - issued, end - start);
    }

    public static void run() {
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
        for (int offset = 0; offset < SIZE; offset += 4) write.putInt(offset, UPLOAD_SEED ^ offset);
        glFlushMappedNamedBufferRange(upload, 0, SIZE);
        Replay.check("transfer setup");
        var order = new ArrayList<>(List.of(Path.values()));
        System.out.println("round,direction,path,size,pieces,scatter,issue_ns,drain_ns,total_ns");
        for (int round = -2; round < 9; ++round) {
            for (Direction direction : Direction.values()) {
                for (int size : new int[] {65536, SIZE}) {
                    for (int pieces : new int[] {1, 16, 128}) {
                        for (boolean scatter : new boolean[] {false, true}) {
                            if (pieces == 1 && scatter)
                                continue;
                            Collections.rotate(order, 1);
                            for (Path path : order) trial(path, direction, size, pieces, scatter, round);
                        }
                    }
                }
            }
        }
        if (!glUnmapNamedBuffer(download) || !glUnmapNamedBuffer(upload))
            throw new AssertionError("unmap");
        glDeleteBuffers(download);
        glDeleteBuffers(upload);
        glDeleteBuffers(scratch);
        Replay.check("transfer close");
    }
}
