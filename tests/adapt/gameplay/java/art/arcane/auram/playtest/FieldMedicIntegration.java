package art.arcane.auram.playtest;

import art.arcane.adapt.api.player.LearnOptions;
import art.arcane.adapt.platform.value.Id;
import art.arcane.auram.compat.adapt.AuramSkills;
import art.arcane.auramtechprogression.compat.nuclear.NuclearAdaptations;
import art.arcane.auramtechprogression.compat.nuclear.NuclearProgress;
import nc.radiation.PlayerRadiation;
import net.minecraft.core.BlockPos;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.entity.BarrelBlockEntity;

import static art.arcane.auram.playtest.Playtest.*;

final class FieldMedicIntegration implements Playtest.Scenario {
    private static final Id SKILL = Id.parse("auram:nuclear");
    private static final Id POWER = Id.parse("auram:nuclear/field_medicine");
    private static final BlockPos POST = new BlockPos(84, 181, 84);
    private ServerPlayer medic;
    private ServerPlayer patient;
    private ItemStack cartridge;
    private BarrelBlockEntity barrel;
    private long awards;
    private int phase;
    private int next;
    private int medicTick;
    private int patientTick;

    @Override
    public boolean tick(MinecraftServer server, int ticks) throws Exception {
        if (ticks == 5) {
            medic = join(server, "FieldMedic", packet -> {});
            patient = join(server, "Traveler", packet -> {});
        }
        if (ticks < 30 || ticks < next || profile(medic) == null || profile(patient) == null) return false;
        if (phase == 0 && !(enterOverworld(medic) & enterOverworld(patient))) return false;
        if (phase == 1 && (medic.tickCount < medicTick + 10 || patient.tickCount < patientTick + 10)) {
            check(ticks < next + 300, "Player ticking did not resume after relocation: " + medicTick + " to "
                    + medic.tickCount + ", " + patientTick + " to " + patient.tickCount);
            return false;
        }
        var progress = profile(medic).skill(SKILL);
        var medicine = medic.getMainHandItem();
        next = ticks + 10;
        switch (phase) {
            case 0 -> {
                var world = server.overworld();
                for (var pos : BlockPos.betweenClosed(80, 179, 80, 86, 182, 86)) {
                    world.setBlockAndUpdate(pos, (pos.getY() == 179 ? Blocks.STONE : Blocks.AIR).defaultBlockState());
                }
                position(medic, 81, 81, 0);
                position(patient, 81, 84, 180);
                medicTick = medic.tickCount;
                patientTick = patient.tickCount;
                AuramSkills.assign(medic, NuclearProgress.SKILL);
                AuramSkills.assign(patient, NuclearProgress.SKILL);
                locked(medic, SKILL, POWER);
                locked(patient, SKILL, POWER);
                var supply = new ItemStack(BuiltInRegistries.ITEM.get(NuclearProgress.itemId("radaway")), 6);
                medic.setItemInHand(InteractionHand.MAIN_HAND, supply);
                patient.setItemInHand(InteractionHand.MAIN_HAND, ItemStack.EMPTY);
                dose(medic, 0);
                supply.finishUsingItem(world, medic);
                check(!NuclearProgress.has(medic, "field/treat"), "Medicine without exposure unlocked Field Medic");
                progress.flush();
                double before = progress.xp();
                dose(medic, 100);
                supply.finishUsingItem(world, medic);
                progress.flush();
                check(NuclearProgress.has(medic, "field/treat") && progress.xp() > before, "Personal treatment proof and XP");
                awards = gameplayAwards(medic, SKILL);
                check(awards > 0, "Missing gameplay receipt for treatment");
                purchase(medic, SKILL, POWER, 1);
                dose(patient, 500);
            }
            case 1 -> {
                check(medic.containerMenu == medic.inventoryMenu, "Open container: " + medic.containerMenu.getClass());
                check(NuclearAdaptations.rank(medic, NuclearAdaptations.Perk.MEDICINE) == 1, "Field Medic rank not active");
                expectAction(medic, "nuclear:offer");
                press(medic, "nuclear:offer");
                check(medicine.getCount() == 4, "Offer spent medicine without consent");
            }
            case 2 -> {
                expectAction(patient, "nuclear:accept");
                medic.setItemInHand(InteractionHand.MAIN_HAND, medicine.copy());
                press(patient, "nuclear:accept");
                check(medic.getMainHandItem().getCount() == 4 && medicine.getCount() == 4, "Replaced dose was accepted");
            }
            case 3 -> {
                expectAction(medic, "nuclear:offer");
                press(medic, "nuclear:offer");
            }
            case 4 -> {
                expectAction(patient, "nuclear:accept");
                press(patient, "nuclear:accept");
                check(medicine.getCount() == 3, "No assisted dose, count=" + medicine.getCount());
                check(!NuclearProgress.has(patient, "field/treat"), "Assisted treatment granted patient proof");
                next = ticks + 25;
            }
            case 5 -> {
                check(PlayerRadiation.dose(patient) < 495, "No native dose reduction");
                press(patient, "nuclear:accept");
                check(medicine.getCount() == 3, "Duplicate acceptance");
                purchase(medic, SKILL, POWER, 2);
                dose(medic, 100);
                int slot = medic.getInventory().getFreeSlot();
                server.getCommands().performPrefixedCommand(medic.createCommandSourceStack(), "fieldmedic load 200");
                cartridge = medic.getInventory().getItem(slot);
                check(cartridge.getCount() == 1 && medicine.getCount() == 2 && cartridge.hasTag()
                        && cartridge.getTag().getDouble("auram:inject_at") == 200, "Load one custom dose");
                next = ticks + 20;
            }
            case 6 -> {
                check(!cartridge.isEmpty(), "Fired below threshold");
                check(profile(medic).preferences().set(POWER, "enabled", "OFF"), "Disable injector");
                dose(medic, 600);
                next = ticks + 20;
            }
            case 7 -> {
                check(!cartridge.isEmpty() && profile(medic).preferences().set(POWER, "enabled", "ON"), "Disabled injector fired");
                next = ticks + 20;
            }
            case 8 -> {
                check(cartridge.isEmpty() && medicine.getCount() == 2, "Injector failed to spend exactly one dose");
                progress.flush();
                check(gameplayAwards(medic, SKILL) == awards, "Assisted treatment generated XP");
                purchase(medic, SKILL, POWER, 3);
                server.overworld().setBlockAndUpdate(POST, Blocks.BARREL.defaultBlockState());
                barrel = (BarrelBlockEntity) server.overworld().getBlockEntity(POST);
                position(medic, 84, 81, 0);
                position(patient, 81, 84, -90);
            }
            case 9 -> {
                expectAction(medic, "nuclear:post");
                press(medic, "nuclear:post");
                check(medicine.getCount() == 1 && barrel.getItem(0).getCount() == 1, "Stock post");
                dose(patient, 500);
            }
            case 10 -> {
                check(profile(medic).preferences().set(POWER, "enabled", "OFF"), "Disable post");
                press(patient, "nuclear:post");
                check(barrel.getItem(0).getCount() == 1, "Post ignored revoked permission");
                check(profile(medic).preferences().set(POWER, "enabled", "ON"), "Enable post");
            }
            case 11 -> {
                expectAction(patient, "nuclear:post");
                press(patient, "nuclear:post");
                check(barrel.isEmpty() && medicine.getCount() == 1, "Post didn't use its own stock");
                check(!NuclearProgress.has(patient, "field/treat"), "Post granted personal proof");
                check(profile(medic).unlearn(POWER, 0, LearnOptions.paying()).succeeded(), "Unlearn Field Medic");
            }
            case 12 -> {
                press(medic, "nuclear:post");
                check(barrel.isEmpty() && medicine.getCount() == 1, "Unlearned medic restocked post");
                return true;
            }
        }
        phase++;
        return false;
    }

    private static void position(ServerPlayer actor, int east, int south, float yaw) {
        actor.teleportTo(actor.server.overworld(), east + 0.5, 180, south + 0.5, yaw, 0);
    }

    private static void dose(ServerPlayer actor, double amount) throws ReflectiveOperationException {
        var method = PlayerRadiation.class.getDeclaredMethod("setDose", ServerPlayer.class, double.class);
        method.setAccessible(true);
        method.invoke(null, actor, amount);
    }

    @Override
    public String toString() {
        return "Field Medic phase=" + phase;
    }
}
