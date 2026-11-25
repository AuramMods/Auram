import java.nio.file.Path;
import java.util.stream.Collectors;
import jdk.jfr.consumer.RecordingFile;

/** Read execution samples without expanding unrelated JFR metadata to JSON. */
public class CpuSamples {
    public static void main(String[] args) throws Exception {
        try (var recording = new RecordingFile(Path.of(args[0]))) {
            while (recording.hasMoreEvents()) {
                var event = recording.readEvent();
                if (!event.getEventType().getName().equals("jdk.ExecutionSample")) continue;
                var thread = event.getThread("sampledThread");
                if (thread == null || (!"Render thread".equals(thread.getJavaName()) && thread.getJavaThreadId() != 1)) {
                    continue;
                }
                var trace = event.getStackTrace();
                if (trace == null || trace.getFrames().isEmpty()) continue;
                String frames = trace.getFrames().stream().map(frame -> {
                    var method = frame.getMethod();
                    return method.getType().getName() + "." + method.getName();
                }).collect(Collectors.joining("\t"));
                System.out.println(event.getStartTime() + "\t" + frames);
            }
        }
    }
}
