import java.lang.management.ManagementFactory;
import java.nio.ByteBuffer;
import java.security.MessageDigest;
import java.util.*;
import org.lwjgl.opengl.GL;
import static org.lwjgl.opengl.GL46C.*;

public final class Dispatch {
    private static final int WIDTH = 512;
    private static final int MAX = 2048;
    private static final String COMPUTE = """
        #version 430 core
        layout(local_size_x=64) in;
        layout(std430, binding=0) buffer Packet { uint words[]; };
        layout(std430, binding=1) buffer Palette { uint ids[]; };
        layout(std430, binding=2) buffer Count { uint draws; uint valid; };
        uniform uint revision;
        void main() {
            uint slot = gl_GlobalInvocationID.x;
            uint base = slot * 5u;
            words[base] = 6u;
            words[base+1u] = 1u;
            words[base+2u] = 0u;
            words[base+3u] = slot * 4u;
            words[base+4u] = 0u;
            uint tag = ((slot * 37u + revision) % 251u) + 1u;
            if (atomicCompSwap(ids[slot],0u,tag)==0u) atomicAdd(valid,1u);
            atomicAdd(draws,1u);
        }
        """;
    private static final String VERTEX = """
        #version 430 core
        layout(std430, binding=1) readonly buffer Palette { uint ids[]; };
        flat out uint material;
        uniform int side;
        void main() {
            int packet = gl_VertexID / 4;
            int tile = packet / 2;
            ivec2 cell = ivec2(tile % side, tile / side);
            ivec2 offset = ivec2(gl_VertexID & 1, (gl_VertexID >> 1) & 1);
            float depth = packet % 2 == 0 ? 0. : (tile % 2 == 0 ? -0.5 : 0.5);
            gl_Position = vec4(2.*vec2(cell+offset)/float(side)-1.,depth,1.);
            material = ids[packet];
        }
        """;
    private static final String MATERIAL = """
        #version 430 core
        flat in uint material;
        layout(location=0) out vec4 color;
        void main() { color = vec4(float(material)/255.,0.25,0.75,1.); }
        """;
    private static final String SCREEN = """
        #version 430 core
        void main() { gl_Position = vec4(4.*vec2(gl_VertexID & 1, gl_VertexID >> 1)-1.,0.,1.); }
        """;
    private static final String CONSUME = """
        #version 430 core
        layout(binding=0) uniform sampler2D palette;
        layout(binding=1) uniform sampler2D distanceMap;
        layout(location=0) out vec4 color;
        void main() {
            ivec2 pos = ivec2(gl_FragCoord.xy);
            float depth = texelFetch(distanceMap,pos,0).r;
            color = vec4(texelFetch(palette,pos,0).r,depth<.4 ? 1. : 0.,depth<.6 ? 1. : 0.,1.);
        }
        """;
    private static native void submit(long address, int count);
    private static native void indexed(long address, int count);
    private static final java.nio.IntBuffer lengths = org.lwjgl.BufferUtils.createIntBuffer(MAX);
    private static final java.nio.IntBuffer bases = org.lwjgl.BufferUtils.createIntBuffer(MAX);
    private static final org.lwjgl.PointerBuffer offsets = org.lwjgl.BufferUtils.createPointerBuffer(MAX);
    private static long indexAddress;
    private static long drawAddress;
    private static int compute, scene, finish, revisionLocation, sideLocation;
    private static int gbuffer, output, palette, depth, result, commands, ids, counter, elements, array;
    private static final int[] zero = new int[MAX];

    private static int compile(String vertex, String fragment) {
        int program = glCreateProgram();
        Replay.attach(program, fragment == null ? GL_COMPUTE_SHADER : GL_VERTEX_SHADER, vertex);
        if (fragment != null)
            Replay.attach(program, GL_FRAGMENT_SHADER, fragment);
        Replay.link(program);
        return program;
    }

    private static int texture(int format, int attachment) {
        int name = glGenTextures();
        glBindTexture(GL_TEXTURE_2D, name);
        glTexStorage2D(GL_TEXTURE_2D, 1, format, WIDTH, WIDTH);
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_NEAREST);
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_NEAREST);
        glFramebufferTexture2D(GL_FRAMEBUFFER, attachment, GL_TEXTURE_2D, name, 0);
        return name;
    }

    private static int storage(int binding, int size) {
        int name = glGenBuffers();
        glBindBuffer(GL_SHADER_STORAGE_BUFFER, name);
        glBufferData(GL_SHADER_STORAGE_BUFFER, size, GL_DYNAMIC_COPY);
        glBindBufferBase(GL_SHADER_STORAGE_BUFFER, binding, name);
        return name;
    }

    private static void init(boolean direct) {
        drawAddress = GL.getCapabilities().glDrawElementsIndirect;
        indexAddress = GL.getCapabilities().glDrawElements;
        compute = compile(COMPUTE, null);
        revisionLocation = glGetUniformLocation(compute, "revision");
        scene = compile(VERTEX, MATERIAL);
        sideLocation = glGetUniformLocation(scene, "side");
        finish = compile(SCREEN, CONSUME);
        array = glGenVertexArrays();
        glBindVertexArray(array);
        elements = glGenBuffers();
        glBindBuffer(GL_ELEMENT_ARRAY_BUFFER, elements);
        int[] quad = {0, 1, 2, 2, 1, 3};
        int[] indices = new int[direct ? MAX * 6 : 6];
        for (int slot = 0; slot < indices.length; slot++) indices[slot] = quad[slot % 6] + 4 * (slot / 6);
        for (int slot = 0; slot < MAX; slot++) {
            lengths.put(slot, 6);
            bases.put(slot, slot * 4);
            offsets.put(slot, 0L);
        }
        glBufferData(GL_ELEMENT_ARRAY_BUFFER, indices, GL_STATIC_DRAW);
        commands = storage(0, MAX * 20);
        ids = storage(1, MAX * 4);
        counter = storage(2, 8);
        glBindBuffer(GL_DRAW_INDIRECT_BUFFER, commands);
        if (GL.getCapabilities().OpenGL46)
            glBindBuffer(GL_PARAMETER_BUFFER, counter);
        gbuffer = glGenFramebuffers();
        glBindFramebuffer(GL_FRAMEBUFFER, gbuffer);
        palette = texture(GL_RGBA8, GL_COLOR_ATTACHMENT0);
        depth = texture(GL_DEPTH24_STENCIL8, GL_DEPTH_STENCIL_ATTACHMENT);
        if (glCheckFramebufferStatus(GL_FRAMEBUFFER) != GL_FRAMEBUFFER_COMPLETE)
            throw new AssertionError("geometry");
        output = glGenFramebuffers();
        glBindFramebuffer(GL_FRAMEBUFFER, output);
        result = texture(GL_RGBA8, GL_COLOR_ATTACHMENT0);
        if (glCheckFramebufferStatus(GL_FRAMEBUFFER) != GL_FRAMEBUFFER_COMPLETE)
            throw new AssertionError("consumer");
        glViewport(0, 0, WIDTH, WIDTH);
        glDisable(GL_DITHER);
        glStencilFunc(GL_ALWAYS, 1, 255);
        glStencilOp(GL_KEEP, GL_KEEP, GL_INCR);
        Replay.check("init");
    }

    private static long frame(String arm, int side, int revision) {
        int count = 2 * side * side;
        glBindBuffer(GL_SHADER_STORAGE_BUFFER, counter);
        glBufferSubData(GL_SHADER_STORAGE_BUFFER, 0, new int[] {0, 0});
        glBindBuffer(GL_SHADER_STORAGE_BUFFER, ids);
        glBufferSubData(GL_SHADER_STORAGE_BUFFER, 0, zero);
        glUseProgram(compute);
        glUniform1ui(revisionLocation, revision);
        glDispatchCompute(count / 64, 1, 1);
        glMemoryBarrier(
                GL_SHADER_STORAGE_BARRIER_BIT | GL_COMMAND_BARRIER_BIT | GL_BUFFER_UPDATE_BARRIER_BIT);
        glBindFramebuffer(GL_FRAMEBUFFER, gbuffer);
        glEnable(GL_DEPTH_TEST);
        glEnable(GL_STENCIL_TEST);
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT | GL_STENCIL_BUFFER_BIT);
        glUseProgram(scene);
        glUniform1i(sideLocation, side);
        long start = System.nanoTime();
        switch (arm) {
            case "indexed" -> {
                for (int index = 0; index < count; index++)
                    glDrawElements(GL_TRIANGLES, 6, GL_UNSIGNED_INT, index * 24L);
            }
            case "cIndexed" -> indexed(indexAddress, count);
            case "base" -> {
                for (int index = 0; index < count; index++)
                    glDrawElementsBaseVertex(GL_TRIANGLES, 6, GL_UNSIGNED_INT, 0L, index * 4);
            }
            case "multi" ->
                glMultiDrawElementsBaseVertex(GL_TRIANGLES, lengths, GL_UNSIGNED_INT, offsets, bases);
            case "merged" -> glDrawElements(GL_TRIANGLES, count * 6, GL_UNSIGNED_INT, 0L);
            case "lwjgl" -> {
                for (int index = 0; index < count; index++)
                    glDrawElementsIndirect(GL_TRIANGLES, GL_UNSIGNED_INT, index * 20L);
            }
            case "native" -> submit(drawAddress, count);
            case "batch" -> glMultiDrawElementsIndirect(GL_TRIANGLES, GL_UNSIGNED_INT, 0L, count, 20);
            case "count" -> glMultiDrawElementsIndirectCount(GL_TRIANGLES, GL_UNSIGNED_INT, 0L, 0L, MAX, 20);
            default -> throw new AssertionError(arm);
        }
        long issued = System.nanoTime() - start;
        glDisable(GL_DEPTH_TEST);
        glDisable(GL_STENCIL_TEST);
        glBindFramebuffer(GL_FRAMEBUFFER, output);
        glUseProgram(finish);
        glActiveTexture(GL_TEXTURE0);
        glBindTexture(GL_TEXTURE_2D, palette);
        glActiveTexture(GL_TEXTURE1);
        glBindTexture(GL_TEXTURE_2D, depth);
        glDrawArrays(GL_TRIANGLES, 0, 3);
        return issued;
    }

    private static String verify(int side, int revision) throws Exception {
        int count = side * side * 2;
        int[] actual = new int[2];
        glBindBuffer(GL_COPY_READ_BUFFER, counter);
        glGetBufferSubData(GL_COPY_READ_BUFFER, 0, actual);
        if (actual[0] != count || actual[1] != count)
            throw new AssertionError("atomic counts " + Arrays.toString(actual));
        int[] packets = new int[count * 5];
        glGetBufferSubData(GL_DRAW_INDIRECT_BUFFER, 0, packets);
        for (int index = 0; index < count; index++) {
            int base = index * 5;
            if (packets[base] != 6 || packets[base + 1] != 1 || packets[base + 2] != 0
                    || packets[base + 3] != index * 4 || packets[base + 4] != 0)
                throw new AssertionError("packet " + index);
        }
        ByteBuffer color = ByteBuffer.allocateDirect(WIDTH * WIDTH * 4);
        ByteBuffer mask = ByteBuffer.allocateDirect(WIDTH * WIDTH);
        glReadPixels(0, 0, WIDTH, WIDTH, GL_RGBA, GL_UNSIGNED_BYTE, color);
        glBindFramebuffer(GL_READ_FRAMEBUFFER, gbuffer);
        glReadPixels(0, 0, WIDTH, WIDTH, GL_STENCIL_INDEX, GL_UNSIGNED_BYTE, mask);
        Replay.check("readback");
        for (int pixel = 0; pixel < WIDTH * WIDTH; pixel++) {
            int tile = (pixel / WIDTH * side / WIDTH) * side + (pixel % WIDTH * side / WIDTH);
            int near = 1 - (tile % 2);
            int expected = ((tile * 2 + near) * 37 + revision) % 251 + 1;
            int slot = pixel * 4;
            if ((color.get(slot) & 255) != expected || (color.get(slot + 1) & 255) != near * 255
                    || color.get(slot + 2) != -1 || color.get(slot + 3) != -1 || mask.get(pixel) != near + 1)
                throw new AssertionError("pixel=" + pixel + " material=" + (color.get(slot) & 255)
                        + " expected=" + expected + " near=" + (color.get(slot + 1) & 255)
                        + " depth=" + (color.get(slot + 2) & 255) + " stencil=" + mask.get(pixel));
        }
        var digest = MessageDigest.getInstance("SHA-256");
        digest.update(color);
        digest.update(mask);
        return HexFormat.of().formatHex(digest.digest());
    }

    static void run(boolean direct) throws Exception {
        init(direct);
        var beans = ManagementFactory.getThreadMXBean();
        var arms = new ArrayList<>(List.of("lwjgl", "native", "batch"));
        if (direct)
            arms = new ArrayList<>(List.of("indexed", "cIndexed", "base", "multi", "merged", "batch"));
        else if (GL.getCapabilities().OpenGL46)
            arms.add("count");
        System.out.println("side,arm,round,revision,issue_ns,cpu_ns,total_ns,sha256");
        for (int side : new int[] {8, 16, 32}) {
            lengths.limit(side * side * 2);
            offsets.limit(side * side * 2);
            bases.limit(side * side * 2);
            for (int round = -2; round < 8; round++) {
                Collections.rotate(arms, 1);
                String first = null;
                for (String arm : arms) {
                    int revision = 100 + round * 4;
                    if (round == -2) {
                        frame(arm, side, revision);
                        glFinish();
                        verify(side, revision);
                    }
                    glFinish();
                    long cpu = beans.getCurrentThreadCpuTime(), start = System.nanoTime();
                    long issue = frame(arm, side, revision);
                    issue += frame(arm, side, revision + 1);
                    glFinish();
                    long total = System.nanoTime() - start;
                    cpu = beans.getCurrentThreadCpuTime() - cpu;
                    Replay.check(arm);
                    String digest = verify(side, revision + 1);
                    if (first != null && !digest.equals(first))
                        throw new AssertionError("different output");
                    first = digest;
                    if (round >= 0)
                        System.out.printf("%d,%s,%d,%d,%d,%d,%d,%s%n", side, arm, round, revision + 1,
                                issue / 2, cpu / 2, total / 2, digest);
                }
            }
        }
        glUseProgram(0);
        glBindVertexArray(0);
        glDeleteVertexArrays(array);
        glDeleteTextures(new int[] {palette, depth, result});
        glDeleteFramebuffers(new int[] {gbuffer, output});
        glDeleteBuffers(new int[] {commands, ids, counter, elements});
        for (int program : new int[] {compute, scene, finish}) glDeleteProgram(program);
        Replay.check("close");
    }
}
