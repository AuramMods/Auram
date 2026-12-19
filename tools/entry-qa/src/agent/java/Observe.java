import java.lang.instrument.ClassFileTransformer;
import java.lang.instrument.Instrumentation;
import java.security.ProtectionDomain;
import java.util.Set;
import jdk.internal.org.objectweb.asm.*;

public final class Observe implements ClassFileTransformer, Opcodes {
    private static final String LAUNCH = "art/arcane/auram/client/launch/";
    private static final String FLOW = "art/arcane/auramflow/display/";
    private static final Set<String> TARGETS = Set.of(LAUNCH + "LaunchSplashBar", LAUNCH + "LoadingFrame",
            LAUNCH + "ProgressSampler", LAUNCH + "ClientLoadingProgress$Attempt", FLOW + "Output", FLOW + "Display");

    public static void premain(String options, Instrumentation instrumentation) {
        instrumentation.addTransformer(new Observe());
    }

    @Override public byte[] transform(ClassLoader loader, String name, Class<?> type,
                                      ProtectionDomain domain, byte[] bytes) {
        if (name == null || !TARGETS.contains(name)) return null;
        ClassReader reader = new ClassReader(bytes);
        ClassWriter writer = new ClassWriter(reader, ClassWriter.COMPUTE_MAXS);
        reader.accept(new ClassVisitor(ASM8, writer) {
            @Override public MethodVisitor visitMethod(int access, String method, String desc,
                                                       String signature, String[] exceptions) {
                return new MethodVisitor(ASM8, super.visitMethod(access, method, desc, signature, exceptions)) {
                    private void probe(String hook, String descriptor) {
                        super.visitMethodInsn(INVOKESTATIC, "entry/EntryProbe", hook, descriptor, false);
                    }

                    @Override public void visitCode() {
                        super.visitCode();
                        if (name.endsWith("/LoadingFrame") && method.equals("present")) {
                            probe("heartbeat", "()V");
                        } else if (name.endsWith("/LaunchSplashBar") && method.equals("draw") && desc.endsWith("F)V")) {
                            super.visitVarInsn(FLOAD, 5);
                            probe("bar", "(F)V");
                        } else if (name.endsWith("/Output") && method.equals("present")) {
                            super.visitVarInsn(ALOAD, 2);
                            super.visitVarInsn(LLOAD, 3);
                            probe("beforeSwap", "(Ljava/lang/Object;J)V");
                        } else if (name.endsWith("$Attempt") && method.equals("<init>")) {
                            super.visitVarInsn(ALOAD, 2);
                            probe("sampler", "(Ljava/lang/Object;)V");
                        } else if (name.endsWith("$Attempt") && method.equals("mark")) {
                            super.visitVarInsn(ALOAD, 1);
                            probe("phase", "(Ljava/lang/Object;)V");
                        }
                    }

                    @Override public void visitFieldInsn(int opcode, String owner, String field, String descriptor) {
                        super.visitFieldInsn(opcode, owner, field, descriptor);
                        if (opcode != PUTFIELD) return;
                        if (method.equals("submit") && field.equals("sequence")) {
                            super.visitVarInsn(ALOAD, 0);
                            super.visitFieldInsn(GETFIELD, owner, field, descriptor);
                            probe("submit", "(J)V");
                        } else if (method.equals("update") && field.equals("displayed")) {
                            super.visitVarInsn(ALOAD, 0);
                            super.visitInsn(DUP);
                            super.visitFieldInsn(GETFIELD, owner, field, descriptor);
                            probe("published", "(Ljava/lang/Object;F)V");
                        }
                    }

                    @Override public void visitMethodInsn(int opcode, String owner, String target, String descriptor, boolean itf) {
                        boolean direct = name.endsWith("/LoadingFrame") && target.equals("glfwSwapBuffers");
                        if (direct) {
                            super.visitVarInsn(FLOAD, 2);
                            probe("direct", "(F)V");
                        }
                        super.visitMethodInsn(opcode, owner, target, descriptor, itf);
                        if (direct) probe("directDone", "()V");
                    }

                    @Override public void visitInsn(int opcode) {
                        if (name.endsWith("/LoadingFrame") && method.equals("present") && opcode == IRETURN) {
                            super.visitInsn(DUP);
                            probe("cost", "(Z)V");
                        }
                        if (name.endsWith("/Output") && method.equals("present") && opcode == IRETURN) {
                            super.visitInsn(DUP);
                            probe("swapped", "(Z)V");
                        }
                        super.visitInsn(opcode);
                    }
                };
            }
        }, 0);
        return writer.toByteArray();
    }
}
