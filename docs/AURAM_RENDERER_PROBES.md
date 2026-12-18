# Auram renderer feasibility probes

December 17, 2026. Evidence for the [Vulkan and OpenGL proposal](AURAM_RENDERER.md). The original checkout was [`ad8a3d94`](https://github.com/AuramMods/Auram/tree/ad8a3d940ef9b20f87c7413196be7cbb720c8cf1). A repeat at `842d804d` produced the same results. Both revisions have the same mod and shader trees. The [pack manifest](../mmc-pack.json) specifies Minecraft 1.20.1, Forge 47.4.10 and LWJGL 3.3.1.

The probes ran outside Minecraft on one Apple M4 Max. **Only the Voxy compute tests checked GPU output.** No Vulkan gameplay, complete shader pack, GL/Vulkan resource exchange, frame interpolation, swapchain, Windows or Linux run, or comparative FPS measurement took place. The GPU notes below are a reconstruction recipe for the standalone tests, not a shipped runner.

## Mod audit

The original Java ASM scan visited method invocation instructions in all 610 top-level `minecraft/mods/*.jar` files and their nested jars. It skipped classes under `org/lwjgl/` and reported zero parse errors. A nested library contributes to its parent jar for coverage and has its own row for direct calls.

| Invocation owner | Top-level jars | Union through this row |
| --- | ---: | ---: |
| `org/lwjgl/opengl/*`, method name starts with `gl` or `ngl` | 49 | 49 |
| `com/mojang/blaze3d/systems/RenderSystem` | 226 | 232 |
| `com/mojang/blaze3d/platform/GlStateManager` | 38 | 233 |

There were 5,344 direct calls in 52 jar locations. The nine largest locations contributed 4,574, or 85.6%. OpticsPortals and Neo-Voxy alone contributed 2,434. Embeddium had 54. These are static call sites, not calls per frame, time spent or a count of required patches. The scan includes dormant paths and bundled libraries. It cannot identify every mixin, reflective call, native call or assumption about framebuffer contents. It also excludes the Minecraft and Forge libraries outside `minecraft/mods`.

<details>
<summary>All 52 locations with direct GL calls, by descending count</summary>

`!` separates a top-level jar from an embedded jar. Methods count distinct GL method names at that location, not overload signatures.

```text
1295 calls in 31 classes, 115 methods: OpticsPortals-0.1.20.jar
1139 calls in 65 classes, 156 methods: neo-voxy-0.4.84-beta.1.jar
455 calls in 11 classes, 112 methods: livinghorizon-0.20.0-mc1.20.1-forge.jar
386 calls in 21 classes, 68 methods: AuramCore-1.0.425.jar
344 calls in 16 classes, 84 methods: auramphoton-compat-0.1.0-dh333.jar
327 calls in 39 classes, 102 methods: Veil-forge-1.20.1-1.0.0.296-slim.jar
257 calls in 10 classes, 61 methods: AuramFlow-1.0.4.jar
195 calls in 29 classes, 95 methods: create-1.20.1-6.0.8.jar!META-INF/jarjar/flywheel-forge-1.20.1-1.0.5.jar
176 calls in 27 classes, 103 methods: oculus-mc1.20.1-1.8.0.jar
106 calls in 2 classes, 45 methods: sable-forge-1.20.1-2.0.5-port.1-auram.2.jar!META-INF/jarjar/imgui-java-lwjgl3-1.86.11.jar
95 calls in 10 classes, 35 methods: psychedelicraft-1.20.1-port.7.jar
67 calls in 16 classes, 37 methods: Resourcify (1.20.1-forge)-1.7.5.jar
61 calls in 9 classes, 52 methods: CodeChickenLib-1.20.1-4.4.0.516-universal.jar
54 calls in 21 classes, 46 methods: embeddium-0.3.31+mc1.20.1.jar
37 calls in 5 classes, 14 methods: mc2_interactivefoliage-2.3.0-forge+1.20.1.jar
31 calls in 6 classes, 5 methods: Pehkui-3.7.12+1.20.1-forge.jar
31 calls in 3 classes, 5 methods: fancydyes-2.2.1.jar
27 calls in 3 classes, 19 methods: ImmersiveEngineering-1.20.1-10.2.0-183.jar
22 calls in 1 classes, 10 methods: AuramLaunchEarly-1.0.227.jar
22 calls in 6 classes, 8 methods: SimpleCustomEarlyLoading-2.0-forge.jar
22 calls in 3 classes, 13 methods: blur-forge-3.1.1.jar!META-INF/jars/satin-forge-1.20.1+1.15.0-SNAPSHOT.jar
22 calls in 4 classes, 7 methods: compactmachines-forge-6.0.3.jar!META-INF/jarjar/rendering-0.1.9.jar
20 calls in 1 classes, 11 methods: astralsorcery-2.0.12+forge.1.20.1.jar
17 calls in 1 classes, 13 methods: bloodmagic-1.20.1-3.3.5-47.jar
17 calls in 1 classes, 10 methods: lodestone-1.20.1-1.6.4.1.jar
17 calls in 1 classes, 7 methods: mcjtylib-1.20-8.0.7.jar
15 calls in 2 classes, 11 methods: sable-forge-1.20.1-2.0.5-port.1-auram.2.jar
11 calls in 4 classes, 8 methods: oculus-flywheel-compat-Forge-2.0.3.jar
8 calls in 2 classes, 6 methods: cofh_core-1.20.1-11.0.2.56.jar
6 calls in 2 classes, 2 methods: CyclopsCore-1.20.1-1.21.3.jar
6 calls in 1 classes, 6 methods: ForgeEndertech-1.20.1-11.1.10.0-build.2048.jar
6 calls in 2 classes, 4 methods: guideme-20.1.14.jar
6 calls in 2 classes, 4 methods: moonlight-1.20-2.16.22-forge.jar
5 calls in 4 classes, 2 methods: IntegratedTerminals-1.20.1-1.6.17.jar
4 calls in 1 classes, 2 methods: create-1.20.1-6.0.8.jar!META-INF/jarjar/Ponder-Forge-1.20.1-1.0.91.jar
4 calls in 2 classes, 3 methods: entityculling-forge-1.12.3-mc1.20.1.jar!META-INF/jars/TRender-1.0.18-1.20.1-forge-SNAPSHOT.jar
4 calls in 2 classes, 3 methods: skinlayers3d-forge-1.10.1-mc1.20.1.jar!META-INF/jars/TRender-1.0.10-1.20.1-forge-SNAPSHOT.jar
3 calls in 1 classes, 3 methods: BrandonsCore-1.20.1-3.2.1.302-universal.jar
3 calls in 2 classes, 3 methods: ftb-library-forge-2001.2.12.jar
3 calls in 1 classes, 3 methods: malum-1.20.1-1.6.7.jar
2 calls in 1 classes, 2 methods: Botania-1.20.1-450-FORGE.jar
2 calls in 1 classes, 1 methods: Cucumber-1.20.1-7.0.16.jar
2 calls in 1 classes, 2 methods: LibX-1.20.1-5.0.12.jar
2 calls in 1 classes, 1 methods: Sounds-2.2.1+1.20.1+forge.jar
2 calls in 1 classes, 1 methods: bossesrise-1.20.1-forge-1.0.9.2b.jar
2 calls in 1 classes, 1 methods: create-aeronautics-forge-1.20.1-1.3.9.jar!META-INF/jarjar/dev.eriksonn.aeronautics.aeronautics-forge-1.20.1-1.3.9.jar
1 calls in 1 classes, 1 methods: CustomMachinery-forge-1.20.1-0.10.7.jar
1 calls in 1 classes, 1 methods: Psi-1.20.1-102.jar
1 calls in 1 classes, 1 methods: create-aeronautics-forge-1.20.1-1.3.9.jar!META-INF/jarjar/dev.simulated_team.simulated.simulated-forge-1.20.1-1.3.9.jar
1 calls in 1 classes, 1 methods: createbigcannons-5.10.2+mc.1.20.1-forge.jar
1 calls in 1 classes, 1 methods: refinedstorage-1.12.4.jar
1 calls in 1 classes, 1 methods: supplementaries-1.20-3.1.42-forge.jar
```

</details>

<details>
<summary>Repeat the inventory from the pack root with JDK 25</summary>

This read-only equivalent uses the JDK class-file API instead of the original internal ASM visitor. The JDK version is for this diagnostic only. It prints the jar counts in table order, followed by the direct-call count and location for each row. Use the same pack revision for an exact comparison.

```sh
jshell - <<'JAVA'
import java.lang.classfile.*;
import java.lang.classfile.instruction.InvokeInstruction;
import java.util.zip.*;

class Audit {
    Set<String> direct = new HashSet<>(), render = new HashSet<>(), state = new HashSet<>();
    Map<String, Integer> calls = new TreeMap<>();
    void scan(String root, String location, InputStream input) throws IOException {
        try (var zip = new ZipInputStream(input)) {
            for (var entry = zip.getNextEntry(); entry != null; entry = zip.getNextEntry()) {
                String path = entry.getName();
                if (path.endsWith(".jar")) {
                    scan(root, location + "!" + path, new ByteArrayInputStream(zip.readAllBytes()));
                }
                if (!path.endsWith(".class")) continue;
                var model = ClassFile.of().parse(zip.readAllBytes());
                if (model.thisClass().asInternalName().startsWith("org/lwjgl/")) continue;
                for (var method : model.methods()) {
                    if (method.code().isEmpty()) continue;
                    for (var element : method.code().get()) {
                        if (!(element instanceof InvokeInstruction call)) continue;
                        String owner = call.owner().asInternalName(), name = call.name().stringValue();
                        if (owner.startsWith("org/lwjgl/opengl/") && (name.startsWith("gl") || name.startsWith("ngl"))) {
                            direct.add(root);
                            calls.merge(location, 1, Integer::sum);
                        }
                        if (owner.equals("com/mojang/blaze3d/systems/RenderSystem")) render.add(root);
                        if (owner.equals("com/mojang/blaze3d/platform/GlStateManager")) state.add(root);
                    }
                }
            }
        }
    }
}
var audit = new Audit();
try (var files = Files.list(Path.of("minecraft/mods"))) {
    var jars = files.filter(path -> path.toString().endsWith(".jar")).sorted().toList();
    for (var path : jars) {
        String name = path.getFileName().toString();
        audit.scan(name, name, Files.newInputStream(path));
    }
    System.out.println(jars.size() + " jars");
    var union = new HashSet<String>();
    for (var group : List.of(audit.direct, audit.render, audit.state)) {
        union.addAll(group);
        System.out.println(group.size() + " cumulative " + union.size());
    }
    audit.calls.entrySet().stream().sorted(Map.Entry.<String,Integer>comparingByValue().reversed())
        .forEach(row -> System.out.println(row.getValue() + " " + row.getKey()));
}
JAVA
```

</details>

## Live device queries

On macOS 27.2.1 the GL test loaded `gla-1.0.1.jar` with `GlaLoader.load()` and made a hidden, unfocused 32×32 GLFW core context current. GLFW requested 4.1. The context reported **OpenGL 4.6.0 Metal 91.7 through GLA**, 174 extensions and GL error 0. This does not describe Apple's stock OpenGL implementation.

| Query | Result on this device |
| --- | --- |
| `GL_ARB_compute_shader`, `GL_ARB_shader_storage_buffer_object`, `GL_ARB_multi_draw_indirect`, `GL_ARB_buffer_storage` | Advertised. `glDispatchCompute` and `glMultiDrawElementsIndirect` resolved. |
| `GL_EXT_memory_object`, `GL_EXT_semaphore`, `GL_NV_draw_vulkan_image` | Not advertised. `glCreateMemoryObjectsEXT`, `glGenSemaphoresEXT` and `glWaitSemaphoreEXT` did not resolve. |
| Vulkan 1.1 instance through MoltenVK 1.4.2, `vkGetPhysicalDeviceFeatures` | `multiDrawIndirect`, `drawIndirectFirstInstance` and `shaderInt64` true. `geometryShader` false. |

The usual GL external-memory and semaphore route was unavailable on this configuration. Nothing here rules out a different driver or a custom Metal bridge. The Vulkan feature query reports available features, not proof that every corresponding draw ran.

## Shader and pipeline tests

The probe expanded includes or imports, assigned descriptor bindings and moved ordinary standalone uniforms into `std140` blocks. It built 12 modules with glslang 16.6.0 and validated the SPIR-V with SPIRV-Tools 2026.4. For each transformed stage the commands were:

```sh
glslang -V --target-env vulkan1.1 --auto-map-locations "$stage" -o "$stage.spv"
spirv-val --target-env vulkan1.1 "$stage.spv"
```

The standalone C++ probe linked MoltenVK directly and used one graphics/compute queue. SPIR-V validation checks the modules. Creating a pipeline checks whether the driver accepts the supplied stages and layouts. Neither verifies a pixel, a light value or the live mod's resource bindings.

| Source and preparation | Observed result | Still untested |
| --- | --- | --- |
| `AuramFlow-1.0.4.jar`, `assets/auramflow/shaders/`. Change GLSL 150 core to 450 and `gl_VertexID` to `gl_VertexIndex`. Use fragment block 0 and samplers starting at 1, vertex block 10 and samplers starting at 11. | Five graphics pipelines created against a single `R16G16B16A16_SFLOAT` target. `screen.vert` paired with `hands`, `consensus`, `scene` and `match` fragments. `warp.vert` paired with `warp.frag`. | No draw, history, generated image, HUD, timing or presentation. The [pack setting](../minecraft/config/auramflow.json) was enabled, `QUALITY`, `INTERPOLATE`. |
| AuramBliss [world](../minecraft/shaderpacks/AuramBliss/shaders/dimensions/compat/lpv_transport.csh), [portal](../minecraft/shaderpacks/AuramBliss/shaders/dimensions/compat/optics_lpv_transport.csh) and [ship](../minecraft/shaderpacks/AuramBliss/shaders/dimensions/compat/auram_ship_lpv_transport.csh) light propagation. Use storage image 0, parameter block 1 and samplers starting at 2. | Three compute pipelines created for the selected Mac variants. | No dispatch or volume comparison. Other presets, dimensions and Oculus transformations were not covered. |
| `neo-voxy-0.4.84-beta.1.jar`, `assets/voxy/shaders/`. Resolve `#import <voxy:...>` recursively for `util/prefixsum/simple.comp` and `lod/gl46/cmdgen.comp`. | Both modules compiled. Prefix, regular command and shadow command dispatches matched the checks below. | No actual indexed draw, world geometry, culling sequence, sorting result or visible shadows. |

For the three AuramBliss stages, prepend `#version 450`, define `MC_OS_MAC`, `IS_IRIS`, `AURAM_BLISS_LPV_BACKEND`, `LPV_ENABLED`, `VOXY`, `VOXY_LPV_OCCUPANCY`, `AURAM_OPTICS_PORTALS` and `AURAM_SHIP_LPV_SIDE 48`, then preprocess with `glslang -E --stdin -S comp` before remapping uniforms. These edits tested specific inputs, not a general GLSL translator.

## Voxy readbacks

Each test dispatched one workgroup with `vkCmdDispatch(1, 1, 1)`. The probe used zeroed, host-visible coherent memory, 8,192 bytes per binding, a compute-write to host-read barrier and a queue idle wait before reading. The wait was for verification, not a proposed frame loop.

**Prefix sum.** Set `IO_BUFFER` to 0. Fill the first 1,024 unsigned 32-bit words of storage binding 0 with `index % 17`. Each output must equal the sum of all preceding inputs, excluding the current input. All 1,024 matched the CPU result.

**Draw commands.** Compile the same command generator for both cases with `TRANSLUCENT_DISTANCE_BUFFER_BINDING=7`, `TRANSLUCENT_WRITE_BASE=1024`, `TEMPORAL_OFFSET=500000` and `SHARED_INDEX_QUAD_CAPACITY=16380`. Binding 0 is a uniform buffer. Bindings 1 through 7 are storage buffers. Set these zero-based 32-bit words in fresh buffers for each run:

| Binding | Word index and input value |
| --- | --- |
| 0, view | `[19] = 12`, `[25] = 0` for normal or `1` for shadow |
| 3, section metadata | `[3] = 7`, `[4] = (3 << 16) \| 2`, `[5] = 4` |
| 4, visibility | `[0] = 0x8000000c` |
| 5, section lookup | `[0] = 1` |

The observed counts at binding 2, words 3 through 5, and the first opaque commands at binding 1 matched these expectations. Each tuple is `indexCount, instanceCount, firstIndex, vertexOffset, firstInstance`.

| Pass | Opaque, translucent, temporal opaque | Opaque command words |
| --- | --- | --- |
| Normal | `2, 1, 0` | `18, 1, 0, 36, 0` and `24, 1, 0, 48, 0` |
| Shadow | `1, 0, 0` | `42, 1, 0, 36, 0` |

The normal case verified the translucent **count**, not the sorted translucent payload. The next useful test is to generate commands for a real section, draw it and compare GL and Vulkan color and depth captures.
