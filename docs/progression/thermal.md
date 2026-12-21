# Thermal Series progression in Auram

## Installed version and sources

Auram uses Forge 1.20.1 with CoFH Core 11.0.2.56. Each installed Thermal module matches its published artifact byte for byte. Foundation bundles Thermal Core 11.0.6.24, with mod ID `thermal`. The seven modules share the `thermal:` content namespace, so use the owning jar and its registration code to attribute each block, item and recipe. The public `1.20.x` branches also contain 1.20.4 changes. The installed Forge bytecode and datapack resources settle version differences. [CoFH source repositories](https://github.com/CoFH) · [CoFH Core 11.0.2.56](https://www.curseforge.com/minecraft/mc-mods/cofh-core/files/5374122) · [Thermal changelog](https://github.com/CoFH/Version/blob/main/thermal/changelog.md)

| Installed module | Forge mod ID | Release |
| --- | --- | --- |
| Foundation with bundled Thermal Core | `thermal_foundation`, `thermal` | [11.0.6.70](https://www.curseforge.com/minecraft/mc-mods/thermal-foundation/files/5443583) |
| Expansion | `thermal_expansion` | [11.0.1.29](https://www.curseforge.com/minecraft/mc-mods/thermal-expansion/files/5372749) |
| Dynamics | `thermal_dynamics` | [11.0.1.23](https://www.curseforge.com/minecraft/mc-mods/thermal-dynamics/files/5372747) |
| Cultivation | `thermal_cultivation` | [11.0.1.24](https://www.curseforge.com/minecraft/mc-mods/thermal-cultivation/files/5372746) |
| Innovation | `thermal_innovation` | [11.0.1.23](https://www.curseforge.com/minecraft/mc-mods/thermal-innovation/files/5372751) |
| Locomotion | `thermal_locomotion` | [11.0.1.19](https://www.curseforge.com/minecraft/mc-mods/thermal-locomotion/files/5372752) |
| Integration | `thermal_integration` | [11.0.1.27](https://www.curseforge.com/minecraft/mc-mods/thermal-integration/files/5374210) |

The installed **Thermalpedia** is `patchouli:guide_book` with string tag `"patchouli:book":"thermal:guidebook"`. Its recipe is shapeless Book plus Crescent Hammer. The bundled Core contains 135 English entries in the equipment, guides, links, storage and transport, technology, and world sections. Read the technology and equipment pages alongside JEI for per-recipe costs and outputs. The installed jars have no native Tips entries. [Team CoFH guidebook guidance](https://teamcofh.com/about/index.html) · [Thermal Core source](https://github.com/CoFH/ThermalCore)

## Native progression research

| Route | Installed evidence and player workflow |
| --- | --- |
| Materials and tools | The Crescent Hammer rotates or dismantles supported Thermal blocks and crafts the Thermalpedia. Foundation generates Tin, Nickel, Lead, Silver, Niter, Sulfur, Cinnabar, Apatite, Oil Sand and Rubberwood under Auram's defaults. Auram's ore handling can yield rocks. Check JEI for the rock-to-metal route. The smelter makes Bronze from Copper and Tin, Invar from Iron and Nickel, Electrum from Gold and Silver, and later alloys from their own ingredients. Basalz, Blitz and Blizz provide rods and specialty dust. Machine Frames, gears, plates, hardened glass, coils and integral components serve different device families. See the installed book's world and technology entries, Foundation tags and the native `smelter` recipes. |
| Dynamos and buffers | Start with a Stirling Dynamo, solid fuel and a powered adjacent block or Fluxduct on the output face. Magmatic consumes Lava. Compression burns a supported fluid such as Tree Oil and may use coolant. Numismatic consumes currency, Lapidary gems, Disenchantment eligible enchantments and Gourmand food. Check each recipe and augment type before choosing. The Flux Cell stores 1,000,000 RF at base and the Fluid Cell 32,000 mB. Orient I/O and verify stored energy or fluid. `DynamoBlockEntity.processTick` consumes native fuel and returns actual generation. It only sends the amount that the adjacent capability accepts. |
| Expansion machines | Redstone Furnaces, Pulverizers, Sawmills and Induction Smelters cover ore, wood and alloy processing. Centrifugal Separators separate eligible ingredients. Multiservo Presses pack or stamp. Magma Crucibles melt, Blast Chillers solidify and Crystallizers form solids from fluids. Refiners split feedstocks, Pyrolyzers make charcoal and byproducts, and Fluid Encapsulators fill or coat. Phytogenic Insolators grow from recipes with water. Alchemical Imbuers brew fluids. Sequential Fabricators turn a configured recipe into repeated crafts. Observe input extraction and an output increase. Check whether fluid outputs, byproducts or incompatible items occupy space before troubleshooting power. The installed `MachineBlockEntity.processFinish` validates the input and resolves outputs and inputs. A preview or full output is no evidence of a batch. |
| Configuration and tuning | Set the native side modes before piping, check both input and output, and set redstone behavior to match the circuit. Redprints can share settings. Slot seals and filters prevent unintended routing. Integral Components set tier and capacity, while other augments affect particular rates or costs. The Tinker's Workbench edits augments and charges or fills supported equipment. Tool effects requiring radius need their supported radius augment. Check the exact item tooltip and slot validity. Avoid a shared benchmark that assumes each machine consumes the same power. |
| Foundation devices and fluids | Match an Arboreal Extractor to a compatible trunk and foliage. Additional extractors on the same tree reduce individual output. Its sap, resin or latex can enter distinct processing recipes. Use an Aqueous Accumulator for water with suitable neighboring blocks, and an Igneous Extruder with the recipe's neighboring fluids or blocks. Use bait in an Aquatic Entangler. Vacuumulators route collected items, Hive Hoppers work with bees, Batch Composters process recipes, and Nullifiers discard eligible inputs. Insightful Condensers draw stored machine XP from compatible machines with the Knowledge Concentrator. The Fluid Reservoir holds fluid for portable transfers. The installed device, storage and world Thermalpedia entries identify the supported inputs. |
| Dynamics | Fluxducts transfer RF. Fluiducts and Windowed Fluiducts need native fluid input or a Servo to pull. Servos and Turbo Servos honor redstone control, compatible fluid, their filters and the receiver's remaining capacity. An Energy Limiter caps RF, and Filter Attachments restrict flow. The Logistical Item Buffer supports pass-through and latched behavior, switching input and output locks as the buffer fills and empties. Use another compatible mod for item routing around the buffer. This build's `TDynBlocks` and `TDynItems` have no Itemducts. |
| Cultivation | Find native starter seeds and produce, plant, wait for a mature crop and harvest. Watering Cans fill from water and use the native water store while watering. Their mode and radius affect the area and water costs. Compare Phyto-Gro and machine-grown output separately. Frost Melons, Cheese, specialty foods and Potion Cakes use their own recipes. Review seed tags, food recipes and the item's native water-spend branch to distinguish a real use from a client particle. |
| Innovation | The registered portable equipment is the Fluxbore, Fluxsaw, Flux Capacitor, Flux Magnet, Reservoir, Potion Infuser and Potion Quiver. Charge the RF tools or fill a compatible reservoir, then test mining, felling, collection or dosing as appropriate. `RFDrillItem` and `RFSawItem` pay real energy on server-side mining of nonzero-hardness blocks. The native energy check, radius and selection remain distinct. The installed `TInoItems` rules out newer or unregistered equipment even when references appear in assets. |
| Locomotion | Lay a Crossover Rail for a crossing. Prismarine variants are waterloggable for underwater runs. Lumium has illuminated standard, powered, activator, detector and crossover rails. An Underwater Minecart has a 4,800-unit shared native air reserve, replenishes outside water and supports Respiration. Prove a ride by actually advancing underwater while receiving air. An Energy Minecart stores 1,000,000 RF at base with 1,000 transfer, and the Fluid Minecart holds 32,000 mB. The module also supplies themed utility minecart variants. Build a real route or protected test site and check delivery and unloading. See `TLocItems`, the rail recipes and the three cart entity classes. |
| Integration | All integration switches are enabled in Auram. This module owns its `thermal:steel_*` and `thermal:rose_gold_*` metal variants. Optional recipe paths include Create tea and zinc, Farmer's Delight crop propagation, Immersive Engineering biodiesel, Mekanism Fluorite crystals, Mystical Agriculture essences, Refined Storage Quartz Enriched Iron, Tinkers' Construct Lavawood and alloys, Biomes O' Plenty flowers, and Quark saplings. The installed `thermal_integration` recipe conditions govern actual availability. Dyenamics and Redstone Arsenal routes depend on mods absent from Auram. Keep those out of required progression. [Auram Integration config](../../minecraft/config/thermal_integration-common.toml) |

### In-game compatibility corrections

The exact partner-mod test rejects the old Thermal Integration Lavawood recipe because the installed Tinkers build has no item registered under that identifier. The branch uses Slimesteel through the installed Induction Smelter recipe. Tinkers’ own Rose Gold recipe can take precedence for ingot inputs. The Thermal-owned Rose Gold route uses Gold Dust and Copper Dust to select the Thermal recipe explicitly. The planted Glimmercap and Fluxtooth mushroom blocks have no corresponding obtainable item in the installed Cultivation module. Their native Spores are the appropriate goal and quest icons.

## Evidence boundaries

The exact selected guide, a deliberate starter craft, or actual Thermal work are meaningful discovery. Incidental common ore, metals and crops can come from several mods. Named crafting statistics and a currently held guide can establish returning-player discovery. Machine recipes and Dynamo operation do not inherently record which player operated them. Placement and authenticated machine use can associate eligible players with their own equipment. Use committed outputs, accepted fluid movement, paid tool work and the rider's own received air as proofs. Preserve automated gameplay for anonymous machines and exclude them from personal XP. Separate native input validation, successful completion and optional augment effects. Sharing a team quest does not confer somebody else's personal adaptation prerequisite.

## Journal and skill design

Register **Thermodynamics** as `auram:thermodynamics` with a Crescent Hammer and copper-orange accent `#EBA15F`. Reveal the first quest when a player holds the exact Thermalpedia in either hand, including the selected Akashic Tome form. Crafting the hammer, starting machinery, legitimate powered tool work, or another named Thermal action can also qualify. A strictly named starter craft reconciles from saved statistics. Quest progress is team-shared while discovery, Adapt assignment, native XP and adaptation proofs are personal.

The Journal opens into independent work areas. Its cross-module routes teach prerequisites without requiring optional partner content for the main capstone. Hide completed dependencies' later branches until they become actionable. Reward the player with automatic XP and Knowledge throughout and reserve permanent Power for mastery of the installed Thermal suite. Keep fixed equipment and rolls manual. Build 21 module-owned Common, Rare and Epic tables. Use affordable components or small raw supplies near entry and place finished specialist stock behind an equivalent native milestone.

| Region | Main routes and gates |
| --- | --- |
| Foundation and materials | Hammer, ore processing, basic alloys, advanced alloy families, hardened glass and augments. Learn storage and service blocks. Visit the natural device and resin branch through a placed-and-producing device. |
| Expansion workshops | First Dynamo and a powered machine, then solids, separating, casting, fluids, chemistry, crop recipes and automated crafting. Finish an actual batch in the named machine on each operational milestone. Optional branches demonstrate the seven Dynamo fuel families. |
| Dynamics networks | Demonstrate energy delivery, place Fluiducts, configure and run a Servo, then use the Turbo Servo and a Logistical Item Buffer. Learn windowed duct variants, filtering and limiting. |
| Cultivation plots | Assemble a watering kit, harvest a mature Thermal crop, try the grower tools and cook the native foods, then prepare the optional alchemical or specialty crop routes. |
| Innovation tools | Charge and use the Fluxbore or Fluxsaw. Compare magnet and portable storage, then fill a Reservoir or assemble native potion equipment. Reward repeat practical tool use with its own fieldwork XP. |
| Locomotion routes | Lay the crossover and prismarine services, demonstrate real underwater assisted travel, then try lumium signalling and both Energy and Fluid transport carts. Keep utility cart variants on a separate route. |
| Integration workshop | Smelt Thermal Rose Gold and obtain configured Steel. Use named native integration outputs in separate optional routes for Auram's supported companion mods, including crops, fuel, alloys, crystallizing and fluids. Place completion of the representative Thermal-owned material work on the chapter capstone. |

### Gameplay XP and ranked adaptations

Award the first meaningful named craft and real tool use, qualifying ore and crop harvests, positive paid batches, generator production, received fluid and underwater breathing. Bulk output counts as one action. Cap repeatable XP by family within the established five-minute gameplay window. Exclude creative, fake players, mere inventory, stalled batches, previews and anonymous machinery. No double credit between discovery and the native event. For machine-bound effects, use the online eligible player who placed the device. Keep that association on the block entity. Existing players can replace a legacy machine to record their ownership, and named saved crafts and existing held gear remain valid evidence where the quest is about obtaining equipment. The recorded operator will earn work XP when their device runs, including legitimate automation.

Learn each power through your own work. Spend 3, 3 and 4 Knowledge, with one Power for the first rank. Use Adapt for the action, Alt + Adapt to choose and Ctrl + Adapt to mute. These powers leave normal tool and machine costs alone.

#### Cold Snap

Finish a Blast Chiller batch. Hold **one** snowball and press Adapt at your chiller to collect a charge. Aim at water and press again to freeze it for up to 20 seconds. At II, sneak + Adapt at a waterfall to lay up to eight spiral steps. At III, press Adapt at your ice to shatter it and push nearby monsters downstream.

#### Heat Exchange

Generate power in your Dynamo. Hold a Fluid Reservoir offhand and press Adapt at the Dynamo. Every 40 RF generated leaves one tick of exhaust, up to 1,600 ticks. Hold raw food and sneak + Adapt to pay its furnace time for one serving. At II, press Adapt at a Blaze Burner under a Create boiler tank to feed it 100 ticks. At III, aim at a parked, loaded cart on straight or climbing rails. Adapt spends the whole reserve (at least 20 ticks) to launch it. A friend with Heat Sink II can fill the same reservoir.

#### Flux Arc

Mine with a charged Fluxbore or Fluxsaw. Each use costs 200 RF. Press Adapt at an ore seam to light up to 24 exposed spaces for 20 seconds. At II aim at an armored monster to shock up to four armored targets. At III aim at an empty machine to draw up to 2,000 FE from an adjacent battery. Connect an output face to an input face.

#### Rain Rail

Water a Thermal crop. With a Watering Can, press Adapt at a parked Fluid Tank Minecart. Face down the strip and repeat at farmland near a rail (up to four blocks horizontally and two vertically). Send the cart past that rail. Each pass waters up to eight crops for 100 mB of water each. At II mark up to four strips, each served by its nearest rail. At III skip fully wet soil. Below 800 mB the cart heads home along straight, level track and draws water from an adjacent tank. Stay within 32 blocks. Mark again after reconnecting or changing dimensions.

#### Reversible Flow

Move fluid through your own Servo. With a Crescent Hammer, press Adapt at its face to drain up to a bucket from an attached machine back into the supply. This pauses the Servo for a minute. Press again to resume early. At II mark a drum with Adapt, then sneak + Adapt at the Servo to flush up to eight buckets. At III mark a second source with sneak + Adapt. Flush again to switch fluids once the line empties. Keep the line loaded, with at most 32 nodes. Filters and tank limits still apply.

#### Air Line

Take a breath aboard a submerged Underwater Minecart. Park it, dismount and press Adapt with a lead to attach a hose. Hold the lead within 16 blocks to draw air. Press again to disconnect. At II, sneak + Adapt to reel yourself back along a clear path. At III another diver can attach their own lead and ride back with you.

Loading tips: `minecraft/kubejs/assets/auram/tips/thermal/`.

Test each rank against native outputs and disabled effects, including partial transfers and failed operations. Exercise fresh discovery, historical crafts, held and selected guides, team payout, all seven routes, each tier and saved state. Inspect a background Journal view at fit-to-view and playing zoom with the regular tooltip and icons. Test without Thermal and with only a subset of its add-ons.

## Reward tables

These tables each draw one stack. The named milestones are the first quests that offer the table in their route. The reward log records other awarding quests.

| Module and tier | Earliest quest | Entries, count × weight |
| --- | --- | --- |
| [Foundation Common](../../minecraft/config/ftbquests/quests/reward_tables/thermal_foundation_common.snbt) | Read the Material Map | Tin Ingot 5 × 5, Lead Ingot 5 × 5, Nickel Ingot 4 × 4, Silver Ingot 4 × 4, Apatite 6 × 4, Cinnabar 4 × 3 |
| [Foundation Rare](../../minecraft/config/ftbquests/quests/reward_tables/thermal_foundation_rare.snbt) | Buffer RF and Fluids | Bronze Ingot 8 × 5, Invar Ingot 6 × 5, Constantan Ingot 6 × 4, Electrum Ingot 6 × 4, Hardened Glass 6 × 3, Redstone Flux Coil 4 × 3 |
| [Foundation Epic](../../minecraft/config/ftbquests/quests/reward_tables/thermal_foundation_epic.snbt) | Tune a Resonant Machine | Signalum Ingot 8 × 5, Lumium Ingot 8 × 5, Enderium Ingot 5 × 4, Signalum Glass 6 × 4, Enderium Glass 4 × 3, Reinforced Integral Components 1 × 2 |
| [Expansion Common](../../minecraft/config/ftbquests/quests/reward_tables/thermal_expansion_common.snbt) | Generate the First RF | Stirling Dynamo 1 × 2, Redstone Flux Coil 4 × 5, Redstone Servo 4 × 4, Machine Frame 2 × 3 |
| [Expansion Rare](../../minecraft/config/ftbquests/quests/reward_tables/thermal_expansion_rare.snbt) | Induct a Useful Alloy | Redstone Furnace 1 × 2, Machine Frame 3 × 5, Flux Efficiency 1 × 3, Rod Cast 1 × 3 |
| [Expansion Epic](../../minecraft/config/ftbquests/quests/reward_tables/thermal_expansion_epic.snbt) | Close the Crafting Loop | Sequential Fabricator 1 × 2, High-Flux RF Coil 1 × 3, Auxiliary Process Sieve 1 × 4, Flux Linkage Amplifier 1 × 4 |
| [Dynamics Common](../../minecraft/config/ftbquests/quests/reward_tables/thermal_dynamics_common.snbt) | Carry RF Through a Fluxduct | Fluxduct 8 × 5, Cured Rubber 8 × 5, Attachment: Redstone Flux Limiter 1 × 3 |
| [Dynamics Rare](../../minecraft/config/ftbquests/quests/reward_tables/thermal_dynamics_rare.snbt) | Extract with a Fluid Servo | Fluiduct 12 × 5, Fluiduct (Windowed) 8 × 4, Attachment: Servo 2 × 3, Attachment: Filter 2 × 2 |
| [Dynamics Epic](../../minecraft/config/ftbquests/quests/reward_tables/thermal_dynamics_epic.snbt) | Move a Larger Fluid Batch | Fluiduct (Windowed) 16 × 5, Attachment: Servo 4 × 3, Attachment: Redstone Flux Limiter 3 × 3, Attachment: Filter 4 × 3 |
| [Cultivation Common](../../minecraft/config/ftbquests/quests/reward_tables/thermal_cultivation_common.snbt) | Prepare a Watering Can | Barley Seeds 8 × 5, Flax Seeds 8 × 5, Radish Seeds 8 × 5, Tomato Seeds 6 × 4, Onion 8 × 3 |
| [Cultivation Rare](../../minecraft/config/ftbquests/quests/reward_tables/thermal_cultivation_rare.snbt) | Harvest Coffee and Tea | Coffee Beans 8 × 4, Tea Seeds 8 × 4, Cheese 8 × 5, Green Bean Pie 4 × 3, Frost Melon Seeds 3 × 2 |
| [Cultivation Epic](../../minecraft/config/ftbquests/quests/reward_tables/thermal_cultivation_epic.snbt) | Bake a Witch’s Food Cake | Witch's Food Cake 2 × 3, Spice Cake 2 × 4, Wheel of Cheese 2 × 4, Green Bean Pie 8 × 4 |
| [Innovation Common](../../minecraft/config/ftbquests/quests/reward_tables/thermal_innovation_common.snbt) | Take a Charged Fluxbore Mining | Redstone Flux Coil 5 × 5, Invar Gear 2 × 5, Redstone Servo 4 × 4 |
| [Innovation Rare](../../minecraft/config/ftbquests/quests/reward_tables/thermal_innovation_rare.snbt) | Carry Portable RF | Flux Capacitor 1 × 3, FluxoMagnet 1 × 3, Stabilized RF Coil 1 × 2, Cured Rubber 12 × 5 |
| [Innovation Epic](../../minecraft/config/ftbquests/quests/reward_tables/thermal_innovation_epic.snbt) | Assemble Both Potion Tools | Potion Infuser 1 × 4, Alchemical Quiver 1 × 4, Reservoir 1 × 3, Alchemical Extender 1 × 3 |
| [Locomotion Common](../../minecraft/config/ftbquests/quests/reward_tables/thermal_locomotion_common.snbt) | Lay the First Crossover | Crossover Rail 12 × 5, minecraft:rail 24 × 5, minecraft:powered_rail 8 × 2 |
| [Locomotion Rare](../../minecraft/config/ftbquests/quests/reward_tables/thermal_locomotion_rare.snbt) | Ride an Underwater Minecart | Prismarine Rail 16 × 5, Prismarine Crossover Rail 8 × 4, Powered Prismarine Rail 8 × 3, Lumium Ingot 3 × 2 |
| [Locomotion Epic](../../minecraft/config/ftbquests/quests/reward_tables/thermal_locomotion_epic.snbt) | Ship RF and Fluid by Minecart | Redstone Flux Minecart 1 × 3, Fluid Tank Minecart 1 × 3, Powered Lumium Rail 16 × 4, Lumium Detector Rail 12 × 4 |
| [Integration Common](../../minecraft/config/ftbquests/quests/reward_tables/thermal_integration_common.snbt) | Alloy Thermal Rose Gold | Rose Gold Ingot 5 × 5, Rose Gold Nugget 12 × 4, Rose Gold Blend 5 × 4, Rose Gold Gear 2 × 2 |
| [Integration Rare](../../minecraft/config/ftbquests/quests/reward_tables/thermal_integration_rare.snbt) | Stock the Steel Form Factor | Steel Ingot 7 × 5, Steel Gear 2 × 3, Rose Gold Plate 6 × 4, Rose Gold Ingot 8 × 4 |
| [Integration Epic](../../minecraft/config/ftbquests/quests/reward_tables/thermal_integration_epic.snbt) | Finish the Integration Material Line | Steel Plate 12 × 5, Rose Gold Plate 12 × 5, Steel Coin 16 × 3, Rose Gold Coin 16 × 3, Steel Gear 4 × 2 |

## Quest ledger

| Order | Dependencies | Personal proof or hardware | XP / Knowledge / Power | Supplies | Reference |
| --- | --- | --- | --- | --- | --- |
| Hold the Thermalpedia (`7B08000000000100`) | — | `discovery` | 8 / 1 / 0 | minecraft:paper ×4 | Installed Thermalpedia and starter recipe |
| Read the Material Map (`7B08000000000200`) | Hold the Thermalpedia | `thermal:wrench` | 14 / 2 / 0 | minecraft:iron_ingot ×4, Foundation Common roll | Thermalpedia and installed Core/Foundation recipes |
| Bring Home Thermal Ores (`7B08000000000300`) | Read the Material Map | `ore/any` | 14 / 2 / 0 | Foundation Common roll | Thermalpedia and installed Core/Foundation recipes |
| Build a Base Alloy Stock (`7B08000000000400`) | Bring Home Thermal Ores | `thermal:bronze_ingot`, `thermal:invar_ingot`, `thermal:electrum_ingot` | 14 / 2 / 0 | Foundation Common roll | Thermalpedia and installed Core/Foundation recipes |
| Sort the Industrial Minerals (`7B08000000000500`) | Bring Home Thermal Ores | `thermal:apatite`, `thermal:cinnabar`, `thermal:sulfur`, `thermal:niter` | 14 / 2 / 0 | Foundation Common roll | Thermalpedia and installed Core/Foundation recipes |
| Hunt the Elementals (`7B08000000000600`) | Bring Home Thermal Ores | `thermal:basalz_rod`, `thermal:blitz_rod`, `thermal:blizz_rod` | 22 / 4 / 0 | — | Thermalpedia and installed Core/Foundation recipes |
| Frame the Workshop (`7B08000000000700`) | Build a Base Alloy Stock | `thermal:machine_frame`, `thermal:rf_coil` | 14 / 2 / 0 | Foundation Common roll | Thermalpedia and installed Core/Foundation recipes |
| Buffer RF and Fluids (`7B08000000000800`) | Frame the Workshop | `thermal:energy_cell`, `thermal:fluid_cell` | 22 / 4 / 0 | Foundation Rare roll | Thermalpedia and installed Core/Foundation recipes |
| Set Up the Service Bench (`7B08000000000900`) | Buffer RF and Fluids | `thermal:tinker_bench`, `thermal:charge_bench` | 22 / 4 / 0 | Foundation Rare roll | Thermalpedia and installed Core/Foundation recipes |
| Refine the Advanced Alloys (`7B08000000000B00`) | Frame the Workshop | `thermal:signalum_ingot`, `thermal:lumium_ingot`, `thermal:enderium_ingot` | 22 / 4 / 0 | Foundation Rare roll | Thermalpedia and installed Core/Foundation recipes |
| Upgrade the Transparent Parts (`7B08000000000C00`) | Refine the Advanced Alloys | `thermal:obsidian_glass`, `thermal:lumium_glass`, `thermal:signalum_glass`, `thermal:enderium_glass` | 22 / 4 / 0 | Foundation Rare roll | Thermalpedia and installed Core/Foundation recipes |
| Tune a Resonant Machine (`7B08000000000D00`) | Upgrade the Transparent Parts | `thermal:upgrade_augment_1`, `thermal:upgrade_augment_2`, `thermal:upgrade_augment_3`, `thermal:machine_efficiency_augment` | 31 / 6 / 0 | Foundation Epic roll | Thermalpedia and installed Core/Foundation recipes |
| Collect a Tree Fluid (`7B08000000000E00`) | Read the Material Map | `thermal:device_tree_extractor`, `device/tree_extraction` | 14 / 2 / 0 | minecraft:bucket ×2, Foundation Common roll | Thermalpedia and installed Core/Foundation recipes |
| Make Cured Rubber (`7B08000000000F00`) | Collect a Tree Fluid | `thermal:rubber`, `thermal:cured_rubber` | 14 / 2 / 0 | Foundation Common roll | Thermalpedia and installed Core/Foundation recipes |
| Capture Water and Stone (`7B08000000001000`) | Collect a Tree Fluid | `thermal:device_water_gen`, `thermal:device_rock_gen` | 22 / 4 / 0 | Foundation Rare roll | Thermalpedia and installed Core/Foundation recipes |
| Set Up the Utility Devices (`7B08000000001100`) | Capture Water and Stone | `thermal:device_collector`, `thermal:device_fisher`, `thermal:device_hive_extractor` | 22 / 4 / 0 | Foundation Rare roll | Thermalpedia and installed Core/Foundation recipes |
| Recycle, Compost and Recover (`7B08000000001200`) | Set Up the Utility Devices | `thermal:device_xp_condenser`, `thermal:device_composter`, `thermal:device_nullifier`, `thermal:xp_storage_augment` | 31 / 6 / 0 | Foundation Epic roll | Thermalpedia and installed Core/Foundation recipes |
| Generate the First RF (`7B08000000001300`) | Hold the Thermalpedia | `thermal:dynamo_stirling`, `generation/dynamo_stirling` | 14 / 2 / 0 | Expansion Common roll | Expansion recipes and native batch or fuel handling |
| Finish a Powered Smelt (`7B08000000001400`) | Generate the First RF | `thermal:machine_furnace`, `batch/machine_furnace` | 14 / 2 / 0 | Redstone Servo ×4, Expansion Common roll | Expansion recipes and native batch or fuel handling |
| Crush an Ore Batch (`7B08000000001500`) | Finish a Powered Smelt | `thermal:machine_pulverizer`, `batch/machine_pulverizer` | 14 / 2 / 0 | Expansion Common roll | Expansion recipes and native batch or fuel handling |
| Cut Logs at Scale (`7B08000000001600`) | Crush an Ore Batch | `thermal:machine_sawmill`, `batch/machine_sawmill` | 14 / 2 / 0 | Expansion Common roll | Expansion recipes and native batch or fuel handling |
| Induct a Useful Alloy (`7B08000000001700`) | Crush an Ore Batch | `thermal:machine_smelter`, `batch/machine_smelter` | 22 / 4 / 0 | Expansion Rare roll | Expansion recipes and native batch or fuel handling |
| Press Gears and Coins (`7B08000000001800`) | Induct a Useful Alloy | `thermal:machine_press`, `thermal:press_gear_die`, `thermal:press_coin_die`, `batch/machine_press` | 22 / 4 / 0 | Expansion Rare roll | Expansion recipes and native batch or fuel handling |
| Separate a Mixed Ingredient (`7B08000000001900`) | Induct a Useful Alloy | `thermal:machine_centrifuge`, `batch/machine_centrifuge` | 22 / 4 / 0 | Expansion Rare roll | Expansion recipes and native batch or fuel handling |
| Turn Items into Process Fluid (`7B08000000001A00`) | Finish a Powered Smelt | `thermal:machine_crucible`, `batch/machine_crucible` | 14 / 2 / 0 | Expansion Common roll | Expansion recipes and native batch or fuel handling |
| Cast a Solid Component (`7B08000000001B00`) | Turn Items into Process Fluid | `thermal:machine_chiller`, `thermal:chiller_ingot_cast`, `batch/machine_chiller` | 22 / 4 / 0 | Expansion Rare roll | Expansion recipes and native batch or fuel handling |
| Crystallize a Fluid Feed (`7B08000000001C00`) | Cast a Solid Component | `thermal:machine_crystallizer`, `batch/machine_crystallizer` | 22 / 4 / 0 | Expansion Rare roll | Expansion recipes and native batch or fuel handling |
| Recover Products from Pyrolysis (`7B08000000001D00`) | Turn Items into Process Fluid | `thermal:machine_pyrolyzer`, `batch/machine_pyrolyzer` | 22 / 4 / 0 | Expansion Rare roll | Expansion recipes and native batch or fuel handling |
| Separate Useful Fluids (`7B08000000001E00`) | Recover Products from Pyrolysis | `thermal:machine_refinery`, `batch/machine_refinery` | 22 / 4 / 0 | Expansion Rare roll | Expansion recipes and native batch or fuel handling |
| Fill or Coat Items (`7B08000000001F00`) | Separate Useful Fluids | `thermal:machine_bottler`, `batch/machine_bottler` | 22 / 4 / 0 | Expansion Rare roll | Expansion recipes and native batch or fuel handling |
| Brew an Alchemical Fluid (`7B08000000002000`) | Fill or Coat Items | `thermal:machine_brewer`, `batch/machine_brewer` | 22 / 4 / 0 | Expansion Rare roll | Expansion recipes and native batch or fuel handling |
| Grow a Repeatable Harvest (`7B08000000002100`) | Finish a Powered Smelt | `thermal:machine_insolator`, `batch/machine_insolator` | 22 / 4 / 0 | Expansion Rare roll | Expansion recipes and native batch or fuel handling |
| Close the Crafting Loop (`7B08000000002200`) | Press Gears and Coins | `thermal:machine_crafter`, `batch/machine_crafter` | 31 / 6 / 0 | Expansion Epic roll | Expansion recipes and native batch or fuel handling |
| Copy a Working Machine Setup (`7B08000000002300`) | Close the Crafting Loop | `thermal:redprint`, `thermal:side_config_augment`, `thermal:rs_control_augment` | 31 / 6 / 0 | Expansion Epic roll | Expansion recipes and native batch or fuel handling |
| Run a Magmatic Dynamo (`7B08000000002400`) | Generate the First RF | `thermal:dynamo_magmatic`, `generation/dynamo_magmatic` | 22 / 4 / 0 | — | Expansion recipes and native batch or fuel handling |
| Burn a Liquid Fuel (`7B08000000002500`) | Run a Magmatic Dynamo | `thermal:dynamo_compression`, `generation/dynamo_compression` | 22 / 4 / 0 | — | Expansion recipes and native batch or fuel handling |
| Convert Coinage to Power (`7B08000000002600`) | Generate the First RF | `thermal:dynamo_numismatic`, `generation/dynamo_numismatic` | 22 / 4 / 0 | — | Expansion recipes and native batch or fuel handling |
| Select a Gem Fuel (`7B08000000002700`) | Convert Coinage to Power | `thermal:dynamo_lapidary`, `generation/dynamo_lapidary` | 22 / 4 / 0 | — | Expansion recipes and native batch or fuel handling |
| Use Surplus Food for Energy (`7B08000000002800`) | Generate the First RF | `thermal:dynamo_gourmand`, `generation/dynamo_gourmand` | 22 / 4 / 0 | — | Expansion recipes and native batch or fuel handling |
| Recover Energy from Enchantments (`7B08000000002900`) | Use Surplus Food for Energy | `thermal:dynamo_disenchantment`, `generation/dynamo_disenchantment` | 22 / 4 / 0 | — | Expansion recipes and native batch or fuel handling |
| Carry RF Through a Fluxduct (`7B08000000002A00`) | Hold the Thermalpedia | `thermal:energy_duct`, `energy/fluxduct` | 14 / 2 / 0 | Dynamics Common roll | Dynamics attachment, grid or buffer behavior |
| Budget Power at an Attachment (`7B08000000002B00`) | Carry RF Through a Fluxduct | `thermal:energy_limiter_attachment` | 14 / 2 / 0 | Dynamics Common roll | Dynamics attachment, grid or buffer behavior |
| Build a Visible Fluid Line (`7B08000000002C00`) | Carry RF Through a Fluxduct | `thermal:fluid_duct`, `thermal:fluid_duct_windowed` | 14 / 2 / 0 | Dynamics Common roll | Dynamics attachment, grid or buffer behavior |
| Extract with a Fluid Servo (`7B08000000002D00`) | Build a Visible Fluid Line | `thermal:servo_attachment`, `fluid/servo` | 22 / 4 / 0 | Fluiduct (Windowed) ×6, Dynamics Rare roll | Dynamics attachment, grid or buffer behavior |
| Restrict the Line by Fluid (`7B08000000002E00`) | Extract with a Fluid Servo | `thermal:filter_attachment` | 22 / 4 / 0 | Dynamics Rare roll | Dynamics attachment, grid or buffer behavior |
| Move a Larger Fluid Batch (`7B08000000002F00`) | Extract with a Fluid Servo | `thermal:turbo_servo_attachment`, `fluid/turbo` | 31 / 6 / 0 | Dynamics Epic roll | Dynamics attachment, grid or buffer behavior |
| Latch an Item Buffer (`7B08000000003000`) | Restrict the Line by Fluid | `thermal:item_buffer` | 31 / 6 / 0 | Dynamics Epic roll | Dynamics attachment, grid or buffer behavior |
| Prepare a Watering Can (`7B08000000003100`) | Hold the Thermalpedia | `thermal:watering_can` | 14 / 2 / 0 | Cultivation Common roll | Cultivation crop or item behavior and recipes |
| Work a Living Thermal Plot (`7B08000000003200`) | Prepare a Watering Can | `water/crops`, `harvest/any` | 14 / 2 / 0 | Phyto-Gro ×5, Cultivation Common roll | Cultivation crop or item behavior and recipes |
| Plant a Mixed Kitchen Garden (`7B08000000003300`) | Work a Living Thermal Plot | `thermal:tomato`, `thermal:bell_pepper`, `thermal:onion`, `thermal:strawberry` | 14 / 2 / 0 | Cultivation Common roll | Cultivation crop or item behavior and recipes |
| Harvest Coffee and Tea (`7B08000000003400`) | Plant a Mixed Kitchen Garden | `thermal:tea`, `thermal:coffee_seeds` | 22 / 4 / 0 | Cultivation Rare roll | Cultivation crop or item behavior and recipes |
| Make a Cultivation Meal (`7B08000000003500`) | Plant a Mixed Kitchen Garden | `thermal:cheese_wedge`, `thermal:green_bean_pie` | 22 / 4 / 0 | Cultivation Rare roll | Cultivation crop or item behavior and recipes |
| Grow Frost Melon (`7B08000000003600`) | Work a Living Thermal Plot | `thermal:frost_melon_slice` | 22 / 4 / 0 | Cultivation Rare roll | Cultivation crop or item behavior and recipes |
| Cultivate Unusual Mushrooms (`7B08000000003700`) | Grow Frost Melon | `thermal:redstone_mushroom_spores`, `thermal:glowstone_mushroom_spores` | 22 / 4 / 0 | — | Cultivation crop or item behavior and recipes |
| Bake a Witch’s Food Cake (`7B08000000003800`) | Make a Cultivation Meal | `thermal:potion_cake`, `thermal:spice_cake` | 31 / 6 / 0 | Cultivation Epic roll | Cultivation crop or item behavior and recipes |
| Take a Charged Fluxbore Mining (`7B08000000003900`) | Hold the Thermalpedia | `thermal:flux_drill`, `tool/mined` | 14 / 2 / 0 | Innovation Common roll | Innovation item behavior and recipes |
| Use a Fluxsaw on Timber (`7B08000000003A00`) | Take a Charged Fluxbore Mining | `thermal:flux_saw` | 14 / 2 / 0 | Innovation Common roll | Innovation item behavior and recipes |
| Carry Portable RF (`7B08000000003B00`) | Use a Fluxsaw on Timber | `thermal:flux_capacitor`, `thermal:flux_magnet` | 22 / 4 / 0 | Innovation Rare roll | Innovation item behavior and recipes |
| Fill a Portable Reservoir (`7B08000000003C00`) | Carry Portable RF | `thermal:fluid_reservoir` | 22 / 4 / 0 | Innovation Rare roll | Innovation item behavior and recipes |
| Assemble Both Potion Tools (`7B08000000003D00`) | Fill a Portable Reservoir | `thermal:potion_infuser`, `thermal:potion_quiver` | 31 / 6 / 0 | minecraft:glass_bottle ×16, Innovation Epic roll | Innovation item behavior and recipes |
| Lay the First Crossover (`7B08000000003E00`) | Hold the Thermalpedia | `thermal:crossover_rail`, `placed/crossover_rail` | 14 / 2 / 0 | Locomotion Common roll | Locomotion recipes and cart behavior |
| Waterlog a Track Segment (`7B08000000003F00`) | Lay the First Crossover | `thermal:prismarine_rail`, `placed/prismarine_rail` | 14 / 2 / 0 | Locomotion Common roll | Locomotion recipes and cart behavior |
| Ride an Underwater Minecart (`7B08000000004000`) | Waterlog a Track Segment | `thermal:underwater_minecart`, `cart/travel` | 22 / 4 / 0 | Prismarine Rail ×12, Locomotion Rare roll | Locomotion recipes and cart behavior |
| Signal a Route with Lumium (`7B08000000004100`) | Lay the First Crossover | `thermal:lumium_rail`, `thermal:lumium_detector_rail`, `thermal:lumium_activator_rail` | 22 / 4 / 0 | Locomotion Rare roll | Locomotion recipes and cart behavior |
| Ship RF and Fluid by Minecart (`7B08000000004200`) | Signal a Route with Lumium | `thermal:energy_minecart`, `thermal:fluid_minecart` | 31 / 6 / 0 | Locomotion Epic roll | Locomotion recipes and cart behavior |
| Review the Utility Cart Catalog (`7B08000000004300`) | Ship RF and Fluid by Minecart | `thermal:phyto_tnt_minecart` | 22 / 4 / 0 | — | Locomotion recipes and cart behavior |
| Alloy Thermal Rose Gold (`7B08000000004400`) | Hold the Thermalpedia | `thermal:rose_gold_ingot`, `integration/thermal:rose_gold_ingot` | 14 / 2 / 0 | Integration Common roll | Integration conditional recipes |
| Stock the Steel Form Factor (`7B08000000004500`) | Alloy Thermal Rose Gold | `thermal:steel_ingot`, `thermal:steel_gear` | 22 / 4 / 0 | Integration Rare roll | Integration conditional recipes |
| Finish the Integration Material Line (`7B08000000004600`) | Stock the Steel Form Factor | `thermal:rose_gold_plate`, `thermal:steel_plate`, `thermal:rose_gold_coin`, `thermal:steel_coin` | 31 / 6 / 0 | Integration Epic roll | Integration conditional recipes |
| Bottle a Create Recipe (`7B08000000004700`) | Alloy Thermal Rose Gold | `integration/create:builders_tea` | 22 / 4 / 0 | — | Integration conditional recipes |
| Grow Farmer’s Delight Cabbage (`7B08000000004800`) | Alloy Thermal Rose Gold | `integration/farmersdelight:cabbage` | 22 / 4 / 0 | — | Integration conditional recipes |
| Propagate an Essence Crop (`7B08000000004900`) | Grow Farmer’s Delight Cabbage | `integration/mysticalagriculture:air_essence` | 22 / 4 / 0 | — | Integration conditional recipes |
| Grow a Quark Tree Supply (`7B08000000004A00`) | Grow Farmer’s Delight Cabbage | `integration/quark:ancient_log` | 22 / 4 / 0 | — | Integration conditional recipes |
| Propagate Biomes O’ Plenty Flowers (`7B08000000004B00`) | Grow Farmer’s Delight Cabbage | `integration/biomesoplenty:blue_hydrangea` | 22 / 4 / 0 | — | Integration conditional recipes |
| Produce Quartz Enriched Iron (`7B08000000004C00`) | Stock the Steel Form Factor | `integration/refinedstorage:quartz_enriched_iron` | 22 / 4 / 0 | — | Integration conditional recipes |
| Crystallize Mekanism Fluorite (`7B08000000004D00`) | Stock the Steel Form Factor | `integration/mekanism:fluorite_gem` | 22 / 4 / 0 | — | Integration conditional recipes |
| Smelt Tinkers’ Slimesteel (`7B08000000004E00`) | Produce Quartz Enriched Iron | `integration/tconstruct:slimesteel_ingot` | 22 / 4 / 0 | — | Integration conditional recipes |
| Plan a Biodiesel Fuel Line (`7B08000000004F00`) | Stock the Steel Form Factor | `immersiveengineering:biodiesel_bucket` | 22 / 4 / 0 | — | Integration conditional recipes |
| Qualify the Thermal Workshop (`7B08000000005000`) | Tune a Resonant Machine | `batch/machine_crafter`, `generation/any`, `fluid/turbo`, `harvest/any`, `tool/mined`, `cart/travel`, `integration/thermal:rose_gold_ingot` | 44 / 8 / 1 | Resonant Integral Components ×1, Enderium Ingot ×8, Foundation Epic roll | Thermalpedia and installed Core/Foundation recipes |

The Journal awards 1674 Thermodynamics XP, 295 Knowledge, and 1 Power across the chapter.

Thirty original [Thermal Series tips](../../minecraft/kubejs/assets/auram/tips/thermal) cover the workshop, tools, transport, crops and rails. [Thermal Series Journal chapter](../../minecraft/config/ftbquests/quests/chapters/thermal.snbt)

## Build and playtest (before the redesign)

AuramCore 1.0.200 passed all 144 build tests. An isolated Forge 47.4.10 dedicated test loaded the seven Thermal modules and Auram’s nine supported partner mods. It verified that a saved hammer craft and the native held Thermalpedia open the chapter and that an unrelated guide and incidental Tin leave it hidden. Actual survival placement assigned ownership to the tested equipment. The fixture ran Thermal’s native Furnace and Smelter processing, Stirling fuel consumption and Fluxduct delivery, Arboreal Extractor output, paid Fluxbore and Fluxsaw mining, Watering Can and mature crop work, Servo fills, and Underwater Minecart air logic. Empty or unpowered machines, blank plot watering, and a full incompatible fluid receiver stayed ineligible for the respective proofs. The partner checks included actual Thermal Rose Gold and Tinkers’ Slimesteel output, with nine named compatibility recipes loaded.

For rank comparisons the Furnace used 2,000 RF at stock settings and 1,900, 1,800, and 1,700 across ranks I–III. One Stirling coal payment yielded a 24,000 RF native budget, increased to 25,200, 26,400, and 27,600. The Fluxbore and Fluxsaw used 200 RF stock, with ranked costs of 190, 180, and 170. Watering costs moved from 100 mB to 90, 80, and 70 mB on a Thermal plot. The Turbo Servo’s 1,000 mB request became 1,080, 1,160, and 1,240 and still respected a 39 mB receiver. Submerged Reserve consumed 886, 776, and 692 units across three sets of 1,000 fixture calls to the native breathing branch. Disabling each adaptation restored its stock behavior. Separate isolated boots also passed with only Foundation and with Thermal absent.

The dedicated quest test supplied equipment and staged 29 further fieldwork signals to check the full quest graph. All 80 nodes completed. The player and teammate received their own automatic receipts for 161 Adapt rewards, including the capstone’s Power. Repeated claims left XP unchanged. All 21 weighted tables loaded with positive weights and valid items. The player manually claimed 61 loot rolls plus the chapter’s fixed items. A dedicated restart retained the capstone, rank III on all six adaptations, personal fieldwork proofs, and the persisted placer of the tested Furnace.

The muted background client opened the Thermalpedia using the real Akashic Tome transformation, then opened the same guide in Patchouli. In the read-only Journal, the welcome and immediate options appeared while the capstone remained hidden. The full map fit the viewport, and the Dynamics cluster remained readable at play zoom. The Servo quest’s native task and Crescent Hammer reward icons, title and wrapped instructions rendered correctly. The same client loaded all 30 authored tips alongside its 81 stock tips.

- [Journal overview](/private/tmp/auram-thermodynamics-qa/client-release200/screenshots/thermodynamics-overview.png)
- [Dynamics cluster](/private/tmp/auram-thermodynamics-qa/client-release200/screenshots/thermodynamics-dynamics-cluster.png)
- [Servo quest and reward icons](/private/tmp/auram-thermodynamics-qa/client-release200/screenshots/thermodynamics-detail.png)
- [Native Thermalpedia](/private/tmp/auram-thermodynamics-qa/client-release200/screenshots/thermodynamics-native-field-guide.png)
