package art.arcane.aurambench;

import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.Container;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.HopperBlock;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.properties.BlockStateProperties;
import net.minecraftforge.registries.ForgeRegistries;

import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;

final class Workshop implements AutoCloseable {
    private final ServerLevel level;
    private final Map<BlockPos, BlockState> originals = new LinkedHashMap<>();
    private final List<Container> outputs = new ArrayList<>();
    private final List<Container> feeders = new ArrayList<>();
    private final List<BlockPos> shafts = new ArrayList<>();
    private long baseline, removed;

    Workshop(ServerLevel level) {
        this.level = level;
        var motor = component("creative_motor").setValue(BlockStateProperties.FACING, Direction.SOUTH);
        var shaft = component("shaft").setValue(BlockStateProperties.AXIS, Direction.Axis.Z);
        var cog = component("cogwheel").setValue(BlockStateProperties.AXIS, Direction.Axis.Z);
        for (int east = -16; east <= 16; east++) {
            for (int south = -14; south <= 14; south++) {
                put(new BlockPos(east, 231, south), (south % 6 == 0 ? Blocks.SEA_LANTERN : Blocks.DEEPSLATE_TILES).defaultBlockState());
            }
        }
        for (int east : new int[]{-14,-10,-6,-2,2,6,10,14}) {
            put(new BlockPos(east, 238, -13), motor);
            for (int south = -12; south <= 12; south++) {
                BlockPos axle = new BlockPos(east, 238, south);
                put(axle, south % 2 == 0 ? shaft : cog);
                if (south == 12) shafts.add(axle);
                if (south % 2 != 0) line(new BlockPos(east, 232, south));
            }
        }
    }

    private BlockState component(String name) {
        return Objects.requireNonNull(ForgeRegistries.BLOCKS.getValue(new ResourceLocation("create", name)), name).defaultBlockState();
    }

    private void put(BlockPos pos, BlockState state) {
        if (level.getBlockEntity(pos) != null) throw new IllegalStateException("Occupied factory site at " + pos);
        originals.put(pos, level.getBlockState(pos));
        level.setBlock(pos, state, 3);
    }

    private Container container(BlockPos pos, BlockState state) {
        put(pos, state);
        if (level.getBlockEntity(pos) instanceof Container inventory) return inventory;
        throw new IllegalStateException("Missing " + state + " at " + pos);
    }

    private void line(BlockPos base) {
        BlockState hopper = Blocks.HOPPER.defaultBlockState().setValue(HopperBlock.FACING, Direction.DOWN);
        outputs.add(container(base, Blocks.BARREL.defaultBlockState()));
        container(base.above(), hopper);
        var smoker = container(base.above(2), Blocks.SMOKER.defaultBlockState());
        smoker.setItem(1, new ItemStack(Items.COAL_BLOCK, 64));
        container(base.above(3), hopper);
        var feed = container(base.above(4), Blocks.BARREL.defaultBlockState());
        feeders.add(feed);
        stock(feed);
    }

    private void stock(Container feed) {
        for (int slot = 0; slot < feed.getContainerSize(); slot++) feed.setItem(slot, new ItemStack(Items.BEEF, 64));
    }

    int turning() {
        int active = 0;
        for (var pos : shafts) {
            var axle = Objects.requireNonNull(level.getBlockEntity(pos), "Missing axle");
            try {
                if (((Number) axle.getClass().getMethod("getSpeed").invoke(axle)).floatValue() != 0) active++;
            } catch (ReflectiveOperationException error) {
                throw new IllegalStateException("Cannot inspect Create shaft", error);
            }
        }
        return active;
    }

    long count() {
        long total = removed;
        for (Container output : outputs) {
            for (int slot = 0; slot < output.getContainerSize(); slot++) {
                var item = output.getItem(slot);
                if (item.is(Items.COOKED_BEEF)) total += item.getCount();
            }
        }
        return total;
    }

    void service() {
        for (Container feed : feeders) if (feed.isEmpty()) stock(feed);
        for (Container output : outputs) {
            if (output.getItem(18).isEmpty()) continue;
            for (int slot = 0; slot < output.getContainerSize(); slot++) {
                var item = output.removeItemNoUpdate(slot);
                if (item.is(Items.COOKED_BEEF)) removed += item.getCount();
            }
            output.setChanged();
        }
    }

    void begin() { baseline = count(); }
    long products() { return count() - baseline; }

    @Override public void close() {
        for (var pos : originals.keySet()) {
            if (level.getBlockEntity(pos) instanceof Container inventory) inventory.clearContent();
        }
        originals.forEach((pos, state) -> level.setBlock(pos, state, 3));
    }
}
