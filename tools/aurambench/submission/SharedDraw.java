import java.util.concurrent.CountDownLatch;
import java.util.concurrent.atomic.AtomicReference;
import java.util.function.IntConsumer;
import org.lwjgl.opengl.GL;
import org.lwjgl.opengl.GLCapabilities;
import static org.lwjgl.glfw.GLFW.*;
import static org.lwjgl.opengl.GL46C.*;

public final class SharedDraw {
    static final int PROGRAMS = 48;
    static final int[] passes = new int[PROGRAMS];
    static final CountDownLatch ready = new CountDownLatch(1);
    static final AtomicReference<Throwable> error = new AtomicReference<>();
    static volatile boolean done;

    static void draws(String stage) {
        for (int index = 0; index < PROGRAMS; ++index) {
            glUseProgram(passes[index]);
            long start = System.nanoTime();
            glDrawArrays(GL_TRIANGLES, 0, 3);
            System.out.println(stage + "," + index + "," + (System.nanoTime() - start));
        }
        float[] values = new float[4];
        glReadPixels(4, 4, 1, 1, GL_RGBA, GL_FLOAT, values);
        Replay.check(stage);
        if (values[0] != PROGRAMS || values[1] != 4.5f)
            throw new AssertionError(java.util.Arrays.toString(values));
    }

    static void run(long display, long producer, String suite, String arm) throws Exception {
        glfwMakeContextCurrent(display);
        var caps = GL.createCapabilities();
        System.err.println(glGetString(GL_RENDERER) + " " + glGetString(GL_VERSION));
        int array = glGenVertexArrays();
        int target = glGenFramebuffers();
        glBindVertexArray(array);
        glBindFramebuffer(GL_FRAMEBUFFER, target);
        int texture = glGenTextures();
        glBindTexture(GL_TEXTURE_2D, texture);
        glTexImage2D(GL_TEXTURE_2D, 0, GL_RGBA16F, 16, 16, 0, GL_RGBA, GL_HALF_FLOAT, 0L);
        glFramebufferTexture2D(GL_FRAMEBUFFER, GL_COLOR_ATTACHMENT0, GL_TEXTURE_2D, texture, 0);
        if (glCheckFramebufferStatus(GL_FRAMEBUFFER) != GL_FRAMEBUFFER_COMPLETE)
            throw new AssertionError("display FBO");
        glViewport(0, 0, 16, 16);
        for (int index = 0; index < PROGRAMS; index++) {
            int program = passes[index] = glCreateProgram();
            Replay.attach(program, GL_VERTEX_SHADER, """
                #version 150
                void main() { gl_Position=vec4(4.*vec2(gl_VertexID&1,gl_VertexID>>1)-1.,0.,1.); }
                """);
            Replay.attach(program, GL_FRAGMENT_SHADER, """
                #version 150
                out vec4 color;
                void main() { color=vec4(%d., gl_FragCoord.x, 0., 1.); }
                """.formatted(index + 1));
            Replay.link(program);
            glUseProgram(program);
        }
        Replay.check("linked");
        System.out.println("stage,program,draw_ns");
        if (arm.endsWith("warm"))
            draws("warm");
        glFinish();
        glfwMakeContextCurrent(producer);
        GL.createCapabilities();
        int dispatches = suite.equals("volume") ? Volume.run(display, caps, arm, () -> draws("shared"))
                : simple(display, caps, arm.startsWith("refill"));
        Replay.check("producer close");
        glfwMakeContextCurrent(display);
        GL.setCapabilities(caps);
        glUseProgram(0);
        for (int pass : passes) glDeleteProgram(pass);
        glDeleteFramebuffers(target);
        glDeleteVertexArrays(array);
        glDeleteTextures(texture);
        Replay.check("display close");
        System.err.println("Validated dispatches=" + dispatches + " draws=" + PROGRAMS + " arm=" + arm);
    }

    private static int simple(long display, GLCapabilities caps, boolean refill) throws Exception {
        int compute = glCreateProgram();
        Replay.attach(compute, GL_COMPUTE_SHADER, """
            #version 430 core
            layout(local_size_x=64) in;
            layout(std430,binding=0) buffer Data { uint values[]; };
            void main() { atomicAdd(values[gl_GlobalInvocationID.x],1u); }
            """);
        Replay.link(compute);
        glUseProgram(compute);
        int buffer = glGenBuffers();
        glBindBuffer(GL_SHADER_STORAGE_BUFFER, buffer);
        glBufferData(GL_SHADER_STORAGE_BUFFER, new int[4096], GL_DYNAMIC_COPY);
        glBindBufferBase(GL_SHADER_STORAGE_BUFFER, 0, buffer);
        int[] report = new int[12];
        int count = race(display, caps, () -> draws("shared"), index -> {
            if (refill && index > 0) {
                glMemoryBarrier(GL_BUFFER_UPDATE_BARRIER_BIT);
                java.util.Arrays.fill(report, index);
                glBindBuffer(GL_SHADER_STORAGE_BUFFER, buffer);
                glBufferSubData(GL_SHADER_STORAGE_BUFFER, 0, report);
                glBindBufferBase(GL_SHADER_STORAGE_BUFFER, 0, buffer);
            }
            glDispatchCompute(64, 1, 1);
            glMemoryBarrier(GL_SHADER_STORAGE_BARRIER_BIT);
        });
        glMemoryBarrier(GL_BUFFER_UPDATE_BARRIER_BIT);
        int[] values = new int[4096];
        glGetBufferSubData(GL_SHADER_STORAGE_BUFFER, 0, values);
        Replay.check("read");
        for (int value : values)
            if (value != count)
                throw new AssertionError(value + " != " + count);
        glUseProgram(0);
        glDeleteProgram(compute);
        glDeleteBuffers(buffer);
        return count;
    }

    static int race(long display, GLCapabilities caps, Runnable draw, IntConsumer step) throws Exception {
        step.accept(0);
        glFinish();
        Replay.check("compute");
        Thread worker = new Thread(() -> {
            try {
                glfwMakeContextCurrent(display);
                GL.setCapabilities(caps);
                ready.countDown();
                draw.run();
            } catch (Throwable failure) {
                error.set(failure);
            } finally {
                ready.countDown();
                done = true;
                GL.setCapabilities(null);
                glfwMakeContextCurrent(0);
            }
        }, "Presentation");
        worker.start();
        ready.await();
        int count = 1;
        do {
            step.accept(count);
            if ((++count & 255) == 0)
                glFlush();
        } while (!done && count < 20000);
        worker.join();
        if (error.get() != null)
            throw new AssertionError(error.get());
        return count;
    }
}
