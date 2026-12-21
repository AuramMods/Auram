# Project Red in Auram

## Installed release

Auram ships the seven Project Red modules from the August 9, 2025 release of 4.21.0 for Minecraft 1.20.1. Each installed archive's SHA-256 matches its official release asset. All seven boot together on Forge 47.4.10 with CodeChickenLib 4.4.0.516 and CBMultipart 3.3.0.146. CBMultipart supplies both multipart and microblock support. Fabrication depends on Core, Integration and Transmission. [Official 4.21.0 assets](https://github.com/MrTJP/ProjectRed/releases/tag/v1.20.1-4.21.0) · [Exact source revision](https://github.com/MrTJP/ProjectRed/tree/9b246a7ef2085b48fbe3f560c09bf38ada5e49c7).

| Module ID | Published artifact | Installed recipes |
| --- | --- | ---: |
| `projectred_core` | [jhpBRUqn](https://modrinth.com/mod/project-red-core/version/jhpBRUqn) | 47 |
| `projectred_expansion` | [mUZSrnRK](https://modrinth.com/mod/project-red-expansion/version/mUZSrnRK) | 15 |
| `projectred_exploration` | [piADj6R5](https://modrinth.com/mod/project-red-exploration/version/piADj6R5) | 101 |
| `projectred_fabrication` | [CDc9EZEc](https://modrinth.com/mod/project-red-fabrication/version/CDc9EZEc) | 7 |
| `projectred_illumination` | [gY5ES9Az](https://modrinth.com/mod/project-red-illumination/version/gY5ES9Az) | 161 |
| `projectred_integration` | [FY2tuztw](https://modrinth.com/mod/project-red-integration/version/FY2tuztw) | 34 |
| `projectred_transmission` | [Gxifp83B](https://modrinth.com/mod/project-red-transmission/version/Gxifp83B) | 120 |

The 485 archive recipes precede CraftTweaker. Auram disables all sixteen colored Exploration backpacks through [Item Obliterator](../../minecraft/config/item_obliterator.json5) and [KubeJS](../../minecraft/kubejs/server_scripts/banned_backpacks.js). Project Red Electrotine Dust is one interchangeable ingredient in several Botania recipes. All Project Red stage hooks in [stages.zs](../../minecraft/scripts/stages.zs) are commented. No Project Red Patchouli, Modonomicon or guidebook resources ship in any of the seven jars. The recipe viewer and Fabrication workbench's in-game editor are the installed player references.

[ProjectRed.cfg](../../minecraft/config/ProjectRed.cfg) enables ore and marble generation, ordinary screwdriver wear and a four-tick minimum timer setting. Frame structures have a 1,024-block limit. Diamond breaking through the Block Breaker is disabled. Workbench auto-compilation is available for small designs up to 20 tiles. The bundled ComputerCraft integration is configured on and this pack has no ComputerCraft artifact. Expansion supplies the Pneumatic Tube, Transposer and other current logistics blocks. There is no separate Transportation module or registered Redstone Tube in the installed release.

## Playable systems

| Module | Native progression and player-facing behavior | Exact source |
| --- | --- | --- |
| Exploration | Mine ruby, sapphire and peridot, plus tin, silver and Electrotine, in their normal and deepslate veins. Refine raw tin and silver. Shape generated marble into decorative variants. Project Red’s registered basalt has no generation in this release, and the guide uses the available marble. The three gem families supply tools, armor and microblock saws. Wool Gin is a reusable crafting tool. Sickles use the installed single-block digging path and the Athame behaves as a sword. Use JEI for the exact gem, metal and decoration alternatives. | Exploration item registration, generated mining tags, recipes, loot and worldgen. |
| Core | Draw Plate is a reusable recipe tool. Plates, coils, silicon and doped chips serve different paths. Heat the raw mixes and boule in the installed furnace recipes. Illumar is available in sixteen dye colors. A screwdriver rotates or cycles supported parts and consumes wear unless config disables it. The registered Multimeter has durability and bypasses crouch-use, and 4.21.0 ships no reading handler for it. | Core recipe provider, `DrawPlateItem`, `ScrewdriverItem`, `MultimeterItem`. |
| Transmission | Red Alloy Wire carries redstone. Insulated wires separate by color. Bundled ribbon transports sixteen byte-valued channels, with neutral and jacketed options. Face wires need valid support and route around supported corners. Framed variants are center parts and take appropriate covers. Low Load Power Wire has face and framed variants and carries the native conductor power used by machines. Match these roles before mixing the families. | `WireType`, part item placement validation, redwire/bundled implementations, API and power-line classes. |
| Integration | Combine the logic families: OR/NOR, AND/NAND, NOT/Buffer, XOR/XNOR, multiplexing, analog comparison, sensors, latches, timers, sequencers, counters, pulse and repeat, synchronization, randomizers, cells, bus gates and the segment display. Wires carry the signal between separately oriented gates. Rotation and supported shape/configuration changes use the screwdriver. Gate output changes are suitable evidence only where a player actually configures, places or probes the circuit. | `GateType`, `GatePart.activate`, gate logic subclasses and generated recipes. |
| Illumination | Standard and inverted illumar lamps and four multipart forms (lantern, cage, fixture, fallout) span sixteen colors. Inverted variants idle on. Smart Lamp reads up to sixteen bundled strengths and derives world light level from the largest byte divided by 17. Its mounting orientation sets the supported face/edge inputs. | Illumination block and part registration, multipart light properties and `IllumarSmartLampBlockEntity`. |
| Expansion power | Electrotine Generator burns dust, buffers native charge and supplies a compatible low-load conductor. Copper-colored graphics and numeric storage are native and do not establish Forge Energy compatibility. Battery Box buffers and exchanges charge through slots. Charging Bench transfers power to batteries and an Electric Screwdriver, with a native 15-unit item-charge attempt and eight input slots served round-robin. Project Bench pulls from its own storage and writes Recipe Plans. Powered Auto Crafter selects stored plans and waits for supply, output room and charge. | Generator, battery, bench and crafter block entities and menus. |
| Expansion movement | Back the Transposer with an extractable inventory, connect Pneumatic Tubes and give the payload an accepting destination. The item-entity pickup method is a stub in this release. Block Breaker queues real drops. Deployer imitates an item use, while Fire Starter has its own ignition behavior. A powered, charged frame machine starts native motion on a fresh rising edge. Motor and Actuator have distinct travel geometry. Check the mounting/orientation, legal structure and clear destination. | Pneumatic Tube graph and queue, `TransposerBlockEntity`, device blocks, `BaseFrameMoverBlockEntity` and the movement manager. |
| Fabrication | Place an IC Blueprint in the IC Workbench. Design with explicit I/O, wire and logic tiles. Compile and test the simulation, then crouch-use to retrieve the compiled blueprint. Plot it with a blank photomask, feed the mask and a Rough Silicon Wafer to Lithography, then put a valid die in the Packaging Table. Keep the reusable blueprint and mask. The available 64 nm rough-wafer process checks 16 candidate dies with a base 50% defect chance for each one. Native plotting, etching and packaging take 200, 1,200 and 400 powered ticks. Corners and unused sides take plates, redstone/analog sides take conductive plates and bundled sides take bundled plates. Install the output as a multipart Fabricated Gate. | `ICWorkbenchBlockEntity`, `ICEditorStateMachine`, `EditorDataUtils`, the three Fabrication machine block entities and `FabricatedGatePart`. |

Check recipe and placement evidence against the installed artifacts. Several code paths are present without a registered recipe or behavior, including experimental process choices, Redstone Tube, the Multimeter reading, and the Transposer entity suction method.

## Electrician design

**Electrician** is `auram:electrician`, with a screwdriver icon and copper-orange accent. Either craft a screwdriver, Draw Plate, Multimeter, or a qualifying piece of Project Red equipment, or perform deliberate native work such as installing a working part. Follow durable, personal use and crafting statistics for returning players. Picking up loose Electrotine, gems, plates or another player's project grants no discovery. The same rule governs all seven add-ons.

- **Field materials and the core workshop** introduce the Electrotine route, the three gems, metal processing, marble and basalt, gem tools/armor, decorative saws, the Wool Gin, Draw Plate, circuit plates, coils and silicon.
- **Transmission and logic** branch into red alloy, insulated, bundled, framed and power conductors. Place parts, then build from combinational circuits to timing, latches, analog and multiplexing, cells and display panels. Demonstrate the outcome on the gates as fitted.
- **Illumination** covers plain and inverted lamps, each multipart geometry, and a color-addressed Smart Lamp. Teach how to power and test a real lamp and why a bundled connection differs from redstone dust.
- **Power and logistics** branch into generator, storage and charging, using the Project Bench's written plans and the powered Auto Crafter, pneumatic item transfer and its devices, then the drive/actuator with a clear destination. No disabled backpack or unregistered tube is required.
- **Fabrication** follows a worked one-input inverter or buffer, compiled and retrieved on the workbench, then begins the mask, wafer and packaging branches. Trace the mark on each output and finish by fitting your own fabricated part. The custom-IC and field workshop capstones each grant one manual Power.
- **Rewards** use reused Common, Rare and Epic tables, one manually claimed roll. Common supplies support components or wiring, Rare adds larger midroute parts, Epic adds station supplies and refill quantities after the relevant capabilities. Never roll a completed custom blueprint, validated die, auto-crafter or a disabled item. Include modest XP and Knowledge in fixed rewards, a repair/replacement supply for major outcomes, and authored Tips in the absence of a native book.

Use firsthand placement confirmed by the native multipart operation, post-craft and post-smelt receipts, ore removal, exact state-changing tool use, powered-state diagnostics, and data-bearing native outputs moved into a player's custody. Do not give passive XP for continuously cycling machines, unattended computers, creative or fake players, canceled clicks, rejected output movement, failed compiles, or handling stored inputs. Persist first outcomes under stable personal IDs. Apply existing per-player repeat limits. Automation capability discovery can be evidenced by the owner setting up equipment or by an operator sampling a working device in person. An FTB party shares quest progress and visible nodes. A player's skill and its eligible rewards are personal.

### Ranked adaptations

Earn each unlock yourself. Buy ranks for 3, 3 and 4 Knowledge before modifiers. Keeping a power active uses one Power, regardless of rank. Keep the tool in your main hand. Offhand items select actions unless the action installs a gate. Normal durability, charge and fabrication costs still apply.

| Power and unlock | I | II | III |
| --- | --- | --- | --- |
| Live Bypass: adjust a gate | Sneak-use a screwdriver with redstone offhand to bridge a simple logic gate. Any high input drives the output. Repeat to release. Each adjustment costs a screwdriver use. | Sneak-use the screwdriver with a Buffer Gate offhand to lift a bridged single-output gate. Stay within 32 blocks to hold its output. | Sneak-use the screwdriver on the Buffer with a simple replacement gate offhand. Hold both until the inputs stay quiet for a tick. |
| Grid Surveyor: probe a wired circuit | Probe with a Multimeter for directions, bundled signals and conductor load. | Hold dye offhand to trace one channel to its source. The trace checks up to 64 surface wires within 32 blocks. | Sneak while probing to wait up to ten seconds for a pulse. Compare arrival times in chat and watch for flame markers on late branches. |
| Pocket Remote: charge a battery or screwdriver in a Charging Bench | Sneak-use a battery on a lever. Use it in air within 64 blocks to flip the lever for 10 charge. | Sneak-use the battery on a bundled cable with dye offhand. Use it in air to pulse that color for four ticks. | Use the battery in air with a book offhand to start or stop recording. Link and fire up to 16 actions. Use paper offhand to replay. Pay for each action. |
| Mask Overlay: plot a photomask | Sneak-use a mask on a Fabricated Gate to compare layouts. Replot older designs that lack layout data. | Check red markers and chat coordinates for crossed traces or missing gates. | Hold paper offhand for a parts list of the matching section. |
| Test Bench: make a working die | Sneak-use a die on a Fabricated Gate to record 20 ticks. Use it in air to simulate the first pulse from reset. | Hold a clock offhand to advance one tick per use. | Use the die in air with paper offhand to save a passing replay. Check later revisions against it. |
| Socket Board: package a Fabricated Gate | Sneak-use a spare with matching ports on an installed gate. Hold the spare within 32 blocks to compare live outputs. | Sneak-use the spare on the gate with a lever offhand to switch which circuit drives the wires. | Sneak-use the spare with a comparator offhand. A passing spare takes over if the installed gate fails your saved test. Put away the spare to disconnect. |

For fabrication credit, insert the blank mask, wafer or die through the machine menu. Taking someone else's output does not count. Probes and simulations have no charge cost or cooldown. Links and live tests are session controls, not chunk loaders.

Loading tips: `minecraft/kubejs/assets/auram/tips/projectred/`.

Use difference checks around native menu actions to remember the specific battery slot or paid fabrication inputs. Never grant processing adaptations merely for opening a GUI. Contributors remain distinct when viewing a machine together. Pause or discard attribution when material changes, the owner leaves, the machine unloads or resets, or native work is invalidated. Maintain separate subscriptions for code that talks to optional module classes. A missing add-on should disable only its own hooks. All full-pack quests target the installed seven-module set.

### Verification

Run the test clients muted with focus disabled. Boot all seven exact jars and run a native test from materials and multipart electrical work through the powered bench and IC circuit. Check reversed inputs, empty or unpowered machines, missing charge, failed and successful compile, invalid die, rejected package, unavailable output, inactive grades and appropriate rank values. Check actual player party membership, claims, restart, language, icons and map progression. Render the Journal overview and cluster details in a real background client.

## Quest ledger

| Order | Dependencies | Personal proof or hardware | XP / Knowledge / Power | Supplies | Reference |
| --- | --- | --- | --- | --- | --- |
| First Current (`7AEA000000000100`) | — | `discovery` | 10 / 1 / 0 | — | Personal crafting, placement or native work |
| Survey a Vein (`7AEA000000000200`) | First Current | `projectred_core:electrotine_dust`, `ore/electrotine_ore` | 13 / 2 / 0 | — | Exploration ore loot and Auram Botania recipes |
| Three Gem Families (`7AEA000000000300`) | Survey a Vein | `projectred_core:ruby`, `projectred_core:sapphire`, `projectred_core:peridot` | 13 / 2 / 0 | — | Exploration gem loot and the three equipment families |
| Equip a Gem Workshop (`7AEA000000000400`) | Three Gem Families | `projectred_exploration:ruby_pickaxe`, `projectred_exploration:sapphire_sword`, `projectred_exploration:peridot_leggings` | 16 / 3 / 0 | Common roll | Exploration equipment recipes |
| Sickles and the Athame (`7AEA000000000500`) | Equip a Gem Workshop | `projectred_exploration:iron_sickle`, `projectred_exploration:athame` | 13 / 2 / 0 | — | SickleItem and AthameItem |
| Refine Tin and Silver (`7AEA000000000600`) | Survey a Vein | `projectred_exploration:raw_tin`, `projectred_exploration:raw_silver`, `projectred_exploration:tin_ingot`, `projectred_exploration:silver_ingot` | 15 / 2 / 0 | — | Exploration ore loot and metal recipes |
| From Marble to Walls (`7AEA000000000700`) | Survey a Vein | `projectred_exploration:marble`, `projectred_exploration:marble_brick`, `projectred_exploration:marble_brick_wall`, `projectred_exploration:marble_wall` | 13 / 2 / 0 | — | Generated marble caves and native masonry recipes |
| Cut Multipart Covers (`7AEA000000000800`) | From Marble to Walls | `projectred_exploration:peridot_saw` | 16 / 2 / 0 | — | Exploration saws and CBMultipart microblocks |
| Separate Wool Fibers (`7AEA000000000900`) | Three Gem Families | `projectred_exploration:wool_gin`, `projectred_core:woven_cloth` | 13 / 2 / 0 | — | Wool Gin and Woven Cloth recipes |
| A Drawer of Circuit Parts (`7AEA000000000A00`) | First Current | `projectred_core:plate`, `projectred_core:draw_plate`, `projectred_core:screwdriver` | 13 / 2 / 0 | — | Core plate, draw plate and screwdriver recipes |
| Wind the Coils (`7AEA000000000B00`) | A Drawer of Circuit Parts | `projectred_core:copper_coil`, `projectred_core:iron_coil`, `projectred_core:gold_coil` | 16 / 2 / 0 | — | Core copper, iron and gold coil recipes |
| Make a Motor and Sail (`7AEA000000000C00`) | Wind the Coils | `projectred_core:motor`, `projectred_core:sail` | 14 / 2 / 0 | — | Core motor and sail recipes |
| Build Three Plate Types (`7AEA000000000D00`) | A Drawer of Circuit Parts | `projectred_core:conductive_plate`, `projectred_core:wired_plate`, `projectred_core:bundled_plate` | 16 / 3 / 0 | Common roll | Core plate recipes and packaging interface types |
| Populate the Gate Board (`7AEA000000000E00`) | Build Three Plate Types | `projectred_core:anode`, `projectred_core:cathode`, `projectred_core:pointer`, `projectred_core:platformed_plate` | 14 / 2 / 0 | — | Core anode, cathode, pointer and platform recipes |
| Slice a Silicon Boule (`7AEA000000000F00`) | A Drawer of Circuit Parts | `projectred_core:sand_coal_comp`, `projectred_core:boule`, `projectred_core:silicon` | 16 / 3 / 0 | — | Core furnace recipes and fabrication wafer recipe |
| Bake Red Alloy and Electrotine (`7AEA000000001000`) | Slice a Silicon Boule | `projectred_core:red_ingot`, `projectred_core:electrotine_ingot` | 16 / 2 / 0 | — | Core iron compounds and furnace recipes |
| Dope the Silicon (`7AEA000000001100`) | Slice a Silicon Boule | `projectred_core:infused_silicon`, `projectred_core:energized_silicon`, `projectred_core:electrotine_silicon`, `projectred_core:silicon_chip`, `projectred_core:energized_silicon_chip` | 19 / 3 / 0 | — | Core silicon compounds and chip recipes |
| Run a Face Wire (`7AEA000000001200`) | First Current | `projectred_transmission:red_alloy_wire`, `installed/projectred_transmission:red_alloy_wire` | 15 / 2 / 0 | — | FaceWirePartItem and RedAlloyWirePart |
| Separate Two Circuits (`7AEA000000001300`) | Run a Face Wire | `projectred_transmission:red_insulated_wire`, `projectred_transmission:blue_insulated_wire`, `installed/projectred_transmission:red_insulated_wire` | 16 / 2 / 0 | — | Insulated wire color and connection rules |
| Carry Signals in Ribbon (`7AEA000000001400`) | Separate Two Circuits | `projectred_transmission:neutral_bundled_wire`, `projectred_transmission:red_bundled_wire`, `installed/projectred_transmission:neutral_bundled_wire` | 18 / 3 / 0 | Rare roll | Bundled and insulated connection rules |
| Route Through the Center (`7AEA000000001500`) | Run a Face Wire | `projectred_transmission:framed_red_alloy_wire`, `projectred_transmission:neutral_framed_bundled_wire`, `projectred_transmission:red_framed_insulated_wire`, `installed/projectred_transmission:framed_red_alloy_wire` | 16 / 2 / 0 | — | CenterWirePartItem and framed recipes |
| Read an Installed Circuit (`7AEA000000001600`) | Run a Face Wire | `projectred_core:multimeter`, `meter/circuit` | 17 / 3 / 0 | — | Electrician diagnostic and the native wire signal |
| Lay a Low Load Feeder (`7AEA000000001700`) | Run a Face Wire | `projectred_transmission:low_load_power_wire`, `projectred_transmission:low_load_framed_power_wire`, `installed/projectred_transmission:low_load_power_wire` | 17 / 3 / 0 | — | LowLoadPowerLine and FramedLowLoadPowerLine |
| Put a Gate into Service (`7AEA000000001800`) | Run a Face Wire | `projectred_integration:not_gate`, `projectred_integration:buffer_gate`, `installed/projectred_integration:not_gate`, `tool/adjusted` | 17 / 3 / 0 | — | GatePart activation, Buffer and NOT logic |
| Compare Boolean Truth Tables (`7AEA000000001900`) | Put a Gate into Service | `projectred_integration:and_gate`, `projectred_integration:or_gate`, `projectred_integration:nand_gate`, `projectred_integration:nor_gate`, `projectred_integration:xor_gate`, `projectred_integration:xnor_gate` | 19 / 2 / 0 | — | Combinational logic gate implementations |
| Build a Clock and a Pulse (`7AEA000000001A00`) | Put a Gate into Service | `projectred_integration:timer_gate`, `projectred_integration:pulse_gate`, `projectred_integration:repeater_gate`, `projectred_integration:sequencer_gate` | 18 / 3 / 0 | — | Timing gates and ProjectRed.cfg timer minimum |
| Give a Circuit Memory (`7AEA000000001B00`) | Put a Gate into Service | `projectred_integration:sr_latch_gate`, `projectred_integration:toggle_latch_gate`, `projectred_integration:transparent_latch_gate`, `projectred_integration:stacking_latch_gate` | 18 / 3 / 0 | — | Latch gate modes and native recipes |
| Choose and Compare Signals (`7AEA000000001C00`) | Put a Gate into Service | `projectred_integration:multiplexer_gate`, `projectred_integration:comparator_gate`, `projectred_integration:counter_gate` | 17 / 3 / 0 | — | Comparator, Multiplexer and Counter gate logic |
| Build Environmental Control (`7AEA000000001D00`) | Build a Clock and a Pulse | `projectred_integration:light_sensor_gate`, `projectred_integration:rain_sensor_gate`, `projectred_integration:state_cell_gate`, `projectred_integration:synchronizer_gate` | 17 / 3 / 0 | — | Sensor, state and synchronization gate logic |
| Generate Controlled Choices (`7AEA000000001E00`) | Build a Clock and a Pulse | `projectred_integration:randomizer_gate`, `projectred_integration:dec_randomizer_gate` | 15 / 2 / 0 | — | Randomizer and Decoding Randomizer gate logic |
| Fit an Array Cell (`7AEA000000001F00`) | Put a Gate into Service | `projectred_integration:null_cell_gate`, `projectred_integration:invert_cell_gate`, `projectred_integration:buffer_cell_gate`, `projectred_integration:and_cell_gate` | 17 / 3 / 0 | — | ArrayGatePart and registered cell variants |
| Drive a Bundled Bus Panel (`7AEA000000002000`) | Carry Signals in Ribbon | `projectred_integration:bus_input_panel_gate`, `projectred_integration:bus_transceiver_gate`, `projectred_integration:bus_converter_gate`, `signal/projectred_integration:bus_input_panel_gate` | 20 / 4 / 0 | — | Native bus gate logic and verified signal read |
| Build a Bus Display (`7AEA000000002100`) | Drive a Bundled Bus Panel | `projectred_integration:segment_display_gate`, `projectred_integration:bus_randomizer_gate` | 18 / 3 / 0 | — | Segment Display and Bundled Randomizer gate logic |
| Read a Live Gate Output (`7AEA000000002200`) | Put a Gate into Service | `signal/projectred_integration:not_gate` | 20 / 3 / 0 | — | Native powered gate output at the clicked edge |
| Light the Bench with Illumar (`7AEA000000002300`) | First Current | `projectred_core:white_illumar`, `projectred_illumination:white_illumar_lamp`, `installed/projectred_illumination:white_illumar_lamp` | 16 / 2 / 0 | — | Illumar recipes and ordinary lamp block |
| Swap the Resting State (`7AEA000000002400`) | Light the Bench with Illumar | `projectred_illumination:red_inverted_illumar_lamp`, `lamp/checked` | 17 / 3 / 0 | — | IllumarLampBlock inversion and actual light reading |
| Fit Fixture and Fallout Lights (`7AEA000000002500`) | Light the Bench with Illumar | `projectred_illumination:yellow_fixture_light`, `projectred_illumination:cyan_fallout_light`, `installed/projectred_illumination:yellow_fixture_light` | 17 / 2 / 0 | — | Multipart lights, fixture and fallout properties |
| Fit Lantern and Cage Lights (`7AEA000000002600`) | Light the Bench with Illumar | `projectred_illumination:orange_cage_light`, `projectred_illumination:purple_lantern`, `installed/projectred_illumination:orange_cage_light` | 17 / 2 / 0 | — | Multipart lights, cage and lantern properties |
| Mix an Illumar Palette (`7AEA000000002700`) | Swap the Resting State | `projectred_core:lime_illumar`, `projectred_core:purple_illumar`, `projectred_core:orange_illumar` | 13 / 2 / 0 | Common roll | Three native Illumar dye recipes |
| Address a Smart Lamp (`7AEA000000002800`) | Swap the Resting State | `projectred_illumination:illumar_smart_lamp`, `lamp/smart` | 22 / 4 / 0 | Rare roll | IllumarSmartLampBlockEntity signal and light state |
| Bring a Generator Online (`7AEA000000002900`) | First Current | `projectred_core:electrotine_generator`, `power/generator` | 19 / 3 / 0 | — | ElectrotineGeneratorBlockEntity native fuel and charge |
| Charge a Battery by Hand (`7AEA000000002A00`) | Bring a Generator Online | `projectred_expansion:charging_bench`, `projectred_expansion:empty_battery`, `charge/transferred` | 20 / 3 / 0 | Rare roll | Charging Bench transfers and round-robin slots |
| Service an Electric Screwdriver (`7AEA000000002B00`) | Charge a Battery by Hand | `projectred_expansion:electric_screwdriver`, `projectred_expansion:battery` | 18 / 3 / 0 | — | ElectricScrewdriverItem and charging mechanics |
| Build a Power Buffer (`7AEA000000002C00`) | Bring a Generator Online | `projectred_expansion:battery_box`, `power/storage` | 19 / 3 / 0 | — | BatteryBoxBlockEntity stored power |
| Write a Project Bench Plan (`7AEA000000002D00`) | Bring a Generator Online | `projectred_expansion:project_bench`, `projectred_expansion:recipe_plan`, `workshop/plan` | 19 / 3 / 0 | — | ProjectBench native writePlan and CraftingHelper |
| Commission the Auto Crafter (`7AEA000000002E00`) | Write a Project Bench Plan | `projectred_expansion:auto_crafter`, `workshop/auto_craft` | 23 / 4 / 0 | Rare roll | Native Auto Crafter craft paid into storage |
| Deliver a Payload by Tube (`7AEA000000002F00`) | Bring a Generator Online | `projectred_expansion:pneumatic_tube`, `projectred_expansion:transposer`, `workshop/tube_delivery` | 22 / 4 / 0 | — | Native tube transport and destination inventory insertion |
| Test Three Utility Devices (`7AEA000000003000`) | Deliver a Payload by Tube | `projectred_expansion:block_breaker`, `projectred_expansion:deployer`, `projectred_expansion:fire_starter` | 21 / 3 / 0 | — | Expansion utility device activation and Auram configuration |
| Move a Real Frame Load (`7AEA000000003100`) | Bring a Generator Online | `projectred_expansion:frame`, `projectred_expansion:frame_motor`, `workshop/frame_move` | 22 / 4 / 0 | — | Native Frame Motor and completed movement descriptor |
| Build an Actuator Stage (`7AEA000000003200`) | Move a Real Frame Load | `projectred_expansion:frame_actuator`, `installed/projectred_expansion:frame_actuator` | 20 / 3 / 0 | — | FrameActuatorBlockEntity motion geometry |
| Sign Off the Field Workshop (`7AEA000000003300`) | Test Three Utility Devices | `workshop/plan`, `workshop/auto_craft`, `workshop/tube_delivery`, `workshop/frame_move`, `power/storage`, `charge/transferred`, `lamp/smart` | 40 / 7 / 1 | Epic roll | Actual native work receipts across installed modules |
| Open an IC Workbench (`7AEA000000003400`) | First Current | `projectred_fabrication:ic_workbench`, `projectred_fabrication:ic_blueprint` | 16 / 2 / 0 | — | Native workbench and design editor |
| Compile a Testable Inverter (`7AEA000000003500`) | Open an IC Workbench | `ic/compiled` | 25 / 4 / 0 | — | IC editor, simulation and valid compiled blueprint |
| Plot the Photomask (`7AEA000000003600`) | Compile a Testable Inverter | `projectred_fabrication:plotting_table`, `projectred_fabrication:blank_photomask`, `ic/plotted` | 23 / 4 / 0 | — | Native Plotting Table paid input and tagged output |
| Prepare the Rough Wafer (`7AEA000000003700`) | Plot the Photomask | `projectred_fabrication:rough_silicon_wafer` | 17 / 2 / 0 | — | Rough Silicon Wafer recipe and actual Lithography process |
| Etch a Valid Die (`7AEA000000003800`) | Prepare the Rough Wafer | `projectred_fabrication:lithography_table`, `ic/die` | 24 / 4 / 0 | Rare roll | Native Lithography Table input payment and valid output |
| Read the Native Yield (`7AEA000000003900`) | Etch a Valid Die | `projectred_fabrication:invalid_die` | 17 / 3 / 0 | — | Installed rough-wafer baseline and die variants |
| Package Your Fabricated Gate (`7AEA000000003A00`) | Etch a Valid Die | `projectred_fabrication:packaging_table`, `ic/packaged` | 25 / 5 / 0 | — | Native packaging I/O mask and paid output |
| Wire the Actual Chip (`7AEA000000003B00`) | Package Your Fabricated Gate | `installed/projectred_fabrication:fabricated_gate`, `signal/projectred_fabrication:fabricated_gate` | 26 / 5 / 0 | — | FabricatedGatePart placement and real output measurement |
| Design a Mixed Interface (`7AEA000000003C00`) | Wire the Actual Chip | `projectred_integration:bus_converter_gate`, `projectred_integration:comparator_gate` | 22 / 3 / 0 | Rare roll | Native analog and bundled editor tiles and packaging |
| File the Complete IC Build (`7AEA000000003D00`) | Wire the Actual Chip | `ic/compiled`, `ic/plotted`, `ic/die`, `ic/packaged`, `installed/projectred_fabrication:fabricated_gate`, `signal/projectred_fabrication:fabricated_gate` | 42 / 8 / 1 | Epic roll | Complete native compiler, fabrication and live gate path |

The Journal awards 1123 Electrician XP, 179 Knowledge, and 2 Power across the chapter.

## Reward tables

All three tables roll one stack and require a manual claim. Common is available after gem tool, component or lamp work. Rare supports a branch that has already used circuit, power or fabrication supplies. Epic is reserved for the two completed workshop capstones.

| Table | Reward | Count | Weight |
| --- | --- | ---: | ---: |
| [Common](../../minecraft/config/ftbquests/quests/reward_tables/projectred_common.snbt) | `projectred_core:plate` | 12 | 5 |
| [Common](../../minecraft/config/ftbquests/quests/reward_tables/projectred_common.snbt) | `projectred_core:wired_plate` | 6 | 3 |
| [Common](../../minecraft/config/ftbquests/quests/reward_tables/projectred_common.snbt) | `projectred_core:copper_coil` | 4 | 3 |
| [Common](../../minecraft/config/ftbquests/quests/reward_tables/projectred_common.snbt) | `projectred_core:white_illumar` | 6 | 3 |
| [Common](../../minecraft/config/ftbquests/quests/reward_tables/projectred_common.snbt) | `projectred_transmission:red_alloy_wire` | 6 | 3 |
| [Common](../../minecraft/config/ftbquests/quests/reward_tables/projectred_common.snbt) | `minecraft:redstone` | 16 | 5 |
| [Rare](../../minecraft/config/ftbquests/quests/reward_tables/projectred_rare.snbt) | `projectred_core:conductive_plate` | 14 | 5 |
| [Rare](../../minecraft/config/ftbquests/quests/reward_tables/projectred_rare.snbt) | `projectred_core:bundled_plate` | 10 | 4 |
| [Rare](../../minecraft/config/ftbquests/quests/reward_tables/projectred_rare.snbt) | `projectred_core:electrotine_dust` | 24 | 5 |
| [Rare](../../minecraft/config/ftbquests/quests/reward_tables/projectred_rare.snbt) | `projectred_core:red_ingot` | 8 | 4 |
| [Rare](../../minecraft/config/ftbquests/quests/reward_tables/projectred_rare.snbt) | `projectred_transmission:low_load_power_wire` | 12 | 3 |
| [Rare](../../minecraft/config/ftbquests/quests/reward_tables/projectred_rare.snbt) | `projectred_core:gold_coil` | 6 | 3 |
| [Epic](../../minecraft/config/ftbquests/quests/reward_tables/projectred_epic.snbt) | `projectred_core:electrotine_dust` | 64 | 5 |
| [Epic](../../minecraft/config/ftbquests/quests/reward_tables/projectred_epic.snbt) | `projectred_core:conductive_plate` | 32 | 5 |
| [Epic](../../minecraft/config/ftbquests/quests/reward_tables/projectred_epic.snbt) | `projectred_core:bundled_plate` | 24 | 5 |
| [Epic](../../minecraft/config/ftbquests/quests/reward_tables/projectred_epic.snbt) | `projectred_core:electrotine_ingot` | 16 | 3 |
| [Epic](../../minecraft/config/ftbquests/quests/reward_tables/projectred_epic.snbt) | `projectred_transmission:low_load_framed_power_wire` | 20 | 3 |
| [Epic](../../minecraft/config/ftbquests/quests/reward_tables/projectred_epic.snbt) | `projectred_core:gold_coil` | 16 | 3 |

## Personal gameplay credit

| Work | Evidence | First XP | Repeat rate and cap per five minutes |
| --- | --- | ---: | --- |
| Discovery | Personal qualifying equipment craft, installed Project Red hardware, or successful deliberate work | 10 | One time |
| Workshop crafting | Taken Project Red crafted output, after discovery for ordinary components | 4 per item type | 1, capped at 18 across all crafts |
| Refining | Personally collect a native smelting output | 7 per result type | 1, capped at 14 across refining |
| Excavation | Confirmed removal of an installed Exploration ore by a qualified player | 8 per ore family | 1, capped at 22 across ores |
| Installation | Successful native block or multipart placement | 5 per component type | 1, capped at 24 across placements |
| Tool adjustment | Native orientation or setting changed on a gate or supported device | 10 | 1, capped at 12 |
| Circuit diagnostics | In-person check of an installed circuit with the Multimeter | 10 for first circuit, 12 per live output type | 1, capped at 12 across diagnostic reads |
| Commissioning | Direct reading of generator, storage, lights, crafter, tube delivery or frame movement after native success | 12 per route | One time per outcome |
| Recipe plans | Native Project Bench writes a changed, valid plan in the operator's menu | 14 | 2, capped at 18 |
| Charging | Native power transferred to the input item the operator placed in the Charging Bench | 15 | One time |
| Compile | Valid compiled blueprint produced through native Workbench retrieval | 23 | One time |
| Fabrication | Take paid valid mask, die or packaged gate from the correct native output slot | 18 per station | 3, capped at 45 across fabrication |

## Playtest and delivery (before the redesign)

- The 4.21.0 Forge fixture passed personal starter discovery and returning-player crafting history. Loose materials and a stored tool left the Journal hidden. All 61 quests and 11 manual random rewards validated. Two players in a real FTB party claimed each Power reward once. A dedicated restart retained rank III, native mission progress and both Power claims. XP and Knowledge required the player's own Electrician line. Gear for elective nodes was supplied per node while testing the complete dependency graph.
- Native Minecraft 1.20.1 / Forge 47.4.10 tests exercised exploration mining, actual multipart placement, both screwdriver variants, a toggled Bus Input Panel driving a Smart Lamp, a burning Electrotine Generator, Battery Box storage, paid Project Bench and Auto Crafter work, and real tube delivery and frame movement. Plot, etch and packaging spent their native material inputs. The editor compiled an inverter and the finished multipart gate emitted a live signal. The fixture supplied charged conductors for some machine tests so the mechanical checks could run in isolation.
- All six adaptations rejected early purchases. Tool Service preserved some uses of both drivers. Grid Surveyor read live mounted circuitry and machine state. Charger Tuning transferred 15 / 18 / 21 / 24 units in the native loop. Plots used 100 / 90 / 82 / 75 W. Four real wafer batches spent one substrate and evaluated sixteen candidate dies apiece. Packaging finished at the four configured durations of 400 / 360 / 328 / 300 ticks. All six adaptations have three ranks through standard Adapt pricing.
- A muted, background client ran the exact release with disabled narrator onboarding and rendered the [discovery route](projectred/welcome.png), [complete graph](projectred/overview.png), [fabrication branch](projectred/fabrication.png) and [paid photomask details](projectred/detail.png). I reduced graph spacing after the first render to enlarge icons in the overview. The client confirmed all 24 loading tips and the localized Electrician reward tooltip.
- AuramCore's 138 unit tests passed. A separate dedicated boot with just Project Red Core and its dependencies also passed. The full seven modules, ProjectRed config, Electrician classes and production archive checks use the exact released jar. [AuramCore 1.0.163](https://github.com/AuramMods/AuramCore/releases/tag/1.0.163).
