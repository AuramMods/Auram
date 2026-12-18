package art.arcane.aurambench;

import java.lang.reflect.Method;

public final class PortalDraws {
    private static Method path, depth;
    static long views, nested, geometry;

    public static void record(Object view, int amount) {
        try {
            if (path == null) {
                path = view.getClass().getDeclaredMethod("path");
                path.setAccessible(true);
                depth = path.getReturnType().getDeclaredMethod("depth");
                depth.setAccessible(true);
            }
            Object route = path.invoke(view);
            views++;
            if (amount > 0) geometry++;
            if (route != null && (int) depth.invoke(route) > 1) nested++;
        } catch (ReflectiveOperationException failure) {
            throw new IllegalStateException("Cannot inspect Optics draw depth", failure);
        }
    }
}
