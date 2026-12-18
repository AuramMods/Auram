package art.arcane.aurambench;

import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.level.GameType;
import net.minecraftforge.common.MinecraftForge;
import net.minecraftforge.event.TickEvent;
import net.minecraftforge.event.server.ServerStartedEvent;

import java.util.Map;

final class Host {
    private final Bench bench;
    private Window window;
    private Window.Trace ticks;
    private long begin;
    private boolean positioned, finished;
    private double distance;
    private int movingTicks;
    private double lastX, lastZ;

    Host(Bench bench) {
        this.bench = bench;
        MinecraftForge.EVENT_BUS.addListener(this::started);
        MinecraftForge.EVENT_BUS.addListener(this::tick);
    }

    private void started(ServerStartedEvent event) {
        bench.write("listening", Map.of("port", event.getServer().getPort()));
        bench.stage("Waiting for client");
    }

    private void tick(TickEvent.ServerTickEvent event) {
        if (finished) return;
        long time = bench.now();
        if (event.phase == TickEvent.Phase.START) {
            begin = time;
            return;
        }
        var server = event.getServer();
        if (bench.cancelled() || (window != null && ticks == null && bench.exists("client-done"))) {
            finished = true;
            if (ticks != null) ticks.finish();
            server.halt(false);
            return;
        }
        var players = server.getPlayerList().getPlayers();
        if (players.isEmpty() && window == null) return;
        ServerPlayer player = players.isEmpty() ? null : players.get(0);
        if (!positioned) {
            if (player.serverLevel() != server.overworld()) {
                bench.stage("Waiting for origin selection");
                return;
            }
            player.setGameMode(GameType.SPECTATOR);
            Pose start = Pose.flyby(0);
            lastX = start.posX();
            lastZ = start.posZ();
            player.teleportTo(server.overworld(), lastX, start.posY(), lastZ, start.yaw(), start.pitch());
            bench.stage("Waiting for rendering and JEI");
            positioned = true;
        } else if (window == null && bench.exists("warmed")) {
            ticks = new Window.Trace(bench.file("ticks.csv"));
            window = Window.starting(time + 3_000_000_000L, bench.plan.durationMs());
            bench.write("window", window);
            bench.stage("Measuring");
        } else if (window != null) {
            if (window.contains(begin)) {
                ticks.add(begin, time);
                if (player != null) {
                    double posX = player.getX(), posZ = player.getZ();
                    distance = Math.max(distance, Math.hypot(posX - 0.5, posZ - 0.5));
                    if (posX != lastX || posZ != lastZ) movingTicks++;
                    lastX = posX;
                    lastZ = posZ;
                    Pose pose = Pose.flyby(begin - window.startNs());
                    player.moveTo(pose.posX(), pose.posY(), pose.posZ(), pose.yaw(), pose.pitch());
                    player.connection.resetPosition();
                    player.serverLevel().getChunkSource().move(player);
                }
            }
            if (time >= window.endNs() && ticks != null) {
                bench.write("server-done", Map.of("lost", ticks.finish(), "maxTravel", distance, "movingTicks", movingTicks));
                ticks = null;
                bench.stage("Waiting for client capture");
            }
        }
    }
}
