# Psychedelicraft progression in Auram

## Installed release and evidence

Auram ships Psychedelicraft 1.20.1-port.5 for Forge 47.4.10. The JAR matches the release asset SHA-256 `91cfc7f9805609a09ee3738adbe66eda1f814de7e64d95d219f0e8b82aa607b7` from source revision `038caf37a9cd81b59a77abf97fb62f3c9e3700d2`. The archive has 95 recipe definitions, 24 native advancements, 67 Patchouli entries and 39 native Tips. The Journal follows the installed mechanics and refers to the game's Field Guide for the full recipe and effect catalog. [Forge port release](https://github.com/AuramMods/Psychedelicraft/releases/tag/v1.20.1-port.5) · [Matching sources](https://github.com/AuramMods/Psychedelicraft/tree/038caf37a9cd81b59a77abf97fb62f3c9e3700d2).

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

| Adaptation | Required personal work | Rank I / II / III |
| --- | --- | --- |
| Careful Shearing | Use native shears on Agave and actually remove a growth stage | Recover one extra leaf per accumulated 20% / 40% / 60% of successful harvests. |
| Dry Bench | Personally remove a native drying-table result | Add 1 / 2 / 3 ordinary Minecraft XP per three hand-collected results, with fractional credit saved across partial takes. |
| Open Vat | Finish a genuine fermentation stage in a personally supplied or operated tub | 10% / 20% / 30% shorter native fermentation stages. Vinegar and cold storage use native timing. |
| Cellar Keeper | Finish a genuine barrel maturation stage from a personally supplied batch | 10% / 20% / 30% shorter maturation stages. Native capacity and stage counts remain authoritative. |
| Heat Control | Complete a native distillation stage with a working outflow on a personally supplied batch | 8% / 16% / 24% shorter already heat-adjusted distillation stages. |
| Glass Anchor | Gain real reserve from a live rift in a jar the player opened for collection | 10% / 20% / 30% faster collection while the owner operates it. Use the native lid, range and overfill behavior. |

Record paid starter craft, recognized crop harvest, hand drying, native mashing, fermentation, barrel maturation, distillation, solid slurry collection, registered serving/trading outcomes and capture as appropriate. Use saved first-time receipts and small per-activity five-minute repeat caps. Give drying XP to the actor taking the output. It is useful to give mash or aged brew work to the personally supplied batch's operator rather than attributing it to the nearest player. Stamp manual accepted fluid input and actual matching mash starts. Clear old ownership on new anonymous fills or a drained tank. Keep UUIDs with saved machine data and resolve only an eligible online player in the same dimension. Direct-hand and GUI vessel intake can both be supported through the native committed transfer. Native stage speed applies while the operator has the adaptation active. Ordinary automation still works at its stock timing. Rift ownership changes on actual use and requires a native live transfer before it yields first XP. Perks and XP require survival players. No fluid, seed or item returns are made for cancelled, previewed, or failed actions.

Test at stock settings or shortened isolated timings that use the same native code paths. Verify actual inputs, denied or blocked stage updates, different operators, hopper support, all six three-rank effects, direct and menu transfers, preserved metadata, exact book/Tome discovery, reload and optional-mod absence. Check the resulting read-only Journal over the blurred map on a muted background client and keep finished camera views in the QA directory.

## Personal progression and repeat limits

| Activity | Exact evidence | First XP | Repeat per five minutes |
| --- | --- | ---: | --- |
| Discover | Hold the exact held native Field Guide or do qualifying paid work | 10 | — |
| Workshop crafting | Craft the Field Guide, named machinery, vessels, equipment or specialist item from a result slot | 7 per named output | 1 XP, 14 maximum across repeat crafts |
| Fieldwork | Harvest a qualifying crop, reduce a grown lattice crop, or remove a growth stage from Agave with native shears | 5 / 7 / 8 by work type | 1 XP, 12 maximum |
| Trade | Trade successfully for a Psychedelicraft result | 10 | 1 XP, 12 maximum |
| Drying | Personally take real dry products from the native output slot | 10 plus 6 per first result species | 2 XP, 16 maximum |
| Mashing | Paid matching basin recipe completes in the native pulse path | 10 plus 6 per first liquid | 2 XP, 16 maximum |
| Fermentation | Actual native stage under the supplied batch's operator, with separate final-stage receipt | 10 plus 9 for the second stage | 1 XP, 14 maximum |
| Cellar | Actual maturation and separate final-stage outcome | 12 plus 14 for the final stage | 1 XP, 14 maximum |
| Distillation | Successful stage with live compatible outlet, with separate spirit and concentrate receipts | 12 plus 8 for spirit, 10 per concentrate milestone | 1 XP, 14 maximum |
| Vinegar and slurry | Native transformation or hardening under the responsible operator | 8 / 9 | Slurry 1 XP, 8 maximum |
| Coffee | Take Coffee Beans, the native cup recipe, and the second warmed cup from their real menus | 8 / 9 / 10 | 1 XP, 10 maximum |
| Serving | Finish a native brew or coffee serving | 8 per liquid | 1 XP, 10 maximum |
| Rift | Jar accepts liquid reserve from a live non-critical rift. The player accumulates real captures equal to five percent jar capacity. | 14 / 20 | — |

The stage owner follows the committed hand or vessel-slot intake. Continued legitimate processing after a saved reload uses that UUID. Anonymous refills and empty tanks clear the stage owner. The denominator for stage timing rounds upward and each stage lasts at least one tick. A player may use the native automation from any skill level. Automation and offline cycle completion receive stock timings and provide no personal XP. Owner lookup requires an online eligible player in the same dimension. Historical proof of two-stage work can complete the corresponding Journal order. Buying dried produce can complete supply inventories. The Dry Bench unlock checks a witnessed hand take. Knowledge and optional Power from the Journal are separate manual claims. Each adaptation costs one Power initially and two per upgrade, subject to normal Adapt skill eligibility.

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

## Verification

AuramCore 1.0.180 passed all 139 clean-build tests. The reobfuscated production JAR reached world-ready on Forge 47.4.10 with the installed Psychedelicraft 1.20.1-port.5 and also with Psychedelicraft absent. The isolated native fixture shortened server batch timers while exercising actual game interactions. It paid the installed crop, crafting, drying, furnace, trade, resolved vat and cellar recipes through the normal native interactions. The stage-zero Grape criterion and stage-two Cane criterion both passed. Native stages kept their amounts and attributes, refused a blocked distillation receiver, and credited the player who made a successful direct or vessel-menu intake. Anonymous intake remained unattributed.

The dry-bench test measured 3 / 4 / 5 / 6 / 3 ordinary XP for the native, ranked and disabled takes. Native fermentation and maturation stages measured 40 / 36 / 32 / 28 / 40 ticks. A Magma-heated distillation stage measured 51 / 47 / 43 / 39 / 51 ticks. Real non-critical rift collection increased from 0.001 reserve units per full-open tick to 0.0011 / 0.0012 / 0.0013, then returned to the native rate with the perk disabled. Agave harvested its real native leaf drop and added precisely one, two or three inventory leaves per five accepted ranked shears. Early purchase attempts were rejected. Production Forge exercised all 39 quests, 28 manual rolls and two personal Power claims without seeding workshop receipts. The restart verified the saved operating player, Rifts capstone receipt, rank III and personal claim state.

The muted background client opened the native Field Guide through a real Akashic Tome transformation and held use. The Journal started hidden, revealed the expected first options, and showed the full route and connected cellar capstone in read-only mode. The fieldwork icon and tooltip used the required item and pointed below. Skill rewards read Drugs and used the Distillery icon. The client loaded the 39 native Psychedelicraft Tips alongside 81 other Tips. Its existing Forge NightConfig unload exception happened after screenshots and world saves.

- Journal and Field Guide evidence is under `/private/tmp/auram-drugs-qa/client180-layout/screenshots`.
- Dedicated evidence is in `/private/tmp/auram-drugs-qa/dedicated-native-release180.log` and `/private/tmp/auram-drugs-qa/dedicated-reload-release180.log`.
- The production JAR SHA-256 is `6d6527031455fd9334977e1ce3908fe1b1928f10e46d4fc3cc0c64d1c1d44fe8`. [AuramCore 1.0.180](https://github.com/AuramMods/AuramCore/releases/tag/1.0.180).
