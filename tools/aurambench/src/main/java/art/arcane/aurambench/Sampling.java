package art.arcane.aurambench;

import com.sun.management.OperatingSystemMXBean;
import jdk.jfr.Configuration;
import jdk.jfr.Recording;
import me.lucko.spark.common.SparkPlatform;
import me.lucko.spark.common.command.sender.CommandSender;
import me.lucko.spark.common.sampler.Sampler;
import me.lucko.spark.common.sampler.SamplerBuilder;
import me.lucko.spark.common.sampler.SamplerMode;
import me.lucko.spark.common.sampler.ThreadDumper;
import me.lucko.spark.common.sampler.ThreadGrouper;
import me.lucko.spark.common.sampler.node.MergeMode;
import me.lucko.spark.common.sampler.source.ClassSourceLookup;
import me.lucko.spark.common.util.MethodDisambiguator;

import java.io.BufferedWriter;
import java.lang.management.ManagementFactory;
import java.nio.file.Files;
import java.util.Map;
import java.util.concurrent.CompletableFuture;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.locks.LockSupport;

public final class Sampling {
    private static volatile SparkPlatform platform;
    private static final ThreadLocal<Long> asyncStop = new ThreadLocal<>();
    private final Bench bench;
    private final CompletableFuture<Window> scheduled = new CompletableFuture<>();
    private final CompletableFuture<Void> prepared = new CompletableFuture<>();
    private final long gameThread = Thread.currentThread().getId();
    private final String prefix;
    private final CompletableFuture<Void> done = new CompletableFuture<>();
    private final Thread worker;
    private volatile boolean cancelled;
    volatile int chunks = -1, entities = -1, meshes = -1;

    public static void register(SparkPlatform instance) { platform = instance; }

    public static void profilerStopped() { asyncStop.set(System.nanoTime()); }

    Sampling(Bench bench) {
        this.bench = bench;
        prefix = bench.local(bench.side + "-");
        worker = new Thread(() -> {
            try {
                measure();
                done.complete(null);
            } catch (Throwable failure) {
                prepared.completeExceptionally(failure);
                done.completeExceptionally(failure);
                failure.printStackTrace();
            }
        }, "AuramBench sampler");
        worker.setDaemon(true);
        worker.start();
    }

    private boolean until(long deadline) {
        while (!cancelled) {
            long left = deadline - bench.now();
            if (left <= 0) return true;
            LockSupport.parkNanos(left);
        }
        return false;
    }

    private void measure() throws Exception {
        String mode = bench.plan.profile();
        boolean allocation = "alloc".equals(mode);
        boolean profile = allocation || "both".equals(mode) || bench.side.equals(mode);
        SparkPlatform spark = platform;
        if (profile && (spark == null || !spark.getPlugin().getPlatformInfo().getType().name().equalsIgnoreCase(bench.side))) {
            throw new IllegalStateException("Spark did not enable on " + bench.side);
        }
        var threads = ManagementFactory.getThreadMXBean();
        var collectors = ManagementFactory.getGarbageCollectorMXBeans();
        var memory = ManagementFactory.getMemoryMXBean();
        var os = (OperatingSystemMXBean) ManagementFactory.getOperatingSystemMXBean();
        var samplerMode = allocation ? SamplerMode.ALLOCATION : SamplerMode.EXECUTION;
        var builder = profile ? new SamplerBuilder().mode(samplerMode).samplingInterval(allocation ? samplerMode.defaultInterval() : 4)
                .threadDumper(ThreadDumper.ALL).threadGrouper(ThreadGrouper.BY_NAME) : null;
        long period = bench.scene().sampleMs() * 1_000_000;
        try (BufferedWriter output = Files.newBufferedWriter(bench.file(prefix + "jvm.csv"));
             Recording recording = bench.plan.jfr() ? new Recording(Configuration.getConfiguration("default")) : null) {
            output.write("time_ns,heap_bytes,committed_bytes,process_cpu_ns,game_cpu_ns,threads,gc_count,gc_ms,free_system_bytes,chunks,entities,meshes\n");
            if (recording != null) {
                try (Recording primer = new Recording(recording.getSettings())) {
                    primer.start();
                    primer.stop();
                }
            }
            if (builder != null) builder.start(spark).stop(true);
            prepared.complete(null);
            Window window = scheduled.join();
            if (cancelled) return;
            if (!until(window.startNs())) return;
            long start = bench.now();
            if (recording != null) recording.start();
            Sampler sampler = builder == null ? null : builder.start(spark);
            long running = bench.now();
            long samplingEnd;
            long next = window.startNs(), missed = 0, samples = 0;
            try {
                while (until(Math.min(next, window.endNs()))) {
                    long time = bench.now();
                    if (time >= window.endNs()) break;
                    var heap = memory.getHeapMemoryUsage();
                    long gcCount = 0, gcMs = 0;
                    for (var collector : collectors) {
                        gcCount += collector.getCollectionCount();
                        gcMs += collector.getCollectionTime();
                    }
                    long cpu = threads.isThreadCpuTimeSupported() && threads.isThreadCpuTimeEnabled() ? threads.getThreadCpuTime(gameThread) : -1;
                    output.write(time + "," + heap.getUsed() + "," + heap.getCommitted() + "," + os.getProcessCpuTime() + "," + cpu
                            + "," + threads.getThreadCount() + "," + gcCount + "," + gcMs + "," + os.getFreeMemorySize()
                            + "," + chunks + "," + entities + "," + meshes + "\n");
                    samples++;
                    long skipped = (time - next) / period;
                    missed += skipped;
                    next += (skipped + 1) * period;
                }
            } finally {
                asyncStop.remove();
                if (sampler != null) sampler.stop(cancelled);
                Long stoppedAt = asyncStop.get();
                samplingEnd = stoppedAt == null ? bench.now() : bench.align(stoppedAt);
                asyncStop.remove();
                if (recording != null) recording.stop();
            }
            long stopped = bench.now();
            if (cancelled) return;
            if (recording != null) recording.dump(bench.file(prefix + "window.jfr"));
            if (sampler != null) {
                String label = bench.scene().id() + " " + bench.side + " " + window.startNs() + ".." + window.endNs();
                var props = new Sampler.ExportProps().creator(new CommandSender.Data("AuramBench", null)).comment(label)
                        .mergeMode(() -> MergeMode.sameMethod(new MethodDisambiguator())).classSourceLookup(() -> ClassSourceLookup.create(spark));
                var data = sampler.toProto(spark, props);
                String expected = bench.side.equals("server") ? "Server thread" : "Render thread";
                var metadata = data.getMetadata();
                String file = bench.side + "-" + (allocation ? "alloc" : "cpu") + ".sparkprofile";
                try (var stream = Files.newOutputStream(bench.file(bench.local(file)))) { data.writeTo(stream); }
                boolean present = data.getThreadsList().stream().anyMatch(thread -> thread.getName().equals(expected) && thread.getTimesCount() > 0);
                bench.write(prefix + "profile", Map.of("file", file, "mode", metadata.getSamplerMode().name(), "interval", metadata.getInterval(),
                        "threads", data.getThreadsCount(), "expectedThread", expected, "present", present, "startMs", metadata.getStartTime(),
                        "endMs", samplingEnd / 1_000_000, "exportMs", metadata.getEndTime(), "engine", sampler.getClass().getName()));
                if (!present || metadata.getSamplerMode() != samplerMode.asProto()) throw new IllegalStateException("Invalid Spark profile: " + label);
            }
            bench.write(prefix + "sampling", Map.of("startedNs", start, "runningNs", running, "stoppedNs", stopped, "samples", samples,
                    "missed", missed, "java", System.getProperty("java.runtime.version"), "cpuThreads", os.getAvailableProcessors(),
                    "maxHeapBytes", Runtime.getRuntime().maxMemory(), "systemBytes", os.getTotalMemorySize()));
        }
    }

    boolean ready() {
        if (!prepared.isDone()) return false;
        prepared.join();
        return true;
    }

    void schedule(Window window) {
        scheduled.complete(window);
        done.orTimeout(window.endNs() - bench.now() + TimeUnit.SECONDS.toNanos(120), TimeUnit.NANOSECONDS);
    }

    void cancel() { cancelled = true; scheduled.complete(null); LockSupport.unpark(worker); }
    boolean finished() {
        if (!done.isDone()) return false;
        done.join();
        return true;
    }
}
