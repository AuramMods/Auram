package dev.auram.bliss.qa;

import java.nio.ByteBuffer;
import java.util.ArrayList;
import java.util.List;
import java.util.concurrent.CompletableFuture;
import java.util.concurrent.CompletionException;
import java.util.function.LongConsumer;
import java.util.zip.CRC32;
import net.minecraft.client.Minecraft;
import net.minecraft.core.BlockPos;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.level.Level;
import net.minecraft.world.phys.Vec3;
import net.minecraftforge.fluids.FluidStack;
import net.minecraftforge.fluids.capability.IFluidHandler;
import net.minecraftforge.registries.ForgeRegistries;
import org.lwjgl.system.MemoryUtil;

import static org.lwjgl.opengl.GL41C.*;

public final class FieldFixture {
    private static final ResourceLocation WIND_ID = new ResourceLocation("auram_bliss_probe", "crosswind");
    private static final BlockPos FAN_OUTLET = new BlockPos(38, 77, 40);
    private static ServerLevel routeLevel;
    private static List<LongConsumer> observers = List.of();
    private static long uploadCount, uploadBytes, uploadMaxBytes, packNanos, uploadNanos;
    private static long uploadStarted = System.nanoTime();

    private FieldFixture() {}

    public static CompletableFuture<Void> configure(String instruction) {
        var server = Minecraft.m_91087_().m_91092_();
        return CompletableFuture.runAsync(() -> {
            var level = server.m_129880_(Level.f_46428_);
            try {
                String[] parts = instruction.split(" ");
                switch (parts[0]) {
                    case "smelteries" -> {
                        for (int index = 1; index < parts.length; index++) fillSmeltery(level, parts[index]);
                    }
                    case "rf" -> {
                        observers = routes(level, Integer.parseInt(parts[1]));
                        routeLevel = level;
                    }
                    case "wind" -> {
                        var wind = Class.forName("art.arcane.auram.wind.Wind");
                        boolean enabled = Boolean.parseBoolean(parts[1]);
                        if (enabled) {
                            wind.getMethod("setEmitter", ServerLevel.class, ResourceLocation.class, BlockPos.class, Vec3.class, float.class)
                                    .invoke(null, level, WIND_ID, FAN_OUTLET, new Vec3(1, 0, 0), 0.3f);
                        } else {
                            wind.getMethod("stopEmitter", ServerLevel.class, ResourceLocation.class, BlockPos.class)
                                    .invoke(null, level, WIND_ID, FAN_OUTLET);
                        }
                    }
                    default -> throw new IllegalArgumentException("Unknown fixture action " + parts[0]);
                }
            } catch (ReflectiveOperationException error) {
                throw new CompletionException(error);
            }
        }, server);
    }

    private static void fillSmeltery(ServerLevel level, String coordinates) throws ReflectiveOperationException {
        String[] axes = coordinates.split(",");
        var position = new BlockPos(Integer.parseInt(axes[0]), Integer.parseInt(axes[1]), Integer.parseInt(axes[2]));
        var controller = level.m_7702_(position);
        if (controller == null || controller.getClass().getMethod("getStructure").invoke(controller) == null) {
            throw new IllegalStateException("Smeltery did not form at " + coordinates);
        }
        var tank = (IFluidHandler) controller.getClass().getMethod("getTank").invoke(controller);
        var iron = ForgeRegistries.FLUIDS.getValue(new ResourceLocation("tconstruct", "molten_iron"));
        int accepted = tank.fill(new FluidStack(iron, 500), IFluidHandler.FluidAction.EXECUTE);
        controller.m_6596_();
        if (tank.getFluidInTank(0).isEmpty()) throw new IllegalStateException("No molten iron at " + coordinates);
        System.out.printf("QA_SMELTERY position=%s filled=%d contained=%d%n",
                coordinates, accepted, tank.getFluidInTank(0).getAmount());
    }

    private static List<LongConsumer> routes(ServerLevel level, int count) throws ReflectiveOperationException {
        var flow = Class.forName("art.arcane.auram.rf.RfFlow");
        var observe = flow.getMethod("observeLongRoute", ServerLevel.class, long[].class);
        var routes = new ArrayList<LongConsumer>(count);
        for (int row = 0; row < count; row++) {
            var positions = new ArrayList<Long>();
            int y = 75 + row % 4;
            int z = 34 + 2 * (row / 4);
            for (int x = 33; x < 44; x++) positions.add(BlockPos.m_121882_(x, y, z));
            for (int offset = 1; offset <= 5; offset++) positions.add(BlockPos.m_121882_(43, y, z + offset));
            var packed = positions.stream().mapToLong(Long::longValue).toArray();
            routes.add((LongConsumer) observe.invoke(null, level, packed));
        }
        return routes;
    }

    public static void tick(ServerLevel level) {
        if (level == routeLevel) {
            for (var observer : observers) observer.accept(100_000_000L);
        }
    }

    public static void addVaporUpload(long bytes, long packTime, long uploadTime) {
        uploadCount++;
        uploadBytes += bytes;
        uploadMaxBytes = Math.max(bytes, uploadMaxBytes);
        packNanos += packTime;
        uploadNanos += uploadTime;
    }

    public static void uploadMetrics(String label) {
        long now = System.nanoTime();
        System.out.printf("QA_EVT {\"event\":\"vapor_upload\",\"status\":\"pass\",\"context\":{\"label\":\"%s\",\"uploads\":%d,\"bytes\":%d,\"maxBytes\":%d,\"packNanos\":%d,\"uploadNanos\":%d,\"elapsedNanos\":%d}}%n",
                label, uploadCount, uploadBytes, uploadMaxBytes, packNanos, uploadNanos, now - uploadStarted);
        uploadStarted = now;
        uploadCount = uploadBytes = uploadMaxBytes = packNanos = uploadNanos = 0;
    }

    public static void readback(String label) throws ReflectiveOperationException {
        var vapor = Class.forName("art.arcane.auram.vapor.client.VaporTexture");
        var rf = Class.forName("art.arcane.auram.rf.client.RfFieldTexture");
        int vaporTexture = activeTexture(vapor);
        int rfTexture = activeTexture(rf);
        int binding = glGetInteger(GL_TEXTURE_BINDING_3D);
        int buffer = glGetInteger(GL_PIXEL_PACK_BUFFER_BINDING);
        int[] packFields = {GL_PACK_ALIGNMENT, GL_PACK_ROW_LENGTH, GL_PACK_IMAGE_HEIGHT,
                GL_PACK_SKIP_PIXELS, GL_PACK_SKIP_ROWS, GL_PACK_SKIP_IMAGES};
        int[] packState = new int[packFields.length];
        for (int i = 0; i < packFields.length; i++) {
            packState[i] = glGetInteger(packFields[i]);
            glPixelStorei(packFields[i], i == 0 ? 1 : 0);
        }
        ByteBuffer data = null;
        try {
            glBindBuffer(GL_PIXEL_PACK_BUFFER, 0);
            glBindTexture(GL_TEXTURE_3D, vaporTexture);
            data = MemoryUtil.memAlloc(readSize(4).totalBytes());
            glGetTexImage(GL_TEXTURE_3D, 0, GL_RGBA, GL_UNSIGNED_BYTE, data);
            int visibleCells = 0;
            long density = 0;
            var checksum = new CRC32();
            for (int cell = 0; cell < data.capacity(); cell += 4) {
                int previous = data.get(cell) & 255;
                int current = data.get(cell + 1) & 255;
                if (previous > 0 || current > 0) visibleCells++;
                density += current;
                checksum.update(current);
            }
            int gl = glGetError();
            if (gl != 0 || visibleCells == 0) throw new IllegalStateException("Vapor readback " + visibleCells + ", GL " + gl);
            RfSnapshot flow = sampleRf(rfTexture);
            System.out.printf("QA_EVT {\"event\":\"field_readback\",\"status\":\"pass\",\"context\":{\"label\":\"%s\",\"cells\":%d,\"density\":%d,\"checksum\":%d,\"rfTexture\":%d,\"rfCells\":%d,\"rfChecksum\":%d,\"vaporBytes\":%d,\"rfBytes\":%d}}%n",
                    label, visibleCells, density, checksum.getValue(), rfTexture, flow.cells(), flow.checksum(), data.capacity(), flow.bytes());
        } finally {
            if (data != null) MemoryUtil.memFree(data);
            glBindTexture(GL_TEXTURE_3D, binding);
            glBindBuffer(GL_PIXEL_PACK_BUFFER, buffer);
            for (int i = 0; i < packFields.length; i++) glPixelStorei(packFields[i], packState[i]);
        }
    }

    private record ReadSize(int sliceBytes, int totalBytes) {}

    private static ReadSize readSize(int stride) {
        int width = glGetTexLevelParameteri(GL_TEXTURE_3D, 0, GL_TEXTURE_WIDTH);
        int height = glGetTexLevelParameteri(GL_TEXTURE_3D, 0, GL_TEXTURE_HEIGHT);
        int depth = glGetTexLevelParameteri(GL_TEXTURE_3D, 0, GL_TEXTURE_DEPTH);
        if (width <= 0 || height <= 0 || depth <= 0) {
            throw new IllegalStateException("Invalid field texture size " + width + "x" + height + "x" + depth);
        }
        int sliceBytes = Math.multiplyExact(Math.multiplyExact(width, height), stride);
        return new ReadSize(sliceBytes, Math.multiplyExact(sliceBytes, depth));
    }

    private record RfSnapshot(int cells, long checksum, int bytes) {}

    private static RfSnapshot sampleRf(int texture) {
        glBindTexture(GL_TEXTURE_3D, texture);
        final int stride = 4 * Integer.BYTES;
        ReadSize size = readSize(stride);
        var data = MemoryUtil.memAlloc(size.totalBytes());
        try {
            glGetTexImage(GL_TEXTURE_3D, 0, GL_RGBA_INTEGER, GL_UNSIGNED_INT, data);
            // Exclude the extra slice containing the clocks that advance every frame.
            data.limit(size.totalBytes() - size.sliceBytes());
            int occupied = 0;
            for (int offset = 0; offset < data.limit(); offset += stride) {
                if ((data.getInt(offset) | data.getInt(offset + 4) | data.getInt(offset + 8)) != 0) occupied++;
            }
            int error = glGetError();
            if (error != 0 || occupied == 0) throw new IllegalStateException("RF readback " + occupied + ", GL " + error);
            var checksum = new CRC32();
            checksum.update(data);
            return new RfSnapshot(occupied, checksum.getValue(), size.totalBytes());
        } finally {
            MemoryUtil.memFree(data);
        }
    }

    private static int activeTexture(Class<?> type) throws ReflectiveOperationException {
        var active = type.getDeclaredField("active");
        active.setAccessible(true);
        if (!active.getBoolean(null)) throw new IllegalStateException(type.getSimpleName() + " inactive");
        int texture = (int) type.getMethod("texture").invoke(null);
        if (texture == 0) throw new IllegalStateException(type.getSimpleName() + " missing texture");
        return texture;
    }
}
