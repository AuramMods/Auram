# PneumaticCraft in Auram

## Installed releases and configuration

Auram ships PneumaticCraft: Repressurized 6.0.22 for Forge 1.20.1. The installed SHA-256 is `d33c6d8ca709ba9b5b238b8919a06c2b2dc3903535f452aac965a15d01713d43`, matching the distributed CurseForge jar. The relevant source tag is `v6.0.22` at `1a670d58294d7aaa9dfd84569d8ac6981bf6ab8a`. The jar contains 425 recipes, 424 advancements including recipe unlocks, 235 English Patchouli entries and categories, 55 tag definitions and no Tips resources. Auram uses Patchouli 84.1. [Distribution](https://www.curseforge.com/minecraft/mc-mods/pneumaticcraft-repressurized/files/7307654) · [Exact source](https://github.com/TeamPneumatic/pnc-repressurized/tree/1a670d58294d7aaa9dfd84569d8ac6981bf6ab8a).

Applied Pneumatics 1.0.6 is installed with Applied Energistics 2 15.4.10 and MEGA Cells 2.4.6. Its SHA-256 is `5df84cc30d69f37ff351d97c4a9c30e26b17e156de757a5bbad4d2c612e18231`. Its 56 recipe definitions include conditional MEGA components. The published 1.0.6 Forge build and the source revision both describe the same Wrench removal fix and version. The exact stack booted together on Forge 47.4.10 with the pack settings. [Applied Pneumatics distribution](https://modrinth.com/mod/applied-pneumatics/version/j3swJKFc) · [Forge 1.20.1 source](https://github.com/Frostbite-time/AppliedPneumatics-1.21.1/tree/48d15fbcc8bbe3b7ff2d4d9d7264e3641dd5930e).

The official guide is `patchouli:guide_book` with `patchouli:book = "pneumaticcraft:book"` under the normal `pneumaticcraft` alias in Auram's Book of Holding. The pack's commented stage does not restrict the mod. Its separate Quantum Quarry recipe consumes Upgrade Matrices. The installed scripts leave the normal PneumaticCraft path intact. The pack enables oil and dungeon loot generation and leaves all Programmer puzzle types available. Relevant defaults include 10 bar for Pressurized Spawners, 3 bar for Logistics Modules, 1,000 mL per full Manual Compressor cycle with 0.1 exhaustion per downstroke, and 12 mL per tick per Jet Boots Upgrade. Its Micromissiles damage entities under the configured in-game rules, with terrain damage and fires disabled. [Book of Holding](../../minecraft/scripts/tome.zs) · [Quarry recipe](../../minecraft/scripts/quarry.zs) · [Common settings](../../minecraft/config/pneumaticcraft-common.toml).

## Air, startup and circuit manufacture

| System | Exact behavior and working evidence |
| --- | --- |
| Compressed Iron | The initial Minecraft explosion recipe takes normal Iron Ingots and applies a nominal 20% random loss. The native handler replaces the actual dropped stack with the recipe result, interrupting the explosion's effect on that item. A formed Pressure Chamber can compress Iron Ingots at 2 bar without the explosion recipe's loss. Jobs at 1 bar include Compressed Stone, and a normal Empty PCB batch requires 1.5 bar. |
| First air supply | Pressure Tubes carry pressurized air and connect with facing-port rules. A coal Air Compressor supplies early pressure. The Manual Compressor can help at a small station without fuel. Its native cooldown, partial pressure progress, distinct return stroke and full reservoir behavior still apply. Use a Manometer, a Safety Module and a regulator. The default Regulator Module permits 4.9 bar on its narrow side and lowers that limit with a redstone signal. |
| Pressure tiers | The guide's nominal working ratings are 5, 10 and 20 bar for base, reinforced and advanced components. The source tracks pressure as stored air divided by volume, in gauge units. The stock critical and maximum values provide headroom before failures. Teach the normal rating and read each device's actual pressure limit. Use a regulator when feeding a lower-rated branch. A Volume Upgrade changes air capacity and the pressure reached by a given amount of added air. |
| Multiblock chamber | Build a hollow 3–5 block cube. Edges and corners use walls or chamber glass. A face carries at least one Valve, or an optional correctly oriented Interface. A native formed valve scans its enclosed ItemEntities and input storage, then checks real pressure and whether every output fits before its committed recipe. Input and output Interfaces support automatic loading and unloading and have filters and sided controls. A chamber can also support useful non-metal recipes and configured enchanting or disenchanting. |
| Heat and oil | Locate actual Oil using worldgen and the Seismic Sensor. The Refinery Controller and two to four Outputs process it at at least 373 K, around 100 °C. Per 10 mB, two Outputs yield 4 mB Diesel and 2 mB LPG. Three yield 2 Diesel, 3 Kerosene and 2 LPG. Four add 3 Gasoline for a total yield of 10 mB. Read the product tanks and maintain real heat through Heat Pipes, insulation or the applicable static source. |
| Plastic and components | The Thermopneumatic Processing Plant uses 100 mB LPG and Coal at 373 K for 1,000 mB Plastic. At the same minimum heat, 100 mB Biodiesel and Charcoal form an alternate route. A Heat Frame cools a bucket's worth at 273 K or below into Plastic, with a colder temperature bonus. The same Plant turns Diesel or Biodiesel and Redstone into Lubricant. The manual recommends using Heat Sinks, Heat Pipes, thermal insulation, a Vortex Tube and the redstone controls where appropriate. |
| Renewables | The Plant makes Yeast Culture from Water and a Mushroom between 303 and 333 K. Feed appropriate crops or Sugar with the Culture for Ethanol. Squeezing Seeds or crops in a Plant with 2 bar produces Vegetable Oil. The Fluid Mixer commits 25 mB Vegetable Oil plus 25 mB Ethanol at 2 bar, and the 300-tick recipe yields 50 mB Biodiesel and Glycerol. Sourdough and recipe alternatives make a useful side branch. |
| First circuit | Buy a PCB Blueprint through Amadron, normally the permanent offer of 8 emeralds. The Pressure Chamber supplies Empty PCBs, Capacitors, Transistors and Etching Acid. The UV Light Box uses real air above its 1 bar threshold. It progresses quickly early and more slowly near 100% exposure, so the native guide budgets up to ten minutes without upgrades. Etch the exposed board, then combine an Unassembled PCB with its Capacitors and Transistors. An early low exposure carries a failure chance. The Etching Tank and fully exposed boards provide the controlled batch route. |
| Assembly | At 3.5 bar or above, the native Assembly Controller sequences adjacent platform, input/output units, and the drill or laser required by its Amadron Program. The physical machine takes materials and exposes the completed output through its proper export unit. The Laser can etch the Empty PCB and produce Advanced Tubes from Valves. The Drill produces Valves and a Netherite Drill Bit. The Pressure Chamber can make Solar Wafers, and the assembly system gives them a route to Solar Cells. |

The item definitions and recipe JSONs confirm material identifiers, pressures, quantities, and dependencies. The matched source distinguishes the output simulations from actual native changes. [Installed guide source](https://github.com/TeamPneumatic/pnc-repressurized/tree/1a670d58294d7aaa9dfd84569d8ac6981bf6ab8a/src/main/resources/assets/pneumaticcraft/patchouli_books/book/en_us) · [Native pressure chamber](https://github.com/TeamPneumatic/pnc-repressurized/blob/1a670d58294d7aaa9dfd84569d8ac6981bf6ab8a/src/main/java/me/desht/pneumaticcraft/common/block/entity/PressureChamberValveBlockEntity.java).

## Automation, equipment and extension routes

| System | Exact behavior and working evidence |
| --- | --- |
| Air production and monitoring | Combustion, Liquid, advanced, Flux, Solar, Thermal and Electrostatic Compressors all have separate energy sources. The relevant temperature gradients, sky access, liquid fuels or charge rates are visible through native diagnostics. Air Grates, Redstone Modules, pressure gauges, junctions, Flow Detectors and Thermostat Modules supply useful controls. The Dynamo converts a pressurized air supply into FE. |
| Tools and armor | A Charging Station fills an Air Canister or supported pressurizable tool. A Pneumatic Wrench configures machines. The Jackhammer can equip different drill bits and paid modes. Its ordinary committed managed block break uses a base 50 mL. Pneumatic Armor upgrades add HUDs, Jet Boots, supplies and other functions. Flight, sustained guarding, repair and magnet functionality have separate costs and triggers. An actual Jet Boots claim follows charged equipment starting the native flight behavior. |
| Logistics and programmable robots | Supply pressure to a Drone and define its work through the Programmer. A native upload validates and withdraws the puzzle-piece difference from adjacent inventories or the player and returns excess pieces from a replaced program. Actual actions happen later through each widget's runtime. External programs, loops, coordinates, safe waits and conditions let a program handle bounded areas. Logistics Frames mark provider, requester and storage behavior for items and fluids. A Logistics Drone or Module executes a real transfer only if the destination can accept it. Charge schedules and an owner determine reasonable gameplay attribution. |
| Amadron and applied integration | Bind an Amadron Tablet to a suitable inventory or tank. A server-accepted offer sends a collection drone and a delivery drone. The native order costs and actual output should be checked separately from previewing a trade. Applied Pneumatics adds air cells and portable cells, charged by the ME Pressure Interface, heat and air P2P tunnels, and a Temperature Interface that consumes both stored air and AE power. A Pressure Chamber makes a standard Air Cell Shell at 4 bar or the installed MEGA Shell at 4.95 bar. Automated Amadron uses a station, its pattern/upgrade, an active ME grid, and the offer's actual inputs. |
| Utilities and spawning | A supported negative pressure network runs the Vacuum Trap. Read the Spawner Core's captured contents before inserting it into a configured 10-bar Pressurized Spawner. An incomplete core can use air without producing a spawn. A Spawner Extractor offers a separate route from a naturally generated spawner. The Aerial Interface, elevators, pneumatic doors, Kerosene Lamps, Heat Frames, Smart and Reinforced Chests, transfer devices, sensors, Crop Supports and control equipment form related utility routes. Start with small native examples showing power, a controlled input and an observable result. |

The three release sources to consult for personal receipts are native tool usage, successful machine commit paths and owner-aware Drone runtime. A simulated craft, a prepared Programmer layout, and a passive refrigerator or automatic dispenser do not by themselves identify the player who supplied a successful operation. Check durable native milestone triggers individually before using them for a returning player. Several advancement paths are inventory achievements that confirm possession. [Native Programmer](https://github.com/TeamPneumatic/pnc-repressurized/blob/1a670d58294d7aaa9dfd84569d8ac6981bf6ab8a/src/main/java/me/desht/pneumaticcraft/common/block/entity/ProgrammerBlockEntity.java) · [Applied Pneumatics recipe source](https://github.com/Frostbite-time/AppliedPneumatics-1.21.1/tree/48d15fbcc8bbe3b7ff2d4d9d7264e3641dd5930e).

## Pneumatics design

Register `auram:pneumatics` with the Pressure Gauge as its icon. Discover it by holding the exact PneumaticCraft guide in either hand, including the transformed Book of Holding, by crafting a Pressure Tube, basic Air Compressor, Manual Compressor, or Manometer, or by personally completing native PneumaticCraft work. Reconcile returning players from durable craft statistics and native evidence for chamber formation, a charged Wrench in use, or flight. An unrelated Patchouli guide and a loose Compressed Iron Ingot leave the chapter hidden.

### Journal map

| Cluster | Starter fieldwork | Advanced fieldwork |
| --- | --- | --- |
| Pressure workshop | Compress iron, form the chamber and read the Manometer while running a basic compressor. | Control a lower-rated branch, power both sides of the chamber, compare reinforced and advanced pressure networks, and process chamber materials. |
| Oil, heat and renewables | Locate Oil, run real heat to the Refinery and collect a basic cut. | Tune heat and cooling, make Plastic and Lubricant, and build a renewable Vegetable Oil, Ethanol and Biodiesel loop. |
| Circuit manufacturing and trade | Bind the Amadron inventory, obtain the PCB Blueprint, expose a board and etch it. | Run a paid Assembly Program through its actual robot units, compare drill and laser outputs, and commission the pressure and circuit workshop. |
| Drones and logistics | Write a valid starter program and execute a physical inventory action with a charged Drone. | Separate pickup, placement and routing exercises, configure provider and requester Frames, then commission an owned automated route. |
| Tools, protection and utilities | Charge a canister and tool, carry a Wrench charged to at least 3 bar, and try the actual Jackhammer and upgraded boots. | Explore armor HUD, pressure-regulated flight, the Spawner kit, thermal frames, sensors and pressure-controlled utility blocks. |
| Applied Pneumatics | Make a standard Chamber housing and connect an ME Pressure Interface to the resulting cell. | Route air and heat, test the paid Temperature Interface, and configure an Amadron process station and a MEGA upgrade. The base chapter's capstones have no ME dependency. |

Keep Air, Heat, Electronics, Drones, Tools, and Applied Pneumatics in readable spatial sections. Put Power on two commissioning quests that require distinct native work. Budget Common for compressed building supplies and basic tube route stock, Rare for already attainable circuit materials and fuel-loop components, and Epic for useful stocked lines and stable repeat materials. The inventory goals cover possession where it is the useful milestone. Native fieldwork gates check a receipt when the objective concerns real operation. Journal claim and Adapt assignment remain personal.

### Adaptations and server evidence

Set **Adapt action** in Controls. The default is `;`. Tap it to use the selected power. Hold Alt and tap to cycle powers, or Ctrl and tap to hide or show hints. On Mac, use Option and Command respectively. Crouching doesn't change the selection. Ordinary item use still works.

Earn each unlock yourself. The Journal can stay closed. Ranks cost 3, 3 and 4 Knowledge before modifiers. Each power uses one Power slot across all ranks. These powers replace the old bonuses and retain the save keys under `auram:pneumatics/`. The equipment still pays its native costs.

| Power and save key | Personal unlock | I | II adds | III adds |
| --- | --- | --- | --- | --- |
| Compressed Vent `pump_technique` | Finish a full Manual Compressor cycle that adds air. | Hold a canister or wear pneumatic armor. Aim and tap to spend 50 mL from one tank. The jet clears smoke and blowing sand for 1 second, up to 8 blocks or the first wall. Fire again when it ends. | Sweep loose items and incoming arrows aside. | Hold the key and stay within one block to keep the lane open. After the first second, pay 10 mL every 0.2 seconds. Release to stop bracing. |
| Pressure Print `photolithography` | Load a board into a UV Light Box and stay nearby until exposure finishes. | Aim an exposed Empty PCB at a tube within 5 blocks and tap. Check up to 64 connected tubes within 32 blocks for leaks. | Aim at a Safety Valve and tap to lay one board down. It vents spikes for 60 seconds or until you pick it up. | Lay boards on two connected valves to vent branches above 90% of their danger pressure. |
| Buddy Hose `charge_coupler` | Load a tool into a Charging Station and let it take air. Charging a canister alone doesn't count. | Hold a canister in your main hand and tap to send up to 250 mL to your other tool or suit. Aim at a pilot holding a feather within 3 blocks for their main-hand tool or suit. | Tap to clip or release a consenting pilot or your own Drone. The hose sends up to 250 mL per second within 8 blocks and in sight. | Tap with a redstone torch in your other hand to cycle the reserve through 500 mL, 1,000 mL and off. With a reserve, refill a clipped suit below 1 bar from your carried canisters. |
| Air Chisel `efficient_drill` | Break a block with a Jackhammer that spends air. | Aim the Jackhammer and tap to raise a solid block one space for 100 mL. Tap the raised block within 10 seconds to lower it for free. | Tap with a stick in your other hand to slide it right for 50 mL. | Aim at the left end of a gravel row. Lift up to five blocks for 100 mL each. Place supports before the 10 seconds run out. |
| Jet Turn `boot_regulation` | Fly using air from your own Jet Boots. | Hold the key in flight with the boots enabled to brake and hover. Cost: 5 mL per tick, or 100 mL per second, on top of native flight. | Hold a stick in your main hand to kick right or your other hand to kick left. | Put the stick away and face downwind under open sky to ride a strong gust. Turn away to brake. |
| Rescue Drone `propeller_trim` | Export cargo into an inventory with your own Drone. | Set a GPS pin within 32 blocks. Aim the GPS Tool at your Drone within 8 blocks. Hold a charged canister in your other hand and tap to send it. The Drone needs a free slot and spends 40 mL per second plus flight for up to 20 seconds. Tap again to cancel. | A pilot at the pin can hold a feather to dock and refill their suit. | Hold a lead instead of a canister to tow a falling pilot holding a feather to a nearby ledge. |

Compressed Vent opens a sightline for ordinary monsters through [Smoke Screen](embers.md#adaptations) too. It doesn't remove radiation or Flux. With shaders off, follow the pale sparks marking the lane. A hiss marks the jet. The other powers have no extra cooldown.

**Send air back to a ledge.** Pin the ledge with the GPS Tool and leave the block above it clear. A glider with Crosswind III can leave a current for five seconds. Fly within two blocks of the launch point on active Jet Boots to catch the lift. Only the first glider or jet pilot catches it. Face the ledge, use Jet Turn II to sidestep, then switch to the GPS Tool. Aim at your own Drone with a charged canister in your other hand and tap Adapt action. Keep the route loaded and leave a cargo slot free.

Pay gameplay XP for actual material conversion, first true chamber formation and operation, a full manual pump cycle, paid tool and armor actions, real charged items, prepared circuit boards, actual assembly completion by the participating operator, successful paid/programmed Drone uploads, and owner-aware inventory transfers. Use stable receipt categories and short shared repeat windows. Bedrock-blocked mining, a shortfall of puzzle pieces, empty machine previews, and simulated transfers earn no XP. Require current eligible ownership for benefits and record durable successful actions. Use the exact accepted item or paid output when an automated machine cannot reliably identify who performed the work.

Native stage evidence can distinguish the original participant from an idle survivor. The chamber formation advancement fires after the installed multiblock check passes. The native Programmer can upload an empty program and return pieces, so the quest needs a real nonempty successful write. Jackhammer rewards require an actual player removal after the native air expense. Assign active Drone transfer receipts after the executed extraction or inventory decrease, while the owning player remains eligible. Keep the factory, tool and Drone hooks optional when the mod is absent.

## Live gameplay XP

The Adapt line and Journal discovery use the same durable player receipt. Existing players can qualify through a crafted starter machine or tool, a formed chamber, a Wrench charged to at least 3 bar, or the game's native flight criterion. Check the versioned Patchouli identifier even when the book is selected through the Book of Holding. A loose Compressed Iron Ingot cannot enroll a player.

| Fieldwork | First XP | Repeat XP / shared category cap |
| --- | ---: | --- |
| Discover the workshop | 10 | — |
| Craft a distinct PneumaticCraft or Applied Pneumatics result after discovery, or craft a starter | 4 | 1 / 16 fabrication |
| Native chamber formation, charged Wrench criterion, and Jet Boots flight criterion | 13 each | — |
| Spend air on airborne Jet Boots lift, separate from the flight criterion | 13 | — |
| Complete a Manual Compressor cycle | 10 | 1 / 20 pumping |
| Compress an actual dropped Iron Ingot in an explosion | 12 | 1 / 18 compression |
| Finish an attributed Chamber batch | 15 | 2 / 28 compression |
| Produce Compressed Iron in the same Chamber | 8 extra once | — |
| Transfer air to a personally slotted target | 12 | 2 / 20 charging |
| Finish native exposure on a manually loaded board | 14 | 3 / 26 photolithography |
| Remove a real block with a paid Jackhammer action | 12 | 1 / 30 jackhammer |
| Complete an attributed Assembly export | 18 | 2 / 25 assembly |
| Commit a program containing a Start piece and at least one other widget | 15 | 2 / 20 programming |
| Pick up or deliver items with a native owned Drone | 16 each | 2 / 24 drone logistics |

The gameplay XP service applies its common rate window. The Compression routes share a category. Taking an already exposed board can count for the Journal, but a new player must finish a personally loaded board for Pressure Print. A program installed through the local Controller menu stays eligible for one completed Assembly export within three minutes of simulated time while the operator is present within 16 blocks. Charging and exposure likewise require the personally loaded stack and an eligible nearby player.

## Reward tables and map

The Journal contains 75 staged quests. Unmet prerequisites hide future nodes. Two commissioning quests award personal Power. Fifteen manual rolls distribute one weighted entry per claim. The three tiers follow demonstrated progression through the corresponding machine families.

| Table | Contents, quantity and weight |
| --- | --- |
| Common, Pressure Workshop Supplies | Compressed Iron ×8 (6), Pressure Tubes ×8 (5), Stone Base ×8 (5), Redstone ×8 (4), Iron Ingots ×8 (4), Coal ×12 (3) |
| Rare, Manufacturing Stock | Plastic ×8 (6), Pressure Chamber Glass ×8 (5), Compressed Iron ×16 (5), Pressure Tubes ×16 (4), Redstone ×16 (4), Heat Pipes ×4 (3) |
| Epic, Commissioning Spares | Printed Circuit Boards ×2 (4), Compressed Iron Blocks ×4 (5), Pressure Tubes ×48 (6), Plastic ×24 (5), Pressure Chamber Glass ×24 (4), Heat Pipes ×12 (3) |

The [chapter](../../minecraft/config/ftbquests/quests/chapters/pneumaticcraft.snbt) reserves the `7AF4` ID prefix, uses a measured minimum node spacing of 1.818 and has no crossing dependency lines. Auram adds [32 PneumaticCraft tips](../../minecraft/kubejs/assets/auram/tips/pneumaticcraft/) covering pressure safety, real processing inputs, the Drone lifecycle, the optional Applied route and all six powers.

## Quest ledger

| Order | Dependencies | Personal proof or hardware | XP / Knowledge / Power | Supplies | Reference |
| --- | --- | --- | --- | --- | --- |
| Open the PneumaticCraft Guide (`7AF4000000000100`) | — | `discovery` | 10 / 1 / 0 | — | Exact tagged guide and personal discovery |
| Prepare Compressed Iron (`7AF4000000000200`) | Open the PneumaticCraft Guide | `pneumaticcraft:ingot_iron_compressed` | 14 / 2 / 0 | Common roll | Native compression routes |
| Supply the First Air Line (`7AF4000000000300`) | Prepare Compressed Iron | `pneumaticcraft:air_compressor`, `pneumaticcraft:pressure_tube` | 16 / 3 / 0 | Common roll | Native combustion and pressure |
| Complete a Manual Pump Cycle (`7AF4000000000400`) | Supply the First Air Line | `pneumaticcraft:manual_compressor`, `air/manual_cycle` | 21 / 4 / 0 | — | Native paid manual pumping |
| Read and Regulate the Air (`7AF4000000000500`) | Supply the First Air Line | `pneumaticcraft:manometer`, `pneumaticcraft:pressure_gauge_module`, `pneumaticcraft:regulator_tube_module`, `pneumaticcraft:safety_tube_module` | 18 / 4 / 0 | Common roll | Native pressure instruments |
| Form a Hollow Pressure Chamber (`7AF4000000000600`) | Read and Regulate the Air | `pneumaticcraft:pressure_chamber_wall`, `pneumaticcraft:pressure_chamber_valve`, `air/chamber_formed` | 23 / 5 / 0 | Pressure Chamber Glass ×4 | Native formed multiblock |
| Compress Iron in the Chamber (`7AF4000000000700`) | Form a Hollow Pressure Chamber | `air/chamber_iron` | 25 / 5 / 0 | — | Committed native chamber output |
| Feed the Chamber Through Interfaces (`7AF4000000000800`) | Form a Hollow Pressure Chamber | `pneumaticcraft:pressure_chamber_interface`, `pneumaticcraft:pressure_chamber_glass` | 22 / 5 / 0 | — | Native chamber ports and filters |
| Cast Stone and Read a Recipe (`7AF4000000000900`) | Compress Iron in the Chamber | `pneumaticcraft:compressed_stone`, `pneumaticcraft:turbine_blade` | 24 / 5 / 0 | — | Native chamber recipe families |
| Try a Chamber Enchantment (`7AF4000000000A00`) | Cast Stone and Read a Recipe | `minecraft:enchanted_book`, `pneumaticcraft:pressure_chamber_glass` | 26 / 5 / 0 | — | Native special chamber recipes |
| Separate Higher Pressure Branches (`7AF4000000000B00`) | Read and Regulate the Air | `pneumaticcraft:reinforced_pressure_tube`, `pneumaticcraft:advanced_pressure_tube` | 20 / 5 / 0 | — | Native pressure tier ladder |
| Control Flow and Temperature (`7AF4000000000C00`) | Separate Higher Pressure Branches | `pneumaticcraft:flow_detector_module`, `pneumaticcraft:redstone_module`, `pneumaticcraft:thermostat_module`, `pneumaticcraft:module_expansion_card` | 22 / 5 / 0 | — | Native modules and controls |
| Convert Energy into Air (`7AF4000000000D00`) | Separate Higher Pressure Branches | `pneumaticcraft:flux_compressor`, `pneumaticcraft:pneumatic_dynamo`, `pneumaticcraft:advanced_air_compressor` | 22 / 5 / 0 | — | Native advanced air and energy |
| Build an Alternative Compressor (`7AF4000000000E00`) | Convert Energy into Air | `pneumaticcraft:thermal_compressor`, `pneumaticcraft:solar_compressor`, `pneumaticcraft:electrostatic_compressor` | 24 / 5 / 0 | — | Native alternative air sources |
| Start a Thermal Workshop (`7AF4000000000F00`) | Open the PneumaticCraft Guide | `pneumaticcraft:thermopneumatic_processing_plant`, `pneumaticcraft:heat_pipe` | 14 / 2 / 0 | Common roll | Native heat and pressure |
| Find and Sample Crude Oil (`7AF4000000001000`) | Start a Thermal Workshop | `pneumaticcraft:oil_bucket`, `pneumaticcraft:seismic_sensor` | 16 / 3 / 0 | — | Native underground Oil and samples |
| Build a Hot Refinery (`7AF4000000001100`) | Find and Sample Crude Oil | `pneumaticcraft:refinery`, `pneumaticcraft:refinery_output` | 18 / 4 / 0 | — | Installed refinery multiblock recipes |
| Collect Separate Fuel Fractions (`7AF4000000001200`) | Build a Hot Refinery | `pneumaticcraft:lpg_bucket`, `pneumaticcraft:diesel_bucket`, `pneumaticcraft:kerosene_bucket`, `pneumaticcraft:gasoline_bucket` | 20 / 5 / 0 | — | Installed refinery yield routes |
| Feed a Liquid Compressor (`7AF4000000001300`) | Collect Separate Fuel Fractions | `pneumaticcraft:liquid_compressor`, `pneumaticcraft:advanced_liquid_compressor` | 22 / 5 / 0 | — | Native liquid-fuel compressors |
| Move Heat Across the Workshop (`7AF4000000001400`) | Build a Hot Refinery | `pneumaticcraft:heat_pipe`, `pneumaticcraft:heat_sink`, `pneumaticcraft:vortex_tube` | 20 / 5 / 0 | — | Native conduction and Vortex Tube |
| Make Liquid Plastic (`7AF4000000001500`) | Move Heat Across the Workshop | `pneumaticcraft:thermopneumatic_processing_plant`, `pneumaticcraft:plastic_bucket` | 22 / 5 / 0 | — | Native Plant recipes |
| Cool a Sheet of Plastic (`7AF4000000001600`) | Make Liquid Plastic | `pneumaticcraft:heat_frame`, `pneumaticcraft:plastic` | 24 / 5 / 0 | Rare roll | Native Heat Frame |
| Make Lubricant from Fuel (`7AF4000000001700`) | Make Liquid Plastic | `pneumaticcraft:lubricant_bucket` | 24 / 5 / 0 | — | Native lubricant recipe |
| Crack One Fuel into Another (`7AF4000000001800`) | Make Lubricant from Fuel | `pneumaticcraft:kerosene_bucket`, `pneumaticcraft:lpg_bucket` | 26 / 5 / 0 | — | Native Plant fuel conversion |
| Make Yeast Culture (`7AF4000000001900`) | Start a Thermal Workshop | `pneumaticcraft:yeast_culture_bucket` | 16 / 3 / 0 | — | Native culture recipe |
| Ferment Ethanol (`7AF4000000001A00`) | Make Yeast Culture | `pneumaticcraft:ethanol_bucket` | 18 / 4 / 0 | — | Native Ethanol variants |
| Press Vegetable Oil (`7AF4000000001B00`) | Make Yeast Culture | `pneumaticcraft:vegetable_oil_bucket` | 18 / 4 / 0 | — | Native Vegetable Oil recipes |
| Mix Renewable Biodiesel (`7AF4000000001C00`) | Ferment Ethanol | `pneumaticcraft:vegetable_oil_bucket`, `pneumaticcraft:fluid_mixer`, `pneumaticcraft:biodiesel_bucket`, `pneumaticcraft:glycerol` | 20 / 5 / 0 | — | Native Fluid Mixer |
| Use the Food Side of Fermentation (`7AF4000000001D00`) | Make Yeast Culture | `pneumaticcraft:sourdough_bread` | 18 / 4 / 0 | — | Installed Sourdough route |
| Bind an Amadron Tablet (`7AF4000000001E00`) | Open the PneumaticCraft Guide | `pneumaticcraft:amadron_tablet` | 14 / 2 / 0 | Common roll | Native Amadron |
| Order the PCB Blueprint (`7AF4000000001F00`) | Bind an Amadron Tablet | `pneumaticcraft:pcb_blueprint` | 16 / 3 / 0 | — | Installed Amadron listing |
| Make Empty Boards and Components (`7AF4000000002000`) | Order the PCB Blueprint | `pneumaticcraft:empty_pcb`, `pneumaticcraft:capacitor`, `pneumaticcraft:transistor` | 18 / 4 / 0 | — | Native circuit recipes |
| Expose an Empty PCB (`7AF4000000002100`) | Make Empty Boards and Components | `pneumaticcraft:uv_light_box`, `circuit/exposed` | 23 / 5 / 0 | Empty PCB ×2 | Committed native UV work |
| Etch Your First PCB (`7AF4000000002200`) | Expose an Empty PCB | `pneumaticcraft:etching_acid_bucket`, `pneumaticcraft:etching_tank`, `pneumaticcraft:unassembled_pcb` | 22 / 5 / 0 | — | Native etching paths |
| Complete a Printed Circuit Board (`7AF4000000002300`) | Etch Your First PCB | `pneumaticcraft:printed_circuit_board` | 24 / 5 / 0 | Rare roll | Native printed board |
| Trade a Fuel Sample (`7AF4000000002400`) | Bind an Amadron Tablet | `pneumaticcraft:amadron_tablet`, `pneumaticcraft:diesel_bucket` | 16 / 3 / 0 | — | Native Amadron fuels |
| Assemble the Machine Line (`7AF4000000002500`) | Complete a Printed Circuit Board | `pneumaticcraft:assembly_controller`, `pneumaticcraft:assembly_platform`, `pneumaticcraft:assembly_io_unit_import`, `pneumaticcraft:assembly_io_unit_export` | 26 / 5 / 0 | — | Native Assembly topology |
| Install and Run a Laser Program (`7AF4000000002600`) | Assemble the Machine Line | `pneumaticcraft:assembly_laser`, `pneumaticcraft:assembly_program_laser`, `circuit/assembled` | 31 / 5 / 0 | Rare roll | Native paid Assembly output |
| Commission an Assembly Drill (`7AF4000000002700`) | Assemble the Machine Line | `pneumaticcraft:assembly_drill`, `pneumaticcraft:assembly_program_drill` | 28 / 5 / 0 | — | Native drill program |
| Finish a Netherite Drill Bit (`7AF4000000002800`) | Commission an Assembly Drill | `pneumaticcraft:unassembled_netherite_drill_bit`, `pneumaticcraft:drill_bit_netherite` | 30 / 5 / 0 | — | Native end-tier drilling |
| Build a Solar Cell (`7AF4000000002900`) | Install and Run a Laser Program | `pneumaticcraft:solar_wafer`, `pneumaticcraft:solar_cell` | 30 / 5 / 0 | — | Native solar fabrication |
| Stock Your Upgrade Matrices (`7AF4000000002A00`) | Complete a Printed Circuit Board | `pneumaticcraft:upgrade_matrix` | 26 / 5 / 0 | — | Installed Plant and pack quarry |
| Commission the Circuit Workshop (`7AF4000000002B00`) | Install and Run a Laser Program | `air/chamber_batch`, `circuit/exposed`, `circuit/assembled`, `pneumaticcraft:printed_circuit_board` | 44 / 8 / 1 | Epic roll | Personal fabrication capstone |
| Prepare a Drone Workbench (`7AF4000000002C00`) | Open the PneumaticCraft Guide | `pneumaticcraft:programmer`, `pneumaticcraft:drone`, `pneumaticcraft:programming_puzzle` | 14 / 2 / 0 | Common roll | Native Programmer and Drone |
| Upload the First Real Program (`7AF4000000002D00`) | Prepare a Drone Workbench | `drone/programmed` | 19 / 3 / 0 | Programming Puzzle Piece ×8 | Committed native program |
| Load a Drone from a Source (`7AF4000000002E00`) | Upload the First Real Program | `drone/import`, `pneumaticcraft:gps_tool` | 21 / 4 / 0 | — | Committed native Drone extraction |
| Deliver a Real Stack (`7AF4000000002F00`) | Load a Drone from a Source | `drone/export` | 23 / 5 / 0 | Rare roll | Committed native Drone export |
| Mark a Local Work Area (`7AF4000000003000`) | Prepare a Drone Workbench | `pneumaticcraft:gps_area_tool`, `pneumaticcraft:gps_tool` | 16 / 3 / 0 | — | Native position and area widgets |
| Guard a Loop with a Condition (`7AF4000000003100`) | Mark a Local Work Area | `pneumaticcraft:programmable_controller`, `pneumaticcraft:programming_puzzle` | 18 / 4 / 0 | — | Native program flow |
| Teach a Drone to Handle Blocks (`7AF4000000003200`) | Guard a Loop with a Condition | `pneumaticcraft:harvesting_drone`, `pneumaticcraft:collector_drone` | 20 / 5 / 0 | — | Native harvest, dig and collection |
| Label a Provider and Requester (`7AF4000000003300`) | Prepare a Drone Workbench | `pneumaticcraft:logistics_configurator`, `pneumaticcraft:logistics_frame_passive_provider`, `pneumaticcraft:logistics_frame_requester` | 16 / 3 / 0 | — | Native Logistics Frames and filters |
| Run a Logistics Route (`7AF4000000003400`) | Label a Provider and Requester | `pneumaticcraft:logistics_drone`, `pneumaticcraft:logistics_module` | 18 / 4 / 0 | — | Native logistics transfer |
| Give the Work Crew a Charger (`7AF4000000003500`) | Run a Logistics Route | `pneumaticcraft:charging_station`, `pneumaticcraft:drone_interface` | 20 / 5 / 0 | — | Native docking and Drone Interface |
| Transfer a Fluid Through Logistics (`7AF4000000003600`) | Run a Logistics Route | `pneumaticcraft:logistics_frame_storage`, `pneumaticcraft:liquid_hopper` | 20 / 5 / 0 | — | Native tank handling |
| Commission an Owned Drone Route (`7AF4000000003700`) | Deliver a Real Stack | `drone/programmed`, `drone/import`, `drone/export` | 44 / 8 / 1 | Epic roll | Personal logistics capstone |
| Build a Charging Station (`7AF4000000003800`) | Open the PneumaticCraft Guide | `pneumaticcraft:charging_station`, `pneumaticcraft:air_canister` | 14 / 2 / 0 | Common roll | Native charging and capacity |
| Personally Charge a Tool (`7AF4000000003900`) | Build a Charging Station | `pneumaticcraft:pneumatic_wrench`, `air/charged_item` | 19 / 3 / 0 | — | Native attributed charging |
| Operate a Charged Wrench (`7AF4000000003A00`) | Personally Charge a Tool | `air/charged_wrench` | 21 / 4 / 0 | — | Native Wrench criterion |
| Break a Block with the Jackhammer (`7AF4000000003B00`) | Personally Charge a Tool | `pneumaticcraft:jackhammer`, `pneumaticcraft:drill_bit_iron`, `tools/drilled` | 21 / 4 / 0 | — | Native paid drilling |
| Lift Off with Jet Boots (`7AF4000000003C00`) | Personally Charge a Tool | `pneumaticcraft:pneumatic_boots`, `pneumaticcraft:jet_boots_upgrade_1`, `armor/lift` | 21 / 4 / 0 | — | Native flight and wearable startup |
| Tune the Full Pneumatic Suit (`7AF4000000003D00`) | Lift Off with Jet Boots | `pneumaticcraft:pneumatic_helmet`, `pneumaticcraft:pneumatic_chestplate`, `pneumaticcraft:pneumatic_leggings` | 20 / 5 / 0 | Rare roll | Installed armor and upgrade kit |
| Try a Vortex for Movement (`7AF4000000003E00`) | Operate a Charged Wrench | `pneumaticcraft:vortex_cannon` | 20 / 5 / 0 | — | Native Vortex equipment |
| Build a Pressure-Controlled Utility (`7AF4000000003F00`) | Build a Charging Station | `pneumaticcraft:pneumatic_door`, `pneumaticcraft:elevator_base`, `pneumaticcraft:universal_sensor` | 16 / 3 / 0 | — | Native pressurized utility blocks |
| Connect an Aerial Interface (`7AF4000000004000`) | Build a Pressure-Controlled Utility | `pneumaticcraft:aerial_interface`, `pneumaticcraft:reinforced_chest`, `pneumaticcraft:smart_chest` | 18 / 4 / 0 | — | Native Aerial Interface and storage |
| Create a Separate Vacuum Line (`7AF4000000004100`) | Build a Pressure-Controlled Utility | `pneumaticcraft:vacuum_pump`, `pneumaticcraft:vacuum_module`, `pneumaticcraft:vacuum_trap` | 18 / 4 / 0 | — | Native vacuum equipment |
| Obtain a Filled Spawner Core (`7AF4000000004200`) | Create a Separate Vacuum Line | `pneumaticcraft:spawner_core`, `pneumaticcraft:spawner_extractor` | 20 / 5 / 0 | — | Native Spawner Core routes |
| Power a Pressurized Spawner (`7AF4000000004300`) | Obtain a Filled Spawner Core | `pneumaticcraft:pressurized_spawner`, `pneumaticcraft:spawner_agitator` | 22 / 5 / 0 | — | Installed spawner threshold and controls |
| Review Local Workshop Controls (`7AF4000000004400`) | Build a Pressure-Controlled Utility | `pneumaticcraft:security_station`, `pneumaticcraft:aphorism_tile`, `pneumaticcraft:tag_workbench` | 18 / 4 / 0 | — | Native security and utility controls |
| Join an ME Air Line (`7AF4000000004500`) | Open the PneumaticCraft Guide | `appliedpneumatics:air_cell_shell`, `appliedpneumatics:air_cell_1k`, `appliedpneumatics:me_pressure_interface_block` | 14 / 2 / 0 | Pressure Tube ×8 | Installed Applied Pneumatics |
| Store Air in the ME Drive (`7AF4000000004600`) | Join an ME Air Line | `appliedpneumatics:air_cell_4k`, `appliedpneumatics:portable_air_cell_1k` | 16 / 3 / 0 | — | Native air storage and tank behavior |
| Maintain a Target Temperature (`7AF4000000004700`) | Join an ME Air Line | `appliedpneumatics:me_temperature_interface` | 16 / 3 / 0 | — | Native paid temperature control |
| Route Air and Heat with P2P (`7AF4000000004800`) | Store Air in the ME Drive | `appliedpneumatics:air_p2p_tunel`, `appliedpneumatics:heat_p2p_tunel` | 18 / 4 / 0 | — | Installed P2P pass-through |
| Build a MEGA Air Reservoir (`7AF4000000004900`) | Store Air in the ME Drive | `appliedpneumatics:mega_air_cell_shell`, `appliedpneumatics:air_cell_1m` | 18 / 4 / 0 | Rare roll | Installed MEGA Cells bridge |
| Connect an Amadron Process Station (`7AF4000000004A00`) | Join an ME Air Line | `appliedpneumatics:me_amadron_process_station`, `appliedpneumatics:amadron_pattern`, `appliedpneumatics:amadron_process_upgrade` | 16 / 3 / 0 | — | Installed ME trade automation |
| Bind the Wireless Amadron Terminal (`7AF4000000004B00`) | Connect an Amadron Process Station | `appliedpneumatics:amadron_wireless_terminal` | 18 / 4 / 0 | — | Installed wireless trading |

The Journal awards 1544 Pneumatics XP, 314 Knowledge, and 2 Power across the chapter.

## Verification

The redesign test ran on a disposable Forge 47.4.10 server. Two test players received matching cloud and jet frames. Compressed Vent opened the zombie's sightline for 20 ticks. Bracing kept it open across renewal. A wall clipped the jet and a locked item stayed put.

A hidden Forge client replayed the jet through ash with AuramBliss on and off. Both views showed the lit center and ash on either side. Oculus received the 8-block endpoint and 1.25-block tip radius. The client loaded all 32 PneumaticCraft tips. FTB Library parsed all 75 quests. Simulated Alt plus Adapt action cycled powers even while crouching. Ctrl toggled hints without firing or changing the selection.

The fixture checked three purchases and a refund per power. A canister alone didn't unlock Buddy Hose. A charged Jackhammer did. A pilot without a feather cost the sender no air. A blocked lift cost nothing and a five-block gravel lift spent 500 mL. Safety Valve tests measured 5, 4.75 and 4.5 bar across the ranks. Jet Boots paid 12 mL on native lift, then 5 mL per hover or kick tick. The Drone dropped one canister, delivered 500 mL to a suit and slowed a fall. This fixture drove the cargo callback and rescue ticks directly.

`JetRescueIntegration` ran a separate flight on a full-pack Forge server. A glider used Crosswind III. The pilot received one lift packet with Jet Boots on and spent 5 mL on a Jet Turn II kick. A real Drone export unlocked Rescue Drone. A blocked landing and a distant pin left the cargo and fuel untouched. The Drone then flew eight blocks to the ledge and dropped one 500 mL canister. Its flight took 45 ticks and used 100 mL. Neither test changed the wind mid-flight.

To repeat the flight, build the [gameplay fixture](../adapt-coverage.md#run-the-gameplay-checks) in AuramTechProgression with `-PauramGameplaySources="$PWD/src/jetRescueTest/java"`. Use `--playtest jetrescue` with matching candidate jars. The glider joins first by default. Pass `-Dauram.playtest.gliderFirst=false` to the server JVM to put the pilot first. Check for exactly one lift packet in both orders.

### Earlier chapter tests, before the redesign

Built the release-shaped AuramCore 1.0.170 jar on Forge 47.4.10. All 138 Java tests passed. Dedicated Forge loaded the exact PneumaticCraft and Applied stack. Separate server runs also reached world-ready with PneumaticCraft alone and with both PneumaticCraft mods absent.

The dedicated fixture used regular server-player profiles with isolated connections. It verified fresh discovery, the actual Tome transformation, returning-player and unrelated-book checks, a compressed Iron explosion, a built and loaded pressure chamber, real pump and pressure transfers, UV output, paid Jackhammer block removal, Jet Boots lift, a full stock-speed Laser Assembly export into a chest, a paid Drone upload, and actual inventory pickup and delivery. Every rank's numerical effect passed. Propeller cadence was counted through its cost hook on the native deployed Drone. Drone movement between the test inventories was fixture-directed. The test validated oil, renewable, and Applied recipes from the installed registry.

All 75 quests completed through their real FTB task and prerequisite APIs. The fixture supplied inventory-task hardware and the charged Wrench receipt. Fifteen weighted rolls each paid one configured stack. Two party members claimed both Power rewards independently, and the unassigned member needed personal enrollment to claim skill XP. A muted background client reviewed the opening node, full dependency map, circuit workshop, reward icon and detail, native Patchouli guide, and Programmer screen. The Tips API loaded all 26 new entries.

Restarting the same server preserved discovery, native receipts, Rank III, deliberate unassignment, and both capstone claims.
