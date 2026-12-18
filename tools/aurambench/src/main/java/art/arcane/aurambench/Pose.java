package art.arcane.aurambench;

record Pose(double posX, double posY, double posZ, float yaw, float pitch) {
    static Pose flyby(long elapsed) {
        double angle = (elapsed % 24_000_000_000L) * 1e-9 * Math.PI / 12;
        return new Pose(0.5 + 48 * (Math.cos(angle) - 1), 172, 0.5 + 48 * Math.sin(angle),
                (float) Math.toDegrees(angle), 24);
    }
}
