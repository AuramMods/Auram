package art.arcane.aurambench;

import net.minecraft.server.level.ServerChunkCache;
import net.minecraft.server.level.TicketType;
import net.minecraft.world.level.ChunkPos;
import net.minecraft.world.level.chunk.ChunkStatus;

import java.util.ArrayDeque;
import java.util.Comparator;
import java.util.LinkedHashSet;
import java.util.concurrent.CompletableFuture;

final class Corridor {
    private static final TicketType<ChunkPos> TICKET = TicketType.create("aurambench-route", Comparator.comparingLong(ChunkPos::toLong));
    private record Pending(ChunkPos pos, CompletableFuture<Boolean> future) {}
    private final ServerChunkCache chunks;
    private final ArrayDeque<ChunkPos> remaining;
    private final ArrayDeque<Pending> requests = new ArrayDeque<>();
    final int total;

    Corridor(Scene scene, ServerChunkCache chunks, int radius) {
        this.chunks = chunks;
        var positions = new LinkedHashSet<ChunkPos>();
        var keys = scene.route();
        boolean startOnly = scene.fixture().equals("frontier");
        for (int index = 1; index < keys.size(); index++) {
            var from = keys.get(index - 1).pose();
            var to = keys.get(index).pose();
            int steps = Math.max(1, (int) Math.ceil(Math.hypot(to[0] - from[0], to[2] - from[2]) / 8));
            int lastStep = startOnly ? 0 : steps;
            for (int step = 0; step <= lastStep; step++) {
                double fraction = (double) step / steps;
                int centerX = (int) Math.floor((from[0] + (to[0] - from[0]) * fraction) / 16);
                int centerZ = (int) Math.floor((from[2] + (to[2] - from[2]) * fraction) / 16);
                for (int east = -radius; east <= radius; east++) {
                    for (int south = -radius; south <= radius; south++) {
                        positions.add(new ChunkPos(centerX + east, centerZ + south));
                        if (positions.size() > 220000) throw new IllegalArgumentException("Route exceeds 220000 chunks; split into scenes");
                    }
                }
            }
            if (startOnly) break;
        }
        remaining = new ArrayDeque<>(positions);
        total = remaining.size();
    }

    int completed() { return total - remaining.size() - requests.size(); }

    boolean ready() {
        for (int index = requests.size(); index > 0; index--) {
            Pending request = requests.remove();
            if (!request.future().isDone()) requests.add(request);
            else {
                if (!request.future().join()) throw new IllegalStateException("Failed to prepare " + request.pos());
                chunks.removeRegionTicket(TICKET, request.pos(), 0, request.pos());
            }
        }
        while (!remaining.isEmpty() && requests.size() < 32) {
            ChunkPos pos = remaining.remove();
            chunks.addRegionTicket(TICKET, pos, 0, pos);
            requests.add(new Pending(pos, CompletableFuture.supplyAsync(() -> chunks.getChunkFuture(pos.x, pos.z, ChunkStatus.FULL, true))
                    .thenCompose(future -> future).thenApply(result -> result.left().filter(chunk -> chunk.getPos().equals(pos)
                            && chunk.getStatus().isOrAfter(ChunkStatus.FULL)).isPresent())));
        }
        return completed() == total;
    }
}
