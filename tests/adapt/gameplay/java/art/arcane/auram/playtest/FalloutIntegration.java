package art.arcane.auram.playtest;

import art.arcane.adapt.api.player.LearnOptions;
import art.arcane.adapt.platform.value.Id;
import art.arcane.auram.atmos.compat.nuclear.NuclearcraftWeather;
import art.arcane.auram.compat.adapt.AuramSkills;
import art.arcane.auram.weather.OverworldWeather;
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

import java.lang.reflect.Method;
import java.util.HashMap;
import java.util.Map;

import static art.arcane.auram.playtest.Playtest.*;

final class FalloutIntegration implements Playtest.Scenario {
    private static final Id SKILL = Id.parse("auram:nuclear");
    private static final Id POWER = Id.parse("auram:nuclear/shield_fit");
    private final Receiver scout = new Receiver();
    private final Receiver companion = new Receiver();
    private ServerPlayer reader;
    private ServerPlayer neighbor;
    private int phase;
    private int wind;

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
                turn(server, 1);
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
                if (OverworldWeather.falloutWind(reader.serverLevel(), reader.blockPosition()).x * wind < .8) return false;
                int downwind = scout.read(wind * 2, 0);
                int upwind = scout.read(-wind * 2, 0);
                if (downwind <= 0 || upwind < 0 || downwind <= upwind) return false;
                var road = reader.blockPosition().offset(wind * 32, 0, 0);
                if (WorldRadiation.rate(reader.serverLevel(), road) <= NuclearcraftWeather.minimumHarmfulRate()) return false;
                if (!scout.crossing()) return false;
                if (wind > 0) {
                    turn(server, -1);
                    return false;
                }
                var wasteland = server.getLevel(NuclearProgress.WASTELAND);
                check(wasteland != null, "Missing NuclearCraft Wasteland");
                reader.teleportTo(wasteland, -8, 140, -8, 0, 0);
                reader.setNoGravity(true);
                contaminate();
                phase++;
            }
            case 4 -> {
                if (!NuclearProgress.WASTELAND.location().equals(scout.dimension) || scout.rank != 3 || !scout.hot) return false;
                if (!scout.crossing()) return false;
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

    private void turn(MinecraftServer server, int direction) throws Exception {
        String command = "execute as FalloutScout at @s run weather affect ";
        var dispatcher = server.getCommands().getDispatcher();
        if (wind != 0) dispatcher.execute(command + "reset", server.createCommandSourceStack());
        wind = direction;
        for (int gust = 0; gust < 3; gust++) {
            check(dispatcher.execute(command + "wind " + (100 * direction) + " 0 10 90",
                    server.createCommandSourceStack()) > 0, "Turn the wind");
        }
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
        for (int column = -5; column <= 5; column++) {
            for (int row = -5; row <= 5; row++) {
                var chunk = new ChunkPos(scout.source.x + column, scout.source.z + row);
                level.getChunk(chunk.x, chunk.z);
                NuclearcraftWeather.capture(level, chunk, true);
            }
        }
        set.invoke(null, level, scout.source, threshold * 64);
        check(WorldRadiation.rate(level, reader.blockPosition()) > threshold, "Real radioactive chunk");
    }

    @Override
    public String toString() {
        return "Fallout phase=" + phase + " rank=" + scout.rank + " in=" + scout.dimension + " coverage=" + scout.coverage
                + " source=" + scout.source + " hot=" + scout.hot + " wind=" + wind + " route=" + scout.route
                + " west=" + scout.read(-2, 0) + " east=" + scout.read(2, 0);
    }

    private static final class Receiver {
        private ResourceLocation dimension;
        private ChunkPos source;
        private long window;
        private int rank = -1;
        private boolean coverage;
        private boolean hot;
        private final Map<ChunkPos, WeatherNetwork.Tile> samples = new HashMap<>();
        private String route;

        private int read(int offsetX, int offsetZ) {
            if (source == null) return -1;
            int column = source.x + offsetX;
            int row = source.z + offsetZ;
            var tile = samples.get(new ChunkPos(column >> 4, row >> 4));
            int index = (row & 15) * 16 + (column & 15);
            return tile == null || tile.survey()[index] == 0 ? -1 : tile.radiation()[index] & 255;
        }

        private boolean crossing() throws ReflectiveOperationException {
            for (int offset = -4; offset <= 4; offset++) {
                if (read(0, offset) < 0) return false;
            }
            var type = Class.forName("art.arcane.auram.weather.client.FalloutSurvey");
            var constructor = type.getDeclaredConstructor();
            constructor.setAccessible(true);
            var client = constructor.newInstance();
            Method accept = type.getDeclaredMethod("accept", WeatherNetwork.Tile.class, int.class, float.class);
            Method mark = type.getDeclaredMethod("mark", int.class, int.class);
            Method snapshot = type.getDeclaredMethod("snapshot", int[].class, int.class, int.class, int.class, int.class, float.class);
            accept.setAccessible(true);
            mark.setAccessible(true);
            snapshot.setAccessible(true);
            for (var tile : samples.values()) accept.invoke(client, tile, rank, 0f);
            mark.invoke(client, source.x, source.z + 4);
            int[] grid = new int[17 * 17];
            route = snapshot.invoke(client, grid, source.x, source.z - 4, 8, rank, 1f).toString();
            if (!route.equals("DETOUR_FOUND")) return false;
            for (var tile : samples.values()) {
                if ((source.z >> 4) != tile.z()) continue;
                byte[] cut = tile.survey().clone();
                int first = (source.z & 15) * 16;
                java.util.Arrays.fill(cut, first, first + 16, (byte) 0);
                var loss = new WeatherNetwork.Tile(window, tile.x(), tile.z(), tile.cells(), tile.flux(), tile.radiation(), cut);
                accept.invoke(client, loss, rank, 2f);
            }
            check(snapshot.invoke(client, grid, source.x, source.z - 4, 8, rank, 3f).toString().equals("MISSING")
                    && grid[grid.length / 2 + 4 * 17] == -1, "Route crossed an unmeasured region");
            check(snapshot.invoke(client, grid, source.x, source.z - 4, 8, rank, 16f).toString().equals("MISSING")
                    && java.util.Arrays.stream(grid).allMatch(value -> value == -1), "Stale readings looked safe");
            return true;
        }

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
                        samples.clear();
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
                    samples.remove(new ChunkPos(column, row));
                    if (data.readableBytes() != count * 3) return;
                    byte[] strength = new byte[count];
                    byte[] measured = new byte[count];
                    data.getBytes(data.readerIndex() + count, strength);
                    data.getBytes(data.readerIndex() + 2 * count, measured);
                    samples.put(new ChunkPos(column, row), new WeatherNetwork.Tile(window, column, row,
                            new int[count], null, strength, measured));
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
