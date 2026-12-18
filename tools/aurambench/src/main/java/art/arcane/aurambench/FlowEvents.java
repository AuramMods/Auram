package art.arcane.aurambench;

import art.arcane.auramflow.FrameMeter;

public final class FlowEvents {
    private static Bench bench;
    private static Window window;
    private static Window.Trace trace;

    static synchronized void open(Bench run, Window schedule) {
        bench = run;
        window = schedule;
        trace = new Window.Trace(run.file(run.local("flow.csv")), "time_ns,type,id,submitted_ns,render_ns,phase_ppm,target_hz,refresh_hz,gpu_ns");
    }

    public static synchronized void presented(long now, FrameMeter.Kind kind, long id, long submitted, long camera, float phase, int target, int refresh) {
        if (trace == null || !window.contains(bench.align(now))) return;
        int code = switch (kind) { case REAL -> 0; case GENERATED -> 1; case REPEAT -> 2; };
        trace.row(bench.align(now), code, id, bench.align(submitted), bench.align(camera), Math.round(phase * 1_000_000), target, refresh, 0);
    }

    public static synchronized void event(int code, long gpuNs) {
        if (trace == null) return;
        long time = bench.now();
        if (window.contains(time)) trace.row(time, code, 0, 0, 0, 0, 0, 0, gpuNs);
    }

    static long close() {
        Window.Trace previous;
        synchronized (FlowEvents.class) {
            previous = trace;
            trace = null;
        }
        return previous == null ? 0 : previous.finish();
    }
}
