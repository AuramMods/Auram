package art.arcane.auram.playtest;

import art.arcane.adapt.platform.value.Id;
import art.arcane.auram.compat.adapt.AuramSkills;
import art.arcane.auramtechprogression.compat.nuclear.NuclearProgress;
import art.arcane.auramtechprogression.mixin.nuclear.FurnaceHeatAccess;
import nc.processor.NuclearFurnaceBlockEntity;
import net.minecraft.core.BlockPos;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.entity.projectile.Snowball;
import net.minecraft.world.inventory.ClickType;
import net.minecraft.world.inventory.ContainerData;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.level.block.Blocks;

import static art.arcane.auram.playtest.Playtest.*;

final class HotBrickIntegration implements Playtest.Scenario {
    private static final Id SKILL = Id.parse("auram:nuclear");
    private static final Id POWER = Id.parse("auram:nuclear/sustained_heat");
    private static final BlockPos FURNACE = new BlockPos(84, 181, 84);
    private ServerPlayer smith;
    private NuclearFurnaceBlockEntity furnace;
    private ContainerData heat;
    private int phase;
    private int next;
    private int banked;
    private Snowball incoming;
    private Snowball outgoing;

    @Override
    public boolean tick(MinecraftServer server, int ticks) throws Exception {
        if (ticks == 5) smith = join(server, "Bricklayer", packet -> {});
        if (ticks < 30 || ticks < next || profile(smith) == null || phase == 0 && !enterOverworld(smith)) return false;
        var level = server.overworld();
        var brick = smith.getMainHandItem();
        next = ticks + 10;
        switch (phase) {
            case 0 -> {
                for (var pos : BlockPos.betweenClosed(80, 179, 80, 86, 182, 94)) {
                    level.setBlockAndUpdate(pos, (pos.getY() == 179 ? Blocks.STONE : Blocks.AIR).defaultBlockState());
                }
                smith.teleportTo(level, 81.5, 180, 84.5, -90, 0);
                AuramSkills.assign(smith, NuclearProgress.SKILL);
                locked(smith, SKILL, POWER);
                var block = BuiltInRegistries.BLOCK.get(NuclearProgress.itemId("nuclear_furnace"));
                level.setBlockAndUpdate(FURNACE, block.defaultBlockState());
                furnace = (NuclearFurnaceBlockEntity) level.getBlockEntity(FURNACE);
                heat = ((FurnaceHeatAccess) (Object) furnace).auram$heat();
                furnace.setItem(0, new ItemStack(Items.RAW_IRON));
                smith.openMenu(furnace);
                smith.containerMenu.setCarried(new ItemStack(BuiltInRegistries.ITEM.get(NuclearProgress.itemId("uranium_block"))));
                smith.containerMenu.clicked(1, 0, ClickType.PICKUP, smith);
                check(!furnace.getItem(1).isEmpty() && !NuclearProgress.has(smith, "shop/furnace"), "Fuel isn't a smelt");
                smith.closeContainer();
                next = ticks + 20;
            }
            case 1 -> {
                check(furnace.getItem(2).is(Items.IRON_INGOT) && furnace.getItem(1).isEmpty(), "Real furnace output");
                check(NuclearProgress.has(smith, "shop/furnace") && heat.get(1) == 3200, "Smelt proof and stock fuel duration");
                purchase(smith, SKILL, POWER, 1);
                smith.setItemInHand(InteractionHand.MAIN_HAND, new ItemStack(Items.BRICK, 2));
            }
            case 2 -> {
                banked = heat.get(0);
                press(smith, "nuclear:brick");
                check(heat.get(0) == 0 && furnace.radiationEmission() == 0 && brick.getCount() == 1
                        && brick.hasTag() && brick.getTag().getInt("auram:burn") == banked, "Banked the exact remaining burn");
                check(smith.getInventory().countItem(Items.BRICK) == 2, "Lost spare brick");
            }
            case 3 -> {
                press(smith, "nuclear:brick");
                check(heat.get(0) == banked && furnace.radiationEmission() > 0 && !brick.hasTag(), "One refill, no copy");
            }
            case 4 -> {
                banked = heat.get(0);
                press(smith, "nuclear:brick");
                purchase(smith, SKILL, POWER, 2);
                smith.teleportTo(level, 81.5, 180, 84.5, 0, 0);
                smith.setItemInHand(InteractionHand.OFF_HAND, new ItemStack(Items.RAW_IRON, 64));
            }
            case 5 -> {
                check(profile(smith).preferences().set(POWER, "enabled", "OFF"), "Disable");
                press(smith, "nuclear:brick");
                check(smith.getOffhandItem().is(Items.RAW_IRON) && brick.getTag().getInt("auram:burn") == banked, "Disabled smelt");
                check(profile(smith).preferences().set(POWER, "enabled", "ON"), "Enable");
            }
            case 6 -> {
                press(smith, "nuclear:brick");
                check(smith.getOffhandItem().is(Items.IRON_INGOT) && smith.getOffhandItem().getCount() == 64
                        && brick.getTag().getInt("auram:burn") == banked - 640 && heat.get(0) == 0, "Field smelt");
                purchase(smith, SKILL, POWER, 3);
                smith.setItemInHand(InteractionHand.OFF_HAND, ItemStack.EMPTY);
                level.setBlockAndUpdate(smith.blockPosition().south(2), Blocks.SNOW.defaultBlockState());
                level.setBlockAndUpdate(smith.blockPosition().south(4).below(), Blocks.ICE.defaultBlockState());
                level.setBlockAndUpdate(smith.blockPosition().south(5), Blocks.STONE.defaultBlockState());
                level.setBlockAndUpdate(smith.blockPosition().south(6), Blocks.SNOW.defaultBlockState());
            }
            case 7 -> {
                press(smith, "nuclear:brick");
                check(brick.isEmpty() && level.isEmptyBlock(smith.blockPosition().south(2))
                        && level.getBlockState(smith.blockPosition().south(4).below()).is(Blocks.WATER)
                        && level.getBlockState(smith.blockPosition().south(6)).is(Blocks.SNOW), "Thaw stopped at a wall");
                incoming = new Snowball(level, 81.5, 181, 86.5);
                outgoing = new Snowball(level, 81.5, 181, 85.5);
                incoming.setDeltaMovement(0, 0, -0.1);
                outgoing.setDeltaMovement(0, 0, 0.1);
                level.addFreshEntity(incoming);
                level.addFreshEntity(outgoing);
                next = ticks + 2;
            }
            case 8 -> {
                check(incoming.isRemoved() && !outgoing.isRemoved(), "Only incoming snowballs melt");
                return true;
            }
        }
        phase++;
        return false;
    }

    @Override
    public String toString() {
        return "Hot Brick phase=" + phase;
    }
}
