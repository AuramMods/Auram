import java.nio.FloatBuffer;
import java.nio.IntBuffer;
import static org.lwjgl.opengl.GL46C.*;
import static org.lwjgl.system.MemoryUtil.*;

final class DepthCopy {
    private static int program(String fragment) {
        int program = glCreateProgram();
        Replay.attach(program, GL_VERTEX_SHADER, """
                #version 450 core
                void main() {
                    vec2 pos = vec2((gl_VertexID << 1) & 2, gl_VertexID & 2);
                    gl_Position = vec4(pos * 2.0 - 1.0, 0.0, 1.0);
                }
                """);
        Replay.attach(program, GL_FRAGMENT_SHADER, "#version 450 core\n" + fragment);
        Replay.link(program);
        return program;
    }

    private record Target(int texture, int framebuffer) implements AutoCloseable {
        static Target create(int width, int height, boolean depth) {
            int texture = glGenTextures();
            glBindTexture(GL_TEXTURE_2D, texture);
            glTexStorage2D(GL_TEXTURE_2D, 1, depth ? GL_DEPTH24_STENCIL8 : GL_R32F, width, height);
            glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_NEAREST);
            glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_NEAREST);
            glBindTexture(GL_TEXTURE_2D, 0);
            int framebuffer = glGenFramebuffers();
            glBindFramebuffer(GL_FRAMEBUFFER, framebuffer);
            glFramebufferTexture2D(GL_FRAMEBUFFER, depth ? GL_DEPTH_STENCIL_ATTACHMENT : GL_COLOR_ATTACHMENT0,
                    GL_TEXTURE_2D, texture, 0);
            if (depth) {
                glDrawBuffer(GL_NONE);
                glReadBuffer(GL_NONE);
            }
            if (glCheckFramebufferStatus(GL_FRAMEBUFFER) != GL_FRAMEBUFFER_COMPLETE)
                throw new AssertionError("Incomplete probe target");
            return new Target(texture, framebuffer);
        }

        void draw(int writer, float depth, int stencil) {
            glBindFramebuffer(GL_FRAMEBUFFER, framebuffer);
            glEnable(GL_DEPTH_TEST);
            glDepthFunc(GL_ALWAYS);
            glEnable(GL_STENCIL_TEST);
            glStencilFunc(GL_ALWAYS, stencil, 255);
            glStencilOp(GL_KEEP, GL_KEEP, GL_REPLACE);
            glUseProgram(writer);
            glUniform1f(0, depth);
            glDrawArrays(GL_TRIANGLES, 0, 3);
            glDisable(GL_DEPTH_TEST);
            glDisable(GL_STENCIL_TEST);
            Replay.check("depth writer");
        }

        @Override public void close() {
            glDeleteFramebuffers(framebuffer);
            glDeleteTextures(texture);
        }
    }

    private static final class Witness implements AutoCloseable {
        final int width, height, pixels;
        final IntBuffer attachment, storage;
        final FloatBuffer depth, stencil, bound;
        final int depthProgram = program("""
                uniform sampler2D image;
                out float result;
                void main() { result = texelFetch(image, ivec2(gl_FragCoord.xy), 0).r; }
                """);
        final int stencilProgram = program("""
                uniform usampler2D image;
                out float result;
                void main() { result = float(texelFetch(image, ivec2(gl_FragCoord.xy), 0).r); }
                """);
        int previousDraw;

        Witness(int width, int height) {
            this.width = width;
            this.height = height;
            pixels = width * height;
            attachment = memAllocInt(pixels);
            storage = memAllocInt(pixels);
            depth = memAllocFloat(pixels);
            stencil = memAllocFloat(pixels);
            bound = memAllocFloat(pixels);
        }

        void read(Target target) {
            glBindFramebuffer(GL_FRAMEBUFFER, target.framebuffer);
            glMemoryBarrier(GL_TEXTURE_UPDATE_BARRIER_BIT | GL_FRAMEBUFFER_BARRIER_BIT);
            glFinish();
            memSet(memAddress(storage), 0xa7, (long) pixels * Integer.BYTES);
            glReadPixels(0, 0, width, height, GL_DEPTH_STENCIL, GL_UNSIGNED_INT_24_8, attachment);
            Replay.check("packed attachment");
            glGetTextureImage(target.texture, 0, GL_DEPTH_STENCIL, GL_UNSIGNED_INT_24_8, storage);
            Replay.check("packed texture");
        }

        void sample(Target target, Target consumer) {
            glBindFramebuffer(GL_FRAMEBUFFER, consumer.framebuffer);
            glBindTexture(GL_TEXTURE_2D, target.texture);
            glUseProgram(depthProgram);
            glDrawArrays(GL_TRIANGLES, 0, 3);
            glReadPixels(0, 0, width, height, GL_RED, GL_FLOAT, depth);
            Replay.check("depth sampler");
            glTexParameteri(GL_TEXTURE_2D, GL_DEPTH_STENCIL_TEXTURE_MODE, GL_STENCIL_INDEX);
            glUseProgram(stencilProgram);
            glDrawArrays(GL_TRIANGLES, 0, 3);
            glReadPixels(0, 0, width, height, GL_RED, GL_FLOAT, stencil);
            Replay.check("stencil sampler");
            glTexParameteri(GL_TEXTURE_2D, GL_DEPTH_STENCIL_TEXTURE_MODE, GL_DEPTH_COMPONENT);
            glGetTexImage(GL_TEXTURE_2D, 0, GL_DEPTH_COMPONENT, GL_FLOAT, bound);
            Replay.check("bound depth");
            glBindTexture(GL_TEXTURE_2D, 0);
        }

        void compare(int round, String phase, float expectedDepth, int expectedStencil) {
            int readErrors = 0, storageErrors = 0, shaderErrors = 0, boundErrors = 0;
            int different = 0, previous = 0, untouched = 0;
            for (int index = 0; index < pixels; index++) {
                int pixel = attachment.get(index), stored = storage.get(index);
                if (!matches(pixel, expectedDepth, expectedStencil)) readErrors++;
                if (!matches(stored, expectedDepth, expectedStencil)) storageErrors++;
                if (pixel != stored) different++;
                if (stored == previousDraw && round > 0 && phase.equals("copy")) previous++;
                if (stored == 0xa7a7a7a7) untouched++;
                if (!(Math.abs(depth.get(index) - expectedDepth) <= 1e-6f) || stencil.get(index) != expectedStencil)
                    shaderErrors++;
                if (!(Math.abs(bound.get(index) - expectedDepth) <= 1e-6f)) boundErrors++;
            }
            if (phase.equals("draw")) previousDraw = attachment.get(0);
            System.out.printf("%d,%s,%d,%d,%d,%d,%d,%d,%d,%d%n", round, phase, pixels, readErrors,
                    storageErrors, shaderErrors, boundErrors, different, previous, untouched);
        }

        private static boolean matches(int packed, float depth, int stencil) {
            return (packed & 255) == stencil && Math.abs((packed >>> 8) / 16777215f - depth) <= 1e-6f;
        }

        @Override public void close() {
            glDeleteProgram(depthProgram);
            glDeleteProgram(stencilProgram);
            memFree(attachment);
            memFree(storage);
            memFree(depth);
            memFree(stencil);
            memFree(bound);
        }
    }

    static void run(String arm) {
        int width = arm.startsWith("full") ? 2570 : 64;
        int height = width == 64 ? 64 : 1498;
        boolean sampleFirst = arm.endsWith("sample");
        int array = glGenVertexArrays();
        glBindVertexArray(array);
        glViewport(0, 0, width, height);
        int writer = program("layout(location=0) uniform float value; void main() { gl_FragDepth = value; }");
        try (var source = Target.create(width, height, true);
                var destination = Target.create(width, height, true);
                var consumer = Target.create(width, height, false);
                var witness = new Witness(width, height)) {
            System.out.println("round,phase,pixels,attachment,dsa,shader,bound,different,previous,untouched");
            destination.draw(writer, .875f, 31);
            for (int round = 0; round < 6; round++) {
                float reset = round % 2 == 0 ? .25f : .625f;
                source.draw(writer, reset, round + 1);
                glBindFramebuffer(GL_FRAMEBUFFER, destination.framebuffer);
                glTextureBarrier();
                glCopyImageSubData(source.texture, GL_TEXTURE_2D, 0, 0, 0, 0,
                        destination.texture, GL_TEXTURE_2D, 0, 0, 0, 0, width, height, 1);
                Replay.check("depth copy");
                for (String phase : new String[]{"copy", "draw"}) {
                    boolean copy = phase.equals("copy");
                    float expectedDepth = copy ? reset : .375f;
                    int expectedStencil = copy ? round + 1 : round + 90;
                    if (!copy) destination.draw(writer, expectedDepth, expectedStencil);
                    if (!sampleFirst) witness.read(destination);
                    witness.sample(destination, consumer);
                    if (sampleFirst) witness.read(destination);
                    witness.compare(round, phase, expectedDepth, expectedStencil);
                }
            }
        } finally {
            glBindFramebuffer(GL_FRAMEBUFFER, 0);
            glUseProgram(0);
            glDeleteProgram(writer);
            glDeleteVertexArrays(array);
        }
        Replay.check("depth cleanup");
    }
}
