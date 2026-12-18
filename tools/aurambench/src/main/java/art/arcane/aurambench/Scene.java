package art.arcane.aurambench;

import java.util.List;
import java.util.Map;

record Scene(String id, String fixture, String dimension, long warmMs, long sampleMs, int margin,
             int time, String weather, Integer fov, boolean looping, List<Key> route,
             List<Action> actions, List<Marker> captures, List<String> requires, Map<String, Long> assertions) {
    record Take(Scene scene, long durationMs) {}
    record Key(long atMs, double[] pose, String ease) {}
    record Marker(long atMs, String label) {}
    record Action(long tick, String kind) {}

    long period() { return route.get(route.size() - 1).atMs(); }

    boolean crossing() { return fixture.equals("crossing"); }
    Pose warmPose(long elapsed) { return at(crossing() || fixture.equals("frontier") ? 0 : elapsed); }

    Pose at(long elapsedNs) {
        long periodNs = period() * 1_000_000L;
        long phaseNs = looping ? Math.floorMod(elapsedNs, periodNs) : Math.max(0, Math.min(elapsedNs, periodNs));
        double millis = phaseNs * 1e-6;
        int lower = 0, upper = route.size() - 1;
        while (upper - lower > 1) {
            int middle = (lower + upper) >>> 1;
            if (route.get(middle).atMs() <= millis) lower = middle;
            else upper = middle;
        }
        Key from = route.get(lower), to = route.get(upper);
        double fraction = (millis - from.atMs()) / (to.atMs() - from.atMs());
        double alpha = switch (from.ease()) {
            case "hold" -> fraction >= 1 ? 1 : 0;
            case "smooth" -> fraction * fraction * (3 - 2 * fraction);
            case "linear" -> fraction;
            default -> throw new IllegalStateException("Unknown easing " + from.ease());
        };
        return new Pose(blend(from, to, alpha, 0), blend(from, to, alpha, 1), blend(from, to, alpha, 2),
                (float) blend(from, to, alpha, 3), (float) blend(from, to, alpha, 4));
    }

    private static double blend(Key from, Key to, double fraction, int index) {
        return from.pose()[index] + fraction * (to.pose()[index] - from.pose()[index]);
    }
}
