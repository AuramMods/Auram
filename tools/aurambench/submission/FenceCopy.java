import java.nio.ByteBuffer;
import java.util.Locale;
import static org.lwjgl.opengl.GL46C.*;

public final class FenceCopy {
    private static final int SIZE = 8 * 1024 * 1024;
    static int source, target;
    private static int program, counts, seed;
    static int sequence;

    static void close() {
        glUseProgram(0);
        glDeleteProgram(program);
        glDeleteBuffers(new int[] {source, target, counts});
        Replay.check("copy close");
    }

    static void setup() {
        program = glCreateProgram();
        Replay.attach(program, GL_COMPUTE_SHADER, """
            #version 430 core
            layout(local_size_x=256) in;
            layout(std430, binding=0) buffer Values { uint values[]; };
            layout(std430, binding=1) buffer Counts { uint count; };
            uniform uint seed;
            void main() {
                uint index = gl_GlobalInvocationID.x;
                values[index] = index ^ seed;
                if (gl_LocalInvocationIndex == 0u) atomicAdd(count, 1u);
            }
            """);
        Replay.link(program);
        seed = glGetUniformLocation(program, "seed");
        glUseProgram(program);
        source = glGenBuffers();
        target = glGenBuffers();
        glBindBuffer(GL_COPY_READ_BUFFER, source);
        glBufferData(GL_COPY_READ_BUFFER, SIZE, GL_DYNAMIC_COPY);
        glBindBufferBase(GL_SHADER_STORAGE_BUFFER, 0, source);
        glBindBuffer(GL_COPY_WRITE_BUFFER, target);
        glBufferData(GL_COPY_WRITE_BUFFER, SIZE, GL_DYNAMIC_COPY);
        counts = glGenBuffers();
        glBindBuffer(GL_SHADER_STORAGE_BUFFER, counts);
        glBufferData(GL_SHADER_STORAGE_BUFFER, new int[] {0}, GL_DYNAMIC_COPY);
        glBindBufferBase(GL_SHADER_STORAGE_BUFFER, 1, counts);
        Replay.check("setup");
    }

    static void burst(int copies) {
        glUniform1ui(seed, ++sequence);
        glDispatchCompute(SIZE / 1024, 1, 1);
        glMemoryBarrier(GL_BUFFER_UPDATE_BARRIER_BIT | GL_SHADER_STORAGE_BARRIER_BIT);
        for (int copy = 0; copy < copies; ++copy)
            glCopyBufferSubData(GL_COPY_READ_BUFFER, GL_COPY_WRITE_BUFFER, 0, 0, SIZE);
    }

    static void verify(int copies) {
        int[] actual = new int[1];
        for (int offset : new int[] {0, SIZE / 2 + 12, SIZE - 4}) {
            glGetBufferSubData(copies == 0 ? GL_COPY_READ_BUFFER : GL_COPY_WRITE_BUFFER, offset, actual);
            if (actual[0] != ((offset / 4) ^ sequence))
                throw new AssertionError("Wrong copy contents: " + actual[0]);
        }
        glGetBufferSubData(GL_SHADER_STORAGE_BUFFER, 0, actual);
        if (actual[0] != sequence * (SIZE / 1024))
            throw new AssertionError("Wrong atomic count: " + actual[0]);
        Replay.check("verify");
    }

    static void trial(String api, String order, int copies, int count, int flags, int repeat) {
        long fence = 0;
        if (!order.equals("pending")) {
            fence = glFenceSync(GL_SYNC_GPU_COMMANDS_COMPLETE, 0);
            glFinish();
        }
        long start = System.nanoTime();
        if (!order.equals("before"))
            burst(copies);
        if (order.equals("pending"))
            fence = glFenceSync(GL_SYNC_GPU_COMMANDS_COMPLETE, 0);
        long begin = System.nanoTime();
        int status = switch (api) {
            case "status" -> glGetSynci(fence, GL_SYNC_STATUS, null);
            case "wait" -> glClientWaitSync(fence, 0, 0L);
            case "flushwait" -> glClientWaitSync(fence, GL_SYNC_FLUSH_COMMANDS_BIT, 0L);
            default -> -1;
        };
        long polled = System.nanoTime();
        if (order.equals("before"))
            burst(copies);
        long issued = System.nanoTime();
        glFinish();
        long end = System.nanoTime();
        glDeleteSync(fence);
        boolean success =
                status == GL_ALREADY_SIGNALED || status == GL_CONDITION_SATISFIED || status == GL_SIGNALED;
        if (status == GL_WAIT_FAILED || (status != -1 && !success && !order.equals("pending")))
            throw new AssertionError("status=" + status);
        verify(copies);
        if (repeat >= 0)
            System.out.printf(Locale.ROOT, "%d,%d,%s,%s,%d,%d,%d,%d,%d,%d,%d%n", count, flags, api, order,
                    copies, repeat, status, polled - begin, issued - start - (polled - begin), end - issued,
                    end - start);
    }

    static void test(int count, int flags) {
        int[] buffers = new int[count];
        ByteBuffer[] mapped = new ByteBuffer[count];
        for (int index = 0; index < count; ++index) {
            buffers[index] = glGenBuffers();
            glBindBuffer(GL_ARRAY_BUFFER, buffers[index]);
            int access = GL_MAP_PERSISTENT_BIT | GL_MAP_COHERENT_BIT | flags;
            glBufferStorage(GL_ARRAY_BUFFER, new int[] {index + 1, 0, 0, 0}, access);
            mapped[index] = glMapBufferRange(GL_ARRAY_BUFFER, 0, 16, access);
            if ((flags & GL_MAP_WRITE_BIT) != 0)
                mapped[index].putInt(0, index + 1);
        }
        Replay.check("map");
        String[] apis = {"none", "status", "wait", "flushwait"};
        for (int repeat = -2; repeat < 12; repeat++) {
            for (int copies : new int[] {0, 1, 16}) {
                for (int arm = 0; arm < apis.length; ++arm) {
                    String api = apis[Math.floorMod(arm + repeat, apis.length)];
                    for (String order : new String[] {"before", "after", "pending"})
                        trial(api, order, copies, count, flags, repeat);
                }
            }
        }
        if ((flags & GL_MAP_READ_BIT) != 0) {
            burst(0);
            for (int index = 0; index < count; ++index) {
                glBindBuffer(GL_COPY_WRITE_BUFFER, buffers[index]);
                glCopyBufferSubData(GL_COPY_READ_BUFFER, GL_COPY_WRITE_BUFFER, index * 32L, 0, 16);
            }
            glMemoryBarrier(GL_CLIENT_MAPPED_BUFFER_BARRIER_BIT);
            long ready = glFenceSync(GL_SYNC_GPU_COMMANDS_COMPLETE, 0);
            int result = glClientWaitSync(ready, GL_SYNC_FLUSH_COMMANDS_BIT, 2_000_000_000L);
            if (result != GL_CONDITION_SATISFIED && result != GL_ALREADY_SIGNALED)
                throw new AssertionError("Read fence " + result);
            glDeleteSync(ready);
            for (int index = 0; index < count; ++index) {
                for (int word = 0; word < 4; ++word) {
                    if (mapped[index].getInt(word * 4) != ((index * 8 + word) ^ sequence))
                        throw new AssertionError("GPU to mapped " + index + ":" + word);
                }
            }
            glBindBuffer(GL_COPY_WRITE_BUFFER, target);
            verify(0);
        }
        for (int index = 0; index < count; ++index) {
            glBindBuffer(GL_ARRAY_BUFFER, buffers[index]);
            if (!glUnmapBuffer(GL_ARRAY_BUFFER))
                throw new AssertionError("Unmap");
            glDeleteBuffers(buffers[index]);
        }
        Replay.check("release");
        System.err.printf("Validated maps=%d flags=%d sequence=%d%n", count, flags, sequence);
    }
}
