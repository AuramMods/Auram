import java.nio.ByteBuffer;
import java.nio.ByteOrder;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;
import static org.lwjgl.opengl.GL46C.*;

final class Uniforms {
    private static final int BYTES = 1024;
    private static final int MAX = 128;
    private enum Path { COPY, UPDATE, RANGE }

    private final int staging = glCreateBuffers();
    private final int copied = glCreateBuffers();
    private final int updated = glCreateBuffers();
    private final int destination = glCreateBuffers();
    private final int shader = glCreateProgram();
    private final ByteBuffer data;
    private final ByteBuffer upload = ByteBuffer.allocateDirect(BYTES).order(ByteOrder.nativeOrder());
    private final int stride;
    private int sequence;

    private Uniforms() {
        int alignment = glGetInteger(GL_UNIFORM_BUFFER_OFFSET_ALIGNMENT);
        stride = (BYTES + alignment - 1) / alignment * alignment;
        System.err.println("UBO alignment=" + alignment + " stride=" + stride);
        int size = stride * MAX;
        int flags = GL_MAP_PERSISTENT_BIT | GL_MAP_WRITE_BIT;
        glNamedBufferStorage(staging, size, flags | GL_CLIENT_STORAGE_BIT);
        data = glMapNamedBufferRange(
                staging, 0, size, flags | GL_MAP_UNSYNCHRONIZED_BIT | GL_MAP_FLUSH_EXPLICIT_BIT);
        glNamedBufferStorage(copied, BYTES, 0);
        glNamedBufferStorage(updated, BYTES, GL_DYNAMIC_STORAGE_BIT);
        glNamedBufferStorage(destination, MAX * BYTES, 0);
        glBindBufferBase(GL_SHADER_STORAGE_BUFFER, 0, destination);
        Replay.attach(shader, GL_COMPUTE_SHADER, """
            #version 430 core
            layout(local_size_x = 64) in;
            layout(std140, binding=0) uniform View { uvec4 words[64]; };
            layout(std430, binding=0) writeonly buffer Output { uvec4 result[]; };
            layout(location=0) uniform uint slot;
            void main() {
                uint index = gl_LocalInvocationIndex;
                result[64u * slot + index] = words[index];
            }
            """);
        Replay.link(shader);
        glUseProgram(shader);
        Replay.check("uniform setup");
    }

    private void trial(Path path, int views, int round) {
        int seed = ++sequence * 65537;
        ByteBuffer source = path == Path.UPDATE ? upload : data;
        long start = System.nanoTime();
        for (int view = 0; view < views; view++) {
            int offset = path == Path.UPDATE ? 0 : view * stride;
            for (int word = 0; word < BYTES / 4; word++) {
                source.putInt(offset + word * 4, seed ^ (view * (BYTES / 4) + word));
            }
            if (path != Path.UPDATE)
                glFlushMappedNamedBufferRange(staging, offset, BYTES);
            switch (path) {
                case COPY -> {
                    glMemoryBarrier(GL_BUFFER_UPDATE_BARRIER_BIT);
                    glCopyNamedBufferSubData(staging, copied, offset, 0, BYTES);
                    glMemoryBarrier(GL_BUFFER_UPDATE_BARRIER_BIT);
                    glBindBufferBase(GL_UNIFORM_BUFFER, 0, copied);
                }
                case UPDATE -> {
                    glNamedBufferSubData(updated, 0, upload);
                    glBindBufferBase(GL_UNIFORM_BUFFER, 0, updated);
                }
                case RANGE -> glBindBufferRange(GL_UNIFORM_BUFFER, 0, staging, offset, BYTES);
            }
            glUniform1ui(0, view);
            glDispatchCompute(1, 1, 1);
        }
        glMemoryBarrier(GL_BUFFER_UPDATE_BARRIER_BIT);
        long issued = System.nanoTime();
        long fence = glFenceSync(GL_SYNC_GPU_COMMANDS_COMPLETE, 0);
        int status = glClientWaitSync(fence, GL_SYNC_FLUSH_COMMANDS_BIT, 2_000_000_000L);
        long end = System.nanoTime();
        if (status != GL_ALREADY_SIGNALED && status != GL_CONDITION_SATISFIED)
            throw new AssertionError("fence " + status);
        glDeleteSync(fence);
        int[] result = new int[views * BYTES / 4];
        glGetNamedBufferSubData(destination, 0, result);
        Replay.check("uniform readback");
        for (int word = 0; word < result.length; word++) {
            if (result[word] != (seed ^ word))
                throw new AssertionError(path + " at " + word);
        }
        if (round >= 0)
            System.out.printf(
                    "%d,%s,%d,%d,%d,%d%n", round, path, views, issued - start, end - issued, end - start);
    }

    static void run() {
        Uniforms uniforms = new Uniforms();
        var order = new ArrayList<>(List.of(Path.values()));
        System.out.println("round,path,views,issue_ns,drain_ns,total_ns");
        for (int round = -4; round < 24; round++) {
            for (int views : new int[] {4, 12, 48, MAX}) {
                Collections.rotate(order, 1);
                for (Path path : order) uniforms.trial(path, views, round);
            }
        }
        if (!glUnmapNamedBuffer(uniforms.staging))
            throw new AssertionError("unmap");
        glDeleteBuffers(
                new int[] {uniforms.staging, uniforms.copied, uniforms.updated, uniforms.destination});
        glUseProgram(0);
        glDeleteProgram(uniforms.shader);
        Replay.check("uniform close");
    }
}
