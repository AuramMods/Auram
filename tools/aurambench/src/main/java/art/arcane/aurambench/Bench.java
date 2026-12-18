package art.arcane.aurambench;

import com.google.gson.Gson;
import net.minecraftforge.api.distmarker.Dist;
import net.minecraftforge.fml.common.Mod;
import net.minecraftforge.fml.loading.FMLEnvironment;

import java.io.IOException;
import java.io.UncheckedIOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardCopyOption;
import java.nio.file.StandardOpenOption;
import java.time.Instant;
import java.util.List;
import java.util.Map;

@Mod("aurambench")
public final class Bench {
    record Terrain(String dimension, int radius) {}
    record Plan(int schema, long owner, long durationMs, long warmupMs, Terrain terrain,
                boolean headless, List<Scene.Take> takes, String author, long seed, String profile, boolean jfr, boolean screenshots) {}
    private final Path root;
    final Plan plan;
    private final long offset;
    final String side;
    private long nextPoll;
    private String lastStage = "";
    private static final Gson JSON = new Gson();
    private int index;

    public Bench() {
        root = Path.of(System.getProperty("aurambench.dir"));
        plan = read("plan", Plan.class);
        if (plan.schema != 2 || plan.durationMs <= 0 || plan.warmupMs < 0
                || plan.terrain == null && plan.author == null && (plan.takes == null || plan.takes.isEmpty())) {
            throw new IllegalArgumentException("Invalid benchmark plan");
        }
        side = FMLEnvironment.dist == Dist.CLIENT ? "client" : "server";
        long smallest = Long.MAX_VALUE;
        long estimate = 0;
        for (int attempt = 0; attempt < 64; attempt++) {
            long before = System.nanoTime();
            Instant wall = Instant.now();
            long span = System.nanoTime() - before;
            if (span < smallest) {
                smallest = span;
                estimate = wall.getEpochSecond() * 1_000_000_000L + wall.getNano() - before - span / 2;
            }
        }
        offset = estimate;
        write(side + "-clock", Map.of("offsetNs", offset, "sampleSpanNs", smallest, "pid", ProcessHandle.current().pid()));
        if (FMLEnvironment.dist == Dist.CLIENT) new Flight(this);
        else if (plan.terrain != null) new Pregenerate(this, plan.terrain);
        else if (plan.author != null) new Author(this);
        else new Host(this);
    }

    long now() { return System.nanoTime() + offset; }
    long align(long time) { return time != 0 ? time + offset : 0; }

    Scene.Take take() { return plan.takes.get(index); }
    Scene scene() { return take().scene(); }
    String local(String name) { return "take-" + (index + 1) + "/" + name; }
    boolean advance() {
        if (index + 1 >= plan.takes.size()) return false;
        index++;
        return true;
    }

    boolean cancelled() {
        long time = now();
        if (time < nextPoll) return false;
        nextPoll = time + 250_000_000;
        return exists("cancel") || ProcessHandle.of(plan.owner).filter(ProcessHandle::isAlive).isEmpty();
    }

    void stage(String value) {
        if (plan.terrain() == null && plan.author() == null) value = (index + 1) + "/" + plan.takes().size() + " " + scene().id() + ": " + value;
        if (lastStage.equals(value)) return;
        lastStage = value;
        var entry = Map.of("timeNs", now(), "phase", value);
        write(side + "-stage", entry);
        try {
            Files.writeString(file(side + "-events.jsonl"), JSON.toJson(entry) + "\n",
                    StandardOpenOption.CREATE, StandardOpenOption.APPEND);
        } catch (IOException failure) {
            throw new UncheckedIOException(failure);
        }
        System.out.println("[AuramBench] " + value);
    }

    boolean exists(String name) { return Files.isRegularFile(root.resolve(name + ".json")); }

    <T> T read(String name, Class<T> type) {
        try {
            return JSON.fromJson(Files.readString(root.resolve(name + ".json")), type);
        } catch (IOException failure) {
            throw new UncheckedIOException(failure);
        }
    }

    void write(String name, Object value) {
        try {
            Path staged = root.resolve(name + ".tmp");
            Files.writeString(staged, JSON.toJson(value));
            Files.move(staged, root.resolve(name + ".json"), StandardCopyOption.ATOMIC_MOVE, StandardCopyOption.REPLACE_EXISTING);
        } catch (IOException failure) {
            throw new UncheckedIOException(failure);
        }
    }

    Path file(String name) { return root.resolve(name); }
}
