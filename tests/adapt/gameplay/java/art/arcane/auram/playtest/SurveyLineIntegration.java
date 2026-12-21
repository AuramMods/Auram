package art.arcane.auram.playtest;

import art.arcane.adapt.api.player.LearnOptions;
import art.arcane.adapt.platform.value.Id;
import art.arcane.auram.compat.adapt.AuramSkills;
import art.arcane.auramtechprogression.compat.nuclear.NuclearProgress;
import net.minecraft.core.BlockPos;
import net.minecraft.network.protocol.Packet;
import net.minecraft.network.protocol.game.ClientboundSystemChatPacket;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.level.block.Blocks;

import java.util.ArrayList;
import java.util.List;

import static art.arcane.auram.playtest.Playtest.*;

final class SurveyLineIntegration implements Playtest.Scenario {
    private static final Id SKILL = Id.parse("auram:nuclear");
    private static final Id POWER = Id.parse("auram:nuclear/wasteland_surefoot");
    private static final BlockPos HOME = new BlockPos(82, 180, 84);
    private static final BlockPos SECOND = HOME.east(8);
    private final Messages outgoing = new Messages();
    private final Messages incoming = new Messages();
    private final Messages privateChat = new Messages();
    private ServerPlayer scout;
    private ServerPlayer rescuer;
    private ServerPlayer bystander;
    private int next;
    private int phase;
    private long awards;

    @Override
    public boolean tick(MinecraftServer server, int ticks) throws Exception {
        if (ticks == 5) {
            scout = join(server, "BeaconScout", outgoing::receive);
            rescuer = join(server, "Rescuer", incoming::receive);
            bystander = join(server, "Bystander", privateChat::receive);
        }
        if (ticks < 30 || ticks < next || profile(scout) == null || profile(rescuer) == null || profile(bystander) == null) return false;
        if (phase == 0 && !(enterOverworld(scout) & enterOverworld(rescuer) & enterOverworld(bystander))) return false;
        var level = server.overworld();
        next = ticks + 25;
        switch (phase) {
            case 0 -> {
                for (var actor : List.of(scout, rescuer, bystander)) {
                    AuramSkills.assign(actor, NuclearProgress.SKILL);
                    locked(actor, SKILL, POWER);
                }
                for (var pos : BlockPos.betweenClosed(80, 179, 80, 94, 183, 99)) {
                    level.setBlockAndUpdate(pos, (pos.getY() == 179 ? Blocks.STONE : Blocks.AIR).defaultBlockState());
                }
                level.setBlockAndUpdate(HOME, Blocks.REDSTONE_TORCH.defaultBlockState());
                level.setBlockAndUpdate(SECOND, Blocks.REDSTONE_TORCH.defaultBlockState());
                move(rescuer, 81, 92, 0);
                move(bystander, 83, 92, 0);
                scout.teleportTo(server.getLevel(NuclearProgress.WASTELAND), 82.5, 180, 81.5, 0, 0);
                scout.setNoGravity(true);
            }
            case 1 -> {
                check(NuclearProgress.has(scout, "field/wasteland") && !NuclearProgress.has(rescuer, "field/wasteland"), "Visit proof");
                awards = gameplayAwards(scout, SKILL);
                check(awards > 0 && profile(scout).skill(SKILL).xp() > 0, "Wasteland XP");
                purchase(scout, SKILL, POWER, 1);
                scout.setNoGravity(false);
                scout.setItemInHand(InteractionHand.MAIN_HAND, new ItemStack(Items.COMPASS));
                move(scout, 82, 81, 23);
            }
            case 2 -> {
                activate();
                outgoing.require("Home beacon at 82, 180, 84");
                move(scout, 90, 93, 0);
            }
            case 3 -> activate();
            case 4 -> {
                outgoing.require("Home | ");
                check(!incoming.has("Home | "), "Leaked personal bearing");
                purchase(scout, SKILL, POWER, 2);
                move(scout, 90, 81, 23);
            }
            case 5 -> {
                activate();
                outgoing.require("Beacon 2 at 90, 180, 84");
                move(scout, 90, 94, 0);
            }
            case 6 -> activate();
            case 7 -> {
                outgoing.require("Beacon 2 | ");
                move(scout, 90, 85, 0);
            }
            case 8 -> {
                outgoing.require("Home | ");
                move(scout, 82, 85, 0);
            }
            case 9 -> {
                outgoing.require("Home beacon reached");
                scout.setItemInHand(InteractionHand.MAIN_HAND, new ItemStack(Items.RECOVERY_COMPASS));
                check(command(scout, "call Rescuer") == 0, "Rank II sent distress");
                purchase(scout, SKILL, POWER, 3);
                move(scout, 92, 97, 0);
                var team = server.getScoreboard().addPlayerTeam("Search");
                server.getScoreboard().addPlayerToTeam(scout.getScoreboardName(), team);
                server.getScoreboard().addPlayerToTeam(rescuer.getScoreboardName(), team);
            }
            case 10 -> {
                activate();
                incoming.require("BeaconScout needs help");
                check(!privateChat.has("needs help") && command(bystander, "rescue BeaconScout") == 0, "Uninvited rescue");
                check(command(scout, "call Rescuer") == 0, "Distress cooldown");
            }
            case 11 -> {
                check(!incoming.has("Home | "), "Guidance before consent");
                check(command(rescuer, "rescue BeaconScout") == 1, "Accept rescue");
            }
            case 12 -> {
                incoming.require("Home | ");
                move(rescuer, 82, 85, 0);
            }
            case 13 -> {
                incoming.require("Beacon 2 | ");
                move(rescuer, 90, 85, 0);
            }
            case 14 -> {
                incoming.require("BeaconScout | ");
                check(profile(scout).preferences().set(POWER, "enabled", "OFF"), "Disable");
            }
            case 15 -> {
                incoming.require("Signal lost");
                check(command(rescuer, "rescue BeaconScout") == 0, "Revoked guidance returned");
                check(profile(scout).preferences().set(POWER, "enabled", "ON"), "Enable");
                next = ticks + 105;
            }
            case 16 -> {
                check(command(scout, "call Bystander") == 1 && command(rescuer, "rescue BeaconScout") == 0,
                        "Private invitation went to a team");
                check(command(bystander, "rescue BeaconScout") == 1, "Named rescue");
                level.removeBlock(HOME, false);
            }
            case 17 -> {
                privateChat.require("Beacon missing");
                check(command(scout, "stop") == 1 && command(bystander, "rescue BeaconScout") == 0, "Cancelled distress");
                check(command(scout, "clear") == 1 && level.getBlockState(SECOND).is(Blocks.REDSTONE_TORCH), "Clearing broke torch");
                check(awards == gameplayAwards(scout, SKILL) && gameplayAwards(rescuer, SKILL) == 0, "Navigation granted XP");
                check(profile(scout).unlearn(POWER, 0, LearnOptions.paying()).succeeded(), "Unlearn Survey Line");
                move(scout, 90, 81, 23);
                scout.setItemInHand(InteractionHand.MAIN_HAND, new ItemStack(Items.COMPASS));
            }
            case 18 -> {
                press(scout, "nuclear:line");
                check(!outgoing.has("Home beacon") && !outgoing.has("Beacon 2"), "Unlearned beacon");
                return true;
            }
        }
        outgoing.clear();
        incoming.clear();
        privateChat.clear();
        phase++;
        return false;
    }

    private void activate() throws ReflectiveOperationException {
        expectAction(scout, "nuclear:line");
        press(scout, "nuclear:line");
    }

    private static int command(ServerPlayer actor, String action) throws Exception {
        return actor.server.getCommands().getDispatcher().execute("surveyline " + action, actor.createCommandSourceStack());
    }

    private static void move(ServerPlayer actor, int east, int south, float pitch) {
        actor.teleportTo(actor.server.overworld(), east + .5, 180, south + .5, 0, pitch);
    }

    private static final class Messages extends ArrayList<String> {
        void receive(Packet<?> packet) {
            if (packet instanceof ClientboundSystemChatPacket chat) add(chat.content().getString());
        }

        boolean has(String part) {
            return stream().anyMatch(text -> text.contains(part));
        }

        void require(String part) {
            check(has(part), "Expected " + part + " in " + this);
        }
    }

    @Override
    public String toString() {
        return "Survey Line phase=" + phase;
    }
}
