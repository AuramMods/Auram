package art.arcane.auram.playtest;

import art.arcane.adapt.api.AdaptApi;
import art.arcane.adapt.platform.value.Id;
import art.arcane.auram.compat.adapt.AuramSkills;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.entity.player.Player;

import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;
import java.util.UUID;

import static art.arcane.auram.playtest.Playtest.*;

final class UpgradeIntegration implements Playtest.Scenario {
    static final Id SENSE = Id.parse("auram:thaumaturge/thaumic_sense");
    static final Id PAN = Id.parse("auram:chef/pan_hand");
    private final int stage = Integer.getInteger("auram.upgrade", -1);
    private List<Id> slots;
    private ServerPlayer refund;
    private ServerPlayer keep;
    private ServerPlayer witness;
    private ServerPlayer guest;
    private int ready;
    private int cursor;

    @Override
    public boolean tick(MinecraftServer server, int ticks) throws Exception {
        if (ticks < 10) return false;
        if (refund == null) {
            slots = Files.readAllLines(Path.of("redesign.txt")).stream().map(Id::parse).toList();
            check(stage >= 0 && stage <= 3 && slots.size() == 294, "Invalid upgrade inputs");
            refund = join(server, new UUID(31, 1), "Refund", packet -> {});
            keep = join(server, new UUID(31, 2), "Keep", packet -> {});
            witness = join(server, new UUID(31, 3), "Witness", packet -> {});
            guest = join(server, new UUID(31, 4), "Guest", packet -> {});
            return false;
        }
        for (var actor : List.of(refund, keep, witness, guest)) {
            if (profile(actor) == null || !enterOverworld(actor)) return false;
        }
        if (++ready < 8) return false;
        if (stage == 0) {
            var data = witness.getPersistentData();
            var history = data.getCompound(Player.PERSISTED_NBT_TAG);
            mark(history, "auram.chef", "kitchen/pan");
            mark(history, "auram.naturist", "gold/harvest");
            mark(history, "auram.nuclear", "field/shield");
            mark(history, "AuramDimensionJournal", "earthling");
            data.put(Player.PERSISTED_NBT_TAG, history);
            var diamonds = server.getAdvancements().getAdvancement(ResourceLocation.parse("auram:dimensions/earthling/diamonds"));
            for (String criterion : diamonds.getCriteria().keySet()) witness.getAdvancements().award(diamonds, criterion);
            profile(witness).skill(Id.parse("auram:chef")).addKnowledge(45);
            profile(guest).skill(Id.parse("auram:chef")).addKnowledge(45);
            snapshot(keep);
            snapshot(refund);
            return true;
        }
        if (cursor == 0) UpgradeChecks.proofs(witness, guest, slots);
        Id id = slots.get(cursor);
        int half = slots.size() / 2;
        UpgradeChecks.review(refund, id, cursor, true, stage, half);
        UpgradeChecks.review(keep, id, cursor, false, stage, half);
        if (++cursor < slots.size()) return false;
        UpgradeChecks.balances(refund, slots, true, stage);
        UpgradeChecks.balances(keep, slots, false, stage);
        return true;
    }

    private static void mark(CompoundTag history, String line, String field) {
        var flags = history.getCompound(line);
        flags.putBoolean(field, true);
        history.put(line, flags);
    }

    private void snapshot(ServerPlayer actor) throws Exception {
        var profile = profile(actor);
        var data = profile.runtime().getData();
        data.giveMasterXp(1000000);
        for (int index = 0; index <= slots.size(); index++) {
            Id id = index == slots.size() ? SENSE : slots.get(index);
            var power = AdaptApi.content().adaptation(id).orElseThrow();
            String skill = power.getSkillId().toString();
            if (AuramSkills.isManaged(skill)) {
                AuramSkills.assign(actor, ResourceLocation.parse(skill));
                check(AuramSkills.permits(profile, power.getSkillId()), "Old skill not assigned: " + skill);
            }
            var line = data.getSkillLine(skill);
            line.setXp(300);
            line.setLastXP(300);
            line.setKnowledge(100);
            int rank = id.equals(SENSE) ? 2 : 1 + index % 3;
            line.setAdaptation(power, rank);
            var saved = line.getAdaptation(id.toString());
            check(saved.getLevel() == rank && saved.getKnowledge() == cost(rank), "Old price or cap: " + id + " at " + rank
                    + " cost " + saved.getKnowledge());
        }
        profile.preferences().store(PAN, "enabled", "OFF");
        check(profile.preferences().saved(PAN, "enabled").orElseThrow().equals("OFF"), "Legacy toggle");
        String snapshot = data.toJson(false);
        check(!snapshot.contains("auramLegacyProfile"), "Expected the old Adapt serializer");
        Files.writeString(Path.of("legacy-player-" + actor.getUUID() + ".json"), snapshot);
    }

    static int cost(int rank) {
        return rank == 3 ? 10 : 3 * rank;
    }
}
