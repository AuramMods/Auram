import jdk.jfr.consumer.*;
import java.nio.file.*;
import java.util.*;
import java.util.regex.*;

/** java ChronosFocus.java <run folder> [rows] [names.tsv] : where each kind of a lab.focus run spends its turns. The names file turns m_1234_ into words. */
public class ChronosFocus {
    record Window(String name, long from, long to, Map<String, Integer>[] mob, Map<String, Integer>[] machine, int[] seen, int[] kinds) {}
    public static void main(String[] args) throws Exception {
        var root = Path.of(args[0]);
        int rows = args.length > 1 ? Integer.parseInt(args[1]) : 22;
        var names = new HashMap<String, String>();
        if (args.length > 2) for (var line : Files.readAllLines(Path.of(args[2]))) { var part = line.split("\t"); if (part.length > 1) names.put(part[0], part[1]); }
        var json = Files.readString(root.resolve("scenes.json"));
        var windows = new ArrayList<Window>();
        var part = Pattern.compile("\"focus\": \\{(.*?)\\}", Pattern.DOTALL).matcher(json);
        if (part.find()) for (var m = Pattern.compile("\"([^\"]+)\": \\[\\s*(\\d+),\\s*(\\d+)").matcher(part.group(1)); m.find();)
            windows.add(new Window(m.group(1), Long.parseLong(m.group(2)), Long.parseLong(m.group(3)), maps(), maps(), new int[2], new int[2]));
        try (var file = new RecordingFile(root.resolve("focus.jfr"))) {
            while (file.hasMoreEvents()) {
                var event = file.readEvent();
                if (!event.getEventType().getName().equals("jdk.ExecutionSample") || event.getStackTrace() == null) continue;
                var thread = event.getThread("sampledThread");
                if (thread == null || !"Server thread".equals(thread.getJavaName())) continue;
                long at = event.getStartTime().toEpochMilli();
                for (var window : windows) if (at >= window.from && at <= window.to) {
                    window.seen[0]++;
                    var frames = event.getStackTrace().getFrames();
                    int top = -1;
                    boolean machine = false;
                    for (int i = 0; i < frames.size(); i++) {
                        var name = name(frames.get(i), names);
                        if (name.matches(".*BoundTickingBlockEntity\\.(tick|m_142224_)")) { top = i; machine = true; break; }
                        if (name.matches(".*ServerLevel\\.(tickNonPassenger|m_8647_)")) { top = i; break; }
                    }
                    if (top < 0) break;
                    window.kinds[machine ? 1 : 0]++;
                    var place = machine ? window.machine : window.mob;
                    window.seen[1]++;
                    var once = new HashSet<String>();
                    for (int i = 0; i < top; i++) once.add(name(frames.get(i), names));
                    for (var name : once) if (!name.matches("[0-9]+\\..*|.*(mixinextras|wrapMethod|WrapOperation).*")) place[0].merge(name, 1, Integer::sum);
                    place[1].merge(name(frames.get(0), names), 1, Integer::sum);
                    break;
                }
            }
        }
        for (var window : windows) {
            System.out.printf("%n== %s  samples %d, in its turns %d%n", window.name, window.seen[0], window.seen[1]);
            boolean block = window.kinds[1] > window.kinds[0];
            System.out.printf("  %d in mobs, %d in machines, showing %s%n", window.kinds[0], window.kinds[1], block ? "machines" : "mobs");
            var maps = block ? window.machine : window.mob;
            print(maps[0], window.kinds[block ? 1 : 0], rows); System.out.println("  leaves:"); print(maps[1], window.kinds[block ? 1 : 0], 6);
        }
    }
    @SuppressWarnings("unchecked") static Map<String, Integer>[] maps() { return new Map[]{new HashMap<>(), new HashMap<>()}; }
    static void print(Map<String, Integer> counts, int all, int rows) {
        counts.entrySet().stream().sorted((a, b) -> b.getValue() - a.getValue()).limit(rows).forEach(row -> System.out.printf("  %5.1f%%  %s%n", 100.0 * row.getValue() / Math.max(1, all), row.getKey()));
    }
    static String name(RecordedFrame frame, Map<String, String> names) {
        var type = frame.getMethod().getType().getName();
        var method = frame.getMethod().getName();
        method = names.getOrDefault(method, method);
        var folders = type.split("\\.");
        return (folders.length > 3 ? folders[0].equals("net") && folders[1].equals("minecraft") ? "" : String.join(".", Arrays.copyOf(folders, Math.min(3, folders.length - 1))) + ".." : "") + folders[folders.length - 1] + "." + method;
    }
}
