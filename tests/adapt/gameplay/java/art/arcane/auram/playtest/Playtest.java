package art.arcane.auram.playtest;

import art.arcane.adapt.api.player.LearnOptions;
import art.arcane.adapt.api.player.LearnResult;
import art.arcane.adapt.engine.player.EnginePlayerProfile;
import art.arcane.adapt.platform.value.Id;
import art.arcane.auram.compat.adapt.AuramAdapt;
import art.arcane.auramprogression.AuramProgression;
import art.arcane.auramprogression.visibility.AdaptActions;
import com.mojang.authlib.GameProfile;
import com.mojang.logging.LogUtils;
import io.netty.channel.embedded.EmbeddedChannel;
import net.minecraft.core.BlockPos;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.Connection;
import net.minecraft.network.PacketSendListener;
import net.minecraft.network.protocol.Packet;
import net.minecraft.network.protocol.PacketFlow;
import net.minecraft.network.protocol.game.ClientboundPlayerPositionPacket;
import net.minecraft.network.protocol.game.ServerboundAcceptTeleportationPacket;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.saveddata.SavedData;
import net.minecraftforge.common.MinecraftForge;
import net.minecraftforge.event.TickEvent;
import net.minecraftforge.event.server.ServerStartedEvent;
import net.minecraftforge.event.server.ServerStoppedEvent;
import net.minecraftforge.eventbus.api.EventPriority;
import net.minecraftforge.fml.ModList;
import net.minecraftforge.fml.common.Mod;
import net.minecraftforge.fml.event.lifecycle.FMLCommonSetupEvent;
import net.minecraftforge.fml.javafmlmod.FMLJavaModLoadingContext;

import java.net.InetSocketAddress;
import java.net.SocketAddress;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;
import java.util.UUID;
import java.util.WeakHashMap;
import java.util.function.Consumer;

@Mod("auram_adapt_playtest")
public final class Playtest {
    private static final WeakHashMap<ServerPlayer, Long> HOLDS = new WeakHashMap<>();
    private static final List<ServerPlayer> PLAYERS = new ArrayList<>();
    private static final WeakHashMap<ServerPlayer, Integer> TELEPORTS = new WeakHashMap<>();
    interface Scenario {
        boolean tick(MinecraftServer server, int ticks) throws Exception;
    }

    private final Scenario scenario;
    private int ticks;
    private boolean done;
    private boolean passed;

    public Playtest(FMLJavaModLoadingContext context) {
        var test = System.getProperty("auram.playtest", "");
        scenario = switch (test) {
            case "fallout" -> extension("FalloutIntegration");
            case "fieldmedic" -> extension("FieldMedicIntegration");
            case "hotbrick" -> extension("HotBrickIntegration");
            case "blueprint" -> extension("BlueprintIntegration");
            case "cleanroom" -> extension("CleanRoomIntegration");
            case "surveyline" -> extension("SurveyLineIntegration");
            case "dimensions" -> extension("DimensionIntegration");
            case "sandsight" -> extension("SandsightIntegration");
            case "origins" -> extension("OriginIntegration");
            case "arcane" -> extension("ArcaneIntegration");
            case "wicken" -> extension("WickenIntegration");
            case "witchery" -> extension("WitcheryIntegration");
            case "malyk" -> extension("MalykIntegration");
            case "occult" -> extension("OccultIntegration");
            case "druid" -> extension("DruidIntegration");
            case "fluxlens" -> extension("FluxLensIntegration");
            case "jetrescue" -> extension("JetRescueIntegration");
            case "naturist" -> extension("NaturistIntegration");
            case "magic" -> extension("MagicIntegration");
            case "archival" -> extension("ArchivalIntegration");
            case "elven" -> extension("ElvenIntegration");
            case "wicked" -> extension("WickedIntegration");
            case "archmage" -> extension("ArchmageIntegration");
            case "nouveau" -> extension("NouveauIntegration");
            case "embers" -> extension("EmbersIntegration");
            case "pneumatics" -> extension("PneumaticsIntegration");
            case "thaumaturge" -> extension("ThaumaturgeIntegration");
            case "theurgy" -> extension("TheurgyIntegration");
            case "astral" -> extension("AstralIntegration");
            case "demonic" -> extension("DemonicIntegration");
            case "upgrade" -> extension("UpgradeIntegration");
            case "economy" -> extension("EconomyIntegration");
            default -> null;
        };
        if (scenario == null) return;
        if (ModList.get().isLoaded("auramorigins") && !test.equals("dimensions") && !test.equals("origins")) {
            MinecraftForge.EVENT_BUS.addListener(EventPriority.HIGHEST, Playtest::prepareLanding);
        }
        if (!ModList.get().isLoaded("auram")) context.getModEventBus().addListener(this::bootstrap);
        MinecraftForge.EVENT_BUS.addListener(this::tick);
        MinecraftForge.EVENT_BUS.addListener(EventPriority.LOWEST, this::afterSave);
    }

    private void afterSave(ServerStoppedEvent event) {
        if (!done || !event.getServer().isDedicatedServer() || !Boolean.getBoolean("auram.disposable")) return;
        Thread server = Thread.currentThread();
        var shutdown = new Thread(() -> {
            try {
                server.join();
                System.exit(passed ? 0 : 1);
            } catch (InterruptedException interrupted) {
                Thread.currentThread().interrupt();
            }
        }, "Disposable playtest shutdown");
        shutdown.setDaemon(true);
        shutdown.start();
    }

    private static void prepareLanding(ServerStartedEvent event) {
        var level = event.getServer().overworld();
        var feet = new BlockPos(8, 185, 8);
        for (var pos : BlockPos.betweenClosed(feet.offset(-3, -1, -3), feet.offset(3, 3, 3))) {
            level.setBlockAndUpdate(pos, (pos.getY() < feet.getY() ? Blocks.STONE : Blocks.AIR).defaultBlockState());
        }
        var positions = new CompoundTag();
        for (String key : List.of("auram:kitchen_sink", "auram:arcane", "auram:aristocrat", "auram:hell", "auram:dune", "auram:umbral", "CloudCitadel")) {
            positions.putLong(key, feet.asLong());
        }
        try {
            var load = Class.forName("art.arcane.auram.origin.OriginPreparation").getDeclaredMethod("load", CompoundTag.class);
            load.setAccessible(true);
            level.getDataStorage().set("auram_origin_preparation", (SavedData) load.invoke(null, positions));
        } catch (ReflectiveOperationException failure) {
            throw new IllegalStateException("Cannot prepare the test landing", failure);
        }
    }

    private static Scenario extension(String name) {
        try {
            return Class.forName(Playtest.class.getPackageName() + "." + name)
                    .asSubclass(Scenario.class).getDeclaredConstructor().newInstance();
        } catch (ReflectiveOperationException failure) {
            throw new IllegalStateException("Build with -PauramGameplaySources pointing to the source root of " + name, failure);
        }
    }

    private void bootstrap(FMLCommonSetupEvent event) {
        event.enqueueWork(() -> {
            AuramProgression.registerNetworks();
            AuramProgression.install();
        });
    }

    private void tick(TickEvent.ServerTickEvent event) {
        if (done || event.phase != TickEvent.Phase.END) return;
        var server = event.getServer();
        try {
            check(++ticks <= 3600, "Timed out: " + scenario);
            for (var actor : PLAYERS) {
                if (actor.isRemoved()) continue;
                Integer teleport = TELEPORTS.remove(actor);
                if (teleport != null) {
                    actor.connection.handleAcceptTeleportPacket(new ServerboundAcceptTeleportationPacket(teleport));
                    actor.serverLevel().getChunkSource().move(actor);
                }
                actor.doTick();
            }
            if (!scenario.tick(server, ticks)) return;
            String name = scenario.getClass().getName();
            Files.writeString(Path.of("TEST-" + name + ".xml"), "<testsuite tests=\"1\" failures=\"0\">"
                    + "<testcase classname=\"" + name + "\" name=\"gameplay\"/></testsuite>");
            LogUtils.getLogger().info("PLAYTEST PASS {} at tick {}", name, ticks);
            passed = true;
        } catch (Throwable error) {
            LogUtils.getLogger().error("PLAYTEST FAIL {} at tick {}", scenario, ticks, error);
        }
        done = true;
        server.halt(false);
    }

    static ServerPlayer join(MinecraftServer server, String name, Consumer<Packet<?>> receive) {
        return join(server, UUID.randomUUID(), name, receive);
    }

    static ServerPlayer join(MinecraftServer server, UUID uuid, String name, Consumer<Packet<?>> receive) {
        var actor = new ServerPlayer(server, server.overworld(), new GameProfile(uuid, name));
        var connection = new Connection(PacketFlow.SERVERBOUND) {
            @Override
            public void send(Packet<?> packet, PacketSendListener listener) {
                if (packet instanceof ClientboundPlayerPositionPacket position) TELEPORTS.put(actor, position.getId());
                receive.accept(packet);
            }

            @Override
            public boolean isMemoryConnection() {
                return true;
            }

            @Override
            public SocketAddress getRemoteAddress() {
                return new InetSocketAddress("127.0.0.1", 10000 + actor.getId());
            }
        };
        new EmbeddedChannel(connection);
        server.getPlayerList().placeNewPlayer(connection, actor);
        PLAYERS.add(actor);
        return actor;
    }

    static EnginePlayerProfile profile(ServerPlayer actor) {
        return (EnginePlayerProfile) AuramAdapt.profile(actor);
    }

    static long gameplayAwards(ServerPlayer actor, Id skill) {
        var profile = profile(actor);
        profile.skill(skill).flush();
        String prefix = skill + "/" + skill + "/";
        return profile.runtime().getData().getXpEarnings().snapshot().stream()
                .filter(entry -> entry.source().startsWith(prefix))
                .mapToLong(entry -> entry.awards()).sum();
    }

    static void press(ServerPlayer actor, String id) throws ReflectiveOperationException {
        var input = AdaptActions.class.getDeclaredMethod("input", ServerPlayer.class, String.class, AdaptActions.Phase.class);
        input.setAccessible(true);
        input.invoke(null, actor, id, AdaptActions.Phase.START);
    }

    static void expectAction(ServerPlayer actor, String id) throws ReflectiveOperationException {
        var players = AdaptActions.class.getDeclaredField("PLAYERS");
        players.setAccessible(true);
        var state = ((java.util.Map<?, ?>) players.get(null)).get(actor);
        check(state != null, "No action state for " + actor.getScoreboardName());
        var sent = AdaptActions.class.getDeclaredField("sent");
        sent.setAccessible(true);
        var choices = (List<?>) sent.get(state);
        for (var choice : choices) {
            var key = choice.getClass().getDeclaredMethod("id");
            var offer = choice.getClass().getDeclaredMethod("offer");
            key.setAccessible(true);
            offer.setAccessible(true);
            if (id.equals(key.invoke(choice)) && ((AdaptActions.Offer) offer.invoke(choice)).ready()) return;
        }
        throw new AssertionError("Expected " + id + " for " + actor.getScoreboardName() + " at " + actor.position()
                + " holding " + actor.getMainHandItem() + ", received " + choices);
    }

    static boolean enterOverworld(ServerPlayer actor) throws ReflectiveOperationException {
        if (!ModList.get().isLoaded("auramorigins")) return true;
        if (actor.level() == actor.server.overworld() && !actor.isSpectator()) {
            var expire = Class.forName("art.arcane.auram.origin.OriginSpawnProtection")
                    .getDeclaredMethod("setExpiration", ServerPlayer.class, long.class);
            expire.setAccessible(true);
            expire.invoke(null, actor, 0L);
            return true;
        }
        long now = System.nanoTime();
        Long begin = HOLDS.get(actor);
        if (begin != null && now - begin < 1_600_000_000L) return false;
        var origin = Class.forName("art.arcane.auram.origin.OriginStart");
        var action = Class.forName("art.arcane.auram.origin.OriginNetwork$Action");
        var choose = origin.getDeclaredMethod("choose", ServerPlayer.class, action, ResourceLocation.class);
        choose.setAccessible(true);
        choose.invoke(null, actor, action.getField(begin == null ? "BEGIN" : "CONFIRM").get(null),
                ResourceLocation.fromNamespaceAndPath("auram", "kitchen_sink"));
        if (begin == null) HOLDS.put(actor, now);
        else HOLDS.remove(actor);
        return false;
    }

    static void locked(ServerPlayer actor, Id skill, Id power) {
        var profile = profile(actor);
        profile.runtime().getData().giveMasterXp(10000);
        profile.skill(skill).addKnowledge(30);
        long balance = profile.skill(skill).knowledge();
        int powerBefore = profile.power();
        var attempt = profile.learn(power, 1, LearnOptions.paying().quietly());
        check(attempt.status() == LearnResult.Status.CANCELLED && balance == profile.skill(skill).knowledge()
                && powerBefore == profile.power(), "Purchase before proof: " + power + " " + attempt.status());
    }

    static void purchase(ServerPlayer actor, Id skill, Id power, int rank) {
        var profile = profile(actor);
        long balance = profile.skill(skill).knowledge();
        int powerBefore = profile.power();
        var result = profile.learn(power, rank, LearnOptions.paying().quietly());
        check(result.succeeded(), "Purchase failed: " + power + " " + result.status());
        check(balance - profile.skill(skill).knowledge() == (rank == 3 ? 4 : 3)
                && Math.abs(profile.power() - powerBefore) == (rank == 1 ? 1 : 0), "Cost: " + power + " " + rank);
    }

    static void check(boolean condition, String message) {
        if (!condition) throw new AssertionError(message);
    }
}
