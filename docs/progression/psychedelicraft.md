# Psychedelicraft progression in Auram

## Installed release and evidence

Auram ships [Psychedelicraft 1.20.1-port.7](https://github.com/AuramMods/Psychedelicraft/releases/tag/v1.20.1-port.7) for Forge 47.4.10. The installed JAR has SHA-256 `51b2205c633c0d8b65ab7588180bacecbae42cc62bbb9b283b216ff4655fc0a6`, 95 recipe definitions, 24 native advancements, 67 Patchouli entries and 39 native Tips. See the Field Guide for the full recipe and effect catalog.

## Research before authoring

| Region | Installed behavior and evidence |
| --- | --- |
| Guide and first contact | The conditional `guide_book` recipe combines a Book and Red Dye and returns `patchouli:guide_book` tagged `{"patchouli:book":"psychedelicraft:psychedelicraft"}`. Held use opens the custom Patchouli guide. The pack includes Patchouli, Akashic Tome and native Tips. `basics/guide`, `basics/first_harvest`. |
| Fieldwork | Plains and many tagged forests or hills have native tall crops. Coca has additional jungle selectors. Plains greenhouse and vineyard pieces and desert greenhouses generate with native village integration. Novice farmers and drying-table dealers provide alternatives to worldgen. The pack enables crop generation, chest integration and trades. Juniper has its own seedling, logs, boats and fruit. Wine Grapes spread to lattice without consuming a grape, and a ripe lattice is harvested with shears. Shearing a sufficiently grown Agave reduces its age and yields leaves, making it a renewable harvest. Morning Glory forms another lattice crop, and Peyote prefers sand. Native Coffea, hops, tall crops, nightshades and vanilla mushrooms fill out the catalogue. `growing/finding_plants`, `growing/lattices`, species guide pages, Forge biome modifiers and `AgavePlantBlock`. |
| Drying | Wood and iron tables use nine single-ingredient input slots and one result. Ordinary installed recipes give three items. Light and biome affect heat. Open rain can reset progress. Base configured maximum-heat durations are 19,200 ticks on wood and 14,400 on iron. Horizontal sides expose input and vertical sides expose output. Comparator and weak power expose different signals. Native hand collection awards ordinary XP using the actual removed count, including partial shift-click. Hopper removal bypasses that result slot. `processing/drying`, `DryingTableBlockEntity.tick`, `DryingTableMenu.ResultSlot.onTake`. |
| Mashing and transfers | A placed Mash Tub occupies a 3×3 footprint and holds 32,000 mB. For matching inputs the player pays the items one at a time, then the tub locks transfers during a short pulsed stew and rewrites the entire batch. An invalid combination of recognized ingredients turns the batch to slurry. Vessels can transfer by direct interaction, a grid recipe, or machine slots. The menu moves up to 50 mB per tick. Native vessels preserve brew attributes and compatible transfers can be partial. Flasks and Distilleries hold 8,000 mB; Barrels hold 16,000. Sided machine inputs and outputs have different access. Unusual containers and filled vessels need their real tank data. `processing/mashing`, `processing/transfers`, `processing/vessels`, `MashTubBlock.interact`, `FluidMachineBlockEntity.transferHeldFluid`. |
| Fermentation, aging and vinegar | The open tub runs two native fermentation stages with recipe-specific timing. Fully fermented liquid eventually acetifies if left in the tub. Move it to a vessel for transport, or into a barrel for maturation. Distillation must precede maturation. Barrel maturation preserves the brew metadata and wine becomes vinegar at stage 16. This makes a plain container or a recipe preview poor evidence of work. The native wash advancements recognize stage-two Wheat and Cane withdrawals and stage-zero Grape withdrawals. `processing/fermenting`, `processing/aging`, `BrewProcess`, `BrewProfile`, `PSCriteria.tookMash`. |
| Distilling and concentrates | The receiver has to connect to the spout, accept its output and have room. Heat rates over ordinary blocks, Magma Block, the native fire/campfire tags, and Lava are 1× / 2× / 3× / 7×. A fermented unaged brew can go through 16 native stages. Each successful stage retains the brew in the Distillery and sends 1 mB of slurry to the receiver when there is enough volume. A flower-extract stage gains its concentration in the receiver at 2 mB input to 1 mB output, with two stages maximum. A blocked receiver pauses processing. Slurry hardens in an eligible tank at 4,000 mB per dirt after the installed 36,000-tick default. `processing/distilling`, `processing/slurry`, `DistilleryBlockEntity.tickProcessing`, `BrewProcess.distillationOutput`. |
| Cups, preparations and display | The stone cup holds 250 mB, a mod bottle 2,000 mB and the native shot glass 40 mB. Vessel type, contents and capacity determine allowed transfers and serving. Coffee has a native recipe and two furnace warmth levels, carries its warmth on the vessel, and cools in a processing tank. Rack, placed drinks, paper bags, field tools, staged flower extracts, mushroom drying, specialist outputs and the compact obsidian workflow have independent stock guide entries. Bunsen burners and trays are decorative. Each preparation quest can use the relevant game's tag, item, stock criterion or registered recipe output. `preparations/*`, `advanced/display`, `advanced/stomach`, `processing/vessels`. |
| Traders and effects | An unemployed villager can claim a drying table or iron drying table to supply stock in three tiers. The pool varies by tier and generated offer. Native player-only profiles can change targeting, reach, appearance, sound and movement. Client settings manage motion, shaders, chat and music separately. Native brewing advancements check the exact consumed fluid, style and maturation through `PSCriteria.drankBrew`. Administrative effect and hallucination commands are operator utilities. The Journal covers observing game profiles as optional reading and avoids requiring unsafe in-game effect stacking. `advanced/villagers`, `advanced/client_settings`, `advanced/advancements`, `effects/*`. |
| Rifts and optional routes | The installed config rolls one spawn chance per 216,000 player ticks and sets the Rift Jar creative catalog toggle off. The ordinary jar recipe remains registered. A placed jar near and below a live Reality Rift uses its lid and collect/discharge controls. A charged jar persists through pickup and placement. Above one full rift's reserve it may break and release its contents. Glitch blocks behave as an unstable encounter resource. Harmonium's config defaults off, including its creative/dealer listings. Its guide and recipe describe the optional content. Keep Harmonium, throwable items and condition-specific effects out of compulsory paths and random payouts. `discoveries/rifts`, `discoveries/harmonium`, `RiftJarBlockEntity.tick`, `PSConfig`. |

Crafting statistics can recover old equipment work. Native old wash and brew advancements can certify exact historical stage or serving outcomes. Drying advancement criteria track possession and can be satisfied by a gift or purchase. They can help returning players find that path but do not certify personal drying work or unlock an effect that depends on it. Raw seeds or incidental chest loot do not show that a player has chosen a workshop.

## Drugs design

Register `auram:drugs` as **Drugs**, with the Distillery icon and a warm rose accent. Reveal its Journal on holding the exact Field Guide in either hand, including when a transformed Tome exposes the real tagged book, or after attributable workshop work. Use exact starter crafting statistics and selected native finished-brew criteria for historical enrollment. Ambient crop pickups, a different Patchouli book, and a purchased dry result provide no first-work XP.

Spread the Journal into field supplies, drying and craftwork, cups and display, native fermentation and cellar work, and Reality Rifts. Start branches as their immediate requirements resolve. Inquiry into playable effects and optional content points to the shipped guide. Make independent routes for ancient or traded supplies. Let normal item possession satisfy equipment quests. Tie active production quests to the native success path whenever possible and explain explicitly where the profile recognizes old criteria or ordinary possession. Reserve Power for a functioning cellar and a captured Reality Rift. Use one weighted stack for each manually claimed Common, Rare, or Epic draw. Keep the 39 stock Tips.

Earn each unlock yourself, even with the Journal closed. A prior personal unlock counts for the same save key. Ranks add to one another and cost 3, 3 and 4 Knowledge before modifiers. Each power uses 1 Power in total. The old bonuses no longer apply.

Press Adapt for the action shown. Alt + Adapt cycles choices. Ctrl + Adapt mutes the prompt. Sneaking changes specific actions. Unless stated otherwise, powers add no cooldown. Tips: `minecraft/kubejs/assets/auram/tips/psychedelicraft/`.

- **Agave Lens** (`auram:drugs/careful_shearing`): Shear a grown Agave. Hold a spyglass with an Agave Leaf offhand and press Adapt to fit the leaf. Hold the glass to see the edges of up to four Reality Rifts within 24 blocks. II shows which way the nearest one moves. At III, Sneak + Adapt projects its outline on the ground for everyone for 10 seconds.
- **Survey Flight** (`auram:drugs/dry_bench`): Collect dried Peyote by hand from a drying table and fly with Peyote Flight. Hold a feather and press Adapt to hold your height. At II, aim at a block within reach to circle it. At III, trace up to 30 seconds of flight, return within one block of the start and select Ride. Put the feather away to build with both hands. Press Adapt to stop. Landing or losing Peyote Flight clears the path. Flight still costs saturation.
- **Sour Switch** (`auram:drugs/open_vat`): Supply a Mash Tub and finish a fermentation stage. Aim a stick at your tub and press Adapt to cycle the remaining stages or release it. The tub stops at the selected stage. At II, press Adapt with one empty Bottle to draw 250 mB and let the rest sour. III adds routing. Set Flasks two blocks from the center: north for up to 250 mB of stage one, east for up to 250 mB of stage two and south for all the vinegar. A missing or blocked Flask pauses that stage. Stay online in the same dimension or the tub runs normally.
- **Vintage** (`auram:drugs/cellar_keeper`): Supply a barrel and finish an aging stage. Press Adapt at an aged barrel with one empty Psychedelicraft Bottle to sample 250 mB without restarting the timer. At II, sneak to seal 1,000 mB at the current age. At III, hold a different aged brew or vintage in each hand, exactly 1,000 mB per Bottle. Press Adapt to blend both Bottles. Each keeps its litre and alternates effects every sip. Vinegar and blends cannot be blended again.
- **Second Sight** (`auram:drugs/heat_control`): Supply a Distillery and finish a stage. Drink a distilled spirit to outline creatures within 16 blocks for 30 seconds. It works in campfire smoke, Smoke Screen ash and machine Vapor. A vent clears the outline. Walls still block sight. At II, press Adapt with a spirit Bottle to share sight with teammates in view within five blocks. At III, Sneak + Adapt throws mist up to 12 blocks. Invisible monsters within three blocks of impact glow for 10 seconds. Either mist costs 250 mB.
- **Bottled Rift** (`auram:drugs/glass_anchor`): Collect reserve from a live Reality Rift in a jar you opened. After 10 seconds of travel, press Adapt with one Rift Jar to replay your path as a ghost. At II, Sneak + Adapt sends it up to 12 blocks ahead to distract monsters. At III, either ghost can trip pressure plates and tripwires. Each costs 5% of a jar. Keep within 32 blocks. Only one ghost can run at a time.

The player who takes a drying result earns the XP. A successful intake by hand or through a vessel slot records the operator on the machine. Emptying the tank or refilling by automation clears the operator. Processing keeps its normal speed, including when the operator is offline. Only an eligible player online in the same dimension gets credit. A Rift Jar records its operator when a player opens it. Only a live transfer earns capture XP.

Test at stock settings or shortened isolated timings that use the same native code paths. Verify actual inputs, denied or blocked stage updates, different operators, hopper support, all six three-rank effects, direct and menu transfers, preserved metadata, exact book/Tome discovery, reload and optional-mod absence. Check the resulting read-only Journal over the blurred map on a muted background client and keep finished camera views in the QA directory.

## Personal progression and repeat limits

| Activity | Exact evidence | First XP | Repeat per five minutes |
| --- | --- | ---: | --- |
| Discover | Hold the exact held native Field Guide or do qualifying paid work | 10 | — |
| Workshop crafting | Craft the Field Guide, named machinery, vessels, equipment or specialist item from a result slot | 7 per named output | 1 XP, 14 maximum across repeat crafts |
| Fieldwork | Harvest a qualifying crop, reduce a grown lattice crop, or remove a growth stage from Agave with native shears | 5 / 7 / 8 by work type | 1 XP, 12 maximum |
| Trade | Trade successfully for a Psychedelicraft result | 10 | 1 XP, 12 maximum |
| Drying and flight | Take dried products from the output slot. After taking dried Peyote, fly with Peyote Flight. | 10 plus 6 per first species, 8 for first flight after drying | Drying: 2 XP, 16 maximum |
| Mashing | Paid matching basin recipe completes in the native pulse path | 10 plus 6 per first liquid | 2 XP, 16 maximum |
| Fermentation | Actual native stage under the supplied batch's operator, with separate final-stage receipt | 10 plus 9 for the second stage | 1 XP, 14 maximum |
| Cellar | Actual maturation and separate final-stage outcome | 12 plus 14 for the final stage | 1 XP, 14 maximum |
| Distillation | Successful stage with live compatible outlet, with separate spirit and concentrate receipts | 12 plus 8 for spirit, 10 per concentrate milestone | 1 XP, 14 maximum |
| Vinegar and slurry | Native transformation or hardening under the responsible operator | 8 / 9 | Slurry 1 XP, 8 maximum |
| Coffee | Take Coffee Beans, the native cup recipe, and the second warmed cup from their real menus | 8 / 9 / 10 | 1 XP, 10 maximum |
| Serving | Finish a native brew or coffee serving | 8 per liquid | 1 XP, 10 maximum |
| Rift | Jar accepts liquid reserve from a live non-critical rift. The player accumulates real captures equal to five percent jar capacity. | 14 / 20 | — |

Historical proof of two-stage work can complete the corresponding Journal order. Purchased dried produce can complete supply inventories but does not count as a drying-table take. Journal rewards are separate from personal unlocks.

## Workshop supply tables

| Tier | Weighted stacks, quantity / weight | Earliest payout |
| --- | --- | --- |
| Common | Lattice 6 / 5, Hop Seeds 3 / 4, Coffea Cherries 4 / 4, Juniper Berries 3 / 3, Glass 8 / 5, Iron Ingot 4 / 4 | First workshop and field supplies. Crop items are obtainable in the field; the table has no finished batches. |
| Rare | Bottle 2 / 5, Flask 1 / 4, Stone Cup 1 / 4, Glass Chalice 2 / 4, Juniper Planks 16 / 5, Copper Ingot 8 / 4 | Finished batch or an equipment branch after its starter. Vessels are empty. |
| Epic | Iron Drying Table 1 / 4, Oak Barrel 2 / 4, Flask 2 / 4, Distillery 1 / 3, Rift Jar 1 / 2, Bottle Rack 2 / 3 | Working Cellar or a genuine five percent reserve. All devices are empty. |

Each linked table pays one manual weighted draw. Fixed quest supplies also use manual claim. The native port's 39 Tips cover early and late gameplay. The chapter adds no duplicate Tips.
## Quest ledger

| Order | Dependencies | Personal proof or hardware | XP / Knowledge / Power | Supplies | Reference |
| --- | --- | --- | --- | --- | --- |
| A Field Guide to Psychedelicraft (`7AFE000000000100`) | — | `discovery` | 10 / 1 / 0 | — | basics/guide |
| Greenhouse to Field (`7AFE000000000200`) | A Field Guide to Psychedelicraft | `psychedelicraft:lattice` | 14 / 2 / 0 | Common roll | growing/finding_plants |
| Fruit on the Lattice (`7AFE000000000300`) | Greenhouse to Field | `psychedelicraft:wine_grapes` | 16 / 3 / 0 | Common roll | growing/grapes |
| A Living Trellis (`7AFE000000000400`) | Greenhouse to Field | `psychedelicraft:morning_glory` | 16 / 3 / 0 | Common roll | growing/lattices |
| Leave a Growing Tip (`7AFE000000000500`) | Greenhouse to Field | `harvest/agave` | 19 / 3 / 0 | minecraft:shears ×1, Common roll | growing/agave |
| Field Collection (`7AFE000000000600`) | Greenhouse to Field | `psychedelicraft:coffea_cherries`, `psychedelicraft:hop_cones`, `psychedelicraft:juniper_berries` | 16 / 3 / 0 | Common roll | growing/coffea |
| Buy from the Workshop (`7AFE000000000700`) | Field Collection | `trader/purchase` | 21 / 4 / 0 | Rare roll | advanced/villagers |
| Hold a Patch in Reserve (`7AFE000000000800`) | A Living Trellis | `psychedelicraft:juniper_sapling`, `psychedelicraft:peyote`, `psychedelicraft:belladonna_seeds` | 18 / 4 / 0 | — | growing/peyote |
| Nine Slots and a Warm Bench (`7AFE000000000900`) | A Field Guide to Psychedelicraft | `psychedelicraft:drying_table` | 14 / 2 / 0 | minecraft:glass_pane ×6, Common roll | processing/drying |
| The First Dried Batch (`7AFE000000000A00`) | Nine Slots and a Warm Bench | `dry/finished` | 19 / 3 / 0 | Rare roll | processing/drying |
| Shelter and Signals (`7AFE000000000B00`) | Nine Slots and a Warm Bench | `psychedelicraft:iron_drying_table` | 16 / 3 / 0 | Common roll | processing/drying |
| The Two Mushroom Colors (`7AFE000000000C00`) | The First Dried Batch | `psychedelicraft:red_magic_mushrooms`, `psychedelicraft:brown_magic_mushrooms` | 18 / 4 / 0 | Rare roll | growing/mushrooms |
| Buds and Leaves (`7AFE000000000D00`) | The First Dried Batch | `psychedelicraft:dried_cannabis_buds`, `psychedelicraft:dried_cannabis_leaf` | 18 / 4 / 0 | Rare roll | growing/cannabis |
| Leaf Stock (`7AFE000000000E00`) | The First Dried Batch | `psychedelicraft:dried_tobacco`, `psychedelicraft:dried_coca_leaves` | 18 / 4 / 0 | Rare roll | growing/coca |
| The Greenhouse Specimens (`7AFE000000000F00`) | The First Dried Batch | `psychedelicraft:dried_belladonna_leaf`, `psychedelicraft:dried_jimsonweed_leaf`, `psychedelicraft:dried_peyote` | 18 / 4 / 0 | Rare roll | processing/drying |
| Workshop Tools and Wrappers (`7AFE000000001000`) | Leaf Stock | `psychedelicraft:smoking_pipe`, `psychedelicraft:bong`, `psychedelicraft:paper_bag` | 20 / 5 / 0 | Rare roll | preparations/smoking_tools |
| Labeled Finished Samples (`7AFE000000001100`) | Buds and Leaves | `psychedelicraft:hash_muffin`, `psychedelicraft:joint` | 20 / 5 / 0 | Rare roll | preparations/cannabis |
| The Obsidian Workshop (`7AFE000000001200`) | Workshop Tools and Wrappers | `psychedelicraft:obsidian_bottle`, `psychedelicraft:obsidian_dust` | 22 / 5 / 0 | Rare roll | preparations/obsidian |
| Cups and Tagged Vessels (`7AFE000000001300`) | A Field Guide to Psychedelicraft | `psychedelicraft:stone_cup`, `psychedelicraft:wooden_mug`, `psychedelicraft:glass_chalice` | 14 / 2 / 0 | minecraft:clay_ball ×6, Common roll | processing/vessels |
| A Furnace for the Cherries (`7AFE000000001400`) | Cups and Tagged Vessels | `coffee/beans` | 19 / 3 / 0 | Common roll | preparations/coffee |
| Bring a Cup up to Temperature (`7AFE000000001500`) | A Furnace for the Cherries | `coffee/cup`, `coffee/hot` | 21 / 4 / 0 | Rare roll | preparations/coffee |
| Nine Bottles on the Rack (`7AFE000000001600`) | Cups and Tagged Vessels | `psychedelicraft:bottle_rack`, `psychedelicraft:bottle` | 16 / 3 / 0 | Rare roll | advanced/display |
| Compare the Small Vessels (`7AFE000000001700`) | Cups and Tagged Vessels | `psychedelicraft:shot_glass`, `psychedelicraft:syringe` | 16 / 3 / 0 | — | processing/vessels |
| Build Around the Basin (`7AFE000000001800`) | A Field Guide to Psychedelicraft | `psychedelicraft:mash_tub`, `psychedelicraft:flask` | 14 / 2 / 0 | minecraft:iron_ingot ×4, Common roll | processing/mashing |
| A Matched Mash (`7AFE000000001900`) | Build Around the Basin | `mash/finished` | 19 / 3 / 0 | Rare roll | preparations/mash_catalog |
| Two Stages in the Open Vat (`7AFE000000001A00`) | A Matched Mash | `process/fermented` | 21 / 4 / 0 | Rare roll | processing/fermenting |
| Build a Cellar (`7AFE000000001B00`) | Two Stages in the Open Vat | `psychedelicraft:oak_barrel`, `process/mature` | 23 / 5 / 0 | Rare roll | processing/aging |
| Copper and a Clear Outlet (`7AFE000000001C00`) | Two Stages in the Open Vat | `psychedelicraft:distillery`, `process/distill` | 23 / 5 / 0 | minecraft:magma_block ×2, Rare roll | processing/distilling |
| Recognize an Overrun (`7AFE000000001D00`) | Two Stages in the Open Vat | `process/vinegar` | 23 / 5 / 0 | — | processing/fermenting |
| Decant the Native Washes (`7AFE000000001E00`) | Two Stages in the Open Vat | `native/wash_grapes`, `native/wash_sugar_cane` | 23 / 5 / 0 | — | advanced/advancements |
| Read a Spirit Batch (`7AFE000000001F00`) | Copper and a Clear Outlet | `process/spirit` | 25 / 5 / 0 | — | processing/distilling |
| The Receiver Holds the Concentrate (`7AFE000000002000`) | Copper and a Clear Outlet | `process/concentrate`, `process/concentrate_twice` | 25 / 5 / 0 | — | preparations/flower_extracts |
| Find a Home for Slurry (`7AFE000000002100`) | Copper and a Clear Outlet | `process/slurry` | 25 / 5 / 0 | — | processing/slurry |
| A Complete Aging Run (`7AFE000000002200`) | Build a Cellar | `process/matured` | 25 / 5 / 0 | — | processing/aging |
| Serve the Native Styles (`7AFE000000002300`) | Build a Cellar | `native/drink_beer`, `native/drink_mature_beer` | 25 / 5 / 0 | — | advanced/advancements |
| The Working Cellar (`7AFE000000002400`) | A Complete Aging Run, Read a Spirit Batch | `process/fermented`, `process/matured`, `process/spirit` | 44 / 8 / 1 | Distillery ×1, Epic roll | processing/aging |
| Glass for a Strange Event (`7AFE000000002500`) | A Field Guide to Psychedelicraft | `psychedelicraft:rift_jar` | 14 / 2 / 0 | Common roll | discoveries/rifts |
| Draw a Live Reserve (`7AFE000000002600`) | Glass for a Strange Event | `rift/capture` | 19 / 3 / 0 | — | discoveries/rifts |
| Take the Reserve Home (`7AFE000000002700`) | Draw a Live Reserve | `rift/reserve` | 44 / 8 / 1 | Rift Jar ×1, Epic roll | discoveries/rifts |

The Journal awards 791 Drugs XP, 152 Knowledge, and 2 Power across the chapter.

## Adventure verification

An isolated Forge server with port.7 exercised all six powers with two survival profiles. The checks covered native shearing and rift projections, flight correction and saturation cutoff, a blocked Flask and a 250 / 250 / 1,500 mB split, barrel timing and alternating servings, smoke outlines, shared and thrown mist, and a ghost tripping a pressure plate. Tests staged machine timers and some inputs. Client rendering and the revised Journal still need a full-pack check.

## Earlier chapter verification

AuramCore 1.0.180 passed all 139 clean-build tests. The reobfuscated production JAR reached world-ready on Forge 47.4.10 with the installed Psychedelicraft 1.20.1-port.5 and also with Psychedelicraft absent. The isolated native fixture shortened server batch timers while exercising actual game interactions. It paid the installed crop, crafting, drying, furnace, trade, resolved vat and cellar recipes through the normal native interactions. The stage-zero Grape criterion and stage-two Cane criterion both passed. Native stages kept their amounts and attributes, refused a blocked distillation receiver, and credited the player who made a successful direct or vessel-menu intake. Anonymous intake remained unattributed.

Production Forge exercised all 39 quests, 28 manual rolls and two personal Power claims without seeding workshop receipts. The restart verified the saved operating player, Rifts capstone receipt, rank III and personal claim state.

The muted background client opened the native Field Guide through a real Akashic Tome transformation and held use. The Journal started hidden, revealed the expected first options, and showed the full route and connected cellar capstone in read-only mode. The fieldwork icon and tooltip used the required item and pointed below. Skill rewards read Drugs and used the Distillery icon. The client loaded the 39 native Psychedelicraft Tips alongside 81 other Tips. Its existing Forge NightConfig unload exception happened after screenshots and world saves.

- Journal and Field Guide evidence is under `/private/tmp/auram-drugs-qa/client180-layout/screenshots`.
- Dedicated evidence is in `/private/tmp/auram-drugs-qa/dedicated-native-release180.log` and `/private/tmp/auram-drugs-qa/dedicated-reload-release180.log`.
- The production JAR SHA-256 is `6d6527031455fd9334977e1ce3908fe1b1928f10e46d4fc3cc0c64d1c1d44fe8`. [AuramCore 1.0.180](https://github.com/AuramMods/AuramCore/releases/tag/1.0.180).
