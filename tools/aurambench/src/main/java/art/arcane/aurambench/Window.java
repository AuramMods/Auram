package art.arcane.aurambench;

import java.io.BufferedWriter;
import java.io.IOException;
import java.io.UncheckedIOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.concurrent.ArrayBlockingQueue;
import java.util.concurrent.CompletableFuture;

record Window(long startNs, long endNs) {
    static Window starting(long start, long durationMs) {
        return new Window(start, Math.addExact(start, Math.multiplyExact(durationMs, 1_000_000)));
    }

    boolean contains(long time) { return time >= startNs && time < endNs; }

    static final class Trace {
        private final ArrayBlockingQueue<long[]> queue = new ArrayBlockingQueue<>(16);
        private final CompletableFuture<Void> writer;
        private long[] batch = new long[512];
        private int used;
        private long lost;

        Trace(Path file) {
            writer = CompletableFuture.runAsync(() -> {
                try (BufferedWriter output = Files.newBufferedWriter(file)) {
                    output.write("start_ns,end_ns\n");
                    while (true) {
                        long[] times = queue.take();
                        if (times.length == 0) return;
                        for (int index = 0; index < times.length; index += 2) {
                            output.write(times[index] + "," + times[index + 1] + "\n");
                        }
                        output.flush();
                    }
                } catch (IOException failure) {
                    throw new UncheckedIOException(failure);
                } catch (InterruptedException failure) {
                    Thread.currentThread().interrupt();
                    throw new IllegalStateException(failure);
                }
            }, task -> {
                Thread thread = new Thread(task, "AuramBench trace");
                thread.setDaemon(true);
                thread.start();
            });
        }

        void add(long start, long end) {
            batch[used++] = start;
            batch[used++] = end;
            if (used == batch.length) {
                if (!queue.offer(batch)) lost += used / 2;
                else batch = new long[512];
                used = 0;
            }
        }

        long finish() {
            if (used > 0) enqueue(java.util.Arrays.copyOf(batch, used));
            enqueue(new long[0]);
            writer.join();
            return lost;
        }

        private void enqueue(long[] times) {
            try {
                while (!queue.offer(times, 100, java.util.concurrent.TimeUnit.MILLISECONDS)) {
                    if (writer.isDone()) writer.join();
                }
            } catch (InterruptedException failure) {
                Thread.currentThread().interrupt();
                throw new IllegalStateException(failure);
            }
        }
    }
}
