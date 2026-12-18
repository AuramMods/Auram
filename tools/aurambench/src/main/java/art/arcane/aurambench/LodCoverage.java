package art.arcane.aurambench;

import me.cortex.voxy.client.network.ClientLodStream;
import me.cortex.voxy.common.world.WorldEngine;
import me.cortex.voxy.commonImpl.WorldIdentifier;
import net.minecraft.client.multiplayer.ClientLevel;

import java.util.Arrays;
import java.util.LinkedHashSet;
import java.util.Map;

final class LodCoverage {
    private final long[] keys;
    private int confirmed;
    private long nextAttempt;

    LodCoverage(Scene scene) {
        var positions = new LinkedHashSet<Long>();
        int margin = (scene.margin() + 3) / 4;
        for (long millis = 0; millis <= scene.period(); millis += 250) {
            var pose = scene.at(millis * 1_000_000L);
            int centerX = (int) Math.floor(pose.posX() / 64);
            int centerZ = (int) Math.floor(pose.posZ() / 64);
            for (int east = -margin; east <= margin; east++) for (int south = -margin; south <= margin; south++) {
                for (int height = 0; height <= 1; height++) {
                    positions.add(WorldEngine.getWorldSectionId(1, centerX + east, height, centerZ + south));
                }
            }
            if (positions.size() > 8192) throw new IllegalArgumentException("Split this LOD route into smaller scenes");
        }
        keys = positions.stream().mapToLong(Long::longValue).toArray();
    }

    String prepare(ClientLevel level, long now) {
        if (!ClientLodStream.hasScope()) return "Waiting for Voxy multiplayer scope";
        var world = WorldIdentifier.ofEngineNullable(level);
        var session = world == null ? null : ClientLodStream.directSession(world);
        if (session == null) return "Waiting for Voxy direct LOD session";
        boolean retry = now >= nextAttempt;
        if (retry) nextAttempt = now + 2_000_000_000L;
        long[] pending = new long[Math.max(0, Math.min(session.capacity(), 32))];
        int count = 0;
        confirmed = 0;
        for (long key : keys) {
            switch (session.state(key)) {
                case PRESENT -> confirmed++;
                case UNAVAILABLE -> { if (retry) session.revisit(key); }
                case NEEDS_REQUEST -> { if (count < pending.length) pending[count++] = key; }
            }
        }
        if (count > 0) {
            long[] required = Arrays.copyOf(pending, count);
            session.fetch(required, required);
        }
        return confirmed == keys.length ? null : "Warming client Voxy sections " + confirmed + "/" + keys.length;
    }

    Map<String, Object> report() {
        return Map.of("cache", "route-warm", "level", 1, "required", keys.length, "confirmed", confirmed,
                "received", ClientLodStream.getReceivedSectionCount(), "keys", keys);
    }
}
