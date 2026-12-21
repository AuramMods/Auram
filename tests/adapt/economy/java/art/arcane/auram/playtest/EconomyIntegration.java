package art.arcane.auram.playtest;

import art.arcane.adapt.api.AdaptApi;
import art.arcane.adapt.api.content.Skill;
import art.arcane.adapt.api.player.MasterworkResult;
import art.arcane.adapt.api.player.MutationResult;
import art.arcane.adapt.engine.masterwork.Masteries;
import art.arcane.adapt.engine.masterwork.SkillMasterworks;
import art.arcane.adapt.engine.skill.SkillHost;
import art.arcane.adapt.engine.xp.XP;
import art.arcane.adapt.platform.value.Id;
import art.arcane.auram.compat.adapt.AuramSkills;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerPlayer;

import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

import static art.arcane.auram.playtest.Playtest.*;

final class EconomyIntegration implements Playtest.Scenario {
    private static final Id SWORDS = Id.parse("adapt:swords");
    private final Map<Id, List<Id>> lines = new LinkedHashMap<>();
    private final List<Id> boosted = new ArrayList<>();
    private ServerPlayer actor;
    private int completed;

    @Override public boolean tick(MinecraftServer server, int ticks) throws Exception {
        if (ticks < 10) return false;
        if (actor == null) {
            actor = join(server, "Accountant", packet -> {});
            return false;
        }
        if (profile(actor) == null || !enterOverworld(actor)) return false;
        if (lines.isEmpty()) {
            int ranks = 0;
            for (String row : Files.readAllLines(Path.of("economy.tsv"))) {
                String[] columns = row.split("\t");
                Id id = Id.parse(columns[0]);
                var power = AdaptApi.content().adaptation(id).orElseThrow();
                lines.computeIfAbsent(power.getSkillId(), ignored -> new ArrayList<>()).add(id);
                check(power.getMaxLevel() == Integer.parseInt(columns[1]), "Max rank: " + id);
                for (int rank = 1; rank <= power.getMaxLevel(); rank++) {
                    check(power.getCostFor(rank) == (rank == 3 ? 4 : 3), "Knowledge: " + id + " " + rank);
                    check(power.getPowerCostFor(rank, rank - 1) == (rank == 1 ? 1 : 0)
                            && power.getPowerCostFor(0, rank) == -1, "Power: " + id + " " + rank);
                    ranks++;
                }
            }
            check(lines.size() == 55 && ranks == 884, "Unexpected skill or rank count");
            profile(actor).runtime().getData().giveMasterXp(100000);
            level(AdaptApi.content().skill(SWORDS).orElseThrow(), 15);
        }
        if (completed < lines.size()) {
            var entry = lines.entrySet().stream().skip(completed++).findFirst().orElseThrow();
            verifyLine(entry.getKey(), entry.getValue());
            return false;
        }
        stockMastery();
        check(boosted.isEmpty(), "Masterwork grants unbought abilities: " + boosted.size() + " " + boosted.stream().limit(5).toList());
        return true;
    }

    private void level(Skill<?> skill, int target) {
        var line = profile(actor).runtime().getData().getSkillLine(SkillHost.lineKey(skill));
        double low = 0;
        double high = XP.getXpForLevel(target + 2);
        for (int step = 0; step < 40; step++) {
            double middle = (low + high) / 2;
            if (XP.getLevelForXp(middle) < target) low = middle;
            else high = middle;
        }
        line.setXp(high);
        line.settleWithoutRewards();
        check(line.getLevel() == target, "Level " + line.getLevel() + " for " + skill.getId());
    }

    private void verifyLine(Id id, List<Id> powers) {
        var profile = profile(actor);
        var data = profile.runtime().getData();
        var skill = AdaptApi.content().skill(id).orElseThrow();
        if (AuramSkills.isManaged(id.toString())) AuramSkills.assign(actor, ResourceLocation.parse(id.toString()));
        level(skill, 14);
        check(profile.masterwork(id).status() == MasterworkResult.Status.LEVEL_TOO_LOW, "Early Masterwork: " + id);
        level(skill, 15);
        var mutation = profile.mutate(id, SWORDS);
        check(skill.getMutationKit().isEmpty() && mutation.status() == MutationResult.Status.INCOMPATIBLE
                && profile.mutations().isEmpty(), "Unexpected Mutation: " + id + " " + mutation.status());
        check(profile.masterwork(id).succeeded() && data.isMasterworked(id), "Masterwork: " + id);
        check(profile.masterwork(id).status() == MasterworkResult.Status.ALREADY_MASTERWORKED, "Repeated Masterwork: " + id);
        check(Masteries.offered(skill).isEmpty(), "Check bundle pricing: " + id);
        for (Id key : powers) {
            var power = AdaptApi.content().adaptation(key).orElseThrow();
            check(SkillMasterworks.effectLevel(data, power, 0) == 0, "Unlearned effect: " + key);
            for (int rank = 1; rank <= power.getMaxLevel(); rank++) {
                if (SkillMasterworks.effectLevel(data, power, rank) != rank) {
                    boosted.add(key);
                    break;
                }
            }
        }
        check(profile.unmasterwork(id).succeeded() && !data.isMasterworked(id), "Remove Masterwork: " + id);
    }

    private void stockMastery() {
        var profile = profile(actor);
        var data = profile.runtime().getData();
        var swords = AdaptApi.content().skill(SWORDS).orElseThrow();
        var mastery = Masteries.offered(swords).get(0);
        var members = Masteries.members(swords, mastery);
        var line = data.getSkillLine(SkillHost.lineKey(swords));
        line.setKnowledge(19);
        check(Masteries.buy(data, swords, mastery) == Masteries.Purchase.NOT_MASTERWORKED, "Early bundle");
        check(profile.masterwork(SWORDS).succeeded(), "Stock Masterwork");
        check(Masteries.buy(data, swords, mastery) == Masteries.Purchase.KNOWLEDGE_MISSING, "Underpaid bundle");
        line.setKnowledge(20);
        check(Masteries.buy(data, swords, mastery) == Masteries.Purchase.BOUGHT && line.getKnowledge() == 0, "Bundle price");
        check(Masteries.buy(data, swords, mastery) == Masteries.Purchase.ALREADY_BOUGHT, "Repeat debit");
        int before = data.getUsedPower();
        line.setAdaptation(members.get(0), 1);
        line.setAdaptation(members.get(1), 1);
        check(data.getUsedPower() == before + 1, "Mastery members did not share a slot");
        check(profile.unmasterwork(SWORDS).succeeded() && line.getKnowledge() == 20
                && data.getUsedPower() == before + 2, "Bundle refund or split");
    }
}
