package art.arcane.aurambench;

import com.mojang.brigadier.arguments.IntegerArgumentType;
import com.mojang.brigadier.arguments.StringArgumentType;
import net.minecraft.commands.CommandSourceStack;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.level.GameType;
import net.minecraft.world.level.Level;
import net.minecraftforge.common.MinecraftForge;
import net.minecraftforge.event.RegisterCommandsEvent;
import net.minecraftforge.event.TickEvent;
import net.minecraftforge.event.server.ServerStartedEvent;

import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

import static net.minecraft.commands.Commands.argument;
import static net.minecraft.commands.Commands.literal;

final class Author {
    private final Bench bench;
    private final List<Scene.Key> route = new ArrayList<>();
    private final List<Scene.Action> actions = new ArrayList<>();
    private final List<Scene.Marker> captures = new ArrayList<>();
    private boolean joined, saved;
    private String dimension;

    Author(Bench bench) {
        this.bench = bench;
        MinecraftForge.EVENT_BUS.addListener(this::started);
        MinecraftForge.EVENT_BUS.addListener(this::commands);
        MinecraftForge.EVENT_BUS.addListener(this::tick);
    }

    private void started(ServerStartedEvent event) {
        bench.write("listening", Map.of("port", event.getServer().getPort()));
        bench.stage("Waiting for builder");
    }

    private boolean owner(ServerPlayer player) {
        return player.getGameProfile().getName().equals(System.getProperty("aurambench.player"));
    }

    private void tick(TickEvent.ServerTickEvent event) {
        if (event.phase != TickEvent.Phase.END) return;
        var server = event.getServer();
        if (bench.cancelled()) { server.halt(false); return; }
        if (saved && bench.exists("client-done")) {
            bench.write("server-done", Map.of("scene", bench.plan.author(), "poses", route.size(), "timeNs", bench.now()));
            server.halt(false);
            return;
        }
        for (var player : server.getPlayerList().getPlayers()) {
            if (!owner(player)) { player.connection.disconnect(Component.literal("Reserved for the builder")); return; }
            if (!joined && player.serverLevel().dimension() == Level.OVERWORLD) {
                joined = true;
                player.setGameMode(GameType.CREATIVE);
                player.sendSystemMessage(Component.literal("Build here. /bench pose 0 to start, then /bench pose <ms>, /bench capture <label>, /bench action <kind>, /bench finish."));
                bench.stage("Recording an editable scenario");
            }
        }
    }

    private void commands(RegisterCommandsEvent event) {
        var root = literal("bench").requires(source -> source.getEntity() instanceof ServerPlayer player && owner(player));
        root.then(literal("pose").then(argument("ms", IntegerArgumentType.integer(0, 86400000))
                .executes(context -> record(context.getSource(), "pose", context.getArgument("ms", Integer.class).toString()))));
        for (String kind : List.of("action", "capture")) {
            root.then(literal(kind).then(argument("name", StringArgumentType.word())
                    .executes(context -> record(context.getSource(), kind, StringArgumentType.getString(context, "name")))));
        }
        for (String kind : List.of("clear", "finish")) {
            root.then(literal(kind).executes(context -> record(context.getSource(), kind, "")));
        }
        event.getDispatcher().register(root);
    }

    private int record(CommandSourceStack source, String kind, String value) {
        var player = (ServerPlayer) source.getEntity();
        if (!joined || saved || player == null) return 0;
        String current = player.serverLevel().dimension().location().toString();
        long at = route.isEmpty() ? -1 : route.get(route.size() - 1).atMs();
        switch (kind) {
            case "clear" -> { route.clear(); actions.clear(); captures.clear(); }
            case "pose" -> {
                long next = Long.parseLong(value);
                if (route.isEmpty()) dimension = current;
                if (!dimension.equals(current) || next <= at || at < 0 && next != 0 || route.size() >= 16384)
                    return error(source, "Start at 0 ms, stay in one dimension and increase the time for each pose.");
                route.add(new Scene.Key(next, new double[]{player.getX(), player.getY(), player.getZ(), player.getYRot(), player.getXRot()}, "linear"));
            }
            case "capture" -> {
                if (at < 0 || !value.matches("[a-z][a-z0-9_.-]{0,71}") || captures.size() >= 64
                        || !captures.isEmpty() && captures.get(captures.size() - 1).atMs() == at)
                    return error(source, "Set a pose first. Use one lowercase capture label per pose.");
                captures.add(new Scene.Marker(at, value));
            }
            case "action" -> {
                if (at < 0 || actions.size() >= 4096 || !List.of("sparks", "swing", "lightning").contains(value))
                    return error(source, "Set a pose first, then choose sparks, swing or lightning.");
                actions.add(new Scene.Action(at / 50, value));
            }
            case "finish" -> {
                if (at < 1000 || at % 1000 != 0 || !captures.isEmpty() && captures.get(captures.size() - 1).atMs() >= at
                        || !actions.isEmpty() && actions.get(actions.size() - 1).tick() * 50 >= at)
                    return error(source, "End on a later pose at a whole second, without a marker or action.");
                var recipe = new LinkedHashMap<String, Object>();
                recipe.putAll(Map.of("schema", 1, "revision", 1, "id", bench.plan.author(), "title", bench.plan.author(),
                        "fixture", "authored", "dimension", dimension, "seed", bench.plan.seed(), "seconds", at / 1000));
                recipe.putAll(Map.of("time", Math.floorMod(source.getLevel().getDayTime(), 24000), "weather", "clear", "reset", "freshWorld",
                        "looping", false, "sampleMs", 1000, "warmMs", 5000, "margin", 7, "requires", List.of("terrain", "meshes")));
                recipe.putAll(Map.of("route", route, "actions", actions, "captures", captures, "assertions", Map.of()));
                bench.write("recipes/scenes/" + bench.plan.author(), recipe);
                bench.write("authored", Map.of("timeNs", bench.now()));
                saved = true;
            }
        }
        player.sendSystemMessage(Component.literal("AuramBench: " + route.size() + " poses, " + captures.size() + " captures, " + actions.size() + " actions"));
        return 1;
    }

    private int error(CommandSourceStack source, String text) {
        source.sendFailure(Component.literal(text));
        return 0;
    }
}
