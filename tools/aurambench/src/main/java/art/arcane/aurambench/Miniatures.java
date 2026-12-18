package art.arcane.aurambench;

import net.minecraft.core.BlockPos;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.item.DyeColor;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Blocks;
import qouteall.mini_scaled.BoxKey;
import qouteall.mini_scaled.MiniScaledRegistries;
import qouteall.mini_scaled.ScaleBoxRecord;
import qouteall.mini_scaled.ScaleBoxTravel;
import qouteall.mini_scaled.block.ScaleBoxPlaceholderBlockEntity;

import java.util.Objects;
import java.util.UUID;

final class Miniatures {
    private final ServerLevel level;
    private static final BlockPos WALL = new BlockPos(-3, 198, 1);

    Miniatures(ServerLevel level) {
        this.level = level;
        var server = level.getServer();
        var pockets = Objects.requireNonNull(server.getLevel(ScaleBoxTravel.POCKETS));
        var record = ScaleBoxRecord.get(server);
        for (int column = 0; column < 7; column++) {
            var key = new BoxKey(new UUID(104729, column + 1), 8, DyeColor.values()[column]);
            var origin = record.open(pockets, key).origin();
            for (int east = 0; east < 8; east++) for (int south = 0; south < 8; south++) {
                int height = (east * 31 + south * 5 + column) % 7;
                for (int up = 0; up <= height; up++) {
                    var block = up == height ? Blocks.SEA_LANTERN : up % 2 == 0 ? Blocks.CUT_COPPER : Blocks.DEEPSLATE_BRICKS;
                    pockets.setBlockAndUpdate(origin.offset(east, up, south), block.defaultBlockState());
                }
            }
            record.refresh(pockets, key);
            for (int row = 0; row < 4; row++) {
                var pos = WALL.offset(column, row, 0);
                level.setBlockAndUpdate(pos, MiniScaledRegistries.HOST.get().defaultBlockState());
                ((ScaleBoxPlaceholderBlockEntity) level.getBlockEntity(pos)).bind(key, "AuramBench");
            }
        }
    }

    static int previews(Level level) {
        int count = 0;
        for (var pos : BlockPos.betweenClosed(WALL, WALL.offset(6, 3, 0))) {
            if (level.getBlockEntity(pos) instanceof ScaleBoxPlaceholderBlockEntity host) {
                var preview = host.getModelData().get(ScaleBoxPlaceholderBlockEntity.PREVIEW);
                if (preview != null && !preview.snapshots().isEmpty()) count++;
            }
        }
        return count;
    }

    void close() {
        for (var pos : BlockPos.betweenClosed(WALL, WALL.offset(6, 3, 0))) level.removeBlock(pos, false);
    }
}
