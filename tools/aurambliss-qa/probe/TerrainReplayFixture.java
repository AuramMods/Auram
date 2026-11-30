package dev.auram.bliss.qa;

import java.util.zip.CRC32;
import org.lwjgl.system.MemoryUtil;

import static org.lwjgl.opengl.GL41C.*;

public final class TerrainReplayFixture {
    private static boolean enabled;
    private static boolean disable;
    private static boolean unfilteredBinary;
    private static long frames, attempts, draws, submissions, submittedDraws;

    private TerrainReplayFixture() {}

    public static void begin(String mode) {
        disable = switch (mode) {
            case "stock" -> true;
            case "candidate", "original" -> false;
            default -> throw new IllegalArgumentException("Unknown terrain cull mode " + mode);
        };
        unfilteredBinary = mode.equals("original");
        enabled = true;
        frames = attempts = draws = submissions = submittedDraws = 0;
    }

    public static boolean disableCull() {
        return disable;
    }

    public static void finishFrame() {
        if (enabled) frames++;
    }

    public static void attempt(int count) {
        if (enabled) {
            attempts++;
            draws += count;
        }
    }

    public static void submission(int count) {
        if (enabled) {
            if (unfilteredBinary) attempt(count);
            submissions++;
            submittedDraws += count;
        }
    }

    public static void readback(String label) throws ReflectiveOperationException {
        var volume = Class.forName("dev.auram.photon.compat.lpv.RasterLightVolume");
        var active = volume.getDeclaredField("active");
        active.setAccessible(true);
        var occupancy = volume.getDeclaredField("occupancy");
        occupancy.setAccessible(true);
        var target = occupancy.get(active.get(null));
        var textureMethod = target.getClass().getDeclaredMethod("texture");
        textureMethod.setAccessible(true);
        int texture = (int) textureMethod.invoke(target);
        int binding = glGetInteger(GL_TEXTURE_BINDING_2D);
        int buffer = glGetInteger(GL_PIXEL_PACK_BUFFER_BINDING);
        int[] packFields = {GL_PACK_ALIGNMENT, GL_PACK_ROW_LENGTH, GL_PACK_SKIP_PIXELS, GL_PACK_SKIP_ROWS};
        int[] packState = new int[packFields.length];
        for (int i = 0; i < packFields.length; i++) {
            packState[i] = glGetInteger(packFields[i]);
            glPixelStorei(packFields[i], i == 0 ? 1 : 0);
        }
        try {
            glBindBuffer(GL_PIXEL_PACK_BUFFER, 0);
            glBindTexture(GL_TEXTURE_2D, texture);
            int width = glGetTexLevelParameteri(GL_TEXTURE_2D, 0, GL_TEXTURE_WIDTH);
            int height = glGetTexLevelParameteri(GL_TEXTURE_2D, 0, GL_TEXTURE_HEIGHT);
            var data = MemoryUtil.memAlloc(Math.multiplyExact(Math.multiplyExact(width, height), 4));
            try {
                glGetTexImage(GL_TEXTURE_2D, 0, GL_RED_INTEGER, GL_UNSIGNED_INT, data);
                int nonzero = 0;
                while (data.remaining() >= Integer.BYTES) {
                    if (data.getInt() != 0) nonzero++;
                }
                data.rewind();
                var checksum = new CRC32();
                checksum.update(data);
                int error = glGetError();
                if (error != 0 || nonzero == 0 || frames == 0 || attempts < submissions) {
                    throw new IllegalStateException("Invalid terrain readback, GL " + error + ", occupied " + nonzero
                            + ", attempts " + attempts + ", submissions " + submissions);
                }
                System.out.printf("QA_EVT {\"event\":\"terrain_readback\",\"status\":\"pass\",\"context\":{\"label\":\"%s\",\"frames\":%d,\"attempts\":%d,\"submissions\":%d,\"draws\":%d,\"submittedDraws\":%d,\"occupied\":%d,\"checksum\":%d}}%n",
                        label, frames, attempts, submissions, draws, submittedDraws, nonzero, checksum.getValue());
            } finally {
                MemoryUtil.memFree(data);
            }
        } finally {
            glBindTexture(GL_TEXTURE_2D, binding);
            glBindBuffer(GL_PIXEL_PACK_BUFFER, buffer);
            for (int i = 0; i < packFields.length; i++) glPixelStorei(packFields[i], packState[i]);
        }
    }
}
