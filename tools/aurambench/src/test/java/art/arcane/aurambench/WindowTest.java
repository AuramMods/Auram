package art.arcane.aurambench;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;

import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;

import static org.junit.jupiter.api.Assertions.*;

class WindowTest {
    @Test void spectatorUsesElapsedTimeAndWrapsWithoutDrifting() {
        assertEquals(Pose.flyby(0), Pose.flyby(24_000_000_000L));
        assertEquals(-95.5, Pose.flyby(12_000_000_000L).posX(), 1e-6);
        for (int fps : new int[]{3, 24, 120, 360}) {
            long frame = 6L * fps;
            assertEquals(48.5, Pose.flyby(frame * 1_000_000_000 / fps).posZ(), 1e-6);
        }
    }

    @Test void windowsAreHalfOpenAndDetectClockOverflow() {
        Window window = Window.starting(8, 2);
        assertFalse(window.contains(7));
        assertTrue(window.contains(8));
        assertTrue(window.contains(2_000_007));
        assertFalse(window.contains(2_000_008));
        assertThrows(ArithmeticException.class, () -> Window.starting(Long.MAX_VALUE, 1));
    }

    @Test void flushesPartialBatchesAndPreservesOrder(@TempDir Path directory) throws IOException {
        Path file = directory.resolve("ticks.csv");
        var trace = new Window.Trace(file);
        for (long index = 0; index < 831; index++) trace.add(index * 50, index * 50 + 20);
        assertEquals(0, trace.finish());
        var rows = Files.readAllLines(file);
        assertEquals(832, rows.size());
        assertEquals("start_ns,end_ns", rows.get(0));
        for (int index = 0; index < 831; index++) {
            assertEquals(index * 50 + "," + (index * 50 + 20), rows.get(index + 1));
        }
    }

    @Test void surfacesWriterFailure(@TempDir Path directory) {
        var trace = new Window.Trace(directory);
        assertThrows(java.util.concurrent.CompletionException.class, trace::finish);
    }
}
