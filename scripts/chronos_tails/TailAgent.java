package tails;

import com.sun.management.ThreadMXBean;
import java.lang.instrument.ClassFileTransformer;
import java.lang.instrument.Instrumentation;
import java.lang.management.ManagementFactory;
import java.nio.file.Files;
import java.nio.file.Path;
import java.security.ProtectionDomain;
import java.util.Map;
import jdk.internal.org.objectweb.asm.ClassReader;
import jdk.internal.org.objectweb.asm.ClassVisitor;
import jdk.internal.org.objectweb.asm.ClassWriter;
import jdk.internal.org.objectweb.asm.MethodVisitor;
import static jdk.internal.org.objectweb.asm.Opcodes.*;

public final class TailAgent implements ClassFileTransformer {
    private static final String SERVER = "net/minecraft/server/MinecraftServer";
    private static final String ACCESS = "net/minecraft/world/level/storage/LevelStorageSource$LevelStorageAccess";
    private static final String QUEST = "dev/ftb/mods/ftbquests/quest/ServerQuestFile";
    private static final String CLOCK = "tails/TailClock";
    private static final Map<String, Map<String, String>> TARGETS = Map.of(
            SERVER, Map.of("m_5705_", "tick", "m_195514_", "save", "m_129885_", "worlds"),
            "net/minecraft/server/players/PlayerList", Map.of("m_11302_", "players"),
            "net/minecraft/server/level/ServerLevel", Map.of("m_8643_", "level"),
            ACCESS, Map.of("m_78290_", "metadata"),
            QUEST, Map.of("saveNow", "quests"),
            "dev/ftb/mods/ftbquests/quest/BaseQuestFile", Map.of("writeDataFull", "full"),
            "dev/ftb/mods/ftblibrary/snbt/SNBT", Map.of("write", "snbt"),
            "net/minecraftforge/common/ForgeHooks", Map.of("writeAdditionalLevelSaveData", "forge"),
            "net/minecraftforge/registries/RegistryManager", Map.of("takeSnapshot", "snapshot"),
            "net/minecraftforge/registries/ForgeRegistry$Snapshot", Map.of("write", "encode"));

    public static void premain(String options, Instrumentation instrumentation) throws Exception {
        if (!"chronos".equals(System.getProperty("auram.smoke")) || !Path.of(".").toRealPath().equals(Path.of(options))) {
            throw new IllegalArgumentException("Use a disposable Chronos fixture and pass its absolute game directory");
        }
        Files.createDirectory(Path.of("tail-observer"));
        var threads = (ThreadMXBean) ManagementFactory.getThreadMXBean();
        var collectors = ManagementFactory.getGarbageCollectorMXBeans();
        TailClock.install(threads::getCurrentThreadCpuTime, threads::getCurrentThreadAllocatedBytes, () -> {
            long total = 0;
            for (var collector : collectors) total += collector.getCollectionTime();
            return total;
        });
        instrumentation.addTransformer(new TailAgent());
    }

    @Override
    public byte[] transform(ClassLoader loader, String name, Class<?> type, ProtectionDomain domain, byte[] bytes) {
        if (name == null || !TARGETS.containsKey(name)) return null;
        try {
            Files.write(Path.of("tail-observer", name.substring(name.lastIndexOf('/') + 1) + ".class"), bytes);
            var reader = new ClassReader(bytes);
            var writer = new ClassWriter(reader, ClassWriter.COMPUTE_MAXS);
            reader.accept(new ClassVisitor(ASM8, writer) {
                @Override
                public MethodVisitor visitMethod(int flags, String method, String desc, String signature, String[] exceptions) {
                    var delegate = super.visitMethod(flags, method, desc, signature, exceptions);
                    String target = name.equals(ACCESS) && method.endsWith("$fastasyncworldsave$writeAsync")
                            ? "handoff" : TARGETS.get(name).get(method);
                    if (target == null) return delegate;
                    System.out.println("TailObserver: " + name + "." + method + desc + " -> " + target);
                    return new MethodVisitor(ASM8, delegate) {
                        private void boundary(boolean enter) {
                            if (target.equals("tick")) {
                                if (enter) {
                                    super.visitVarInsn(ALOAD, 0);
                                    super.visitVarInsn(ALOAD, 0);
                                    super.visitFieldInsn(GETFIELD, SERVER, "f_129766_", "I");
                                    super.visitMethodInsn(INVOKESTATIC, CLOCK, "start", "(Ljava/lang/Object;I)V", false);
                                } else {
                                    super.visitMethodInsn(INVOKESTATIC, CLOCK, "finish", "()V", false);
                                }
                                return;
                            }
                            super.visitLdcInsn(target);
                            if (target.equals("quests")) {
                                super.visitVarInsn(ALOAD, 0);
                                super.visitFieldInsn(GETFIELD, QUEST, "shouldSave", "Z");
                            } else {
                                super.visitInsn(ICONST_0);
                            }
                            super.visitMethodInsn(INVOKESTATIC, CLOCK, enter ? "enter" : "exit", "(Ljava/lang/String;Z)V", false);
                        }

                        @Override public void visitCode() {
                            super.visitCode();
                            boundary(true);
                        }

                        @Override public void visitInsn(int opcode) {
                            if (opcode >= IRETURN && opcode <= RETURN) boundary(false);
                            super.visitInsn(opcode);
                        }
                    };
                }
            }, 0);
            return writer.toByteArray();
        } catch (Exception failure) {
            failure.printStackTrace();
            return null;
        }
    }
}
