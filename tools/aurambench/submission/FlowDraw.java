import org.lwjgl.opengl.GL;
import static org.lwjgl.glfw.GLFW.*;
import static org.lwjgl.opengl.GL46C.*;

final class FlowDraw {
    private static final int SIDE = 16;

    static void run(long display, long producer, String arm) throws Exception {
        var caps = GL.getCapabilities();
        var type = Class.forName("art.arcane.auramflow.display.Refinement");
        var constructor = type.getDeclaredConstructor();
        var particles = type.getDeclaredField("particles");
        var prime = type.getDeclaredMethod("prime");
        constructor.setAccessible(true);
        particles.setAccessible(true);
        prime.setAccessible(true);
        int array = glGenVertexArrays();
        int framebuffer = glGenFramebuffers();
        int input = glGenTextures();
        int output = glGenTextures();
        try (var passes = (AutoCloseable) constructor.newInstance()) {
            glBindVertexArray(array);
            glBindFramebuffer(GL_FRAMEBUFFER, framebuffer);
            glActiveTexture(GL_TEXTURE0);
            glBindTexture(GL_TEXTURE_2D, output);
            glTexImage2D(GL_TEXTURE_2D, 0, GL_RGBA16F, SIDE, SIDE, 0, GL_RGBA, GL_HALF_FLOAT, 0L);
            glFramebufferTexture2D(GL_FRAMEBUFFER, GL_COLOR_ATTACHMENT0, GL_TEXTURE_2D, output, 0);
            if (glCheckFramebufferStatus(GL_FRAMEBUFFER) != GL_FRAMEBUFFER_COMPLETE)
                throw new AssertionError("Incomplete particle target");
            float[] texels = new float[SIDE * SIDE * 4];
            for (int index = 0; index < texels.length; index += 4) {
                texels[index] = .5f;
                texels[index + 1] = .25f;
                texels[index + 2] = .625f;
                texels[index + 3] = 10f;
            }
            glBindTexture(GL_TEXTURE_2D, input);
            glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_NEAREST);
            glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_NEAREST);
            glTexImage2D(GL_TEXTURE_2D, 0, GL_RGBA16F, SIDE, SIDE, 0, GL_RGBA, GL_FLOAT, texels);
            for (int unit : new int[] {0, 1, 2, 3, 4, 5, 9}) {
                glActiveTexture(GL_TEXTURE0 + unit);
                glBindTexture(GL_TEXTURE_2D, input);
            }
            glViewport(0, 0, 1, 1);
            glEnable(GL_SCISSOR_TEST);
            glScissor(0, 0, 0, 0);
            long start = System.nanoTime();
            if (arm.endsWith("warm")) prime.invoke(passes);
            long elapsed = System.nanoTime() - start;
            glDisable(GL_SCISSOR_TEST);
            System.err.printf("%s %s prime_ns=%d%n", type.getProtectionDomain().getCodeSource(), arm, elapsed);
            glClearBufferfv(GL_COLOR, 0, new float[4]);
            glViewport(0, 0, SIDE, SIDE);
            int program = particles.getInt(passes);
            glUseProgram(program);
            glUniform3f(glGetUniformLocation(program, "sampling"), 4, .125f, 1);
            Replay.check("particle setup");
            glFlush();
            glfwMakeContextCurrent(producer);
            GL.createCapabilities();
            try {
                int dispatches = Volume.run(display, caps, arm, FlowDraw::draw);
                Replay.check("producer close");
                System.err.println("Validated dispatches=" + dispatches);
            } finally {
                glfwMakeContextCurrent(display);
                GL.setCapabilities(caps);
            }
        } finally {
            glUseProgram(0);
            glDeleteFramebuffers(framebuffer);
            glDeleteTextures(input);
            glDeleteTextures(output);
            glDeleteVertexArrays(array);
        }
        Replay.check("display close");
    }

    private static void draw() {
        long start = System.nanoTime();
        glDrawArrays(GL_TRIANGLES, 0, 3);
        long duration = System.nanoTime() - start;
        float[] data = new float[SIDE * SIDE * 4];
        glReadPixels(0, 0, SIDE, SIDE, GL_RGBA, GL_FLOAT, data);
        Replay.check("particle draw");
        float[] expected = {.0625f, .03125f, .625f, 10f};
        for (int index = 0; index < data.length; index++)
            if (data[index] != expected[index % 4])
                throw new AssertionError("Unexpected component " + index + ": " + data[index]);
        System.out.println("stage,round,draw_ns");
        System.out.println("particles,0," + duration);
    }
}
