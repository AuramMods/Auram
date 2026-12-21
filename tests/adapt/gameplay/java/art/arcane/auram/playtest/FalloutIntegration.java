package art.arcane.auram.playtest;

import art.arcane.adapt.api.player.LearnOptions;
import art.arcane.adapt.platform.value.Id;
import art.arcane.auram.atmos.compat.nuclear.NuclearcraftWeather;
import art.arcane.auram.compat.adapt.AuramSkills;
import art.arcane.auram.weather.WeatherNetwork;
import art.arcane.auramtechprogression.compat.nuclear.NuclearAdaptations;
import art.arcane.auramtechprogression.compat.nuclear.NuclearProgress;
import nc.radiation.PlayerRadiation;
import nc.radiation.WorldRadiation;
import net.minecraft.core.Direction;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.network.protocol.Packet;
import net.minecraft.network.protocol.game.ClientboundCustomPayloadPacket;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.ChunkPos;
import net.minecraft.world.level.Level;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.Vec3;

import static art.arcane.auram.playtest.Playtest.*;

final class FalloutIntegration implements Playtest.Scenario {
    private static final Id SKILL = Id.parse("auram:nuclear");
    private static final Id POWER = Id.parse("auram:nuclear/shield_fit");
    private final Receiver scout = new Receiver();
    private final Receiver companion = new Receiver();
    private ServerPlayer reader;
    private ServerPlayer neighbor;
    private int phase;

    @Override
    public boolean tick(MinecraftServer server, int ticks) throws Exception {
        if (ticks == 5) {
            reader = join(server, "FalloutScout", scout::receive);
            neighbor = join(server, "Neighbor", companion::receive);
        }
        if (ticks < 30 || profile(reader) == null || profile(neighbor) == null) return false;
        if (phase == 0 && !(enterOverworld(reader) & enterOverworld(neighbor))) return false;
        var profile = profile(reader);
        switch (phase) {
            case 0 -> {
                AuramSkills.assign(reader, NuclearProgress.SKILL);
                AuramSkills.assign(neighbor, NuclearProgress.SKILL);
                locked(reader, SKILL, POWER);
                locked(neighbor, SKILL, POWER);
                var geiger = new ItemStack(BuiltInRegistries.ITEM.get(NuclearProgress.itemId("geiger_counter")));
                reader.setItemInHand(InteractionHand.MAIN_HAND, geiger);
                check(!NuclearProgress.has(reader, "field/survey") && scout.rank == 0, "Holding a meter isn't a survey");
                var progress = profile.skill(SKILL);
                progress.flush();
                double before = progress.xp();
                check(WorldRadiation.rate(reader.serverLevel(), reader.blockPosition()) == 0, "Expected clean ground");
                geiger.use(reader.level(), reader, InteractionHand.MAIN_HAND);
                progress.flush();
                check(NuclearProgress.has(reader, "field/survey"), "Clean reading");
                check(progress.xp() > before, "Reading XP: " + before + " -> " + progress.xp());
                check(!NuclearProgress.has(neighbor, "field/survey")
                        && !profile(neighbor).learn(POWER, 1, LearnOptions.paying().quietly()).succeeded(), "Personal unlock");
                checkFixedMeter();
                purchase(reader, SKILL, POWER, 1);
                contaminate();
                phase++;
            }
            case 1, 2 -> {
                if (scout.rank != phase || !scout.hot) return false;
                check(companion.rank == 0 && !companion.coverage, "Shared survey without a purchase");
                check(scout.dimension.equals(Level.OVERWORLD.location()), "Overworld frame");
                purchase(reader, SKILL, POWER, phase + 1);
                phase++;
            }
            case 3 -> {
                if (scout.rank != 3 || !scout.hot) return false;
                var wasteland = server.getLevel(NuclearProgress.WASTELAND);
                check(wasteland != null, "Missing NuclearCraft Wasteland");
                reader.teleportTo(wasteland, -8, 140, -8, 0, 0);
                reader.setNoGravity(true);
                contaminate();
                phase++;
            }
            case 4 -> {
                if (!NuclearProgress.WASTELAND.location().equals(scout.dimension) || scout.rank != 3 || !scout.hot) return false;
                double dose = PlayerRadiation.dose(reader);
                double rate = WorldRadiation.rate(reader.serverLevel(), reader.blockPosition());
                check(profile.preferences().set(POWER, "enabled", "OFF"), "Disable survey");
                check(NuclearAdaptations.rank(reader, NuclearAdaptations.Perk.SURVEY) == 0, "Disabled rank");
                check(PlayerRadiation.dose(reader) == dose && rate == WorldRadiation.rate(reader.serverLevel(), reader.blockPosition()),
                        "Display changed physical radiation");
                phase++;
            }
            case 5 -> {
                if (scout.rank != 0) return false;
                check(!scout.coverage && profile.preferences().set(POWER, "enabled", "ON"), "Revoked frame");
                phase++;
            }
            case 6 -> {
                if (scout.rank != 3 || !scout.hot) return false;
                check(profile.unlearn(POWER, 0, LearnOptions.paying()).succeeded(), "Unlearn");
                phase++;
            }
            case 7 -> {
                if (scout.rank != 0) return false;
                check(!scout.coverage && !companion.coverage, "Stale survey after unlearning");
                return true;
            }
        }
        return false;
    }

    private void checkFixedMeter() {
        var level = neighbor.serverLevel();
        var position = neighbor.blockPosition().east();
        var meter = BuiltInRegistries.BLOCK.get(NuclearProgress.itemId("geiger_block")).defaultBlockState();
        var hit = new BlockHitResult(Vec3.atCenterOf(position), Direction.WEST, position, false);
        var progress = profile(neighbor).skill(SKILL);
        progress.flush();
        double before = progress.xp();
        level.setBlockAndUpdate(position, meter);
        neighbor.setItemInHand(InteractionHand.MAIN_HAND, reader.getMainHandItem().copy());
        meter.use(level, neighbor, InteractionHand.MAIN_HAND, hit);
        check(!NuclearProgress.has(neighbor, "field/survey"), "Occupied hand is not a reading");
        neighbor.setItemInHand(InteractionHand.MAIN_HAND, ItemStack.EMPTY);
        meter.use(level, neighbor, InteractionHand.MAIN_HAND, hit);
        progress.flush();
        check(NuclearProgress.has(neighbor, "field/survey") && progress.xp() > before, "Placed meter unlock");
        for (int count = 0; count < 12; count++) meter.use(level, neighbor, InteractionHand.MAIN_HAND, hit);
        progress.flush();
        double capped = progress.xp();
        meter.use(level, neighbor, InteractionHand.MAIN_HAND, hit);
        progress.flush();
        check(capped == progress.xp(), "Repeated reading exceeded the XP cap");
    }

    private void contaminate() throws ReflectiveOperationException {
        var level = reader.serverLevel();
        scout.source = reader.chunkPosition();
        scout.hot = false;
        level.getChunk(scout.source.x, scout.source.z);
        double threshold = NuclearcraftWeather.minimumHarmfulRate();
        check(threshold > 0 && Double.isFinite(threshold), "Harm threshold " + threshold);
        var set = WorldRadiation.class.getDeclaredMethod("setChunkRate", ServerLevel.class, ChunkPos.class, double.class);
        set.setAccessible(true);
        set.invoke(null, level, scout.source, threshold * 64);
        check(WorldRadiation.rate(level, reader.blockPosition()) > threshold, "Real radioactive chunk");
    }

    @Override
    public String toString() {
        return "Fallout phase=" + phase + " rank=" + scout.rank + " in=" + scout.dimension + " coverage=" + scout.coverage
                + " source=" + scout.source + " hot=" + scout.hot;
    }

    private static final class Receiver {
        private ResourceLocation dimension;
        private ChunkPos source;
        private long window;
        private int rank = -1;
        private boolean coverage;
        private boolean hot;

        private void receive(Packet<?> packet) {
            if (!(packet instanceof ClientboundCustomPayloadPacket payload)
                    || !payload.getIdentifier().toString().equals("auram:weather")) return;
            var data = payload.getData();
            try {
                int type = data.readVarInt();
                if (type == 0) {
                    long next = data.readLong();
                    if (next != window) {
                        hot = false;
                        coverage = false;
                        window = next;
                    }
                    data.skipBytes(12);
                    boolean desert = data.isReadable() && data.readBoolean();
                    dimension = desert ? WeatherNetwork.ATUM.location()
                            : data.isReadable() ? data.readResourceLocation() : Level.OVERWORLD.location();
                    if (data.isReadable()) data.readBoolean();
                    if (data.isReadable()) data.readBoolean();
                    rank = data.isReadable() ? data.readUnsignedByte() : 0;
                } else if (type == 1 && window == data.readLong()) {
                    int column = data.readInt();
                    int row = data.readInt();
                    int count = WeatherNetwork.TILE_CELLS;
                    data.skipBytes(count * 4);
                    if (data.readableBytes() != count * 3) return;
                    coverage = true;
                    check(rank > 0, "Survey bytes without rank");
                    if (source == null || (source.x >> 4) != column || (source.z >> 4) != row) return;
                    int index = (source.z & 15) * 16 + (source.x & 15);
                    int reading = data.getUnsignedByte(data.readerIndex() + count + index);
                    int direction = data.getUnsignedByte(data.readerIndex() + count * 2 + index);
                    check(direction <= (rank > 1 ? 9 : 1), "Wind disclosed too early");
                    hot = reading > 0 && direction != 0;
                }
            } finally {
                data.release();
            }
        }
    }
}
