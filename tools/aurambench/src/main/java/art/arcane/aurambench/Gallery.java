package art.arcane.aurambench;

import art.arcane.portalforge.api.OpticsPortalsApi;
import art.arcane.portalforge.api.PortalOpening;
import art.arcane.portalforge.api.PortalService;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.state.BlockState;

import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.UUID;

final class Gallery implements AutoCloseable {
    private final PortalService service;
    private final List<UUID> ids = new ArrayList<>();
    private final Map<BlockPos, BlockState> originals = new HashMap<>();
    private final ServerLevel destination;

    Gallery(MinecraftServer server, boolean crossing) {
        service = OpticsPortalsApi.portals(server);
        destination = Objects.requireNonNull(server.getLevel(Level.NETHER));
        for (int east = -10; east <= 10; east++) for (int south = -13; south <= 13; south++) {
            var floor = new BlockPos(east, 143, south);
            place(floor, ((east ^ south) & 3) == 0 ? Blocks.SEA_LANTERN.defaultBlockState() : Blocks.POLISHED_DEEPSLATE.defaultBlockState());
            if (Math.abs(east) == 9 && south % 4 == 0) {
                for (int height = 1; height <= 9; height++) {
                    place(floor.above(height), (east < 0 ? Blocks.GOLD_BLOCK : Blocks.OXIDIZED_COPPER).defaultBlockState());
                }
            }
        }
        var back = PortalOpening.between(Level.NETHER, Direction.SOUTH, new BlockPos(-4, 144, -8), new BlockPos(4, 151, -8));
        if (crossing) {
            var entry = PortalOpening.between(Level.OVERWORLD, Direction.NORTH, new BlockPos(-4, 232, 0), new BlockPos(4, 239, 0));
            ids.add(service.link(entry, back).first().id());
        } else {
            var front = PortalOpening.between(Level.NETHER, Direction.NORTH, new BlockPos(-4, 144, 8), new BlockPos(4, 151, 8));
            ids.add(service.mirror(front).first().id());
            ids.add(service.mirror(back).first().id());
        }
    }

    private void place(BlockPos pos, BlockState state) {
        if (destination.getBlockEntity(pos) != null) throw new IllegalStateException("Occupied gallery at " + pos);
        originals.put(pos, destination.getBlockState(pos));
        destination.setBlock(pos, state, 3);
    }

    boolean ready() { return ids.stream().allMatch(id -> service.find(id).isPresent()); }

    @Override public void close() {
        for (var id : ids) if (!service.remove(id)) throw new IllegalStateException("Cannot remove benchmark portal " + id);
        originals.forEach((pos, state) -> destination.setBlock(pos, state, 3));
    }
}
