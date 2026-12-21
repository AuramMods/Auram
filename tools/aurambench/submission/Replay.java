import java.nio.file.Files;
import java.nio.file.Path;
import java.security.MessageDigest;
import java.util.HexFormat;
import org.lwjgl.glfw.GLFWErrorCallback;
import org.lwjgl.opengl.GL;
import static org.lwjgl.glfw.GLFW.*;
import static org.lwjgl.opengl.GL46C.*;

public final class Replay {
    static void check(String phase) {
        int error = glGetError();
        if (error != GL_NO_ERROR)
            throw new AssertionError(phase + " GL error " + error);
    }

    static void attach(int program, int stage, String source) {
        int shader = glCreateShader(stage);
        glShaderSource(shader, source);
        glCompileShader(shader);
        if (glGetShaderi(shader, GL_COMPILE_STATUS) == 0)
            throw new AssertionError(glGetShaderInfoLog(shader));
        glAttachShader(program, shader);
        glDeleteShader(shader);
    }

    static void link(int program) {
        glLinkProgram(program);
        if (glGetProgrami(program, GL_LINK_STATUS) == 0)
            throw new AssertionError(glGetProgramInfoLog(program));
    }

    private static void execute(String[] args, long display) throws Exception {
        glfwMakeContextCurrent(display);
        GL.createCapabilities();
        System.err.printf("vendor=%s renderer=%s version=%s glsl=%s%n", glGetString(GL_VENDOR),
                glGetString(GL_RENDERER), glGetString(GL_VERSION), glGetString(GL_SHADING_LANGUAGE_VERSION));
        switch (args[0]) {
            case "alias" -> Alias.run();
            case "depth" -> DepthCopy.run(args[1]);
            case "shared", "volume", "flow" -> {
                long producer = glfwCreateWindow(16, 16, "producer", 0, display);
                if (producer == 0)
                    throw new IllegalStateException("No shared context");
                try {
                    if (args[0].equals("flow")) FlowDraw.run(display, producer, args[1]);
                    else SharedDraw.run(display, producer, args[0], args[1]);
                } finally {
                    glfwMakeContextCurrent(0);
                    glfwDestroyWindow(producer);
                }
            }
            case "uniforms" -> Uniforms.run();
            case "dispatch", "indexed" -> {
                System.load(args[1]);
                Dispatch.run(args[0].equals("indexed"));
            }
            case "fence", "transfer", "streams" -> {
                FenceCopy.setup();
                if (args[0].equals("transfer"))
                    Transfer.run();
                else if (args[0].equals("streams"))
                    Streams.run();
                else {
                    System.out.println(
                            "maps,flags,api,order,copies,repeat,status,poll_ns,issue_ns,drain_ns,total_ns");
                    FenceCopy.test(0, 0);
                    for (int count : new int[] {1, 16, 64}) {
                        FenceCopy.test(count, GL_MAP_WRITE_BIT);
                        FenceCopy.test(count, GL_MAP_READ_BIT);
                        FenceCopy.test(count, GL_MAP_READ_BIT | GL_MAP_WRITE_BIT);
                    }
                }
                FenceCopy.close();
            }
            default -> throw new IllegalArgumentException(args[0]);
        }
    }

    public static void main(String[] args) throws Exception {
        boolean mac = System.getProperty("os.name").startsWith("Mac");
        if (mac) {
            Class.forName("dev.rdh.gla.GlaLoader").getMethod("load").invoke(null);
            Path library = Path.of(System.getProperty("org.lwjgl.opengl.libname"));
            byte[] bytes = Files.readAllBytes(library);
            System.err.println(library + " "
                    + HexFormat.of().formatHex(MessageDigest.getInstance("SHA-256").digest(bytes)));
        }
        try (var errors = GLFWErrorCallback.createPrint(System.err).set()) {
            if (mac)
                glfwInitHint(GLFW_COCOA_MENUBAR, GLFW_FALSE);
            if (!glfwInit())
                throw new IllegalStateException("GLFW init");
            try {
                glfwWindowHint(GLFW_VISIBLE, GLFW_FALSE);
                glfwWindowHint(GLFW_FOCUSED, GLFW_FALSE);
                glfwWindowHint(GLFW_FOCUS_ON_SHOW, GLFW_FALSE);
                glfwWindowHint(GLFW_CONTEXT_VERSION_MAJOR, 4);
                glfwWindowHint(GLFW_CONTEXT_VERSION_MINOR, mac ? 1 : 6);
                glfwWindowHint(GLFW_OPENGL_PROFILE, GLFW_OPENGL_CORE_PROFILE);
                glfwWindowHint(GLFW_OPENGL_FORWARD_COMPAT, GLFW_TRUE);
                long display = glfwCreateWindow(64, 64, "Submission replay", 0, 0);
                if (display == 0)
                    throw new IllegalStateException("No display context");
                try {
                    execute(args, display);
                } finally {
                    GL.setCapabilities(null);
                    glfwMakeContextCurrent(0);
                    glfwDestroyWindow(display);
                }
            } finally {
                glfwTerminate();
                glfwSetErrorCallback(null);
            }
        }
    }
}
