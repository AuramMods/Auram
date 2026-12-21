# NuclearCraft: Overhauled in Auram

## Installed Forge release

Auram ships NuclearCraft: Overhauled `2o.9.8-forge`, mod ID `nuclearcraft`, for Minecraft 1.20.1 and Forge 47.4.10. The installed `nuclearcraft-1.20.1-2o.9.8-forge.jar` matches the published SHA-256 `7044aa7134f77fce13bca66c4ed003ba69e1c8d7587fdf07f01422c6dd4141ee`. The release tag resolves to `d9d459797aae89788731cff358a08b0dbbd3b8cd`. Its Forge implementation sits in `src/forge/java/nc`. Use that code, the corresponding game tests, and the released data for recipe and progression decisions. The port documentation identifies `ef28c65` from the original Overhauled source as the legacy reference. [Auram release](https://github.com/AuramMods/NuclearCraft/releases/tag/v2o.9.8-forge) · [Exact source and verification notes](https://github.com/AuramMods/NuclearCraft/blob/d9d459797aae89788731cff358a08b0dbbd3b8cd/docs/forge-port.md).

The earlier 2o.9.7 jar included 3,063 recipe definitions, 1,481 item model definitions, 65 advancement definitions, 38 English Tips resources, and 20 native Patchouli entries across six categories. Registry conditions can omit recipes from the live catalog. The port's release-shaped test found all 135 reactor fuels and 2,718 active recipes in its clean Forge fixture. The release notes record 336 passing Forge GameTests on the pre-Tips validation jar. An isolated Forge 47.4.10 server also reached world-ready with the then-installed NuclearCraft and AuramCore 1.0.170 with current pack settings. Those are baseline results for the mod, and the Journal's test results follow separately.

### Discovery and pack settings

The English guide is a `patchouli:guide_book` with NBT `patchouli:book = "nuclearcraft:guide"`. Its recipe uses a book and a tagged Uranium Ingot. The native optional starter grant uses the `give_guidebook` world setting. Auram's Book of Holding uses the same tagged item under its `nuclearcraft` alias. Returning players have durable native assembly and inventory advancements. Entering the Overworld grants NuclearCraft's root advancement, so that root alone cannot establish workshop activity. [Book of Holding](../../minecraft/scripts/tome.zs) · [Guide data in the published implementation](https://github.com/AuramMods/NuclearCraft/blob/daa419f2090a892b03d20d72cabc9d049d1b711f/docs/forge-port.md#nuclearcraft-guide).

Auram enables all 21 stock processor families, both battery families, the four armor and tool families, and native quantum hardware. Copper, tin, lead, thorium, uranium, boron, lithium, and magnesium generate in the Overworld and NuclearCraft Wasteland with current ore settings. Material output selection uses Forge tags and its configured provider priority, with Minecraft, Thermal, Tech Reborn, then NuclearCraft first. For recipes whose output provider can vary, use possession alternatives or evidence of the committed native recipe. The exact installed item or fluid filters matter for in-game fission and automated ports. [Ore settings](../../minecraft/config/nuclearcraft-ore-worldgen.toml) · [Processor availability](../../minecraft/config/nuclearcraft-processor-availability.toml) · [Recipe outputs](../../minecraft/config/nuclearcraft-recipe-outputs.toml).

## Playable in-game routes

| Workshop area | Player actions and evidence from the exact Forge build |
| --- | --- |
| Materials and starter FE | Start with a Machine Chassis, a Manufactory, and a local FE supply such as the basic Solar Panel or an external FE provider. The Voltaic Pile and Lithium Ion Battery store available power. A first Manufactory job, independently measured FE supply, and the Alloy Furnace show the workshop's basic flow. The Alloy Furnace's Bronze recipe accepts three units of Copper and one unit of Tin through its tagged slots. |
| Compact processing | The Alloy Furnace, Separator, Melter, Ingot Former, Pressurizer and other compact machines support different materials and recipes. A Manufactory turns raw materials into processable products, and the Melter's stock Ice recipe yields 1,000 mB of Water. Item, fluid and FE faces are separately configurable. Follow both outputs and supply space for the complete batch. The Multitool can copy compatible processor settings. Ctrl-modified controls can hold or void an output. |
| Circuit materials and chemistry | The Forge catalog includes Graphite, Boron, Ferroboron, Tough Alloy, Advanced and Elite Plating, and chemistry with both item and fluid outputs. Acid, Fluoride, isotope recovery and FLiBe use the documented in-game recipes. The Fuel Reprocessor and Centrifuge have separate solid and fluid routes. Metal tags reflect the selected pack provider. |
| Solid-fuel reactor | Build a closed shell with the Solid Fuel Fission Controller, coolant vents, input and output ports, cells and legal heat sinks. Opening a formed controller records the native assembly advancement. Moderators, reflectors and sources affect the in-game neutron graph. The controller labels unpowered projections **Predicted**. Connect the planned inputs, make room for outputs and use the live coolant and heat readings when starting a batch. Fuel state and stored heat persist independently. |
| Pebble-bed and molten-salt reactors | Pebble-bed chambers share a filtered item-fuel bank and pair with gas coolers. Molten-salt vessels use a distinct filtered fluid-fuel circuit and NaK heater ports. Coolant and fuel circuits have separate ports, according to variant. The native recipe catalog includes 27 pebble fuels and 27 molten-salt fuels. Both variants have unique native assembly evidence. |
| Steam, thermal exchange and decay | The Heat Exchanger couples its tube sides across valid layout and coolant rules. The Condenser returns vapor-side output using shell-side coolant. The Turbine needs opposed centers along its shaft, inlet and outlet geometry, and valid dynamo coil positions. It consumes compatible steam, generates FE and produces a distinct exhaust. The Decay Pool uses heat sources and water to produce steam and records its own assembly. Existing pack tests exercised a reactor feeding a Turbine through external fluid transfer. |
| Large chemical machines | The Distiller validates stacked planes, trays and assemblies. Its heavy-water chain uses separator streams and recycled hydrogen sulfide. The Large Electrolyzer validates its electrode and diaphragm arrangement and can process water and deuterium-related recipes. The Infiltrator uses a pressured reservoir and valid heater adjacency. Each has a real native assembly advancement and its own block and fluid requirements. |
| Radiation and Wasteland | Use the handheld Geiger Counter to read personal dose and surrounding rate, and the fixed block to read its chunk. Shielding and protective apparel attenuate exposure. Rad-X temporarily changes resistance. RadAway stages treatment over time. The powered Radiation Scrubber reduces actual loaded-chunk radiation while processing a valid medium. The Wasteland dimension is `nuclearcraft:wasteland`, with portals, altered terrain, ghouls, glowing mushrooms and vaults. |
| Quantum, controls and side technology | The native Quantum Computer connects a controller and qubits or gates face to face. A rising redstone edge requests one operation, and the Multitool selects or saves the target list where applicable. The code generators can export observed gate sequences. This in-mod branch has its own block namespace within NuclearCraft and independent controls. Also cover RTGs, collectors, battery banks, the Universal Bin, nuclear equipment, the Portable Ender Chest, and food. |

The Forge Tokamak guide is a work-in-progress page. The shipped jar has no craftable Fusion Controller or working Fusion multiblock implementation. Plasma can exist as a registered fluid. Keep the quest ledger tied to playable Forge hardware and recipes.

### Native evidence for quest design

Ten original advancements use actual formed-multiblock action triggers. The normal path is a main-hand controller interaction with a formed machine. Their IDs are the three `fission/*_fission_reactor_assembled` goals, two Heat Exchanger or Condenser goals, four Large Machine goals for the Decay Pool, Distiller, Electrolyzer, and Infiltrator, and `turbine/turbine_assembled`. These distinguish an assembled device from owning its controller. For operating goals, add a separate committed-action observation. Ported tests cover real assembly, FE transfers, recipe reservations and output backpressure. [Native advancements](https://github.com/AuramMods/NuclearCraft/blob/daa419f2090a892b03d20d72cabc9d049d1b711f/docs/forge-port.md#advancements) · [Installed-version gameplay record](https://github.com/AuramMods/NuclearCraft/blob/daa419f2090a892b03d20d72cabc9d049d1b711f/docs/forge-port.md#gameplay-coverage).

## Journal and Adapt design

Register `auram:nuclear` as **Nuclear**, using the actual Geiger Counter icon. Holding the exact tagged guide in either hand, including the genuine Book of Holding transform, starts the chapter. Crafting a Machine Chassis, Manufactory, Multitool or Geiger Counter can start the chapter. Personal milestones and native assembly advancements can do the same. If the native starter grant lands in the selected slot, the chapter waits for deliberate use, selection, or other qualifying work. The automatic Overworld advancement, ordinary books and incidental raw ore leave it hidden. Reconcile saving and deliberate unassignment with AuramCore's existing Adapt API. Store native activity receipts separately from faction or party progress.

Lay out the Journal around the welcome node with early materials, power, and personally processed work branching into factory chemistry, protective fieldwork, three separate reactor variants, steam and thermal exchange, and large-machine process control. Place the native quantum branch and Wasteland excursions off the main material chain. Keep the accessible portable devices, gear, collectors and culinary curiosities in short side branches. A new player sees immediate available work. Material providers can change with the pack, so use exact hardware and native recipe or controller evidence where ownership alone would be ambiguous.

| Area | Starting work | Advanced fieldwork |
| --- | --- | --- |
| Independent workshop | Obtain the guide, craft a chassis and power a real Manufactory batch. Read the FE store and route one output. | Upgrade processing, learn independent sides, share throughput with the Machine Interface, and handle full outputs. |
| Chemistry and fuel handling | Make a material alloy, separate inputs and configure a compact fluid machine. | Compare solid Fuel Reprocessor and fluid Centrifuge outputs, then operate conductivity, grade and coolant-specific routes. |
| Solid, pebble and molten-salt fission | Use the correct shell and formed controller for each route. Watch the difference between a prediction and live output. | Confirm real running output, route distinct input and output circuits, manage heat and perform in-game irradiation. |
| Heat and power | Form the Heat Exchanger, connect its two feed loops, and separate the Hot and Cold output sides. | Condense exhaust, form and run the Turbine, try a Decay Pool and export useful power. |
| Chemical multiblocks | Form and inspect the Distiller, Electrolyzer, and Infiltrator. | Follow the heavy-water and electrolyte loops, validate separated outputs, and compare reusable reservoir fluids. |
| Radiation and Wasteland | Read a native Geiger report, fit protective equipment, complete eligible treatment, and filter a powered batch. | Enter the Wasteland, learn local indicators, find native salvage, and observe a repaired survey route. |
| Quantum and utility | Join the controller and qubits, configure and pulse a gate with the Multitool, and measure a result. | Explore gate control and code generation with optional interfaces. Expand the battery bank, collectors, tools, and food as separate branches. |

Offer tiered manual reward rolls. Common pools supply attainable shop stock after introductory processing. Rare pools supply intermediate plating and side-routing components after the player can make them. Epic pools provide durable spares after commissioning and avoid reactors, ready-made fuel, and gate hardware that would bypass broad progression. Put the two personal Power claims on independent late routes for fission/steam commissioning and fieldwork/advanced chemistry.

### Ranked adaptations

Nuclear powers cost 3, 3 and 4 Knowledge before modifiers. Each uses one Power, regardless of rank. Turn a power off in Adapt without giving up the rank.

| Adaptation | Learn after | Native effect at Ranks I, II, and III |
| --- | --- | --- |
| Reactor Blueprint | Craft a fission controller | I: Mark missing parts. II: Trace neutrons and find cooling gaps. III: Compare two layouts with the same fuel. |
| Hot Brick | Smelt in a Nuclear Furnace | I: Carry the remaining burn to another furnace. II: Smelt a stack in the field. III: Crack the brick to thaw a path and melt incoming snowballs. |
| Fallout Survey | Take a Geiger reading, even on clean ground | I: See harmful radiation on both maps. II: See plume movement and hear clicks as you approach. III: Compare a direct crossing with a route through lower readings. |
| Field Medic | Treat a dose with RadAway | I: Offer treatment to a friend. II: Set your own injector threshold. III: Stock a treatment post. |
| Clean Room | Run a Radiation Scrubber with your own media | I: See its reach and incoming fallout. II: Move cleaning upwind. III: Link Scrubbers to follow the wind. |
| Survey Line | Enter the Wasteland | I: Follow a beacon home. II: Chain up to 32 beacons. III: Guide rescuers along your trail. |

Rebind **Adapt action** in Controls. It defaults to `;`. Use `Alt` with the key to cycle actions or `Ctrl` to mute hints. Crouching still works with the action key.

**Reactor Blueprint:** Aim a controller at the shell, or aim an empty hand at a placed controller. Tap **Adapt action**. Hold test fuel in your off hand to choose it. Scan the second layout within five minutes. Scans cost no fuel and take one second to recharge.

**Hot Brick:** Tap **Adapt action** with a brick at a burning Nuclear Furnace. Repeat at a cold one to transfer the heat. In the field, hold the input in your off hand and tap the key to smelt it for 10 burn ticks per item. At rank III, empty your off hand to crack the brick. This spends the brick and all remaining heat, thaws eight blocks ahead and melts incoming snowballs for ten seconds. No cooldown.

**Field Medic:** Aim RadAway at a friend and tap **Adapt action**. They accept with an empty hand. Use `/fieldmedic load <rads>` to arm a single injection. Aim RadAway at a barrel to stock it. Exposed travelers can take treatment with an empty hand. Each treatment uses one RadAway and follows the usual medicine cooldown.

**Clean Room:** Aim at a running Scrubber and tap **Adapt action**. Use an empty hand to see the blue boundary and orange incoming fallout. Use a Geiger Counter to shift cleaning one chunk upwind, or redstone dust to link up to eight Scrubbers. Repeat to undo. At least two must run to follow the wind. Stay within 64 blocks. Normal FE and media costs apply. No cooldown.

**Survey Line:** Aim a compass at a redstone torch and tap **Adapt action**. Start at your portal. Aim away and tap again to follow the trail in reverse. Use a recovery compass to call your team or `/surveyline call <player>` to call one friend. Accept with `/surveyline rescue <caller>`. Calls last two minutes and take ten seconds to recharge. Use `/surveyline stop` to cancel or `/surveyline clear` to remove your trail.

Click **N** on the map to switch Fallout Survey on or off. It works alongside Flux Radar, including in the Wasteland. Hatching shows the stronger of local and wind-carried radiation. Gray crosses mean missing or stale data. Use a Geiger Counter for the exact rate and your personal dose. The map never changes exposure.

At rank II, arrows appear only when rising readings agree with the wind. Right-click **N** to mute approach clicks. At rank III, Alt-click a destination to compare the direct crossing with a detour. Alt-click it again to clear it. Routes stop at unknown ground and don't account for walls. No fuel or cooldown. The save ID stays `auram:nuclear/shield_fit`.

Reuse ten native assembly advancements as durable assembly evidence. Require a live reactor with positive output and a hot product in the native readout. A Turbine inspection requires actual processing with positive FE output. Credit the player who uses the native qubit readout after a real measurement. Stock dedicated worlds need their own quantum setting enabled for gate operation. Capture native Wasteland travel through the dimension boundary and recovered direct visits. Pay bounded repeat XP for committed processing, radiation surveying, treatment and personal native interactions. Leave independent Journal Knowledge and personal Power to manual claims. Validate preserved operation with all ranked effects disabled and each optional dependency absent as relevant.

The stock mod already includes 38 Tips resources. Supplement the gaps with original Auram advice on resource-provider output, connecting the port's machines to installed transport, separating variants, and avoiding idle diagnostics as operational proof.

## Gameplay XP and reward tables

The native milestones use the shared five-minute repeat-budget service. Journal rewards are separate manual claims. The skill records the real actor for meter use, treatment, machine input and commissioning. Previews, automatic refills and another player’s work earn no gameplay XP.

| Action | First XP | Repeat XP and cap |
| --- | ---: | --- |
| Discover the NuclearCraft workshop | 10 | — |
| Craft a distinct in-mod result | 4 | 1, up to 16 for fabrication |
| Complete a powered, locally supplied compact processor batch | 12 | 2, up to 24 for processors |
| Complete a Nuclear Furnace smelt with personal fuel, or first collect a real output | 14 | 2, up to 20 for personally fueled smelts |
| Open a formed device for its native assembly goal | 18 per machine family | — |
| Inspect live solid, pebble-bed, or molten-salt output | 19 per variant | — |
| Inspect a real steam-fed Turbine making FE | 20 | — |
| Take a native Geiger reading | 10 | 1, up to 8 for survey |
| Equip positive native resistance after a meter reading | 12 | — |
| Complete RadAway intake on existing dose | 12 | 1, up to 10 for treatment |
| Start a powered Scrubber with your own media (`field/running`) | 8 | — |
| Complete a paid Scrubber batch with your Borax | 16 | 2, up to 20 for scrubbing |
| Arrive in the Wasteland | 18 | — |
| Inspect a real measured native qubit | 18 | — |

The Journal uses 77 fixed IDs across eight sectors, with a closest node separation of 2.342 and no crossing dependency lines. Two capstones pay personal Power. Fifteen weighted rewards each pick one item stack. These make a useful spare stock in any branch while preserving the work needed to commission native machines.

| Table | Quantity and weight |
| --- | --- |
| Common, Bench Supplies | Graphite Dust ×4 (5), Basic Plating ×2 (4), Copper Ingots ×8 (5), Redstone ×8 (4), Iron Ingots ×8 (4), Coal ×12 (3) |
| Rare, Factory Stock | Advanced Plating ×4 (6), Fission Casing ×8 (5), Machine Glass ×6 (5), Graphite Blocks ×4 (4), Redstone ×16 (4), Ferroboron Ingots ×4 (3) |
| Epic, Commissioning Spares | Elite Plating ×4 (4), Fission Casing ×20 (5), Heat Exchanger Glass ×16 (6), Machine Frames ×16 (5), Turbine Casing ×16 (4), Thermoconducting Ingots ×6 (3) |

The twelve supplemental Tips are in `minecraft/kubejs/assets/auram/tips/nuclearcraft`. They refer to current Auram output selection, personally loaded work, actual production readings, and other practical machine or menu behavior.

## Quest ledger

| Order | Dependencies | Personal proof or hardware | XP / Knowledge / Power | Supplies | Reference |
| --- | --- | --- | --- | --- | --- |
| Read the NuclearCraft Guide (`7AF5000000000100`) | — | `discovery` | 10 / 1 / 0 | — | Exact tagged guide and personal discovery |
| Build a Compact Workshop (`7AF5000000000200`) | Read the NuclearCraft Guide | `nuclearcraft:chassis`, `nuclearcraft:manufactory` | 14 / 2 / 0 | — | Native chassis and Manufactory |
| Put the First FE on the Bench (`7AF5000000000300`) | Build a Compact Workshop | `nuclearcraft:voltaic_pile_basic`, `nuclearcraft:solar_panel_basic` | 16 / 3 / 0 | Common roll | Native collectors and energy storage |
| Run a Paid Manufactory Batch (`7AF5000000000400`) | Put the First FE on the Bench | `shop/process` | 21 / 4 / 0 | Machine Chassis ×1, Common roll | Native processing and personal input |
| Make an Alloy in Two Slots (`7AF5000000000500`) | Run a Paid Manufactory Batch | `nuclearcraft:alloy_furnace` | 20 / 5 / 0 | Common roll | Installed Bronze Alloy Furnace recipe |
| Separate and Compress Materials (`7AF5000000000600`) | Run a Paid Manufactory Batch | `nuclearcraft:separator`, `nuclearcraft:pressurizer` | 20 / 5 / 0 | — | Native Separator and Pressurizer |
| Send a Liquid Between Machines (`7AF5000000000700`) | Make an Alloy in Two Slots | `nuclearcraft:melter`, `nuclearcraft:ingot_former` | 22 / 5 / 0 | — | Native Melter and Ingot Former |
| Tune a Compact Machine (`7AF5000000000800`) | Separate and Compress Materials | `nuclearcraft:speed_upgrade`, `nuclearcraft:energy_upgrade` | 22 / 5 / 0 | — | Native machine upgrades |
| Route Through a Machine Interface (`7AF5000000000900`) | Tune a Compact Machine | `nuclearcraft:machine_interface`, `nuclearcraft:multitool` | 24 / 5 / 0 | — | Native Interface and processor settings |
| Join a Battery Bank (`7AF5000000000A00`) | Put the First FE on the Bench | `nuclearcraft:lithium_ion_battery_basic`, `nuclearcraft:lithium_ion_battery_advanced` | 18 / 4 / 0 | — | Native energy bank grouping |
| Smelt with the Nuclear Furnace (`7AF5000000000B00`) | Build a Compact Workshop | `nuclearcraft:nuclear_furnace`, `shop/furnace` | 19 / 3 / 0 | Common roll | Native paid Nuclear Furnace smelt |
| Stock Up on Plating (`7AF5000000000C00`) | Make an Alloy in Two Slots | `nuclearcraft:plate_basic`, `nuclearcraft:plate_advanced` | 22 / 5 / 0 | Rare roll | Native grade-based plating |
| Open the Wet Chemistry Bench (`7AF5000000000D00`) | Read the NuclearCraft Guide | `nuclearcraft:chemical_reactor`, `nuclearcraft:electrolyzer`, `nuclearcraft:infuser` | 14 / 2 / 0 | Common roll | Native compact chemistry |
| Keep Acid and Water in Separate Loops (`7AF5000000000E00`) | Open the Wet Chemistry Bench | `nuclearcraft:hydrofluoric_acid_bucket`, `nuclearcraft:sulfuric_acid_bucket` | 16 / 3 / 0 | — | Installed acid routes |
| Enrich, Separate and Recover (`7AF5000000000F00`) | Open the Wet Chemistry Bench | `nuclearcraft:enricher`, `nuclearcraft:extractor`, `nuclearcraft:crystallizer` | 16 / 3 / 0 | — | Native compact material processing |
| Work with Lithium and Boron (`7AF5000000001000`) | Keep Acid and Water in Separate Loops | `nuclearcraft:salt_mixer`, `nuclearcraft:flibe_bucket` | 18 / 4 / 0 | — | Native Salt Mixer and carrier recipes |
| Set Up Depleted Fuel Recovery (`7AF5000000001100`) | Enrich, Separate and Recover | `nuclearcraft:fuel_reprocessor`, `nuclearcraft:centrifuge` | 18 / 4 / 0 | — | Installed item and fluid recovery paths |
| Prepare Elite Shop Components (`7AF5000000001200`) | Set Up Depleted Fuel Recovery | `nuclearcraft:plate_elite`, `nuclearcraft:assembler`, `nuclearcraft:supercooler` | 20 / 5 / 0 | Rare roll | Native late compact manufacturing |
| Take a Geiger Reading (`7AF5000000001300`) | Read the NuclearCraft Guide | `nuclearcraft:geiger_counter`, `field/survey` | 17 / 2 / 0 | Common roll | Native meter action |
| Fit Radiation Protection (`7AF5000000001400`) | Take a Geiger Reading | `nuclearcraft:chest_hazmat`, `field/shield` | 19 / 3 / 0 | RadAway ×1, Rare roll | Native equipped resistance |
| Watch Radiation in a Chunk (`7AF5000000001500`) | Take a Geiger Reading | `nuclearcraft:geiger_block`, `nuclearcraft:radiation_badge` | 16 / 3 / 0 | — | Native stationary meter and badge |
| Complete Personal RadAway Treatment (`7AF5000000001600`) | Fit Radiation Protection | `nuclearcraft:radaway`, `nuclearcraft:rad_x`, `field/treat` | 21 / 4 / 0 | — | Native treatment on nonzero dose |
| Run a Charged Radiation Scrubber (`7AF5000000001700`) | Watch Radiation in a Chunk | `nuclearcraft:radiation_scrubber`, `field/scrub` | 21 / 4 / 0 | — | Native Scrubber batch and exposure |
| Assemble a Wasteland Field Kit (`7AF5000000001800`) | Fit Radiation Protection | `nuclearcraft:helm_hazmat`, `nuclearcraft:legs_hazmat`, `nuclearcraft:boots_hazmat`, `nuclearcraft:rad_shielding_medium` | 18 / 4 / 0 | — | Native Hazmat and shield upgrades |
| Cross into the Nuclear Wasteland (`7AF5000000001900`) | Assemble a Wasteland Field Kit | `field/wasteland` | 23 / 5 / 0 | — | Native dimension arrival |
| Catalog a Native Wasteland Sample (`7AF5000000001A00`) | Cross into the Nuclear Wasteland | `nuclearcraft:glowing_mushroom`, `nuclearcraft:wasteland_earth` | 22 / 5 / 0 | — | Native Wasteland flora and soil |
| Fit Heavy Radiation Shielding (`7AF5000000001B00`) | Assemble a Wasteland Field Kit | `nuclearcraft:rad_shielding_heavy` | 20 / 5 / 0 | — | Native heavy shielding upgrade |
| Form a Solid Fuel Reactor (`7AF5000000001C00`) | Read the NuclearCraft Guide | `nuclearcraft:solid_fission_controller`, `nuclearcraft:fission_casing`, `nuclearcraft:solid_fission_cell`, `assembly/solid` | 17 / 2 / 0 | — | Native solid fission assembly |
| Plumb the Coolant Loop (`7AF5000000001D00`) | Form a Solid Fuel Reactor | `nuclearcraft:fission_vent`, `nuclearcraft:fission_cell_port`, `nuclearcraft:water_heat_sink` | 16 / 3 / 0 | — | Native solid cell filters and heat sink rules |
| Shape the In-Game Neutron Path (`7AF5000000001E00`) | Plumb the Coolant Loop | `nuclearcraft:graphite_block`, `nuclearcraft:beryllium_carbon_reflector`, `nuclearcraft:fission_source_radium_beryllium` | 18 / 4 / 0 | Rare roll | Native moderator and source blocks |
| Inspect a Live Solid Fuel Reactor (`7AF5000000001F00`) | Plumb the Coolant Loop | `nuclearcraft:leu_235_oxide`, `inspect/solid` | 21 / 4 / 0 | — | Native live solid fission menu |
| Try the Irradiator (`7AF5000000002000`) | Shape the In-Game Neutron Path | `nuclearcraft:fission_irradiator`, `nuclearcraft:fission_monitor` | 20 / 5 / 0 | — | Native fission irradiation use |
| Prepare a Readable Shutdown (`7AF5000000002100`) | Inspect a Live Solid Fuel Reactor | `nuclearcraft:boron_silver_shield`, `nuclearcraft:fission_shield_manager`, `nuclearcraft:fission_monitor` | 20 / 5 / 0 | — | Native shield and monitoring controls |
| Form a Pebble-Bed Reactor (`7AF5000000002200`) | Form a Solid Fuel Reactor | `nuclearcraft:pebble_fission_controller`, `nuclearcraft:pebble_fission_chamber`, `assembly/pebble` | 19 / 3 / 0 | — | Native pebble-bed assembly |
| Connect the Gas Cooler (`7AF5000000002300`) | Form a Pebble-Bed Reactor | `nuclearcraft:pebble_fission_cooler_helium`, `nuclearcraft:fission_cooler_port_helium`, `nuclearcraft:helium_bucket` | 18 / 4 / 0 | Helium Gas Cooler ×2 | Native filtered gas cooling |
| Read the Running Pebble-Bed (`7AF5000000002400`) | Connect the Gas Cooler | `nuclearcraft:leu_235_triso`, `inspect/pebble` | 23 / 5 / 0 | — | Native live pebble fieldwork |
| Form a Molten Salt Reactor (`7AF5000000002500`) | Form a Solid Fuel Reactor | `nuclearcraft:salt_fission_controller`, `nuclearcraft:salt_fission_vessel`, `nuclearcraft:fission_vessel_port`, `assembly/salt` | 19 / 3 / 0 | — | Native molten-salt assembly |
| Filter a NaK Heater Circuit (`7AF5000000002600`) | Form a Molten Salt Reactor | `nuclearcraft:fission_heater_port_iron`, `nuclearcraft:iron_nak_bucket` | 18 / 4 / 0 | — | Native NaK port matches |
| Read the Running Salt Reactor (`7AF5000000002700`) | Filter a NaK Heater Circuit | `nuclearcraft:leu_235_fluoride_flibe_bucket`, `inspect/salt` | 23 / 5 / 0 | — | Native live molten-salt fieldwork |
| Save the Spent Fuel Products (`7AF5000000002800`) | Inspect a Live Solid Fuel Reactor | `nuclearcraft:depleted_leu_235_oxide`, `nuclearcraft:fuel_reprocessor` | 20 / 5 / 0 | — | Native depleted output and reprocessing |
| Form a Heat Exchanger (`7AF5000000002900`) | Read the NuclearCraft Guide | `nuclearcraft:heat_exchanger_controller`, `nuclearcraft:heat_exchanger_casing`, `assembly/exchanger` | 17 / 2 / 0 | — | Native exchanger assembly |
| Exchange Heat Across Separate Sides (`7AF5000000002A00`) | Form a Heat Exchanger | `nuclearcraft:heat_exchanger_tube_copper`, `nuclearcraft:heat_exchanger_inlet`, `nuclearcraft:heat_exchanger_outlet` | 16 / 3 / 0 | — | Native tube geometry and recipe pairs |
| Condense the Return Stream (`7AF5000000002B00`) | Exchange Heat Across Separate Sides | `nuclearcraft:condenser_controller`, `nuclearcraft:heat_exchanger_glass`, `assembly/condenser` | 21 / 4 / 0 | — | Native condenser assembly and coolant |
| Assemble a Steam Turbine (`7AF5000000002C00`) | Form a Heat Exchanger | `nuclearcraft:turbine_controller`, `nuclearcraft:turbine_casing`, `nuclearcraft:turbine_rotor_bearing`, `nuclearcraft:turbine_rotor_shaft`, `assembly/turbine` | 19 / 3 / 0 | — | Native turbine assembly |
| Make a Valid Dynamo Coil Stack (`7AF5000000002D00`) | Assemble a Steam Turbine | `nuclearcraft:turbine_dynamo_coil_magnesium`, `nuclearcraft:turbine_dynamo_coil_beryllium`, `nuclearcraft:turbine_dynamo_coil_copper`, `nuclearcraft:turbine_coil_connector` | 18 / 4 / 0 | — | Native dynamo validation |
| Inspect a Turbine Making FE (`7AF5000000002E00`) | Assemble a Steam Turbine | `nuclearcraft:turbine_rotor_blade_steel`, `nuclearcraft:high_pressure_steam_bucket`, `inspect/turbine` | 21 / 4 / 0 | Rare roll | Native positive turbine processing |
| Close the Steam Return Loop (`7AF5000000002F00`) | Inspect a Turbine Making FE | `nuclearcraft:exhaust_steam_bucket`, `nuclearcraft:preheated_water_bucket`, `assembly/condenser` | 23 / 5 / 0 | — | Native turbine exhaust to condensation |
| Commission the Reactor-to-Turbine Line (`7AF5000000003000`) | Close the Steam Return Loop | `inspect/solid`, `inspect/turbine` | 44 / 8 / 1 | Epic roll | Independent steam commissioning Power |
| Build a Decay Pool (`7AF5000000003100`) | Form a Heat Exchanger | `nuclearcraft:decay_pool_controller`, `nuclearcraft:decay_pool_container`, `nuclearcraft:machine_reservoir_port`, `assembly/pool` | 19 / 3 / 0 | — | Native decay pool assembly and thermal route |
| Collect Heat from a Decay Pool Batch (`7AF5000000003200`) | Build a Decay Pool | `nuclearcraft:decay_generator`, `nuclearcraft:low_pressure_steam_bucket` | 18 / 4 / 0 | — | Native decay heat products |
| Start the Large Machine Bay (`7AF5000000003300`) | Read the NuclearCraft Guide | `nuclearcraft:machine_frame`, `nuclearcraft:machine_glass`, `nuclearcraft:machine_process_port`, `nuclearcraft:machine_power_port` | 14 / 2 / 0 | — | Native Large Machine structure families |
| Form a Multiblock Distiller (`7AF5000000003400`) | Start the Large Machine Bay | `nuclearcraft:distiller_controller`, `nuclearcraft:distiller_sieve_tray`, `nuclearcraft:steel_sieve_assembly`, `assembly/distiller` | 19 / 3 / 0 | Steel Sieve Assembly ×2 | Native Distiller assembly |
| Concentrate the Heavy Water Stream (`7AF5000000003500`) | Form a Multiblock Distiller | `nuclearcraft:heavy_water_bucket`, `nuclearcraft:hydrogen_sulfide_bucket`, `nuclearcraft:depleted_hydrogen_sulfide_bucket` | 18 / 4 / 0 | — | Four installed Distiller recipes |
| Form a Large Electrolyzer (`7AF5000000003600`) | Start the Large Machine Bay | `nuclearcraft:electrolyzer_controller`, `nuclearcraft:electrolyzer_anode_terminal`, `nuclearcraft:electrolyzer_cathode_terminal`, `assembly/electrolyzer` | 19 / 3 / 0 | — | Native Large Electrolyzer assembly |
| Supply an Electrolyte Feed (`7AF5000000003700`) | Form a Large Electrolyzer | `nuclearcraft:sintered_steel_diaphragm`, `nuclearcraft:hydrogen_bucket`, `nuclearcraft:oxygen_bucket` | 18 / 4 / 0 | Rare roll | Native paid dual output chemistry |
| Form a Pressure Infiltrator (`7AF5000000003800`) | Start the Large Machine Bay | `nuclearcraft:infiltrator_controller`, `nuclearcraft:infiltrator_heating_unit`, `nuclearcraft:infiltrator_pressure_chamber`, `assembly/infiltrator` | 19 / 3 / 0 | — | Native Infiltrator assembly |
| Run a Pressured Material Recipe (`7AF5000000003900`) | Form a Pressure Infiltrator | `nuclearcraft:machine_reservoir_port`, `nuclearcraft:infiltrator_pressure_chamber` | 18 / 4 / 0 | — | Native Infiltrator pressure medium |
| Commission the Protected Chemistry Bay (`7AF5000000003A00`) | Supply an Electrolyte Feed | `assembly/distiller`, `field/scrub`, `field/treat`, `field/shield` | 44 / 8 / 1 | Epic roll | Independent protected plant commissioning Power |
| Set Up the Native Quantum Bench (`7AF5000000003B00`) | Read the NuclearCraft Guide | `nuclearcraft:quantum_computer_controller`, `nuclearcraft:quantum_computer_qubit` | 14 / 2 / 0 | — | NuclearCraft Quantum Computer configuration |
| Configure a Single-Qubit Gate (`7AF5000000003C00`) | Set Up the Native Quantum Bench | `nuclearcraft:quantum_computer_gate_single_h`, `nuclearcraft:multitool` | 16 / 3 / 0 | — | Native gate target setup |
| Read a Real Quantum Measurement (`7AF5000000003D00`) | Configure a Single-Qubit Gate | `quantum/measure` | 21 / 4 / 0 | — | Native measured qubit inspection |
| Pair Controls and Targets (`7AF5000000003E00`) | Configure a Single-Qubit Gate | `nuclearcraft:quantum_computer_gate_control_cx`, `nuclearcraft:quantum_computer_gate_swap_swap` | 18 / 4 / 0 | — | Native controlled and Swap hardware |
| Trace and Export a Quantum Circuit (`7AF5000000003F00`) | Read a Real Quantum Measurement | `nuclearcraft:quantum_computer_code_generator_qasm`, `nuclearcraft:quantum_computer_code_generator_qiskit` | 20 / 5 / 0 | — | Native code recording and exports |
| Make the Workshop Pocket Kit (`7AF5000000004000`) | Read the NuclearCraft Guide | `nuclearcraft:multitool`, `nuclearcraft:bin` | 14 / 2 / 0 | Common roll | Native Multitool and disposal |
| Power Quiet Lights and Small Collectors (`7AF5000000004100`) | Join a Battery Bank | `nuclearcraft:solar_panel_advanced`, `nuclearcraft:tritium_lamp` | 20 / 5 / 0 | — | Native collectors and lighting |
| Link a Portable Ender Chest (`7AF5000000004200`) | Make the Workshop Pocket Kit | `nuclearcraft:portable_ender_chest` | 16 / 3 / 0 | — | Native portable storage |
| Install a Compact RTG (`7AF5000000004300`) | Make the Workshop Pocket Kit | `nuclearcraft:rtg_uranium`, `nuclearcraft:voltaic_pile_advanced` | 16 / 3 / 0 | — | Native RTG fieldwork |
| Compare Another RTG Family (`7AF5000000004400`) | Install a Compact RTG | `nuclearcraft:rtg_plutonium`, `nuclearcraft:rtg_americium` | 18 / 4 / 0 | — | Native RTG families |
| Finish NuclearCraft Field Equipment (`7AF5000000004500`) | Fit Radiation Protection | `nuclearcraft:spaxelhoe_boron_nitride`, `nuclearcraft:chest_boron_nitride` | 18 / 4 / 0 | — | Native equipment families |
| Make a Workshop S'more (`7AF5000000004600`) | Make the Workshop Pocket Kit | `nuclearcraft:marshmallow`, `nuclearcraft:smore` | 16 / 3 / 0 | — | Native food recipes |
| Split a Workshop Distribution Network (`7AF5000000004700`) | Route Through a Machine Interface | `nuclearcraft:distributor_buffer`, `nuclearcraft:distributor_inlet`, `nuclearcraft:distributor_outlet` | 26 / 5 / 0 | — | Native Distributor multiblock and Forge capabilities |
| Compare a Complete Isotope Recovery Batch (`7AF5000000004800`) | Save the Spent Fuel Products | `nuclearcraft:plutonium_239_ingot`, `nuclearcraft:uranium_238_ingot` | 22 / 5 / 0 | — | Native multi-output isotope recovery |
| Read the Deuterium Process (`7AF5000000004900`) | Supply an Electrolyte Feed | `nuclearcraft:heavy_water_bucket`, `nuclearcraft:deuterium_bucket` | 20 / 5 / 0 | — | Large Electrolyzer deuterium recipes |
| Link Reactor Heat Across Clusters (`7AF5000000004A00`) | Prepare a Readable Shutdown | `nuclearcraft:heavy_water_moderator`, `nuclearcraft:graphite_block`, `nuclearcraft:lead_steel_reflector` | 22 / 5 / 0 | — | Native conductors and shared fission clusters |
| Compare a Second Turbine Blade (`7AF5000000004B00`) | Make a Valid Dynamo Coil Stack | `nuclearcraft:turbine_rotor_blade_sic_sic_cmc`, `nuclearcraft:turbine_rotor_stator` | 20 / 5 / 0 | — | Native advanced turbine rotors |
| Fit an Alternate Diaphragm (`7AF5000000004C00`) | Read the Deuterium Process | `nuclearcraft:zirfon_diaphragm`, `nuclearcraft:polyethersulfone_diaphragm` | 22 / 5 / 0 | — | Native diaphragm grades |
| Bring a Survey Back to the Workshop (`7AF5000000004D00`) | Catalog a Native Wasteland Sample | `nuclearcraft:radiation_badge`, `field/wasteland`, `field/survey` | 27 / 5 / 0 | — | Native personal Wasteland and meter evidence |

The Journal awards 1510 Nuclear XP, 303 Knowledge, and 2 Power across the chapter.

## Historical checks before the Adapt redesign

The release-shaped Forge 47.4.10 test with the exact installed NuclearCraft port and AuramCore 1.0.171 verified that a passive starter-book grant leaves the Journal hidden. It then exercised explicit selection, native Book of Holding transformation, a real starter recipe receipt, returning-player enrollment, and the loose-Uranium and root-advancement negatives. It also verified the branch opens after a guide in either hand.

The dedicated fixture used actual connected server-player profiles. It ran the Manufactory, Nuclear Furnace, and Borax Scrubber to their real committed outputs, used the real Geiger and RadAway routes, and read direct movement attributes during a test trip into the Wasteland. All six adaptations passed each rank with the expected effect and returned to stock behavior when disabled. The Scrubber was advanced through native ticks without waiting in real time. The fluid-only Electrolyzer retained normal inventory clicks.

The server formed three actual fission variants and a Turbine. Empty or predictive menus withheld operating credit. The Pebble-Bed and Molten Salt plants produced actual hot products. The solid reactor delivered 1,200 mB of high-pressure steam through native Forge handlers into the Turbine, which made positive FE. On the separate opted-in server setting, a real redstone pulse measured a qubit and the player's actual native readout earned personal credit. The fixture placed and supplied these builds using the released layout examples, including the Salt fuel filters.

All 77 Journal quests completed through real FTB progress methods with data editing off in the rendered Journal. The test supplied the inventory hardware and sent the six other assembly proofs for the Exchanger, Condenser, Decay Pool, Distiller, Electrolyzer, and Infiltrator. The released NuclearCraft port independently verifies those native assembly triggers. The player claimed all 15 tiered rolls, and two party members independently claimed the two Power rewards. The fixture checked that an unassigned member had to personally enroll before receiving skill XP. The muted background client captured the native guide, gated welcome, overview, plant cluster, capstone detail and native Nuclear Furnace. The Tips API loaded 12 supplemental resources, all 38 mod resources and the base pool.

The clean AuramCore build passed all 138 unit tests. A dedicated restart preserved the two capstone claims, Processor Calibration Rank III, gameplay receipts, and deliberate unassignment. The release artifact also reached world-ready without NuclearCraft installed.
