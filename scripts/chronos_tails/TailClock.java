package tails;

import java.io.IOException;
import java.io.PrintWriter;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.function.LongSupplier;

public final class TailClock {
    private static final Map<String, Stage> stages = new LinkedHashMap<>();
    private static LongSupplier cpu, bytes, gc;
    private static PrintWriter log;
    private static Thread owner;
    private static int tick;
    private static long startWall, startCpu, startBytes, startGc;
    private static String dirty;

    private static final class Stage {
        private int calls;
        private boolean active;
        private long wall, ownerCpu, allocated;
    }

    public static void install(LongSupplier threadCpu, LongSupplier allocated, LongSupplier collection) throws IOException {
        cpu = threadCpu;
        bytes = allocated;
        gc = collection;
        log = new PrintWriter(Files.newBufferedWriter(Path.of("tail-observer/events.csv")));
        log.println("tick,stage,calls,wallNs,cpuNs,bytes,gcMs,flags");
        for (var label : List.of("save", "players", "worlds", "level", "quests", "full", "snbt", "metadata",
                "forge", "snapshot", "encode", "handoff")) stages.put(label, new Stage());
    }

    private static void edit(Object server) throws ReflectiveOperationException {
        var fileType = server.getClass().getClassLoader().loadClass("dev.ftb.mods.ftbquests.quest.ServerQuestFile");
        var file = fileType.getField("INSTANCE").get(null);
        var chapter = ((List<?>) fileType.getMethod("getAllChapters").invoke(file)).get(0);
        String title = "Chronos tail fixture " + tick;
        chapter.getClass().getMethod("setRawTitle", String.class).invoke(chapter, title);
        fileType.getMethod("markDirty").invoke(file);
        if (!title.equals(chapter.getClass().getMethod("getRawTitle").invoke(chapter))) throw new AssertionError(title);
        log.println(tick + ",edit,1,0,0,0,0," + title);
    }

    public static void start(Object server, int previous) throws ReflectiveOperationException {
        owner = Thread.currentThread();
        tick = previous + 1;
        startGc = gc.getAsLong();
        startBytes = bytes.getAsLong();
        startCpu = cpu.getAsLong();
        startWall = System.nanoTime();
        if (tick == 23800 || tick == 29800) edit(server);
    }

    public static void enter(String label, boolean pending) {
        if (Thread.currentThread() != owner) return;
        if (label.equals("save")) {
            dirty = "";
            for (var stage : stages.values()) {
                stage.calls = 0;
                stage.wall = stage.ownerCpu = stage.allocated = 0;
                stage.active = false;
            }
        } else if (!stages.get("save").active) return;
        if (label.equals("snbt") && !stages.get("full").active) return;
        if (label.equals("quests")) dirty += pending ? "1" : "0";
        var stage = stages.get(label);
        if (stage.active) throw new AssertionError("Reentrant save stage: " + label);
        stage.active = true;
        stage.calls++;
        stage.allocated -= bytes.getAsLong();
        stage.ownerCpu -= cpu.getAsLong();
        stage.wall -= System.nanoTime();
    }

    public static void exit(String label, boolean pending) {
        if (Thread.currentThread() != owner || !stages.get("save").active) return;
        var stage = stages.get(label);
        if (!stage.active) return;
        stage.wall += System.nanoTime();
        stage.ownerCpu += cpu.getAsLong();
        stage.allocated += bytes.getAsLong();
        stage.active = false;
        if (label.equals("quests")) dirty += pending ? "1" : "0";
    }

    public static void finish() {
        long wall = System.nanoTime() - startWall;
        long elapsedCpu = cpu.getAsLong() - startCpu;
        long allocated = bytes.getAsLong() - startBytes;
        long collection = gc.getAsLong() - startGc;
        owner = null;
        if (dirty != null || wall > 50_000_000 || tick % 1000 == 0) {
            log.println(tick + ",tick,1," + wall + "," + elapsedCpu + "," + allocated + "," + collection + ",");
            if (dirty != null) {
                for (var entry : stages.entrySet()) {
                    var stage = entry.getValue();
                    if (stage.active) throw new AssertionError("Unclosed stage: " + entry.getKey());
                    log.println(tick + "," + entry.getKey() + "," + stage.calls + "," + stage.wall + "," + stage.ownerCpu
                            + "," + stage.allocated + ",," + (entry.getKey().equals("quests") ? dirty : ""));
                }
                dirty = null;
            }
            log.flush();
        }
    }
}
