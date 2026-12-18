# Auram's Vulkan and OpenGL renderer

**Proposal, December 17, 2026.** Auram still renders with OpenGL. No Vulkan backend, backend selector or shared GPU resources ship with this proposal. The [probe record](AURAM_RENDERER_PROBES.md) lists what ran on hardware, the mod inventory and the limits of those tests.

## What we want to own

Build one renderer for **Auram on Minecraft 1.20.1 and Forge 47.4.10**, with two complete ways to render a frame. Keep OpenGL working throughout development. Add Vulkan without requiring a Minecraft upgrade, waiting for upstream mod ports or targeting other packs. `AuramVK` is a working name for the project.

Auram owns the frame from the loading screen through presentation. We can patch or replace the rendering parts of bundled mods, including their shaders. We do not need a general OpenGL emulator or support for arbitrary third-party shader packs. We do need the same Auram scenes, settings and effects on every supported GPU. Disabling Voxy, losing portal shadows or turning off frame generation to make Vulkan run does not count as a port.

Treat this as many months of renderer and integration work, followed by ongoing maintenance. The biggest unknown is how much code relies on *when* another mod draws or changes state. A single hook into an Embeddium upload or an Oculus shadow pass can matter more than hundreds of GL calls.

## Why keep both APIs?

OpenGL already supports compute shaders, storage buffers and indirect draws on the tested M4 Max with GLA. In the [GL 4.6 FloodFill experiment](AURAMBLISS_GL46_BENCHMARK.md#floodfill-propagation), switching from raster to compute reduced sparse 256³ frame p95 from 18.72 to 14.15 ms and dense 256³ from 21.02 to 18.03 ms. Those figures are medians of three 300-frame windows per path and scene. Smaller volumes varied. We can improve lighting without changing APIs.

Vulkan gives us direct control over resource lifetime, upload scheduling, batching, parallel command recording and presentation. Those are reasons to **measure** it. Changing APIs does not make the same fog shader cheaper. In a [rainy Overworld trace](AURAMBLISS_M4_FRAME_PACING.md#what-remains-on-the-installed-build), 239 walking frames had medians of 34.41 ms between frames, 22.76 ms of render-thread CPU and 29.96 ms of GPU activity. The spans overlap. Even eliminating CPU submission cost would leave substantial GPU work. Both studies used older pack builds. Neither compared GL with Vulkan.

Mojang's [Java Edition 26.2 release notes](https://www.minecraft.net/en-us/article/minecraft-java-edition-26-2) describe a choice of renderer at restart. That backend does not backport the 1.20.1 mod hooks. The [Forge 1.20.1 VulkanMod fork](https://github.com/UncleNoor/vulkanMod-forgifyed/blob/8ef34ccc47731c0813e55ed3d450d23deb0676bd/README.md#installation) lists Oculus and Embeddium as incompatible. Study its bootstrap if useful, but review the exact code and license before reusing anything. Neither option delivers the pack's rendering behavior as installed.

## What hybrid means

**One backend owns the frame and the window by default.** Select it at launch. Both backends consume the same scene data and pass descriptions. During development, Vulkan can replay one captured pass offscreen while the full client keeps running on GL. As more passes work, replay whole views and then whole frames. This lets us migrate one subsystem at a time without passing live GL textures through Vulkan on every machine.

For example, Voxy supplies visible sections and geometry. The renderer generates draw commands, draws the sections, then exposes distant depth to AuramBliss. On GL those steps can stay entirely on GL. On Vulkan they can stay entirely on Vulkan. The lighting pass needs to know what the depth values mean, not which driver allocated the texture.

**Same-frame mixing is optional.** A GL client could run a Vulkan compute job if the result can reach its consumer cheaply. Start with independent work that can arrive a frame later. A Voxy command buffer needed by the very next draw or an AuramFlow image needed for the next swap is a poor first experiment.

- For a shared buffer or image, match the physical GPU, external handle types, format, usage and allocation rules on both APIs. Prove an actual export, import, write and read in both directions. Use [external memory and semaphores](https://docs.vulkan.org/guide/latest/extensions/external.html) for storage and ordering. Specify who signals, waits, transfers ownership and retires each slot, including during reload and resize.
- Compare the whole producer-to-consumer interval with each single-API path. Include waits, copies, memory pressure and any extra frame of latency. Zero-copy still requires synchronization. Keep the single-API path if sharing is slower or unavailable. Reserve CPU readback for diagnostics or genuinely low-rate data, not per-frame color, depth or motion transfers.
- The tested GLA build lacked the standard GL sharing extensions. Both GLA and MoltenVK using Metal does not make their allocations interchangeable. A private GLA/Metal bridge is a separate research question, never a requirement for Apple support.

## Keep the same picture on every GPU

Start with the working GL path as the default. A future automatic choice can prefer Vulkan on one driver and GL on another. Keep a forced choice for comparisons and recovery. Record the adapter, driver, effective backend, selected variants and any failure. If Vulkan initialization fails, retry with a clean GL startup. After device loss, rebuild from CPU-side data or restart. Never switch a live frame or reuse another device's history.

| Test hardware | Paths to compare | What to watch |
| --- | --- | --- |
| Apple Silicon on macOS | GLA over Metal vs. Vulkan through [MoltenVK](https://github.com/KhronosGroup/MoltenVK) | Shared memory pressure, missing geometry shaders, tile traffic and presentation cadence |
| NVIDIA on Windows and Linux | Driver GL vs. Vulkan | CPU submission, shader compilation, indirect draws and display pacing. CUDA is a separate compute API, not a rendering requirement. |
| AMD on Windows and Linux | Driver GL vs. Vulkan | Discrete and integrated memory, synchronization, subgroup and workgroup choices |
| Intel on Windows and Linux | Driver GL vs. Vulkan | Integrated and discrete GPUs, memory budgets, texture and storage limits |

Test real devices in each supported class, including laptops with two adapters. Use the same adapter for each comparison. Choose shader variants by the operations and limits a device supports, then time them. For example, use compute or instanced vertex expansion where a geometry stage is unavailable, and batch draws when an indirect feature is missing. A faster vendor path must produce the same result as the portable path. A Mac win cannot offset a regression on NVIDIA, AMD or Intel.

The support floor and acceptable timing variance are open until we have repeat runs on those devices. Keep an unmeasured driver on its known working path. If neither path can produce a required effect, record that gap rather than silently reducing quality or claiming support.

## Where the port work lives

The [bytecode audit](AURAM_RENDERER_PROBES.md#mod-audit) found 5,344 direct GL call sites across 49 of 610 top-level jars. Nine components account for 4,574 sites. Including Minecraft's two rendering wrappers brings the union to 233 jars. Start at those shared entry points. Do not assume the other 377 jars are compatible or that all 233 need forks.

| Owner | Contract both backends must preserve |
| --- | --- |
| Minecraft, Forge and early loading | Window and context setup, loading overlays, resource reloads, texture atlases, render types, buffers, GUI, entities and particles. Route `RenderSystem` and `GlStateManager` through Auram. Patch direct LWJGL calls at their owners. |
| Auram renderer | Extract immutable per-view data with frame and view IDs, transforms, jitter, materials and visible geometry. Each pass declares reads, writes, formats, depth convention, blending and history. Each backend owns its handles, uploads, barriers, pipeline cache and retirement after the last GPU use. |
| Embeddium, Create and Flywheel | Keep chunk builds, culling, uploads, instancing and moving contraptions. Submit near terrain, cutouts, translucency and shadow casters in the order the shader pipeline expects. |
| Oculus, AuramBliss and the shader companion | Preserve includes, options, generated variants, uniforms, sampler bindings, draw buffers and pass order. Compile GL GLSL and Vulkan SPIR-V from shared inputs with explicit layouts. Check clip depth, Y direction, winding, color space and precision before comparing images. |
| Neo-Voxy | Preserve section visibility, indirect command generation, sorting, [terrain and water depth](../minecraft/shaderpacks/AuramBliss/shaders/dimensions/voxy.json), light occupancy and [shared sunlight shadows](AURAMBLISS.md#voxy-and-embeddium-sunlight-shadows). Test near/far seams while moving. |
| OpticsPortals, ships and AuramCore | Isolate depth, transforms, light propagation volumes and temporal history by view and portal path. Keep [packed depth](AURAMBLISS.md#depth-packing-and-optics-portals) semantics across recursive views, mirrors, moving ships and dimension changes. |
| Living Horizon, Veil and remaining mod hooks | Trace active custom draws, offscreen targets and state changes. Port the active paths, including nested libraries, overlays and debug views. Keep a narrow adapter for repeated legacy operations. Never acknowledge an unsupported draw as successful. |
| AuramFlow | Preserve [TAA output](../minecraft/shaderpacks/AuramBliss/shaders/dimensions/composite5.fsh) and the [motion and surface encoding](../minecraft/shaderpacks/AuramBliss/shaders/lib/auram_flow.glsl) for depth, hands, particles, transparency, distant terrain and portal ownership. Port the presenter thread, snapshot lifetime, synthesis, HUD composition and real/generated/held cadence. One presenter owns the final swap. |

For each new mod or version, repeat the audit, check render mixins and exercise its visible behavior on both paths. Patch the mod as part of the 1.20.1 backport if it bypasses the shared renderer. A gameplay-only mod needs no graphics rewrite just because the pack has a Vulkan backend.

## Where to resume

1. **Capture the GL reference first.** Pin a pack revision, save, route, camera, settings, time, weather and cache state. Record pass inputs, color, near and distant depth, motion, portal IDs and presentation events. Keep the shipping GL renderer available for comparison while moving its calls behind the shared interface.
2. **Draw one real Voxy section offscreen.** Reproduce the [verified compute outputs](AURAM_RENDERER_PROBES.md#voxy-readbacks), then replace the synthetic input with a captured section. Feed the generated commands directly to a Vulkan indexed draw. Compare color and depth with GL on Apple and a non-Apple GPU. This tests the missing link between a correct command buffer and a correct picture without requiring interop.
3. **Bring up the client.** Add device and window creation, resource allocation, shader compilation, pass scheduling and presentation. Exercise startup through world entry, reload, resize, exit and rejoin. Move near terrain and Flywheel onto this path.
4. **Join the world passes.** Restore the Oculus/AuramBliss pipeline, Voxy, FloodFill, shadows, water, weather and Vapor. Add portal recursion, moving ships and the remaining mod draws. Compare intermediate buffers before diagnosing differences in final color.
5. **Port frame generation and validate the full pack.** Start with paired real frames, then compare generated frames, UI, pacing and history resets. Only change the default for hardware where the complete candidate matches the GL reference and performs well. Leave both paths maintained.

Use [AuramBench](../tools/aurambench/README.md) to replay the same manifest and snapshot. Run `reference`, `overworld.lod` and `endurance` with `flow-off` and `flow-on`. Include cold starts and warmed runs in alternating order. The isolated benchmark omits some mods, so also launch the exact shipping pack. Extend the [AuramBliss QA fixtures](../tools/aurambliss-qa/README.md) for matched readbacks. Check integer IDs and command words exactly. Establish tolerances for depth and color from repeat GL captures and inspect moving sequences for flicker, ghosting and newly exposed pixels.

For each GPU and scene, compare real-frame p50/p95/p99 in ms, CPU submission, GPU pass time, waits, shader stutter and peak memory against **that device's** GL baseline. Count generated, held, dropped and late frames separately. Check source age and missed display slots. Hidden runs cannot establish physical scanout or input latency. Verify those on a display and keep diagnostic readbacks out of timing runs. Do not promote a path on average FPS alone.
