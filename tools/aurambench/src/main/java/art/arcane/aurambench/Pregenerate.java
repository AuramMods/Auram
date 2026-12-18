package art.arcane.aurambench;

import net.minecraft.server.level.ServerChunkCache;
import net.minecraft.server.level.TicketType;
import net.minecraft.world.level.ChunkPos;
import net.minecraft.world.level.chunk.ChunkStatus;
import net.minecraftforge.common.MinecraftForge;
import net.minecraftforge.event.TickEvent;
import net.minecraftforge.event.server.ServerStartedEvent;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Comparator;
import java.util.Map;
import java.util.concurrent.CompletableFuture;

final class Pregenerate {
    private record Request(ChunkPos pos, CompletableFuture<Boolean> result, boolean ticket) {}
    private static final TicketType<ChunkPos> TICKET = TicketType.create("aurambench", Comparator.comparingLong(ChunkPos::toLong));
    private final Bench bench;
    private final Bench.Terrain terrain;
    private final ArrayList<ChunkPos> positions = new ArrayList<>();
    private final ArrayDeque<Request> pending = new ArrayDeque<>();
    private ServerChunkCache chunks;
    private long nextUpdate, started;
    private int cursor, done, reused, checkpoint;
    private long generationStart;
    private boolean verifying, stopping;

    Pregenerate(Bench bench, Bench.Terrain terrain) {
        this.bench = bench;
        this.terrain = terrain;
        MinecraftForge.EVENT_BUS.addListener(this::started);
        MinecraftForge.EVENT_BUS.addListener(this::tick);
    }

    private void started(ServerStartedEvent event) {
        for (var level : event.getServer().getAllLevels()) {
            if (level.dimension().location().toString().equals(terrain.dimension())) chunks = level.getChunkSource();
        }
        if (chunks == null) throw new IllegalStateException("Missing dimension " + terrain.dimension());
        int radius = terrain.radius();
        for (int blockZ = -radius; blockZ <= radius; blockZ += 16) {
            for (int blockX = -radius; blockX <= radius; blockX += 16) {
                for (int chunkZ = blockZ; chunkZ < blockZ + 16; chunkZ++) {
                    for (int chunkX = blockX; chunkX < blockX + 16; chunkX++) {
                        if (chunkX * chunkX + chunkZ * chunkZ <= radius * radius) positions.add(new ChunkPos(chunkX, chunkZ));
                    }
                }
            }
        }
        positions.sort(Comparator.comparingInt(pos -> Math.max(Math.abs(pos.x >> 4), Math.abs(pos.z >> 4))));
        started = bench.now();
        bench.stage("Preparing " + terrain.dimension());
    }

    private void tick(TickEvent.ServerTickEvent event) {
        if (chunks == null || stopping || event.phase != TickEvent.Phase.END) return;
        if (bench.cancelled()) {
            stopping = true;
            event.getServer().halt(false);
            return;
        }
        int backlog = pending.size();
        for (int index = 0; index < backlog; index++) {
            Request request = pending.removeFirst();
            ChunkPos pos = request.pos;
            if (!request.result.isDone()) {
                pending.addLast(request);
            } else if (request.result.join()) {
                if (request.ticket) chunks.removeRegionTicket(TICKET, pos, 0, pos);
                else if (!verifying) reused++;
                done++;
            } else if (verifying || request.ticket) {
                throw new IllegalStateException("Missing FULL chunk " + pos + " in " + terrain.dimension());
            } else {
                chunks.addRegionTicket(TICKET, pos, 0, pos);
                pending.addLast(new Request(pos, CompletableFuture.supplyAsync(() ->
                                chunks.getChunkFuture(pos.x, pos.z, ChunkStatus.FULL, true))
                        .thenCompose(future -> future)
                        .thenApply(result -> result.left().filter(chunk -> chunk.getPos().equals(pos)
                                && chunk.getStatus().isOrAfter(ChunkStatus.FULL)).isPresent()), true));
            }
        }
        boolean save = !verifying && done - reused - checkpoint >= 2048;
        if (save && pending.isEmpty()) {
            event.getServer().saveEverything(false, true, true);
            chunks.chunkMap.flushWorker();
            checkpoint = done - reused;
            save = false;
        }
        int limit = Runtime.getRuntime().maxMemory() < 10L << 30 ? 24 : 64;
        while (!save && cursor < positions.size() && pending.size() < limit) {
            ChunkPos pos = positions.get(cursor++);
            pending.addLast(new Request(pos, chunks.chunkMap.read(pos).thenApply(data -> data.filter(tag ->
                    tag.getString("Status").equals("minecraft:full") && tag.getInt("xPos") == pos.x
                            && tag.getInt("zPos") == pos.z).isPresent()), false));
        }
        long time = bench.now();
        if (generationStart == 0 && done > reused) generationStart = time;
        if (time >= nextUpdate || done == positions.size()) {
            nextUpdate = time + 2_000_000_000L;
            double rate = verifying ? done * 1e9 / Math.max(1, time - started)
                    : generationStart == 0 || time == generationStart ? 0 : (done - reused) * 1e9 / (time - generationStart);
            bench.write("terrain-progress", Map.of("timeNs", time, "chunks", done, "total", positions.size(),
                    "verifying", verifying, "reused", reused, "chunksPerSecond", rate,
                    "etaSeconds", rate > 0 ? Math.round((positions.size() - done) / rate) : -1));
        }
        if (done != positions.size()) return;
        if (!verifying) {
            bench.stage("Saving and checking " + terrain.dimension());
            event.getServer().saveEverything(false, true, true);
            chunks.chunkMap.flushWorker();
            verifying = true;
            cursor = done = 0;
            started = bench.now();
        } else {
            stopping = true;
            bench.write("server-done", Map.of("terrain", terrain, "timeNs", time, "verifiedChunks", done, "reused", reused));
            event.getServer().halt(false);
        }
    }
}
