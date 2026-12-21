package art.arcane.auram.playtest;

import art.arcane.adapt.api.AdaptApi;
import art.arcane.adapt.api.player.LearnOptions;
import art.arcane.adapt.engine.adaptation.AdaptationLearningTransaction;
import art.arcane.adapt.engine.adaptation.AdaptationLearningTransaction.Result;
import art.arcane.adapt.engine.world.PlayerAdaptation;
import art.arcane.adapt.platform.value.Id;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.entity.player.Player;

import java.util.HashMap;
import java.util.HashSet;
import java.util.List;
import java.util.Set;

import static art.arcane.auram.playtest.Playtest.*;
import static art.arcane.auram.playtest.UpgradeIntegration.*;

final class UpgradeChecks {
    private static final Set<Id> RETAIN = Set.of(PAN, Id.parse("auram:naturist/deft_grafting"),
            Id.parse("auram:nuclear/shield_fit"), Id.parse("auram:earthling/deep_delver"));

    static void proofs(ServerPlayer witness, ServerPlayer guest, List<Id> slots) {
        for (var actor : List.of(witness, guest)) {
            var snapshot = actor.getPersistentData().getCompound(Player.PERSISTED_NBT_TAG).getCompound("auram.legacy_proofs.v1");
            var answers = snapshot.getCompound("answers");
            check(snapshot.hasUUID("owner") && snapshot.getUUID("owner").equals(actor.getUUID()), "Wrong owner");
            var expected = new HashSet<>(slots.stream().map(Id::toString).toList());
            expected.removeAll(answers.getAllKeys());
            check(expected.isEmpty() && answers.size() == slots.size(), "Missing proofs: " + expected
                    + "; unresolved: " + snapshot.getCompound("unresolved"));
            for (Id id : slots) {
                boolean earned = answers.getBoolean(id.toString());
                check(earned == profile(actor).hasLegacyUnlock(id), "Import disagrees with proof for " + id);
                if (RETAIN.contains(id)) check(earned == (actor == witness), "Personal unlock: " + id);
                profile(actor).importLegacyUnlock(id, !earned);
                check(earned == profile(actor).hasLegacyUnlock(id), "Proof changed on replay: " + id);
            }
        }
    }

    static void review(ServerPlayer actor, Id id, int index, boolean refund, int stage, int half) {
        var profile = profile(actor);
        var power = AdaptApi.content().adaptation(id).orElseThrow();
        var line = profile.runtime().getData().getSkillLineNullable(power.getSkillId().toString());
        String key = id.toString();
        var held = line.getAdaptation(key);
        int rank = 1 + index % 3;
        boolean resolved = stage == 3 || stage == 2 && index < half;
        boolean retain = !refund && RETAIN.contains(id);
        check(profile.hasLegacyUnlock(id), "Paid unlock missing: " + id);
        if (!resolved) {
            check(line.awaitingReview(key) && held.getLevel() == rank && held.redesignRefund() == cost(rank)
                    && power.getLevel(profile) == 0 && power.getActiveLevel(profile.player()) == 0, "Not suspended: " + id);
            if (stage == 1 && index >= half) return;
            long before = line.getKnowledge();
            int used = profile.power();
            var result = AdaptationLearningTransaction.resolveRedesign(power, profile.player(), refund);
            check(result.result() == (refund ? Result.UNLEARNED : Result.LEARNED), "Review " + id + ": " + result.message());
            check(line.getKnowledge() == before + (refund ? cost(rank) : 0)
                    && profile.power() == used - (refund ? 1 : 0), "Review price: " + id);
            if (!refund) {
                check(power.getLevel(profile) == rank && held.getKnowledge() == cost(rank), "Changed rank: " + id);
                if (!retain) {
                    check(profile.unlearn(id, 0, LearnOptions.paying().quietly()).succeeded(), "Cannot unlearn " + id);
                    check(line.getKnowledge() == before + cost(rank) && profile.power() == used - 1, "Unlearn cost: " + id);
                }
            }
        }
        long before = line.getKnowledge();
        int used = profile.power();
        for (boolean retry : List.of(true, false)) {
            var replay = AdaptationLearningTransaction.resolveRedesign(power, profile.player(), retry);
            check(replay.result() == Result.NO_CHANGE && before == line.getKnowledge() && profile.power() == used,
                    "Replayed choice: " + id);
        }
        check(!line.awaitingReview(key) && (retain ? held != null && held.getRedesign() == PlayerAdaptation.Redesign.KEPT
                && power.getLevel(profile) == rank : line.getAdaptation(key) == null), "Choice not saved: " + id);
    }

    static void balances(ServerPlayer actor, List<Id> slots, boolean refund, int stage) {
        var profile = profile(actor);
        var sense = AdaptApi.content().adaptation(SENSE).orElseThrow();
        var data = profile.runtime().getData();
        var original = data.getSkillLineNullable(sense.getSkillId().toString());
        check(!original.awaitingReview(SENSE.toString()) && sense.getLevel(profile) == 2
                && !profile.hasLegacyUnlock(SENSE), "Thaumic Sense changed");
        check(profile.preferences().saved(PAN, "enabled").orElseThrow().equals("OFF"), "Lost OFF setting");
        var totals = new HashMap<String, Integer>();
        int resolved = stage == 1 ? slots.size() / 2 : slots.size();
        int held = 1 + slots.size() - resolved;
        for (int index = 0; index < slots.size(); index++) {
            Id id = slots.get(index);
            boolean retain = !refund && RETAIN.contains(id) && index < resolved;
            if (retain) held++;
            String key = id.toString().split("/")[0];
            totals.merge(key, index < resolved && !retain ? cost(1 + index % 3) : 0, Integer::sum);
        }
        totals.forEach((key, paid) -> {
            var line = data.getSkillLineNullable(key);
            check(line.getXp() >= 300 && line.getKnowledge() == 100 + paid, "Balance " + key + ": "
                    + line.getXp() + " XP, " + line.getKnowledge() + " Knowledge, expected " + (100 + paid));
        });
        check(profile.power() == held, "Power " + profile.power() + ", expected " + held);
        profile.runtime().saveNow();
    }
}
