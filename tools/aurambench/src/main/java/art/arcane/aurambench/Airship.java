package art.arcane.aurambench;

import dev.ryanhcode.sable.api.SubLevelAssemblyHelper;
import dev.ryanhcode.sable.api.physics.handle.RigidBodyHandle;
import dev.ryanhcode.sable.api.sublevel.SubLevelContainer;
import dev.ryanhcode.sable.companion.math.BoundingBox3i;
import dev.ryanhcode.sable.sublevel.ServerSubLevel;
import dev.ryanhcode.sable.sublevel.storage.SubLevelRemovalReason;
import net.minecraft.core.BlockPos;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.level.block.Blocks;
import net.minecraftforge.registries.ForgeRegistries;
import org.joml.Vector3d;

import java.util.ArrayList;
import java.util.Objects;

final class Airship {
    private final ServerLevel level;
    private final ServerSubLevel ship;
    private final Vector3d start;
    private final Vector3d velocity = new Vector3d();
    private final Vector3d rotation = new Vector3d();
    private double travel;

    Airship(ServerLevel level) {
        this.level = level;
        var envelope = Objects.requireNonNull(ForgeRegistries.BLOCKS.getValue(new ResourceLocation("aeronautics", "cyan_envelope")));
        var keel = new BlockPos(0, 202, 0);
        var hull = new ArrayList<BlockPos>();
        for (int east = -7; east <= 7; east++) for (int south = -3; south <= 3; south++) {
            for (int up = 0; up <= 8; up++) {
                double radius = east * east / 49. + south * south / 9. + (up - 5) * (up - 5) / 9.;
                var block = radius <= 1 ? envelope : up == 0 && Math.abs(east) <= 4 && Math.abs(south) <= 1
                        ? Blocks.SPRUCE_PLANKS : up <= 3 && Math.abs(east) == 3 && Math.abs(south) == 1 ? Blocks.OAK_LOG : null;
                if (block == null) continue;
                var pos = keel.offset(east, up, south);
                level.setBlockAndUpdate(pos, block.defaultBlockState());
                hull.add(pos);
            }
        }
        ship = Objects.requireNonNull(SubLevelAssemblyHelper.assembleBlocks(level, keel, hull,
                new BoundingBox3i(keel.offset(-7, 0, -3), keel.offset(7, 8, 3))));
        start = new Vector3d(ship.logicalPose().position());
    }

    void update(long elapsedNs) {
        var body = RigidBodyHandle.of(ship);
        if (!body.isValid()) throw new IllegalStateException("Lost Sable airship");
        var actual = ship.logicalPose().position();
        double seconds = Math.max(0, elapsedNs) * 1e-9;
        travel = Math.max(travel, Math.hypot(actual.x - start.x, actual.z - start.z));
        velocity.set(13 * Math.sin(seconds * Math.PI / 8), 1.2 * Math.sin(seconds), 0).add(start).sub(actual).mul(3);
        velocity.y += 0.5;
        velocity.sub(body.getLinearVelocity());
        rotation.set(0, 0.12, 0).sub(body.getAngularVelocity());
        body.addLinearAndAngularVelocity(velocity, rotation);
    }

    long distanceCm() { return Math.round(travel * 100); }

    void close() {
        SubLevelContainer.getContainer(level).removeSubLevel(ship, SubLevelRemovalReason.REMOVED);
    }
}
