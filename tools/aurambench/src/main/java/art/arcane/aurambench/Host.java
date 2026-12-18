package art.arcane.aurambench;

import art.arcane.adapt.client.server.ClientUiService;
import net.minecraft.core.BlockPos;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.level.GameRules;
import net.minecraft.world.level.GameType;
import net.minecraft.world.level.Level;
import net.minecraftforge.common.MinecraftForge;
import net.minecraftforge.event.TickEvent;
import net.minecraftforge.event.server.ServerStartedEvent;

import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

final class Host {
    private enum Phase { JOIN, TERRAIN, FIXTURE, READY, WARM, CAPTURE, FLUSH, DONE }
    private final Bench bench;
    private Phase phase = Phase.JOIN;
    private ServerLevel level;
    private Window window;
    private Window.Trace ticks;
    private Sampling sampling;
    private long begin, nextUpdate, tickNumber, prepared, deadline;
    private int movingTicks, actionIndex, generated;
    private double lastX, lastZ, distance;
    private Workshop workshop;
    private Gallery gallery;
    private Miniatures miniatures;
    private Airship airship;
    private Corridor destination;
    private long traverseNs;
    private Corridor corridor;
    private final List<BlockPos> forced = new ArrayList<>();
    private final List<Object> events = new ArrayList<>();

    Host(Bench bench) {
        this.bench = bench;
        MinecraftForge.EVENT_BUS.addListener(this::started);
        MinecraftForge.EVENT_BUS.addListener(this::tick);
        MinecraftForge.EVENT_BUS.addListener(this::traversed);
        MinecraftForge.EVENT_BUS.addListener(this::loaded);
    }

    private void loaded(net.minecraftforge.event.level.ChunkEvent.Load event) {
        if (phase == Phase.CAPTURE && event.getLevel() == level && event.isNewChunk() && window.contains(bench.now())) generated++;
    }

    private void traversed(art.arcane.portalforge.api.PortalTraverseEvent event) {
        if (phase == Phase.CAPTURE && bench.scene().crossing() && event.destination() == Level.NETHER && !event.isCanceled()) {
            traverseNs = bench.now();
            events.add(Map.of("timeNs", traverseNs, "tick", tickNumber, "kind", "crossing", "arrival", event.arrival().toString()));
        }
    }

    private void started(ServerStartedEvent event) {
        if (bench.plan.headless()) beginScene(event.getServer());
        else {
            bench.write("listening", Map.of("port", event.getServer().getPort()));
            deadline = bench.now() + 900_000_000_000L;
            bench.stage("Waiting for client");
        }
    }

    private void beginScene(MinecraftServer server) {
        Scene scene = bench.scene();
        level = null;
        for (var world : server.getAllLevels()) {
            if (world.dimension().location().toString().equals(scene.dimension())) level = world;
        }
        if (level == null) throw new IllegalArgumentException("Missing dimension " + scene.dimension());
        level.getGameRules().getRule(GameRules.RULE_DAYLIGHT).set(false, server);
        level.getGameRules().getRule(GameRules.RULE_WEATHER_CYCLE).set(false, server);
        level.setDayTime(scene.time());
        boolean rain = !scene.weather().equals("clear");
        level.setWeatherParameters(rain ? 0 : 2400000, 2400000, rain, scene.weather().equals("thunder"));
        int margin = Math.max(scene.margin(), server.getPlayerList().getViewDistance() + 1);
        corridor = new Corridor(scene, level.getChunkSource(), margin);
        destination = scene.crossing() ? new Corridor(scene, java.util.Objects.requireNonNull(server.getLevel(Level.NETHER)).getChunkSource(), margin) : null;
        traverseNs = 0;
        phase = Phase.TERRAIN;
        deadline = bench.now() + 900_000_000_000L;
        tickNumber = actionIndex = movingTicks = generated = 0;
        distance = 0;
        events.clear();
        bench.stage("Preparing route");
    }

    private void install(ServerPlayer player) {
        Scene scene = bench.scene();
        Pose start = scene.at(0);
        lastX = start.posX();
        lastZ = start.posZ();
        if (player != null) {
            player.setGameMode(GameType.SPECTATOR);
            player.teleportTo(level, lastX, start.posY(), lastZ, start.yaw(), start.pitch());
            if (scene.fixture().equals("whiplash")) {
                player.setGameMode(GameType.CREATIVE);
                player.getAbilities().flying = true;
                player.onUpdateAbilities();
                player.setItemInHand(net.minecraft.world.InteractionHand.MAIN_HAND, new net.minecraft.world.item.ItemStack(net.minecraft.world.item.Items.DIAMOND_SWORD));
            }
        }
        switch (scene.fixture()) {
            case "factory" -> {
                for (int east = -1; east <= 0; east++) for (int south = -1; south <= 0; south++) {
                    if (level.setChunkForced(east, south, true)) forced.add(new BlockPos(east, 0, south));
                }
                workshop = new Workshop(level);
            }
            case "terrain", "frontier", "authored", "storm", "whiplash" -> {}
            case "miniature" -> miniatures = new Miniatures(level);
            case "airship" -> airship = new Airship(level);
            case "crossing", "mirrors" -> gallery = new Gallery(level.getServer(), scene.crossing());
            default -> throw new IllegalArgumentException("Unsupported fixture " + scene.fixture());
        }
        phase = Phase.FIXTURE;
        bench.stage("Checking fixture");
    }

    private void position(ServerPlayer player, Pose pose) {
        if (player == null) return;
        if (bench.scene().crossing() && player.serverLevel() != level) return;
        var previous = player.position();
        player.moveTo(pose.posX(), pose.posY(), pose.posZ(), pose.yaw(), pose.pitch());
        if (phase == Phase.CAPTURE && bench.scene().crossing()) art.arcane.portalforge.PortalTraversal.afterMove(player, previous);
        player.connection.resetPosition();
        player.serverLevel().getChunkSource().move(player);
    }

    private void tick(TickEvent.ServerTickEvent event) {
        if (phase == Phase.DONE) return;
        long time = bench.now();
        if (event.phase == TickEvent.Phase.START) {
            begin = time;
            return;
        }
        var server = event.getServer();
        if (bench.cancelled()) {
            phase = Phase.DONE;
            if (ticks != null) ticks.finish();
            if (sampling != null) sampling.cancel();
            server.halt(false);
            return;
        }
        var players = server.getPlayerList().getPlayers();
        ServerPlayer player = players.isEmpty() ? null : players.get(0);
        if (player != null && (bench.plan.headless() || !player.getGameProfile().getName().equals(System.getProperty("aurambench.player")))) {
            player.connection.disconnect(net.minecraft.network.chat.Component.literal("Reserved for the benchmark client"));
            return;
        }
        if (phase != Phase.JOIN && phase != Phase.FLUSH && !bench.plan.headless() && player == null) {
            bench.stage("Disconnected during " + phase);
            phase = Phase.DONE;
            server.halt(false);
            return;
        }
        if (phase != Phase.CAPTURE && time > deadline) {
            String waiting = !bench.plan.headless() && bench.exists("client-stage")
                    ? bench.read("client-stage", Map.class).get("phase").toString() : phase.name();
            bench.stage("Timed out: " + waiting);
            throw new IllegalStateException("Timed out in " + phase + ": " + waiting);
        }
        Scene scene = bench.scene();
        if (airship != null) airship.update(phase == Phase.CAPTURE ? time - window.startNs() : 0);
        switch (phase) {
            case JOIN -> {
                if (player != null && player.serverLevel().dimension() == Level.OVERWORLD) beginScene(server);
            }
            case TERRAIN -> {
                if (corridor.ready() && (destination == null || destination.ready())) install(player);
                else if (time >= nextUpdate) {
                    bench.stage("Preparing route " + (corridor.completed() + (destination == null ? 0 : destination.completed())) + "/" + (corridor.total + (destination == null ? 0 : destination.total)));
                    nextUpdate = time + 2_000_000_000L;
                }
            }
            case FIXTURE -> {
                if (gallery != null && !gallery.ready()) { bench.stage("Waiting for portal registration"); return; }
                if (workshop != null && (workshop.count() == 0 || workshop.turning() == 0)) {
                    bench.stage("Waiting for steak output and powered shafts");
                    return;
                }
                prepared = time;
                sampling = new Sampling(bench);
                deadline = time + (bench.plan.warmupMs() + scene.warmMs() + 600_000) * 1_000_000;
                bench.write(bench.local("prepared"), Map.of("timeNs", time, "chunks", corridor.total,
                        "products", workshop == null ? 0 : workshop.count(), "shafts", workshop == null ? 0 : workshop.turning()));
                bench.stage(bench.plan.headless() ? "Warming up simulation" : "Waiting for renderer and JEI");
                phase = Phase.READY;
            }
            case READY -> {
                if (!sampling.ready()) return;
                if (player != null && ClientUiService.modded()) {
                    var sessions = ClientUiService.activeSessions();
                    if (sessions == null || !sessions.ready(player.getUUID())) {
                        bench.stage("Waiting for Adapt handshake");
                        return;
                    }
                    bench.stage("Waiting for renderer and JEI");
                }
                if (bench.plan.headless() ? time - prepared >= bench.plan.warmupMs() * 1_000_000 : bench.exists(bench.local("ready"))) {
                    window = Window.starting(time + 1_000_000_000L, scene.warmMs());
                    bench.write(bench.local("warm"), window);
                    phase = Phase.WARM;
                    bench.stage("Warming route");
                }
            }
            case WARM -> {
                if (window.contains(time)) position(player, scene.warmPose(time - window.startNs()));
                if (time < window.endNs()) return;
                position(player, scene.at(0));
                if (bench.exists(bench.local("missed-" + window.endNs()))) {
                    window = Window.starting(time + 1_000_000_000L, scene.warmMs());
                    bench.write(bench.local("warm"), window);
                    return;
                }
                if (!bench.plan.headless() && !bench.exists(bench.local("warmed"))) return;
                ticks = new Window.Trace(bench.file(bench.local("ticks.csv")));
                window = Window.starting(time + 3_000_000_000L, bench.take().durationMs());
                sampling.schedule(window);
                bench.write(bench.local("window"), window);
                phase = Phase.CAPTURE;
                bench.stage("Measuring");
            }
            case CAPTURE -> {
                if (window.contains(begin)) {
                    if (time >= nextUpdate) {
                        sampling.chunks = level.getChunkSource().getLoadedChunksCount();
                        sampling.entities = com.google.common.collect.Iterables.size(level.getAllEntities());
                        nextUpdate = time + scene.sampleMs() * 1_000_000;
                    }
                    if (tickNumber == 0 && workshop != null) workshop.begin();
                    if (player != null) {
                        double posX = player.getX(), posZ = player.getZ();
                        Pose start = scene.at(0);
                        distance = Math.max(distance, Math.hypot(posX - start.posX(), posZ - start.posZ()));
                        if (posX != lastX || posZ != lastZ) movingTicks++;
                        lastX = posX;
                        lastZ = posZ;
                        position(player, scene.at(begin - window.startNs()));
                    }
                    if (workshop != null && tickNumber % 600 == 0) workshop.service();
                    actions(scene, player);
                    tickNumber++;
                    ticks.add(begin, bench.now());
                }
                if (time >= window.endNs()) finish(time);
            }
            case FLUSH -> {
                if (!sampling.finished()) return;
                if (!bench.plan.headless() && !bench.exists(bench.local("client-done"))) return;
                sampling = null;
                if (workshop != null) { workshop.close(); workshop = null; }
                if (gallery != null) { gallery.close(); gallery = null; }
                if (airship != null) { airship.close(); airship = null; }
                if (miniatures != null) { miniatures.close(); miniatures = null; }
                if (player != null && scene.fixture().equals("whiplash")) {
                    player.setItemInHand(net.minecraft.world.InteractionHand.MAIN_HAND, net.minecraft.world.item.ItemStack.EMPTY);
                    player.setGameMode(GameType.SPECTATOR);
                }
                for (var pos : forced) level.setChunkForced(pos.getX(), pos.getZ(), false);
                forced.clear();
                if (bench.advance()) beginScene(server);
                else {
                    phase = Phase.DONE;
                    bench.write("server-done", Map.of("timeNs", time));
                    server.halt(false);
                }
            }
        }
    }

    private void actions(Scene scene, ServerPlayer player) {
        if (scene.actions().isEmpty() || player == null) return;
        long period = (scene.period() + 49) / 50;
        long phaseTick = scene.looping() ? tickNumber % period : tickNumber;
        if (phaseTick == 0) actionIndex = 0;
        while (actionIndex < scene.actions().size() && scene.actions().get(actionIndex).tick() == phaseTick) {
            Scene.Action action = scene.actions().get(actionIndex++);
            switch (action.kind()) {
                case "swing" -> player.swing(net.minecraft.world.InteractionHand.MAIN_HAND, true);
                case "sparks" -> level.sendParticles(ParticleTypes.FIREWORK, player.getX(), player.getY(), player.getZ() + 6, 96, 2, 2, 2, 0.1);
                case "lightning" -> {
                    var bolt = net.minecraft.world.entity.EntityType.LIGHTNING_BOLT.create(level);
                    if (bolt == null) throw new IllegalStateException("Cannot create lightning");
                    bolt.setVisualOnly(true);
                    bolt.moveTo(player.getX(), player.getY() - 6, player.getZ() + 16);
                    if (!level.addFreshEntity(bolt)) throw new IllegalStateException("Lightning not spawned");
                }
                default -> throw new IllegalArgumentException("Unknown action " + action.kind());
            }
            events.add(Map.of("timeNs", bench.now(), "tick", tickNumber, "kind", action.kind()));
        }
    }

    private void finish(long time) {
        var counters = new LinkedHashMap<String, Object>();
        counters.put("moving", movingTicks);
        counters.put("maxTravel", distance);
        counters.put("actions", events.size());
        counters.put("generatedchunks", generated);
        if (airship != null) counters.put("shipcm", airship.distanceCm());
        if (bench.scene().fixture().equals("storm")) counters.put("thunder", level.isThundering() ? 1 : 0);
        if (gallery != null) {
            counters.put("crossings", traverseNs > 0 ? 1 : 0);
            counters.put("traversens", traverseNs);
        }
        if (workshop != null) {
            counters.put("products", workshop.products());
            counters.put("shafts", workshop.turning());
        }
        bench.write(bench.local("actions"), events);
        bench.write(bench.local("server-done"), Map.of("lost", ticks.finish(), "counters", counters, "timeNs", time));
        ticks = null;
        deadline = time + 180_000_000_000L;
        phase = Phase.FLUSH;
        bench.stage("Flushing captures");
    }
}
