package art.arcane.auram.playtest;

import art.arcane.adapt.api.player.LearnOptions;
import art.arcane.adapt.platform.value.Id;
import art.arcane.auram.compat.adapt.AuramSkills;
import art.arcane.auram.weather.OverworldWeather;
import art.arcane.auramtechprogression.compat.nuclear.CleanRoom;
import art.arcane.auramtechprogression.compat.nuclear.NuclearProgress;
import nc.processor.RadiationScrubber;
import nc.radiation.WorldRadiation;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.network.protocol.game.ClientboundLevelParticlesPacket;
import net.minecraft.network.protocol.game.ClientboundSystemChatPacket;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.inventory.ClickType;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.level.ChunkPos;
import net.minecraft.world.level.block.Blocks;
import net.minecraftforge.common.capabilities.ForgeCapabilities;
import net.minecraftforge.energy.IEnergyStorage;

import java.util.ArrayList;
import java.util.List;

import static art.arcane.auram.playtest.Playtest.*;

final class CleanRoomIntegration implements Playtest.Scenario {
    private static final Id SKILL = Id.parse("auram:nuclear");
    private static final Id POWER = Id.parse("auram:nuclear/filter_tuning");
    private static final BlockPos FIRST = new BlockPos(84, 181, 84);
    private static final BlockPos SECOND = FIRST.south(2);
    private static final BlockPos WEST = FIRST.west(16);
    private static final BlockPos EAST = FIRST.east(16);
    private ServerPlayer actor;
    private RadiationScrubber first;
    private RadiationScrubber second;
    private IEnergyStorage energy;
    private String report;
    private int points;
    private int phase;
    private int next;
    private double earned;
    private long awards;

    @Override
    public boolean tick(MinecraftServer server, int ticks) throws Exception {
        if (ticks == 5) actor = join(server, "FilterTester", packet -> {
            if (packet instanceof ClientboundLevelParticlesPacket) points++;
            if (packet instanceof ClientboundSystemChatPacket chat && chat.content().getString().startsWith("Scrubber covers")) {
                report = chat.content().getString();
            }
        });
        if (ticks < 30 || ticks < next || profile(actor) == null || phase == 0 && !enterOverworld(actor)) return false;
        var level = server.overworld();
        var progress = profile(actor).skill(SKILL);
        next = ticks + 10;
        switch (phase) {
            case 0 -> {
                for (var pos : BlockPos.betweenClosed(80, 179, 80, 88, 182, 88)) {
                    level.setBlockAndUpdate(pos, (pos.getY() == 179 ? Blocks.STONE : Blocks.AIR).defaultBlockState());
                }
                level.getChunkAt(EAST);
                level.getChunkAt(WEST);
                aim(FIRST);
                AuramSkills.assign(actor, NuclearProgress.SKILL);
                locked(actor, SKILL, POWER);
                first = place(FIRST);
                second = place(SECOND);
                energy = energy(first);
                actor.openMenu(first);
                actor.containerMenu.setCarried(media());
                actor.containerMenu.clicked(0, 0, ClickType.PICKUP, actor);
                actor.closeContainer();
                actor.setItemInHand(InteractionHand.MAIN_HAND, ItemStack.EMPTY);
                second.inventory().insertItem(0, media(), false);
                energy(second).receiveEnergy(1000000, false);
                wind(3);
            }
            case 1 -> {
                if (second.contribution() <= 0) return false;
                check(first.contribution() == 0 && !NuclearProgress.has(actor, "field/running"), "Automation or unpaid batch gave proof");
                progress.flush();
                earned = progress.xp();
                energy.receiveEnergy(1000000, false);
            }
            case 2 -> {
                if (OverworldWeather.falloutWind(level, FIRST).x < .8) return false;
                progress.flush();
                check(first.contribution() > 0 && NuclearProgress.has(actor, "field/running") && progress.xp() > earned, "Paid start and XP");
                check(first.inventory().getStackInSlot(0).isEmpty(), "Native scrubber did not reserve media");
                awards = gameplayAwards(actor, SKILL);
                check(awards > 0, "Missing gameplay receipt for running a Scrubber");
                purchase(actor, SKILL, POWER, 1);
            }
            case 3 -> {
                WorldRadiation.addLeak(level, WEST, 0.025);
                points = 0;
                activate();
                check(points >= 36 && report != null && report.contains("Incoming: west"), "Missing footprint or entry edge: " + report + ", " + points);
                purchase(actor, SKILL, POWER, 2);
                actor.setItemInHand(InteractionHand.MAIN_HAND, new ItemStack(BuiltInRegistries.ITEM.get(NuclearProgress.ICON)));
            }
            case 4 -> {
                activate();
                first.measuredRemoval(0);
            }
            case 5 -> {
                check(zone(WEST).equals(List.of(first)) && zone(FIRST, first, second).equals(List.of(second)), "Scrubber ran twice or missed upwind chunk");
                if (first.measuredRemoval() <= 0) {
                    WorldRadiation.addLeak(level, WEST, 0.001);
                    return false;
                }
                purchase(actor, SKILL, POWER, 3);
                actor.setItemInHand(InteractionHand.MAIN_HAND, new ItemStack(Items.REDSTONE));
            }
            case 6 -> {
                activate();
                aim(SECOND);
            }
            case 7 -> {
                check(zone(WEST).isEmpty(), "One link followed the wind");
                activate();
            }
            case 8 -> {
                check(zone(WEST).size() == 2 && zone(FIRST, first, second).isEmpty(), "Two links failed to move");
                wind(-3);
            }
            case 9 -> {
                if (OverworldWeather.falloutWind(level, FIRST).x > -.8 || OverworldWeather.falloutWind(level, SECOND).x > -.8) return false;
                if (zone(EAST).size() != 2) return false;
                check(zone(WEST).isEmpty(), "Old wind kept cleaning");
                int progressTicks = first.saveWithoutMetadata().getInt("progress");
                check(energy.getEnergyStored() == 1000000 - 200 * progressTicks, "Scrubber got free FE");
                var saved = second.saveWithoutMetadata();
                saved.putInt("energy", 0);
                second.load(saved);
            }
            case 10 -> {
                check(second.contribution() == 0 && zone(EAST).isEmpty(), "Unpowered linked machine still worked");
                energy(second).receiveEnergy(50000, false);
            }
            case 11 -> {
                check(zone(EAST).size() == 2, "Did not restart");
                check(profile(actor).preferences().set(POWER, "enabled", "OFF"), "Disable Clean Room");
            }
            case 12 -> {
                check(zone(EAST).isEmpty() && zone(FIRST, first, second).size() == 2, "Disabled overrides remain");
                check(profile(actor).unlearn(POWER, 0, LearnOptions.paying()).succeeded(), "Unlearn Clean Room");
                progress.flush();
                check(gameplayAwards(actor, SKILL) == awards, "Directing Scrubbers gave XP");
                press(actor, "nuclear:scrub");
                return true;
            }
        }
        phase++;
        return false;
    }

    private void aim(BlockPos target) {
        actor.teleportTo(actor.server.overworld(), target.getX() - 2.5, 180, target.getZ() + .5, -90, 0);
    }

    private void activate() throws Exception {
        expectAction(actor, "nuclear:scrub");
        press(actor, "nuclear:scrub");
    }

    private List<RadiationScrubber> zone(BlockPos pos, RadiationScrubber... local) {
        var machines = new ArrayList<>(List.of(local));
        CleanRoom.route(actor.serverLevel(), new ChunkPos(pos), machines);
        return machines;
    }

    private void wind(float east) throws Exception {
        var anomaly = Class.forName("art.arcane.auram.weather.WeatherAnomaly");
        var constructor = anomaly.getDeclaredConstructors()[0];
        constructor.setAccessible(true);
        var clear = OverworldWeather.class.getDeclaredMethod("clearAnomalies", ServerPlayer.class);
        clear.setAccessible(true);
        clear.invoke(null, actor);
        var add = OverworldWeather.class.getDeclaredMethod("addAnomaly", ServerPlayer.class, anomaly);
        add.setAccessible(true);
        var gust = constructor.newInstance(5, 5, 10, actor.level().getGameTime() + 3600, 0f, 0f, east, 0f);
        check((boolean) add.invoke(null, actor, gust), "No Atmos wind");
    }

    private RadiationScrubber place(BlockPos pos) {
        var block = BuiltInRegistries.BLOCK.get(NuclearProgress.itemId("radiation_scrubber"));
        actor.level().setBlockAndUpdate(pos, block.defaultBlockState());
        return (RadiationScrubber) actor.level().getBlockEntity(pos);
    }

    private ItemStack media() {
        return new ItemStack(BuiltInRegistries.ITEM.get(NuclearProgress.itemId("borax")));
    }

    private IEnergyStorage energy(RadiationScrubber machine) {
        return machine.getCapability(ForgeCapabilities.ENERGY, Direction.NORTH).orElseThrow(AssertionError::new);
    }

    @Override
    public String toString() {
        return "Clean Room phase=" + phase + " wind=" + (actor == null ? "-" : OverworldWeather.falloutWind(actor.serverLevel(), FIRST));
    }
}
