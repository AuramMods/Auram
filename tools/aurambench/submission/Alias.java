import java.nio.ByteBuffer;
import org.lwjgl.BufferUtils;
import static org.lwjgl.opengl.GL46C.*;

public final class Alias {
    private static final String VERTEX = """
            #version 330 core
            layout(location = 0) in vec3 meshPosition;
            layout(location = 1) in vec4 meshColor;
            layout(location = 3) in vec2 meshLight;
            %s
            out vec4 value;
            void main() {
                gl_Position = vec4(meshPosition, 1.0);
                value = vec4(meshColor.r, meshLight.xy, 1.0) %s;
            }
            """;
    private static final String FRAGMENT = """
            #version 330 core
            in vec4 value;
            out vec4 color;
            void main() { color = value; }
            """;

    private static void input(int slot, int components, int offset) {
        glVertexAttribPointer(slot, components, GL_FLOAT, false, 11 * Float.BYTES, (long) offset * Float.BYTES);
        glEnableVertexAttribArray(slot);
    }

    static void run() {
        System.out.println("variant,binding,round,status,mesh,terrain,active,pixel,link_ns");
        int vao = glGenVertexArrays();
        int buffer = glGenBuffers();
        glBindVertexArray(vao);
        glBindBuffer(GL_ARRAY_BUFFER, buffer);
        glBufferData(GL_ARRAY_BUFFER, new float[] {
                -1,-1,0, 1,0,0,1, 0,1, 0,1,
                 3,-1,0, 1,0,0,1, 0,1, 0,1,
                -1, 3,0, 1,0,0,1, 0,1, 0,1
        }, GL_STATIC_DRAW);
        input(0, 3, 0);
        input(1, 4, 3);
        input(3, 2, 7);
        int target = glGenFramebuffers();
        int color = glGenRenderbuffers();
        glBindFramebuffer(GL_FRAMEBUFFER, target);
        glBindRenderbuffer(GL_RENDERBUFFER, color);
        glRenderbufferStorage(GL_RENDERBUFFER, GL_RGBA8, 16, 16);
        glFramebufferRenderbuffer(GL_FRAMEBUFFER, GL_COLOR_ATTACHMENT0, GL_RENDERBUFFER, color);
        if (glCheckFramebufferStatus(GL_FRAMEBUFFER) != GL_FRAMEBUFFER_COMPLETE)
            throw new AssertionError("Incomplete attribute test target");
        glViewport(0,0,16,16);
        Replay.check("attributes");
        for (String variant : new String[]{"absent", "unused", "dead", "live", "explicit"}) {
            String declaration = switch (variant) {
                case "absent" -> "";
                case "explicit" -> "layout(location = 7) in vec2 iris_UV2;";
                default -> "in vec2 iris_UV2;";
            };
            String use = switch (variant) {
                case "live", "explicit" -> "+ vec4(iris_UV2, 0., 0.)";
                case "dead" -> "+ vec4(iris_UV2, 0., 0.) * 0.";
                default -> "";
            };
            for (String binding : new String[]{"none", "collision", "free"}) {
                int program = glCreateProgram();
                Replay.attach(program,GL_VERTEX_SHADER,VERTEX.formatted(declaration,use));
                Replay.attach(program,GL_FRAGMENT_SHADER,FRAGMENT);
                if (!binding.equals("none"))
                    glBindAttribLocation(program,binding.equals("collision") ? 3 : 8,"iris_UV2");
                long start = System.nanoTime();
                glLinkProgram(program);
                int linked = glGetProgrami(program,GL_LINK_STATUS);
                long duration = System.nanoTime()-start;
                String log = glGetProgramInfoLog(program);
                if (!log.isBlank()) System.err.printf("%s %s: %s%n",variant,binding,log);
                int mesh = -1, terrain = -1, active = -1, pixel = 0;
                if (linked == 1) {
                    mesh = glGetAttribLocation(program,"meshLight");
                    terrain = glGetAttribLocation(program,"iris_UV2");
                    active = glGetProgrami(program, GL_ACTIVE_ATTRIBUTES);
                }
                boolean overlaps = terrain == 0 || terrain == 1 || terrain == 3;
                if (linked == 1 && !overlaps) {
                    if (terrain >= 0) input(terrain, 2, 9);
                    glUseProgram(program);
                    glClearColor(0,1,0,1);
                    glClear(GL_COLOR_BUFFER_BIT);
                    glDrawArrays(GL_TRIANGLES,0,3);
                    ByteBuffer read = BufferUtils.createByteBuffer(4);
                    glReadPixels(2,2,1,1,GL_RGBA,GL_UNSIGNED_BYTE,read);
                    for (int component = 0; component < 4; component++)
                        pixel = (pixel << 8) | (read.get(component) & 255);
                    glUseProgram(0);
                    if (terrain >= 0) glDisableVertexAttribArray(terrain);
                }
                glDeleteProgram(program);
                System.out.printf("%s,%s,0,%d,%d,%d,%d,%08x,%d%n",variant,binding,linked,mesh,terrain,active,pixel,duration);
                Replay.check(variant+" "+binding);
            }
        }
        glDeleteFramebuffers(target);
        glDeleteRenderbuffers(color);
        glDeleteBuffers(buffer);
        glDeleteVertexArrays(vao);
    }
}
