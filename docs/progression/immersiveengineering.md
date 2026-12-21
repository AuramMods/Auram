# Immersive Engineering progression in Auram

## Installed release and evidence

Auram installs Immersive Engineering 10.2.0-183 for Forge 1.20.1. Its SHA-1 is `b6e403e0e5be1802268be366ad1a7791f07fb793`. The exact upstream tag resolves to `e63e4824800945eccf3684200a2c2270e2e1cdf2`. The archive contains 84 English manual pages, 22 multiblock templates, 1,109 recipe definitions, 625 advancement resources and 307 loot resources. The manual is the registered `immersiveengineering:manual`, crafted from a Book and Lever. The exact manual textures, page layouts, templates and recipe registries supply the assembly instructions. [Installed release](https://modrinth.com/mod/immersiveengineering/version/WUzj4tgJ) · [Matching upstream source](https://github.com/BluSunrize/ImmersiveEngineering/tree/10.2.0-183).

An isolated Forge 47.4.10 world started with the exact jar and AuramCore 1.0.177. A second baseline loaded the installed KubeJS Immersive Engineering adapter 2001.5.29 build 23 and its dependencies. The adapter extends recipe scripting. Auram's cloche datapack is a separate Paxi integration, already investigated with Mystical Agriculture. *Air Seeds* are an example of a real added recipe. Several legacy datapack entries fail to parse, so progression must rely on native crops. The similarly named Create: Occult Engineering addon connects Create with Occultism. Auram ships no Immersive Petroleum or Immersive Geology jar. [Mystical Agriculture progression](mysticalagriculture.md).

## Research before authoring

| Region | Installed behavior and source of truth |
| --- | --- |
| Handbook and starter shop | Use the Engineer's Manual, Hammer, Wire Cutters, Screwdriver, Toolbox, Engineer's Crafting Table and Workbench. The Manual shows every template layer and highlights missing positions. Engineer villager professions supply trade alternatives, mineral maps, shader bags and specialized blueprint access. Hammer crafting provides an early route to grit and plates at the native material cost. See `introduction`, `workbench`, `blueprints`, `villagers` and `ores`. |
| Basic heat and materials | The Coke Oven and Crude Blast Furnace each use 27 of their own bricks in a 3×3×3 cube, activated at a side middle with the Hammer. A Coke Oven turns Coal into Coal Coke and produces Creosote. Logs give Charcoal and less oil. Creosote treats wood. The Blast Furnace accepts high-carbon fuel, outputs Steel and Slag, and the native ingot recipe takes 1,200 ticks. The Improved Blast Furnace uses reinforced bricks and a top Hopper. Feed iron and fuel at the top, take Steel from the front and Slag from the back. Each of two optional powered Preheaters uses 32 FE/t. The separate Alloy Kiln handles starter alloys. Hemp supplies fiber, windmill sails and press oil. See `cokeoven`, `treated_wood`, `hemp`, `crude_blast_furnace`, `improved_blast_furnace`, `alloykiln` and `alloys`. |
| Generation and safe wiring | Attach a Windmill or up to three Water Wheels to a Kinetic Dynamo. Give the windmill open air, add hemp sails or guide water along the wheel's circumference. Auram's existing weather hook supplies an overworld wind scale to power and rotation. Thermoelectric Generators use hot/cold pairs. A Lightning Rod stores the bolt and uses steel fences for collection. Native copper/electrum/HV span defaults are 16/16/32 blocks and their connector limits are 256/1,024/4,096 FE/t. Wire capacity and connector capacity are separate. Select matched coils and connector classes, then relays, breakers, transformers and accumulators. Use a Voltmeter and Current Transformer for diagnosis. Insulation and clearances still matter. See `generator`, `thermoelectric`, `lightning_rod`, `wiring`, `accumulators`, `breaker` and `current_transformer`. |
| Transport and control | Route items by basic, vertical, dropper, extractor, splitter and redstone conveyors. An Item Router filters routes and an Item Batcher holds inputs until the requested group can go. Fluid Pipes, Pump, Barrel, Metal Barrel, Jerrycan, Tank and Fluid Router handle liquids. A Silo stores bulk items. A Turntable and redstone wiring, probes and logic cards control machine and inventory state. Use the Screwdriver to configure supported controls. See `conveyors`, `item_batcher`, `item_router`, `fluid_transport`, `fluid_router`, `logic_circuits`, `redstone_wire` and `silo`. |
| Production shop | Crusher for material processing and secondary outputs, Sawmill for cutting stripped logs and planks, Metal Press for plates, rods, gears and packing molds, and Automated Workbench or Assembler for sustained crafted output. A standard Press recipe takes an iron ingot, plate mold and 2,400 FE. A Mixer makes fluids such as liquid Concrete from water, sand, gravel and clay. Bottling Machine combines items and liquids. The Arc Furnace depends on graphite electrode charge, high-voltage power and accessible outputs. It can smelt alloys, process compatible ores and recycle suitable material based on installed recipe knowledge. See `crusher`, `sawmill`, `metal_press`, `assembler`, `automated_workbench`, `mixer`, `bottling_machine`, `arc_furnace` and `graphite`. |
| Water, farms and Diesel | Garden Cloche needs FE, water and the correct soil/seed. A normal dose uses 250 mB water and provides 6,000 working ticks. The configured energy budget is 8 FE/t. Fertilizer increases growth. Wheat on Dirt yields two wheat and a seed at 640 native progress. The Squeezer turns Hemp Seeds into 120 mB Plant Oil. The Fermenter turns Sugar Cane into 80 mB Ethanol. The Refinery uses eight of each fluid with Saltpeter catalyst for 16 mB Biodiesel per native process. The Diesel Generator delivers up to 4,096 FE/t across its top connectors, accepts fuel at the lower corners, drains per ten eligible ticks and requires accepted energy output. Default Biodiesel lasts 250 ticks per bucket. See `garden_cloche`, `squeezer`, `fermenter`, `refinery` and `diesel_generator`. |
| Survey and excavation | The Core Sample Drill requires solid support, its side power input, a player start and 200 working ticks at stock 40 FE/t. Retrieve the actual printed sample to inspect local mineral composition and remaining deposits. Geology may leave a dry sample. Ore maps and multiple samples help locate a productive site. The Excavator has two structures, an engine and its Bucket Wheel. Build them together, connect power on the side and receive output at the back. A vein can deplete. The Mining Drill and Buzzsaw have their own fuel, heads/blades, Workbench upgrades and tool maintenance. See `minerals`, `excavator`, `mining_drill`, `buzzsaw` and `maintenance_kit`. |
| Equipment, defenses and building | Charging Station, Powerpack, Ear Defenders, Skyhook, Glider, lighting and structural components round out the workshop. The Engineer's Revolver, Railgun, Chemical Thrower, Shield, electric defenses and automated turrets all have native recipes and workbench or control systems. Learn their distinct resource/upgrade paths and use the manual for ammo or chemical compatibility. Shader Bags supply cosmetic shader patterns for compatible equipment. Teach Treated Wood variants, Scaffolding, metal walls and platforms, posts, lighting, Concrete and Clinker without gating production on elective decoration. See `charging_station`, `powerpack`, `skyhook`, `glider`, `shader`, `turrets`, `tesla_coil`, `metalconstruction`, `lighting` and `clinker_brick`. |

## Native completion and existing saves

The stock wire advancement is triggered only after additional endpoint validation, obstruction checking, insertion into the local network and both endpoint updates. Its saved criterion can restore first personal wire credit. The stock coke and blast formation criteria run after `createStructure` returns success in the player's Hammer action. The optional Blueprint, ore map and steel routes can be covered through exact acquisitions. Advancements that merely detect possession do not show who worked the machine. For other formed machines, the exact template's replaced part resolves its canonical master. For recurring production, the Coke Oven commits Creosote with its output, the Cloche inserts all intended crop output before the paid energy branch, the sample drill creates a sample before it may be retrieved, the Diesel Generator drains fuel after delivery, and the Press resolves its queued process after powered work. These are different from crafting previews, read-only GUIs and cancelled formation events. Credit must follow the native success path.

## Engineer design

Register `auram:engineer` as **Engineer** with the Engineer's Manual and brass color `0xD6A057`. Reveal the Journal on holding the exact Manual, including a Tome already morphed to that item, crafting starter engineering equipment, making a real wire connection or forming a native structure. Reconcile actual native wire, mineral-map purchase and basic multiblock advancements and exact starter craft statistics on login. Keep ambient ore and incidental materials outside discovery. Normalize the pack's old Tome whitelist entry to the actual Manual. FTB progress is team-shared. Access to the skill, purchased ranks, first-time work records and earned gameplay XP are personal.

The map branches from the drafting table into fuel and metals, a power grid, works and logistics, chemical farming, surveying, and equipment. Each region uses checked native components and explicit work milestones. The workshop capstone converges on working steel, wiring, mechanical processing and power. The industrial capstone follows the survey, extraction and heavy production routes. Other branches can be completed independently. Supply rolls follow the completion of their own region. Common carries starter materials, Rare carries production supplies, and Epic carries late industrial components. Each capstone grants one personal Adapt Power point.

Earn each unlock yourself. Each power takes one Power slot. Ranks cost 3, 3 and 4 Knowledge before discounts. To tap, sneak and left-click once.
 Existing saves keep the same IDs. Prior unlocks can carry over through the save upgrade. A party quest alone does not unlock a power.

#### Line Crew (`auram:engineer/line_surveyor`)

Connect two terminals with a wire. Tap relays with the coil. Tap the last again to pull. Tap a wired end with a crate to send it across. Preview sag, obstacles and your coil’s longest span.

At II, connect up to eight spans in one pull. At III, hang a trolley and carry a packed crate over a wire.

One coil per span. Stay within 64 blocks.

#### Creosote Trail (`auram:engineer/coking_practice`)

Make Coal Coke in your Coke Oven. Tap a fence post with a brush and a creosote bucket offhand to light a signal. Tap either end with flint and steel. Hold a compass offhand for a storm trail.

At II, light a fuse along up to 16 posts from either end. At III, chase the lights toward shelter in rain or thunder.

One bucket per post. The smoke signal lasts five minutes while you stay nearby. The torch stays on the post.

#### Seed Library (`auram:engineer/glasshouse_timing`)

Harvest a crop in your Garden Cloche. With a book and empty off hand, tap a planted Cloche to save its seed and soil. Tap a single supply chest with the book, then an empty Cloche with paper to plant.

At II, tap a working Cloche with paper to swap the saved pair in after harvest. At III, tap a pantry chest with the book and a crop offhand. Swap only if it holds fewer than 16 of that crop.

Put one seed in slot one and one soil block in slot two. Stay within 64 blocks.

#### Core Survey (`auram:engineer/survey_drill_economy`)

Collect a finished Core Sample. Tap with the sample and a filled map offhand. Tap the wheel site with the map and a hammer offhand. Pin a Core Sample and its minerals on a map.

At II, mark likely edges between different readings. At III, preview an Excavator at the wheel site and check the reachable deposit.

Up to 32 samples per map. No cost.

#### Storm Railgun (`auram:engineer/charge_controller`)

Charge equipment at your Charging Station. Put a lightning rod on your Charging Station. Tap the station with one iron or steel rod before and after a strike. Shoot a hostile monster for 8 extra damage.

At II, arc the shot to two more armored monsters within six blocks. At III, shoot the ground under open sky to draw the next strike within 16 blocks for five minutes.

One strike per charged round. Normal Railgun costs.

#### Tow Motor (`auram:engineer/diesel_metering`)

Power a load with your Diesel Generator. Tap a rail on a straight track with a biodiesel bucket. Sneak and use a lead on a cart without passengers. Winch a cart toward a higher rail.

At II, tow up to five carts on the same track. At III, tap a solid platform beside the shaft instead of a rail to lift the cart straight up.

One bucket per haul. Use a straight track up to 32 blocks long. For a lift, start directly below the block next to the platform.

A player who forms a multiblock or places a standalone machine can earn work XP for its real operations while online in the machine's dimension. A player can claim an unowned older machine through its supported server-side interaction. An existing owner is retained. The sample drill can also credit a player who personally retrieves a completed sample. Reward the first distinct installed technique heavily enough to discover new processes, with small, capped repeat awards. Separate advancement recovery, formation, craft, wire, sample, charging, diesel and production budgets. Failed actions, mere queue insertion, other players' automation and fake player inputs earn no credit. Existing attributed work survives world saves and death through native advancement or Auram's personal records. Reopen the same save for verification.

Exercise real wire endpoints with and without an active rank. Rebuild native structures from the Manual data and start native jobs, check their consumed inputs and produced results, and complete the FTB tasks after normal gameplay. Check three supply tiers, both capstones, teammate attribution, source ranks, denied/disabled effects, save recovery, and loading with the optional mod absent. Render the exact Manual and Journal at two scales plus tooltip inspection in a quiet, independent client.

## Delivered progression rules

The Journal uses the registered Manual for the Engineer XP and Knowledge icons. Native milestone tasks use the equipment or result pictured in the node and point to the instructions below. Equipment proofs use existing crafted and picked-up statistics or the currently held item. Visible branches open when their requirements are complete. The multiple prerequisites on the Arc Furnace, Refinery, Diesel, Excavator and capstones remain enforced while their cross-region lines are hidden. The Air Seeds branch is elective, and appears once the installed integration provides the Air Seeds proof.

| Activity | Native event and attribution | First XP | Repeat XP / five-minute cap |
| --- | --- | ---: | ---: |
| Discover Engineer | Exact held Manual or the player's first successful starter or workshop action, including saved starter stats | 10 | — |
| Craft engineering stock or equipment | Forge accepted result for an installed IE item. Starter equipment can discover the skill and earns seven XP, with five for later equipment | 5–7 per item | 1 / 20 |
| Wire a validated span | Actual coil use after both endpoints accept the network edge | 11 | 2 / 16 |
| Form a structure | Native successful Hammer formation with a resolved IE master | 14 per machine type | — |
| Complete a Coke Oven batch | Committed output and creosote filling in the owned oven | 12 | 1 / 14 |
| Make an alloy or steel | A native furnace or kiln paid its primary input during recipe I/O | 13 per machine type | 2 / 18 |
| Finish a powered production cycle | Owned machine's completion or committed Assembler recipe, including Press, Crusher, Mixer, Bottling, Automated Workbench, Squeezer, Fermenter, Refinery and Arc Furnace | 13 per machine and 5 per distinct processor recipe | 1 / 24 |
| Recycle metal | Completed a registered native Arc Furnace recycling recipe | 15 | — |
| Harvest in the Cloche | Paid growth cycle after complete crop output | 12 | 1 / 14 |
| Run the Sawmill or Excavator | Main Sawmill output or a successful native mineral-bucket result from an active vein | 16 per machine type | 2 / 18 |
| Retrieve a sample | Player collects the finished native Core Sample | 15 | 3 / 18 |
| Buy a Mineral Deposit Map | The installed, paid villager trade earns the native map advancement. Its icon is the native Filled Map. | 10 | — |
| Charge a device | First positive device FE transfer in the owned station | 11 | — |
| Generate with Biodiesel | Generator drained fuel after FE was delivered to its connected output | 16 | 1 / 16 |

The six adaptations have three ranks. The first rank costs one Power and the Adapt line supplies the higher-rank costs. Each initial purchase checks the corresponding permanent proof. Already-owned machines use eligible, online owners in the same dimension. Use a supported interaction to enroll an unowned older machine. A disabled rank uses the native rate. Formed machines' owner tags live on the master block entity and are saved with the machine.

## Manual supply tables

Each linked quest awards one manually claimed stack. The quantities and weights are both recorded here.

| Tier | Weighted stacks, quantity / weight | Earliest claim and safeguards |
| --- | --- | --- |
| Common | Coke Brick 4 / 5, Industrial Hemp Fiber 6 / 5, Coal 8 / 5, Treated Stick 6 / 4, Copper Wire 5 / 4, Iron Plate 3 / 3 | Available on real entry gear branches. Stock helps the next task. Nothing in this tier completes firing, wiring or forming proof. |
| Rare | Iron Mechanical Component 4 / 5, Electrum Plate 4 / 4, Constantan Plate 4 / 4, Insulated LV Wire Coil 6 / 5, Tough Fabric 4 / 4, Fluid Pipe 8 / 3 | Comes from intermediate workshop jobs, growth, survey, or finished routing and wiring gear. The table carries components and expendables within reach of a first factory. |
| Epic | Heavy Engineering Block 4 / 4, Steel Mechanical Component 6 / 5, Steel Ingot 12 / 5, Steel Plate 8 / 4, Generator Block 3 / 4, Radiator 3 / 4 | Paid on **Commission the Works** after actual steel, wiring and press work, and on **An Industrial Site in Service** after Arc Furnace, Diesel and Excavator operation. Both reward one personal Power point. Components help expand the next plant without crediting a finished machine. |

The 30 Engineer Tips live in `minecraft/kubejs/assets/auram/tips/immersiveengineering`. They cover ordinary player actions from the first handbook through power, automated processing, mineral extraction and equipment.

## Quest ledger

| Order | Dependencies | Personal proof or hardware | XP / Knowledge / Power | Supplies | Reference |
| --- | --- | --- | --- | --- | --- |
| An Engineer’s Field Manual (`7AFC000000000100`) | — | `discovery` | 10 / 1 / 0 | — | introduction |
| The Brickworks (`7AFC000000000200`) | An Engineer’s Field Manual | `immersiveengineering:hammer`, `immersiveengineering:cokebrick` | 14 / 2 / 0 | Common roll | cokeoven |
| A Coal Oven That Pays Twice (`7AFC000000000300`) | The Brickworks | `form/coke_oven`, `work/coke_oven` | 19 / 3 / 0 | Coke Brick ×4 | cokeoven |
| Boards That Hold Up (`7AFC000000000400`) | A Coal Oven That Pays Twice | `immersiveengineering:treated_wood_horizontal`, `immersiveengineering:stick_treated` | 18 / 4 / 0 | Treated Stick ×8, Common roll | treated_wood |
| Workshop Furniture (`7AFC000000000500`) | Boards That Hold Up | `immersiveengineering:craftingtable`, `immersiveengineering:crate`, `immersiveengineering:treated_scaffold` | 20 / 5 / 0 | — | craftingtable · crate |
| A Shop With Real Walls (`7AFC000000000600`) | Boards That Hold Up | `immersiveengineering:hempcrete`, `immersiveengineering:clinker_brick`, `immersiveengineering:electric_lantern` | 20 / 5 / 0 | — | metalconstruction · lighting |
| The Fiber Plot (`7AFC000000000700`) | The Brickworks | `immersiveengineering:seed`, `immersiveengineering:hemp_fiber`, `immersiveengineering:hemp_fabric` | 16 / 3 / 0 | Tough Fabric ×2, Common roll | hemp |
| A Pair of Metals (`7AFC000000000800`) | The Brickworks | `form/alloy_smelter`, `work/alloy_smelter` | 19 / 3 / 0 | Common roll | alloykiln · alloys |
| Ore Chest Labels (`7AFC000000000900`) | A Pair of Metals | `minecraft:raw_copper`, `immersiveengineering:raw_aluminum`, `immersiveengineering:raw_lead`, `immersiveengineering:ingot_nickel` | 18 / 4 / 0 | Common roll | ores |
| First Steel (`7AFC000000000A00`) | A Coal Oven That Pays Twice | `form/blast_furnace`, `work/blast_furnace` | 21 / 4 / 0 | Rare roll | crude_blast_furnace · slag |
| Steel by the Hopper (`7AFC000000000B00`) | First Steel | `form/advanced_blast_furnace`, `work/advanced_blast_furnace` | 23 / 5 / 0 | Rare roll | improved_blast_furnace |
| Give the Blast Furnace Air (`7AFC000000000C00`) | Steel by the Hopper | `immersiveengineering:blastfurnace_preheater` | 22 / 5 / 0 | — | improved_blast_furnace |
| From Slag to Floors (`7AFC000000000D00`) | First Steel | `immersiveengineering:slag`, `immersiveengineering:slag_brick` | 20 / 5 / 0 | — | slag |
| Wire the First Span (`7AFC000000000E00`) | An Engineer’s Field Manual | `wire/connection` | 17 / 2 / 0 | LV Wire Connector ×2 | wiring |
| Safe Low Voltage (`7AFC000000000F00`) | Wire the First Span | `immersiveengineering:wirecoil_copper_ins`, `immersiveengineering:connector_lv_relay` | 16 / 3 / 0 | Common roll | wiring |
| Read the Grid (`7AFC000000001000`) | Wire the First Span | `immersiveengineering:voltmeter`, `immersiveengineering:current_transformer` | 16 / 3 / 0 | — | current_transformer · wiring |
| A Bank With Sides (`7AFC000000001100`) | Read the Grid | `immersiveengineering:capacitor_lv`, `immersiveengineering:breaker_switch` | 18 / 4 / 0 | — | accumulators · breaker |
| Rise Through the Voltages (`7AFC000000001200`) | A Bank With Sides | `immersiveengineering:connector_mv`, `immersiveengineering:transformer`, `immersiveengineering:capacitor_mv` | 20 / 5 / 0 | Rare roll | wiring · accumulators |
| A High-Voltage Yard (`7AFC000000001300`) | Rise Through the Voltages | `immersiveengineering:transformer_hv`, `immersiveengineering:connector_hv`, `immersiveengineering:wirecoil_steel` | 22 / 5 / 0 | — | wiring |
| Put the River to Work (`7AFC000000001400`) | Wire the First Span | `immersiveengineering:watermill`, `immersiveengineering:dynamo` | 16 / 3 / 0 | — | generator |
| Sails to the Weather (`7AFC000000001500`) | Put the River to Work | `immersiveengineering:windmill`, `immersiveengineering:windmill_sail` | 18 / 4 / 0 | — | generator · Auram wind integration |
| A Quiet Power Pair (`7AFC000000001600`) | Wire the First Span | `immersiveengineering:thermoelectric_generator` | 16 / 3 / 0 | — | thermoelectric |
| Weather Into Storage (`7AFC000000001700`) | A High-Voltage Yard | `form/lightning_rod` | 27 / 5 / 0 | — | lightning_rod |
| Light the Service Yard (`7AFC000000001800`) | A Bank With Sides | `immersiveengineering:floodlight`, `immersiveengineering:electric_lantern` | 20 / 5 / 0 | — | lighting |
| The Workbench and Blueprints (`7AFC000000001900`) | An Engineer’s Field Manual | `immersiveengineering:workbench`, `immersiveengineering:blueprint` | 14 / 2 / 0 | Common roll | workbench · blueprints |
| A Useful Impression (`7AFC000000001A00`) | The Workbench and Blueprints | `form/metal_press`, `work/metal_press` | 19 / 3 / 0 | Iron Plate ×4, Rare roll | metal_press |
| A Rack of Dies (`7AFC000000001B00`) | A Useful Impression | `immersiveengineering:mold_gear`, `immersiveengineering:mold_wire`, `immersiveengineering:mold_packing_4`, `immersiveengineering:mold_unpacking` | 18 / 4 / 0 | — | metal_press · blueprints |
| Ore Through the Crusher (`7AFC000000001C00`) | The Workbench and Blueprints | `form/crusher`, `work/crusher` | 19 / 3 / 0 | Rare roll | crusher |
| Logs Through the Sawmill (`7AFC000000001D00`) | The Workbench and Blueprints | `form/sawmill`, `work/sawmill` | 19 / 3 / 0 | Rare roll | sawmill |
| A Recipe on Repeat (`7AFC000000001E00`) | A Useful Impression | `form/assembler`, `work/assembler` | 21 / 4 / 0 | — | assembler |
| A Blueprint on Repeat (`7AFC000000001F00`) | A Recipe on Repeat | `form/auto_workbench`, `work/auto_workbench` | 23 / 5 / 0 | — | automated_workbench |
| Mix a Pourable Floor (`7AFC000000002000`) | Ore Through the Crusher | `form/mixer`, `work/mixer` | 21 / 4 / 0 | — | mixer · concrete |
| Bottling Line (`7AFC000000002100`) | Mix a Pourable Floor | `form/bottling_machine`, `work/bottling_machine` | 23 / 5 / 0 | — | bottling_machine |
| Carbon for the Arc (`7AFC000000002200`) | Ore Through the Crusher | `immersiveengineering:ingot_hop_graphite`, `immersiveengineering:graphite_electrode` | 18 / 4 / 0 | — | graphite · arc_furnace |
| Make the Arc Strike (`7AFC000000002300`) | Carbon for the Arc, A High-Voltage Yard | `form/arc_furnace`, `work/arc_furnace` | 23 / 5 / 0 | — | arc_furnace |
| A Second Life for Alloy (`7AFC000000002400`) | Make the Arc Strike | `work/arc_recycling`, `immersiveengineering:ingot_steel`, `immersiveengineering:plate_steel` | 25 / 5 / 0 | — | arc_furnace |
| A Guided Conveyor (`7AFC000000002500`) | The Workbench and Blueprints | `immersiveengineering:conveyor_basic`, `immersiveengineering:conveyor_vertical`, `immersiveengineering:conveyor_dropper` | 16 / 3 / 0 | Common roll | conveyors |
| Choose the Item’s Exit (`7AFC000000002600`) | A Guided Conveyor | `immersiveengineering:sorter`, `immersiveengineering:item_batcher`, `immersiveengineering:conveyor_splitter`, `immersiveengineering:conveyor_extract` | 18 / 4 / 0 | Rare roll | item_router · item_batcher |
| A Pump With Somewhere to Send It (`7AFC000000002700`) | A Guided Conveyor | `immersiveengineering:fluid_pipe`, `immersiveengineering:fluid_pump`, `immersiveengineering:metal_barrel`, `immersiveengineering:jerrycan` | 18 / 4 / 0 | — | fluid_transport · barrel · jerrycan |
| Bulk Storage in Two Forms (`7AFC000000002800`) | A Pump With Somewhere to Send It | `form/tank`, `form/silo` | 23 / 5 / 0 | — | tank · silo |
| Send Liquids to the Right Bay (`7AFC000000002900`) | A Pump With Somewhere to Send It | `immersiveengineering:fluid_sorter`, `immersiveengineering:fluid_placer`, `immersiveengineering:wooden_barrel` | 20 / 5 / 0 | — | fluid_router |
| Carry Redstone Across the Shop (`7AFC000000002A00`) | Choose the Item’s Exit | `immersiveengineering:wirecoil_redstone`, `immersiveengineering:connector_redstone`, `immersiveengineering:connector_probe`, `immersiveengineering:redstone_breaker` | 20 / 5 / 0 | — | redstone_wire · breaker |
| A Workshop That Makes Decisions (`7AFC000000002B00`) | Carry Redstone Across the Shop | `immersiveengineering:circuit_table`, `immersiveengineering:logic_circuit`, `immersiveengineering:logic_unit`, `immersiveengineering:turntable` | 22 / 5 / 0 | — | logic_circuits · turntable |
| Commission the Works (`7AFC000000002C00`) | A Useful Impression, First Steel, Wire the First Span | `work/metal_press`, `work/blast_furnace`, `wire/connection` | 44 / 8 / 1 | Steel Mechanical Component ×6, Epic roll | Workshop capstone |
| A Wet Workshop (`7AFC000000002D00`) | An Engineer’s Field Manual | `immersiveengineering:cloche`, `immersiveengineering:fertilizer` | 14 / 2 / 0 | — | garden_cloche |
| An Actual Crop Under Glass (`7AFC000000002E00`) | A Wet Workshop | `work/cloche` | 19 / 3 / 0 | Rare roll | garden_cloche |
| A Botanist’s Glasshouse (`7AFC000000002F00`) | An Actual Crop Under Glass | `mysticalagriculture:air_seeds` | 18 / 4 / 0 | — | Auram Garden Cloche datapack |
| Press Hemp for Oil (`7AFC000000003000`) | A Wet Workshop | `form/squeezer`, `work/squeezer` | 19 / 3 / 0 | minecraft:bucket ×2, Rare roll | squeezer |
| Ferment the Sugars (`7AFC000000003100`) | A Wet Workshop | `form/fermenter`, `work/fermenter` | 19 / 3 / 0 | Rare roll | fermenter |
| A Continuous Biodiesel Line (`7AFC000000003200`) | Press Hemp for Oil, Ferment the Sugars | `form/refinery`, `work/refinery` | 21 / 4 / 0 | — | refinery |
| Fuel a Working Grid (`7AFC000000003300`) | A Continuous Biodiesel Line, A High-Voltage Yard | `form/diesel_generator`, `work/diesel_generator` | 23 / 5 / 0 | — | diesel_generator |
| Chemicals to a Solid Sheet (`7AFC000000003400`) | A Continuous Biodiesel Line | `immersiveengineering:phenolic_resin_bucket`, `immersiveengineering:plate_duroplast` | 20 / 5 / 0 | — | chemicals · plastic · redstone_acid |
| The Surveyor’s Kit (`7AFC000000003500`) | An Engineer’s Field Manual | `immersiveengineering:sample_drill`, `immersiveengineering:survey_tools` | 14 / 2 / 0 | LV Wire Coil ×3, Common roll | minerals |
| Read the Core (`7AFC000000003600`) | The Surveyor’s Kit | `survey/sample` | 19 / 3 / 0 | Rare roll | minerals |
| The Geologist’s Map (`7AFC000000003700`) | Read the Core | `survey/map` | 21 / 4 / 0 | — | villagers · minerals |
| A Wheel That Brings Up Ore (`7AFC000000003800`) | Read the Core, A High-Voltage Yard | `form/excavator`, `work/excavator` | 21 / 4 / 0 | — | excavator |
| An Industrial Site in Service (`7AFC000000003900`) | A Wheel That Brings Up Ore, Make the Arc Strike, Fuel a Working Grid | `work/excavator`, `work/arc_furnace`, `work/diesel_generator` | 44 / 8 / 1 | Heavy Engineering Block ×4, Epic roll | Industrial capstone |
| A Drill You Carry (`7AFC000000003A00`) | The Surveyor’s Kit | `immersiveengineering:drill`, `immersiveengineering:drillhead_iron` | 16 / 3 / 0 | — | mining_drill |
| Heads, Seals and Portable Repairs (`7AFC000000003B00`) | A Drill You Carry | `immersiveengineering:drillhead_steel`, `immersiveengineering:toolupgrade_drill_waterproof`, `immersiveengineering:maintenance_kit` | 18 / 4 / 0 | — | mining_drill · maintenance_kit |
| The Forester’s Buzzsaw (`7AFC000000003C00`) | A Drill You Carry | `immersiveengineering:buzzsaw`, `immersiveengineering:sawblade`, `immersiveengineering:toolupgrade_buzzsaw_spareblades` | 18 / 4 / 0 | — | buzzsaw |
| Outfit the Engineer (`7AFC000000003D00`) | An Engineer’s Field Manual | `immersiveengineering:toolbox`, `immersiveengineering:earmuffs` | 14 / 2 / 0 | Common roll | toolbox · ear_defenders |
| Put Power Into a Device (`7AFC000000003E00`) | Outfit the Engineer | `immersiveengineering:charging_station`, `work/charging_station` | 19 / 3 / 0 | Rare roll | charging_station |
| A Battery on Your Back (`7AFC000000003F00`) | Put Power Into a Device | `immersiveengineering:powerpack`, `immersiveengineering:capacitor_lv`, `immersiveengineering:toolupgrade_powerpack_induction` | 18 / 4 / 0 | — | powerpack |
| A Way Across the Valley (`7AFC000000004000`) | Outfit the Engineer | `immersiveengineering:skyhook`, `immersiveengineering:glider`, `immersiveengineering:wirecoil_structure_steel` | 16 / 3 / 0 | — | skyhook · glider |
| The Engineer’s Equipment Rack (`7AFC000000004100`) | Outfit the Engineer | `immersiveengineering:revolver`, `immersiveengineering:speedloader` | 16 / 3 / 0 | — | revolver · bullets |
| A Powered Projectile Tool (`7AFC000000004200`) | The Engineer’s Equipment Rack | `immersiveengineering:railgun`, `immersiveengineering:toolupgrade_railgun_scope` | 18 / 4 / 0 | — | railgun |
| Carry the Right Fluid (`7AFC000000004300`) | The Engineer’s Equipment Rack | `immersiveengineering:chemthrower`, `immersiveengineering:toolupgrade_chemthrower_multitank` | 18 / 4 / 0 | — | chemthrower |
| Workshop Protection (`7AFC000000004400`) | The Engineer’s Equipment Rack | `immersiveengineering:shield`, `immersiveengineering:toolupgrade_shield_flash`, `immersiveengineering:armor_faraday_chestplate` | 18 / 4 / 0 | — | shield · wiring |
| Controlled Industrial Defenses (`7AFC000000004500`) | Workshop Protection | `immersiveengineering:tesla_coil`, `immersiveengineering:turret_gun`, `immersiveengineering:turret_chem` | 20 / 5 / 0 | — | tesla_coil · turrets |
| An Engineer’s Signature (`7AFC000000004600`) | Outfit the Engineer | `immersiveengineering:shader_bag_common` | 16 / 3 / 0 | — | shader · villagers |
| Useful Bits for a Workshop (`7AFC000000004700`) | Outfit the Engineer | `immersiveengineering:electromagnet`, `immersiveengineering:strip_curtain`, `immersiveengineering:cushion` | 16 / 3 / 0 | — | electromagnet · metalconstruction |

The Journal awards 1383 Engineer XP, 276 Knowledge, and 2 Power across the chapter.

## Historical verification before the redesign

These measurements describe the retired bonuses. The new powers use normal machine rates and wire limits.

AuramCore 1.0.178 passed all 139 build tests. The Forge 47.4.10 dedicated fixture used the installed Immersive Engineering, Adapt and FTB jars, with Mystical Agriculture, Mystical Agradditions and Auram's Paxi cloche datapack. The player acquired the first wire, formations, crops, survey, charge, fuel, metal and advanced process records through native actions. The fixture paid the actual Engineer villager offer for a marked map. It also supplied materials, power and a test deposit to exercise the industrial machines. Zero work records were seeded. All 71 Journal quests reached completion through their dependency graph, with 24 one-stack random claims and duplicate-claim protection on both Power rewards. Joining the party did not give the teammate the other engineer's XP. A separate restart verified the persisted workshop owner, rank III, task records and capstone claims. The artifact also reached world-ready when Immersive Engineering was absent.

| Native measurement | Stock | Rank I | Rank II | Rank III | Disabled |
| --- | ---: | ---: | ---: | ---: | ---: |
| Successful LV span, blocks | 16 | 17 | 19 | 20 | 16 |
| Coke batch working ticks | 1,800 | 1,620 | 1,440 | 1,260 | 1,800 |
| Wheat Cloche output, ticks | 641 | 558 | 494 | 443 | 641 |
| Core Sample Drill FE per work tick | 40 | 34 | 30 | 24 | 40 |
| Charging Station FE delivered per tick in fixture | 256 | 294 | 332 | 384 | 256 |
| Biodiesel consumed per paid draw, mB | 40 | 36 | 32 | 28 | 40 |

The muted background client used the real Akashic Tome morph function and opened the mod's Manual. It checked an initially hidden chapter, the immediate entry branches, the expanded chapter at fit-to-view and workshop zoom, the task icon and “below” tooltip, the localized Engineer reward text and Manual icon, and all 24 new Tips alongside 81 existing Tips. Forge emitted its existing NightConfig shutdown exception after the client fixture had saved the world and screenshots. This was also present before the Engineer change.

- Journal review artifacts are in `/private/tmp/auram-engineer-qa/client178-layout/screenshots`.
- Dedicated verification logs are in `/private/tmp/auram-engineer-qa/dedicated-native-release178.log` and `/private/tmp/auram-engineer-qa/dedicated-reload-release178.log`.
- The production artifact has SHA-256 `37a440c13f68f947109b5994b92978db2be34a0fd1b4f142a70ec965e8ca5b70`. [AuramCore 1.0.178 release](https://github.com/AuramMods/AuramCore/releases/tag/1.0.178).
