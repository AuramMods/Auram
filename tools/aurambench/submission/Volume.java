import org.lwjgl.opengl.GLCapabilities;
import static org.lwjgl.opengl.GL46C.*;

final class Volume {
    static int run(long display, GLCapabilities caps, String arm, Runnable draw) throws Exception {
        int compute = glCreateProgram();
        Replay.attach(compute, GL_COMPUTE_SHADER, """
            #version 430 core
            layout(local_size_x=4,local_size_y=4,local_size_z=4) in;
            layout(std430,binding=0) readonly buffer Labels { uint labels[]; };
            layout(std430,binding=1) readonly buffer Wind { uint wind[]; };
            layout(std430,binding=2) readonly buffer Prior { uint prior[]; };
            layout(std430,binding=3) readonly buffer Next { uint nextValue[]; };
            layout(std430,binding=4) readonly buffer Proposals { uint proposed[]; };
            layout(std430,binding=5) readonly buffer Capacity { uint volume[]; };
            layout(std430,binding=6) readonly buffer Addition { uint added[]; };
            layout(std430,binding=7) buffer Report { uint totals[]; };
            layout(binding=0,rgba8) writeonly uniform image3D density;
            uniform uint phase;
            void main() {
                uint index = gl_GlobalInvocationID.x + 16u * (gl_GlobalInvocationID.y + 16u * gl_GlobalInvocationID.z);
                uint value = labels[index] + wind[index] + prior[index] + nextValue[index] + proposed[index] + volume[index] + added[index];
                atomicAdd(totals[index],value+phase);
                if (phase == 2u) imageStore(density,ivec3(gl_GlobalInvocationID),vec4(float(value)/255.,0.,0.,1.));
            }
            """);
        Replay.link(compute);
        glUseProgram(compute);
        int phase = glGetUniformLocation(compute, "phase");
        int[] buffers = new int[8];
        int[][] data = new int[8][4096];
        glGenBuffers(buffers);
        for (int index = 0; index < 8; index++) {
            if (index < 7) java.util.Arrays.fill(data[index], index + 1);
            glBindBuffer(GL_SHADER_STORAGE_BUFFER, buffers[index]);
            glBufferData(GL_SHADER_STORAGE_BUFFER, data[index], GL_DYNAMIC_COPY);
            glBindBufferBase(GL_SHADER_STORAGE_BUFFER, index, buffers[index]);
        }
        int density = glGenTextures();
        glBindTexture(GL_TEXTURE_3D, density);
        glTexStorage3D(GL_TEXTURE_3D, 1, GL_RGBA8, 16, 16, 16);
        glBindImageTexture(0, density, 0, true, 0, GL_WRITE_ONLY, GL_RGBA8);
        boolean replace = arm.startsWith("refill");
        boolean update = arm.startsWith("subdata");
        int count = SharedDraw.race(display, caps, draw, iteration -> {
            if (iteration > 0 && (replace || update)) {
                int index = iteration % 7;
                glBindBuffer(GL_SHADER_STORAGE_BUFFER, buffers[index]);
                if (replace) glBufferData(GL_SHADER_STORAGE_BUFFER, data[index], GL_DYNAMIC_COPY);
                else glBufferSubData(GL_SHADER_STORAGE_BUFFER, 0, data[index]);
                glBindBufferBase(GL_SHADER_STORAGE_BUFFER, index, buffers[index]);
            }
            step(phase);
        });
        glMemoryBarrier(GL_TEXTURE_UPDATE_BARRIER_BIT | GL_BUFFER_UPDATE_BARRIER_BIT);
        glBindBuffer(GL_SHADER_STORAGE_BUFFER, buffers[7]);
        int[] values = new int[4096];
        glGetBufferSubData(GL_SHADER_STORAGE_BUFFER, 0, values);
        int[] pixels = new int[4096];
        glGetTexImage(GL_TEXTURE_3D, 0, GL_RGBA, GL_UNSIGNED_INT_8_8_8_8_REV, pixels);
        Replay.check("read");
        for (int value : values)
            if (value != count*87)
                throw new AssertionError(value + " != " + count*87);
        for (int pixel : pixels)
            if (pixel != 0xff00001c) throw new AssertionError(Integer.toHexString(pixel));
        glUseProgram(0);
        glDeleteProgram(compute);
        glDeleteBuffers(buffers);
        glDeleteTextures(density);
        return count * 3;
    }

    private static void step(int phase) {
        for (int index = 0; index < 3; index++) {
            glUniform1ui(phase, index);
            glDispatchCompute(4, 4, 4);
            glMemoryBarrier(GL_SHADER_STORAGE_BARRIER_BIT);
        }
        glMemoryBarrier(GL_TEXTURE_FETCH_BARRIER_BIT | GL_SHADER_IMAGE_ACCESS_BARRIER_BIT | GL_BUFFER_UPDATE_BARRIER_BIT);
    }
}
