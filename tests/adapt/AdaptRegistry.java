package art.arcane.auram.audit;

import art.arcane.adapt.api.AdaptApi;
import art.arcane.adapt.api.content.StatLines;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.animal.Pig;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.Vec3;
import net.minecraftforge.common.MinecraftForge;
import net.minecraftforge.event.TickEvent;
import net.minecraftforge.fml.ModList;
import net.minecraftforge.fml.common.Mod;

import java.io.IOException;
import java.io.OutputStream;
import java.nio.file.Files;
import java.nio.file.Path;
import java.security.DigestInputStream;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;
import java.util.ArrayList;
import java.util.HexFormat;
import java.util.List;

@Mod("auram_adapt_audit")
public final class AdaptRegistry {
    private boolean finished;

    public AdaptRegistry() {
        if (Boolean.getBoolean("auram.audit")) MinecraftForge.EVENT_BUS.addListener(this::started);
    }

    private void started(TickEvent.ServerTickEvent event) {
        if (finished || event.phase != TickEvent.Phase.END) return;
        finished = true;
        try {
            var level = event.getServer().m_129783_();
            var pig = new Pig(EntityType.f_20510_, level);
            var fall = new Vec3(0, -0.25, 0);
            var bounds = new AABB(0, 512, 0, 1, 513, 1);
            if (!fall.equals(Entity.m_198894_(pig, fall, bounds, level, List.of()))) {
                throw new IllegalStateException("Unexpected collision in open air");
            }
            var loaded = new ArrayList<String>();
            for (var mod : ModList.get().getMods()) {
                if (!mod.getModId().startsWith("auram") && !mod.getModId().equals("adapt") && !mod.getModId().equals("witchery")) continue;
                Path path = mod.getOwningFile().getFile().getFilePath();
                var hash = MessageDigest.getInstance("SHA-256");
                try (var stream = new DigestInputStream(Files.newInputStream(path), hash)) {
                    stream.transferTo(OutputStream.nullOutputStream());
                }
                loaded.add(String.join("\t", mod.getModId(), path.getFileName().toString(), HexFormat.of().formatHex(hash.digest())));
            }
            Files.write(Path.of("adapt-loaded.tsv"), loaded);
            if (!ModList.get().isLoaded("adapt")) return;
            var rows = new ArrayList<String>();
            for (var power : AdaptApi.content().adaptations()) {
                if (!power.getId().namespace().equals("auram")) continue;
                if (!power.getId().toString().startsWith(power.getSkillId() + "/")) {
                    throw new IllegalStateException("Wrong skill for " + power.getId());
                }
                String usage = power.getUsage();
                String details = power.getDescription() + (usage.isBlank() ? "" : " / Control: " + usage);
                var fields = new ArrayList<>(List.of(power.getId().toString(), power.getDisplayName(),
                        details, Boolean.toString(power.isEnabled() && power.getSkill().isEnabled())));
                for (int rank = 1; rank <= power.getMaxLevel(); rank++) {
                    StatLines stats = new StatLines();
                    power.addLevelStats(rank, stats);
                    fields.add(String.join(" / ", stats.lines()));
                }
                fields.replaceAll(value -> value.replaceAll("§.", "").replaceAll("\\s+", " ").trim());
                rows.add(String.join("\t", fields));
            }
            Files.write(Path.of("adapt-registry.tsv"), rows);
        } catch (IOException | NoSuchAlgorithmException error) {
            throw new IllegalStateException(error);
        } finally {
            event.getServer().m_7570_(false);
        }
    }
}
