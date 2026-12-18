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
        private final int columns;
        private long[] batch;
        private int used;
        private long lost;

        Trace(Path file) {
            this(file, "start_ns,end_ns");
        }

        Trace(Path file, String header) {
            columns = header.split(",").length;
            batch = new long[columns * 256];
            writer = CompletableFuture.runAsync(() -> {
                try (BufferedWriter output = Files.newBufferedWriter(file)) {
                    output.write(header + "\n");
                    while (true) {
                        long[] times = queue.take();
                        if (times.length == 0) return;
                        for (int index = 0; index < times.length; index++) {
                            output.write(Long.toString(times[index]));
                            output.write((index + 1) % columns == 0 ? '\n' : ',');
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
            submit();
        }

        void row(long... values) {
            if (values.length != columns) throw new IllegalArgumentException("Trace width");
            System.arraycopy(values, 0, batch, used, columns);
            used += columns;
            submit();
        }

        private void submit() {
            if (used == batch.length) {
                if (!queue.offer(batch)) lost += used / columns;
                else batch = new long[columns * 256];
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
