package art.arcane.aurambench;

import org.junit.jupiter.api.Test;
import java.util.List;
import java.util.Map;

import static org.junit.jupiter.api.Assertions.*;

class SceneTest {
    private Scene path(boolean looping) {
        return new Scene("test", "terrain", "minecraft:overworld", 5000, 1000, 7, 6000, "clear", null, looping,
                List.of(new Scene.Key(0, new double[]{1, 70, 4, 0, 20}, "hold"),
                        new Scene.Key(1000, new double[]{2, 72, 8, 90, 0}, "smooth"),
                        new Scene.Key(3000, new double[]{10, 72, 8, 450, -20}, "linear")),
                List.of(), List.of(), List.of(), Map.of());
    }

    @Test void clipsWithoutStretchingAndRespectsCuts() {
        Scene path = path(false);
        assertEquals(1, path.at(999_999_999).posX());
        assertEquals(2, path.at(1_000_000_000).posX());
        assertEquals(3.25, path.at(1_500_000_000).posX());
        assertEquals(450, path.at(9_000_000_000L).yaw());
    }

    @Test void unwrappedTurnsRepeatAtAnyFrameRate() {
        Scene path = path(true);
        for (int fps : new int[]{2, 15, 60, 120, 360}) {
            long frame = 5L * fps;
            assertEquals(270, path.at(frame * 1_000_000_000L / fps).yaw());
        }
        assertEquals(path.at(0), path.at(3_000_000_000L));
    }
}
