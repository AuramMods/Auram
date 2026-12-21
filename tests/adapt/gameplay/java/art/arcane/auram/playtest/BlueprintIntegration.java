package art.arcane.auram.playtest;

import art.arcane.adapt.api.player.LearnOptions;
import art.arcane.adapt.platform.value.Id;
import art.arcane.auram.compat.adapt.AuramSkills;
import art.arcane.auramtechprogression.compat.nuclear.NuclearProgress;
import nc.init.NCFission;
import nc.init.NCPebbleFission;
import nc.init.NCSaltFission;
import nc.multiblock.fission.SolidFissionController;
import net.minecraft.core.BlockPos;
import net.minecraft.network.protocol.game.ClientboundSystemChatPacket;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.SimpleContainer;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.block.Blocks;
import net.minecraftforge.common.MinecraftForge;
import net.minecraftforge.event.entity.player.PlayerEvent;

import java.util.ArrayList;
import java.util.List;

import static art.arcane.auram.playtest.Playtest.*;

final class BlueprintIntegration implements Playtest.Scenario {
    private static final Id SKILL = Id.parse("auram:nuclear");
    private static final Id POWER = Id.parse("auram:nuclear/processor_calibration");
    private static final BlockPos WALL = new BlockPos(82, 181, 84);
    private static final BlockPos CELL = WALL.south().west();
    private final List<String> messages = new ArrayList<>();
    private int phase;
    private int next;
    private ServerPlayer engineer;
    private long awards;

    @Override
    public boolean tick(MinecraftServer server, int ticks) throws Exception {
        if (ticks == 5) engineer = join(server, "Blueprint", packet -> {
            if (packet instanceof ClientboundSystemChatPacket chat) messages.add(chat.content().getString());
        });
        if (ticks < 30 || ticks < next || profile(engineer) == null || !enterOverworld(engineer)) return false;
        var level = server.overworld();
        var progress = profile(engineer).skill(SKILL);
        next = ticks + 30;
        messages.clear();
        switch (phase) {
            case 0 -> {
                for (var cursor : BlockPos.betweenClosed(80, 179, 80, 84, 184, 86)) {
                    var block = cursor.getY() == 179 ? Blocks.STONE : cursor.getZ() >= 84 && cursor.getY() <= 182
                            ? NCFission.CASING.get() : Blocks.AIR;
                    level.setBlockAndUpdate(cursor, block.defaultBlockState());
                }
                level.setBlockAndUpdate(WALL, NCFission.CONTROLLER.get().defaultBlockState());
                level.setBlockAndUpdate(WALL.east(2), Blocks.AIR.defaultBlockState());
                level.setBlockAndUpdate(CELL, NCFission.CELL.get().defaultBlockState());
                level.setBlockAndUpdate(CELL.east(), NCFission.HEAVY_WATER_MODERATOR.get().defaultBlockState());
                level.setBlockAndUpdate(CELL.east(2), NCFission.CELL.get().defaultBlockState());
                engineer.teleportTo(level, 82.5, 180, 81.5, 0, 0);
                AuramSkills.assign(engineer, NuclearProgress.SKILL);
                locked(engineer, SKILL, POWER);
                var hand = new ItemStack(NCFission.CONTROLLER.get());
                engineer.setItemInHand(InteractionHand.MAIN_HAND, hand);
                MinecraftForge.EVENT_BUS.post(new PlayerEvent.ItemCraftedEvent(engineer, hand, new SimpleContainer(9)));
                progress.flush();
                awards = gameplayAwards(engineer, SKILL);
                check(awards > 0 && progress.xp() > 0 && NuclearProgress.has(engineer, "made/nuclearcraft:solid_fission_controller"), "No craft proof");
                purchase(engineer, SKILL, POWER, 1);
            }
            case 1 -> {
                scan();
                require("1 frame casing");
                check(!contains("Test fuel"), "Got preview at rank I");
                level.setBlockAndUpdate(WALL.east(2), NCFission.CASING.get().defaultBlockState());
                var fuel = level.getRecipeManager().getAllRecipesFor(NCFission.FUEL_TYPE.get()).stream()
                        .filter(recipe -> recipe.id().getPath().endsWith("hecf_251_oxide")).findFirst().orElseThrow();
                engineer.setItemInHand(InteractionHand.OFF_HAND, fuel.fuel().alternatives().get(0).copyWithCount(1));
                purchase(engineer, SKILL, POWER, 2);
            }
            case 2 -> {
                var reactor = (SolidFissionController) level.getBlockEntity(WALL);
                check(reactor.assembled(), "Assembly: " + reactor.validationMessage().getString());
                var before = level.getBlockEntity(CELL).saveWithoutMetadata();
                scan();
                require("2 active cells");
                require("Neutron paths highlighted");
                require("hot cells: 2");
                check(!contains("Dry run:") && before.equals(level.getBlockEntity(CELL).saveWithoutMetadata()), "Rank II changed fuel");
                purchase(engineer, SKILL, POWER, 3);
            }
            case 3 -> {
                scan();
                require("Dry run:");
                require("Scan another layout");
                level.setBlockAndUpdate(CELL.east(), Blocks.AIR.defaultBlockState());
            }
            case 4 -> {
                scan();
                require("Compared with");
                require("0 active cells");
                require("0 heat/t");
                check(engineer.getOffhandItem().getCount() == 1, "Consumed sample");
                check(profile(engineer).preferences().set(POWER, "enabled", "OFF"), "Disable");
            }
            case 5 -> {
                press(engineer, "nuclear:blueprint");
                check(!contains("Dry run:"), "Disabled Blueprint");
                progress.flush();
                check(awards == gameplayAwards(engineer, SKILL), "Earned XP for previews");
                check(profile(engineer).preferences().set(POWER, "enabled", "ON"), "Enable");
                engineer.setItemInHand(InteractionHand.OFF_HAND, ItemStack.EMPTY);
                swap(NCPebbleFission.CONTROLLER.get(), NCPebbleFission.CHAMBER.get());
            }
            case 6 -> {
                scan();
                require("Dry run:");
                check(!contains("Compared with"), "Compared different fuels");
                swap(NCSaltFission.CONTROLLER.get(), NCSaltFission.VESSEL.get());
            }
            case 7 -> {
                scan();
                require("Dry run:");
                check(!contains("Compared with"), "Compared different fuels");
                check(profile(engineer).unlearn(POWER, 0, LearnOptions.paying()).succeeded(), "Unlearn Blueprint");
            }
            case 8 -> {
                press(engineer, "nuclear:blueprint");
                check(!contains("Dry run:"), "Unlearned Blueprint");
                return true;
            }
        }
        phase++;
        return false;
    }

    private void swap(net.minecraft.world.level.block.Block controller, net.minecraft.world.level.block.Block cell) {
        var level = engineer.serverLevel();
        level.setBlockAndUpdate(WALL, controller.defaultBlockState());
        level.setBlockAndUpdate(CELL, cell.defaultBlockState());
        level.setBlockAndUpdate(CELL.east(2), cell.defaultBlockState());
        engineer.setItemInHand(InteractionHand.MAIN_HAND, ItemStack.EMPTY);
    }

    private void scan() throws Exception {
        expectAction(engineer, "nuclear:blueprint");
        press(engineer, "nuclear:blueprint");
    }

    private boolean contains(String text) {
        return messages.stream().anyMatch(message -> message.contains(text));
    }

    private void require(String text) {
        check(contains(text), "Expected " + text + " in " + messages);
    }

    @Override
    public String toString() {
        return "Blueprint phase=" + phase;
    }
}
