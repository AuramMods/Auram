# Butchery

## Installed build and sources

- Auram ships Butchery 4.5 for Minecraft 1.20.1 and Forge 47.4.10. The installed `butchery-4.5-forge-1.20.1.jar` has SHA-256 `e2d8549be907b069800c771952f5191b9ecbc8debfc0a33fdad542a7198e0812` and matches the published SHA-512. The manifest gives mod ID `butchery`. The publisher provides an archive and guide, and the version has no linked source repository. The generated procedure names below come from the installed JVM classes. [Modrinth 4.5](https://modrinth.com/mod/butchery/version/S1yv9ghB) · [CurseForge 7394004](https://www.curseforge.com/minecraft/mc-mods/butchery/files/7394004).
- The archive includes 460 recipes, 968 loot tables, 26 gameplay advancements, 789 localized item and block names, and 41 Patchouli pages across 16 guide entries. The book stack is `patchouli:guide_book` with `patchouli:book = "butchery:butchers_guide"`. Auram's Akashic Tome provides that exact stack and its morph tag. The guide's main text covers the initial equipment, blood, salt, the rack, and the grinder. It predates some 4.5 craft recipes and gives a different rack sequence from the current procedures.
- The installed `Butchery.toml` requires a cleaver for carcasses, uses timed draining, enables organ drops and carcass weight, and enables Looting, salt/sulfur generation, and blood spread. Species settings cover ordinary, hostile, aquatic and boss mobs. The cleaver checks in the exact artifact accept `forge:cleaver`, `c:cleaver`, or a weapon with Butcher's Touch on applicable mobs. The native item tag includes Bone, Copper, Iron, Gold, Diamond and Netherite.
- Boots on the release AuramCore 1.0.156 succeeded with the installed 4.5 JAR. The smallest standalone world logged missing Farmer's Delight item references in five optional loot tables. Adding Auram's shipped Farmer's Delight 1.2.9 resolved those references in the fixture. Keep Patchouli for the book and Farmer's Delight for those shared processing routes. The pack's Sulfauram gunpowder recipe accepts Butchery Sulfur among its ingredients.

## Installed play routes

| Route | Native mechanics | Source of truth |
| --- | --- | --- |
| Entry and tools | Obtain the Butchers Guide through the Akashic Tome or begin crafting a real cleaver. Use JEI for the six tool families. Netherite tool upgrades are native smithing recipes. Most carcasses require a cleaver or Butcher's Touch. Typical starter work takes a cleaver, hooks, a supported carcass, a skinning knife, and a place to keep the parts. | Patchouli Book definition, tool tags and item/upgrade recipes, and the variant-specific death procedures. |
| Opening a workshop | Use a Hook attached to a face or horizontal chain to hang a carcass. The native placement produces a block variant, then a cleaver starts draining. Place a Blood Grate below to collect fluid. A wooden or metal Butchers Table gives a working surface for a drained carcass. The native stages also work in valid hanging or floor configurations where supported. | Hook entry, the `Place…carcassProcedure` classes, `CowcarcassbleedingProcedure`, `FillbloodgrateProcedure`, and table block handlers. |
| Processing & harvest | Process a drained carcass with the cleaver. Use the skinning knife for stages that hold skin or fur. Resume the cleaver for portioning. Use a compatible Hammer for turtle, shulker and other hard-shell routes. Native variants use different numbers of stages and produce their own meat, bones, organs, heads, skins or shells. | Species block state families, on-use procedures, vanilla item/block tags, and loot tables. |
| Blood, cleaning and tools | The Grate collects fluid below valid draining stations. Draw ordinary blood into bottles or buckets. Infected sources use their own fluid. The Butchers Papers cycle the grate's supported format. A wet Rag or Sponge cleans blood and wets skins. Re-wet at source water or a full cauldron using the installed interactions. | `BloodgratewithdrawbloodProcedure`, `BloodgratechangeProcedure`, `CleanbloodProcedure`, `WetragProcedure`, and container capabilities. |
| Salt and curing | Gather the underwater salt discs or coastal formations, or fill a Basin and wait for daytime with sky exposure and no rain. The Basin schedules work every 2,000 ticks and accumulates salt through the water-level stages. For a native cure, place skin on a rack, apply `forge:salt` or `c:salt`, then use a sufficiently wet Rag or Sponge. The salted rack stage is 26. The wetting path starts the 1,800-tick conversion. Collect the resulting leather after the rack finishes. | Basin placed features and `BasinupdatetickProcedure`, `PlaceskinonrackProcedure`, `ConvertingskinProcedure`, and `RetrieveskinProcedure`. The shipped advancement records salt before wetting. |
| Powered-by-hand kitchen | The Meat Grinder's gameplay logic covers beef mince, mutton mince, scraps and two sausage types. Sausage takes pork, intestines and an attachment. Blood sausage adds bottled blood. The native progress steps are stored per block entity and recipes take 150 ticks. Take the finished stack from its slot. Cook cuts in a furnace, smoker or campfire where their recipes exist. For spit cooking, mount a drained Pig carcass and use a cleaver to collect the cooked cuts in time. | Six grinder JEI displays and `MeatgrinderrecipeprocedureProcedure`, individual cook recipes, `PlacecarcassonspitroastProcedure`, and native achievements. |
| Use every resource | The Pestle and Mortar has seven installed recipes. Hooves make Slime Balls. Wishbones and Chicken Feet make ordinary Bone Meal. Icy, Wither and Sculk bones make specialized meals. Sulfur and acid have a separate mineral/utility branch. Several native organs and ingredients have individual uses. The wolf diet route turns grinders' surplus into Meat Scraps. | Installed `butchery:pestleandmortarrecipetype` recipes, `PestleupdatetickProcedure`, ore and crafting data, and food/item effects. |
| Hunting and preservation | Explore terrestrial, aquatic, hostile, Nether, and End targets. Shulker and Turtle teach the hammer step. The End dragon route schedules a special carcass after 210 ticks when the native death observer accepts the tool and config. Advanced materials include shells, fur and specialty drops. Capture item and block evidence from the installed variant families. | `EnddragonDropProcedure`, species death events, block loot, mob toggles, and Netherite tool recipes. |
| Trophies, clothing and oddments | Use the Taxidermy Table's three inputs to make a mount. The native output slot consumes the stored inputs when taken. Taxidermy has 79 installed recipes. Use wooden displays, field trophies, four fur pieces, the Butchers Apron and turtle shell equipment for workshop and travel. The Frog Balloon and unusual boat are separate native projects. | `TaxidermytableOnTickUpdateProcedure`, `TaxidermyTakenfromslotProcedure`, decorative and equipment recipes, and the native `breathless` / `itsafloater` advancements. |

Native advancements are useful for recovering old progress. The awarded conditions differ by procedure. Some listen to pickups or check a click before the actual operation. For new gameplay XP, use an accepted loot spawn, an actual native state or tank change, or a paid product transfer. Keep the 4.5 tool gates and state transitions intact.

## Journal and integration design

Assign **Butcher** when an eligible player holds the exact Butchers Guide, including the transformed Tome, crafts a cleaver or starter workshop station, or completes a native processing action. Ordinary leather, food, and looted components alone do not reveal it. On login, use personal crafting statistics and trustworthy Butchery advancement history for existing saves. The chapter remains hidden until that player's unlock.

- **From cleaver to cuts** covers the six materials, Hook placement, valid carcass handling, draining, skinning, head and meat cuts, tools by stage, and cleaning. Follow multiple sample species through the same procedure families.
- **Grates and salt** covers native blood and infected blood, bottles and buckets, paper-selected formats, ordinary cleaning, salt deposits, the Basin and curing. Include the salt-then-wet order and the actual 90-second native cure.
- **Kitchen and resource recovery** covers mince, scraps, both sausage recipes and attachments, cooked cuts, the timed pig spit, all major Pestle output classes, sulfur and acid, and Farmer's Delight recipe integration.
- **Hunts and shells** covers terrestrial, aquatic, hostile and Nether samples, hard shells and their equipment, dragon handling and Netherite tools. Give players routes at different stages of normal Auram progression.
- **Trophies and travel** covers taxidermy input and native product removal, displays and variants, fur, aprons, turtle equipment, and the two unusual travel/toy projects.

Use real output or state changes for personal Journal tasks where they can be detected. For collection nodes, accept durable crafting history or the relevant native item. Use native advancements for catch-up only where they actually represent the stated step. Keep future tasks hidden behind direct dependencies. Place workshop, kitchen, hunt and decorative routes in separate regions. Write practical titles and colored steps, followed by field notes with tool and recipe details. The guide exists, so add tips for the gaps or contradictions in its pages.

Use three reusable Common, Rare and Epic tables with one manual stack per roll. Basic rolls provide hooks, salt, rag supplies or ordinary scraps. Mid-tier rolls may give replaceable workshop supplies or processed meats after their path has been introduced. Reserve higher quantities, decorative mounts and already-unlocked workshop hardware for later rolls. Keep Netherite tools, boss parts and equipment progression outside random payouts. Award modest manual XP and Knowledge and use two Power capstones for complete workshop/kitchen and advanced hunt/trophy work.

Recurring XP should come from finished native work, bounded by the normal five-minute windows. Accept real carcass transformations, filled bottles, cured leather and paid machine outputs. Bank first-time outcomes under stable proof IDs. Require the relevant outcome for each adaptation and keep all five adaptations based on native accepted work. Guard optional mixins on the exact Butchery classes, and limit shared vanilla hooks to the installed target and relevant item or block.

### Adaptations

Earn each unlock yourself, even with the Journal closed. A prior personal unlock counts for the same save key. Ranks add to one another and cost 3, 3 and 4 Knowledge before modifiers. Each power uses 1 Power in total. The old bonuses no longer apply.

Press Adapt for the action shown. Alt + Adapt cycles choices. Ctrl + Adapt mutes the prompt. Sneaking changes specific actions. Unless stated otherwise, powers add no cooldown. Tips: `minecraft/kubejs/assets/auram/tips/butchery/`.

Use the normal workshop recipes. None of these powers changes processing time, extends the roast timer or refunds wetness. Adapt actions have no cooldown.

- **Borrowed Hide** (`auram:butcher/careful_curing`): Take cured leather from a Skin Rack. Use Adapt with the leather and an empty helmet slot. Wild mobs of that species ignore you until you attack. At II, use Adapt empty-handed to call up to 12 matching animals within 16 blocks for 30 seconds. At III, aim at an open gate from the near side to send them through. Give them a clear path. Hides placed before the update have no recorded species.
- **Bait Grinder** (`auram:butcher/steady_crank`): Collect a grinder product. Use Adapt at the grinder with Meat Scraps and an empty off hand. Lay the bait on the ground with Adapt. It draws predators within 12 blocks away from you for 10 seconds. At II, grind in a Butchery head to attract only that species. At III, use a carcass instead to hold the pack for 30 seconds. Each lure costs one scrap and any added head or carcass. A new lure replaces your last one.
- **Salt Circle** (`auram:butcher/salt_keeper`): Collect evaporated salt. Aim salt at the floor and use Adapt to lay a 3-block line for one salt. At II, choose a 7 by 7 square for four salt. Stand at the center or aim at it. Keep the border on solid ground and stay within 32 blocks. One ward lasts 5 minutes. At III, use Adapt empty-handed inside to break the ward and drive out undead.
- **Carving Station** (`auram:butcher/even_heat`): Carve a cooked pig with a cleaver. Lay empty item frames face up within 3 blocks of the spit. Press Adapt with your cleaver and keep aiming at the spit until cooked. Each plate catches one pork cut. Extra drops land normally. At II, stay within 8 blocks so hungry guests can use Adapt empty-handed at the spit to eat. At III, aim a bell at the spit and press Adapt to feed your team and injured meat-eating pets within 8 blocks. Each serving empties one plate.
- **Bloodhound** (`auram:butcher/careful_cleanup`): Clean blood with a wet Rag or Sponge. Your next wipe identifies the animal if the puddle still has a scent. At II, show the Rag to your own standing wolf with Adapt. It searches for the species within 24 blocks. At III, choose Fetch to retrieve a matching dropped carcass. Stay close and follow the wolf. A new search replaces the previous one and lasts up to 30 seconds.

Verify the exact reobfuscated artifact on a dedicated fixture, a fresh restart, and a muted client that opens the native Patchouli guide and the Journal. Test representative meat, salt, rack and table transactions, any declared optional Farmer's Delight route, party claims, and each adaptation's denials and rank effects. Record fixture-supplied elective steps separately from actions completed in the native world.

## Quest ledger

| Order | Dependencies | Personal proof or hardware | XP / Knowledge / Power | Supplies | Reference |
| --- | --- | --- | --- | --- | --- |
| Open the Butchers Guide (`7AD7000000000100`) | — | `discovery` | 9 / 1 / 0 | — | Exact Patchouli book and native discovery |
| Forge a First Cleaver (`7AD7000000000200`) | Open the Butchers Guide | `butchery:bone_cleaver` | 11 / 2 / 0 | — | Bone cleaver recipe and forge:cleaver tag |
| Stock the Tool Rail (`7AD7000000000300`) | Forge a First Cleaver | `butchery:copper_cleaver`, `butchery:iron_cleaver` | 14 / 2 / 0 | — | Copper and Iron cleaver recipes |
| Prepare the Full Cutting Set (`7AD7000000000400`) | Stock the Tool Rail | `butchery:iron_skinning_knife`, `butchery:iron_hammer` | 15 / 2 / 0 | Common roll | Skinning Knife and Hammer recipes |
| Upgrade the Workshop Blades (`7AD7000000000500`) | Prepare the Full Cutting Set | `butchery:gold_cleaver`, `butchery:diamond_cleaver`, `butchery:diamond_skinning_knife`, `butchery:diamond_hammer` | 14 / 2 / 0 | — | Tool metal families |
| Recover Your First Carcass (`7AD7000000000600`) | Forge a First Cleaver | `butchery:cow_carcass` | 14 / 2 / 0 | — | CowcarcassdropProcedure and configured weight |
| Hang a Carcass to Work (`7AD7000000000700`) | Recover Your First Carcass | `butchery:hook`, `work/hang` | 16 / 3 / 0 | — | PlaceCowcarcassProcedure and Hook guide |
| Start the Native Drain (`7AD7000000000800`) | Hang a Carcass to Work | `work/drain`, `butchery:drained_cow_carcass` | 17 / 3 / 0 | — | CowcarcassbleedingProcedure |
| Build a Pair of Butcher Tables (`7AD7000000000900`) | Start the Native Drain | `butchery:oak_butchers_table`, `butchery:metal_butchers_table` | 15 / 2 / 0 | — | Native table block handlers |
| Remove a Skin with the Right Knife (`7AD7000000000A00`) | Start the Native Drain | `butchery:cow_skin`, `work/skin` | 17 / 3 / 0 | — | CowcutupProcedure and HangingcowcutupProcedure |
| Portion the Whole Carcass (`7AD7000000000B00`) | Remove a Skin with the Right Knife | `butchery:raw_ribeye_steak`, `butchery:cow_head`, `butchery:intestines`, `work/cut` | 20 / 3 / 0 | — | Cow cut and organ drop procedures |
| Practice Chicken and Sheep Cuts (`7AD7000000000C00`) | Recover Your First Carcass | `butchery:chicken_carcass`, `butchery:sheep_carcass` | 15 / 2 / 0 | — | Chicken and Sheep drop families |
| Collect Blood Beneath the Hook (`7AD7000000000D00`) | Open the Butchers Guide | `butchery:blood_grate`, `butchery:hook` | 14 / 2 / 0 | — | Blood Grate guide and FillbloodgrateProcedure |
| Bottle and Bucket a Grate (`7AD7000000000E00`) | Collect Blood Beneath the Hook | `butchery:bottle_of_blood`, `butchery:blood_bucket`, `grate/draw` | 18 / 3 / 0 | — | BloodgratewithdrawbloodProcedure |
| Try the Butchers Papers (`7AD7000000000F00`) | Bottle and Bucket a Grate | `butchery:butchers_papers` | 16 / 2 / 0 | — | BloodgratechangeProcedure |
| Handle Infected Blood Separately (`7AD7000000001000`) | Bottle and Bucket a Grate | `butchery:bottle_of_infected_blood` | 17 / 3 / 0 | — | Native infected drops and fluid withdrawal |
| Wash Down a Workshop (`7AD7000000001100`) | Collect Blood Beneath the Hook | `butchery:rag`, `work/clean` | 16 / 3 / 0 | — | WetragProcedure and CleanbloodProcedure |
| Follow the Salt Deposits (`7AD7000000001200`) | Collect Blood Beneath the Hook | `butchery:salt` | 13 / 2 / 0 | — | Salt guide and native tags |
| Harvest an Evaporating Basin (`7AD7000000001300`) | Follow the Salt Deposits | `butchery:basin`, `basin/filled`, `basin/salt` | 20 / 3 / 0 | Common roll | FillsaltbasinProcedure and BasinupdatetickProcedure |
| Cure a Hide into Leather (`7AD7000000001400`) | Follow the Salt Deposits | `butchery:skin_rack`, `butchery:cow_skin`, `rack/leather` | 22 / 3 / 0 | — | PlaceskinonrackProcedure, ConvertingskinProcedure and RetrieveskinProcedure |
| Store Your Salt Reserves (`7AD7000000001500`) | Harvest an Evaporating Basin | `butchery:salt_block` | 14 / 2 / 0 | — | Salt block and decompression recipes |
| Build a Meat Grinder (`7AD7000000001600`) | Open the Butchers Guide | `butchery:meat_grinder` | 14 / 2 / 0 | — | Meat Grinder recipe and GUI |
| Grind Beef and Mutton (`7AD7000000001700`) | Build a Meat Grinder | `grinder/raw_beef_mince`, `grinder/raw_lamb_mince` | 18 / 3 / 0 | — | Native Grinder beef and lamb recipes |
| Turn Offcuts into Meat Scraps (`7AD7000000001800`) | Build a Meat Grinder | `grinder/meat_scraps` | 15 / 2 / 0 | — | Grinder scraps recipes and tags |
| Make a String of Sausages (`7AD7000000001900`) | Grind Beef and Mutton | `butchery:sausage_attachment`, `grinder/raw_sausage` | 18 / 3 / 0 | — | Native sausage and cook recipes |
| Make Blood Sausage (`7AD7000000001A00`) | Make a String of Sausages | `grinder/raw_blood_sausage` | 21 / 3 / 0 | Rare roll | Native blood sausage recipe |
| Cook Several Cuts (`7AD7000000001B00`) | Grind Beef and Mutton | `butchery:cooked_ribeye_steak`, `butchery:cooked_beef_mince`, `butchery:cooked_lamb_mince` | 16 / 2 / 0 | — | Installed smelting, smoking and campfire recipes |
| Set Up the Wooden Rotisserie (`7AD7000000001C00`) | Build a Meat Grinder | `butchery:wooden_spit_rotisserie`, `spit/loaded` | 18 / 3 / 0 | — | PlacecarcassonspitroastProcedure |
| Serve a Full Pig Roast (`7AD7000000001D00`) | Set Up the Wooden Rotisserie | `spit/cooked`, `butchery:cooked_ham` | 22 / 4 / 0 | — | Rotisserie callbacks and Pigging Out advancement |
| Use the Pestle and Mortar (`7AD7000000001E00`) | Build a Meat Grinder | `butchery:pestle_and_mortar`, `mortar/output` | 16 / 2 / 0 | — | Pestle recipes and native output |
| Sort Specialty Bone Meals (`7AD7000000001F00`) | Use the Pestle and Mortar | `butchery:icey_bone_meal`, `butchery:wither_bone_meal`, `butchery:sculkbonemeal` | 21 / 3 / 0 | — | Installed seven Pestle recipes |
| Process Sulfur Supplies (`7AD7000000002000`) | Use the Pestle and Mortar | `butchery:sulfur`, `butchery:bottle_of_sulfuric_acid` | 17 / 2 / 0 | — | Sulfur feature, acid recipe, and Auram recipes |
| Run a Complete Workshop (`7AD7000000002100`) | Make Blood Sausage | `grate/draw`, `rack/leather`, `basin/salt`, `grinder/raw_blood_sausage`, `spit/cooked`, `mortar/output` | 34 / 5 / 1 | Epic roll | Native workshop transactions |
| Cross-Check Cutting Board Recipes (`7AD7000000002200`) | Cook Several Cuts | `butchery:raw_cod_fillet` | 14 / 2 / 0 | — | Installed Butchery and Farmer’s Delight loot and cut recipes |
| Keep Aquatic Specimens (`7AD7000000002300`) | Open the Butchers Guide | `butchery:turtle_carcass`, `butchery:pufferfish` | 16 / 3 / 0 | — | Turtle and Pufferfish native families |
| Break Open a Hard Shell (`7AD7000000002400`) | Keep Aquatic Specimens | `butchery:empty_turtle_shell`, `work/shell` | 19 / 3 / 0 | — | Turtle cut and hammer procedures |
| Assemble Turtle Shell Gear (`7AD7000000002500`) | Break Open a Hard Shell | `butchery:turtle_shell_fragment`, `butchery:turtle_shell_armor_boots`, `butchery:turtle_shell_armor_leggings`, `butchery:turtle_shell_armor_chestplate` | 21 / 3 / 0 | Rare roll | Turtle armor and turtle helmet recipes |
| Process the Ocean Catch (`7AD7000000002600`) | Keep Aquatic Specimens | `butchery:raw_salmon`, `butchery:raw_cod_fillet`, `butchery:squid_head` | 17 / 2 / 0 | — | Native aquatic drops and fish stages |
| Work Hostile Specimens (`7AD7000000002700`) | Keep Aquatic Specimens | `butchery:creeper_carcass`, `butchery:wither_skeleton_corpse` | 20 / 3 / 0 | — | Creeper and Wither Skeleton native loot |
| Survey the Nether Carcass Routes (`7AD7000000002800`) | Work Hostile Specimens | `butchery:piglin_corpse`, `butchery:piglin_brute_corpse`, `butchery:magma_chunks` | 21 / 4 / 0 | — | Nether mob procedures and loot tables |
| Keep End Materials (`7AD7000000002900`) | Work Hostile Specimens | `butchery:shulker_carcass`, `butchery:raw_enderman_steak` | 20 / 3 / 0 | — | Enderman and Shulker carcass procedures |
| Smith Netherite Butchery Tools (`7AD7000000002A00`) | Keep End Materials | `butchery:netherite_cleaver`, `butchery:netherite_skinning_knife`, `butchery:netherite_hammer` | 23 / 4 / 0 | — | Shipped Netherite smithing recipes |
| Process an End Dragon Carcass (`7AD7000000002B00`) | Smith Netherite Butchery Tools | `butchery:ender_dragon_carcass`, `butchery:dragon_scale` | 28 / 4 / 0 | — | EnddragonDropProcedure and EnderdragoncutupProcedure |
| Make Dragon Scale Armor (`7AD7000000002C00`) | Process an End Dragon Carcass | `butchery:dragon_scale_ingot`, `butchery:dragon_scale_armor_helmet`, `butchery:dragon_scale_armor_chestplate`, `butchery:dragon_scale_armor_leggings`, `butchery:dragon_scale_armor_boots` | 29 / 4 / 0 | — | Dragon Scale material and armor recipes |
| Collect Illager Workshop Materials (`7AD7000000002D00`) | Work Hostile Specimens | `butchery:pillager_corpse`, `butchery:evoker_corpse` | 19 / 3 / 0 | — | Illager procedures and equipment |
| Build a Taxidermy Table (`7AD7000000002E00`) | Open the Butchers Guide | `butchery:taxidermy_table` | 15 / 2 / 0 | — | Taxidermy Table and native recipe types |
| Mount a Workshop Trophy (`7AD7000000002F00`) | Build a Taxidermy Table | `butchery:cow_head_mount`, `taxidermy/mount` | 20 / 3 / 0 | — | Cow Head Mount recipe and TaxidermyTakenfromslotProcedure |
| Build a Mixed Trophy Wall (`7AD7000000003000`) | Mount a Workshop Trophy | `butchery:turtle_head_mount`, `butchery:wither_skeleton_head_mount` | 20 / 3 / 0 | — | 79 registered taxidermy recipes |
| Furnish a Butcher’s Shop (`7AD7000000003100`) | Build a Taxidermy Table | `butchery:oak_butcher_display`, `butchery:cash_register` | 15 / 2 / 0 | Common roll | Butcher displays, Cash Register and decorations |
| Sew an Apron and a Fur Suit (`7AD7000000003200`) | Build a Taxidermy Table | `butchery:butchers_apron_chestplate`, `butchery:fur_suit_helmet`, `butchery:fur_suit_chestplate`, `butchery:fur_suit_leggings`, `butchery:fur_suit_boots` | 19 / 3 / 0 | — | Workshop and Fur Suit recipes |
| Find the Frog Balloon (`7AD7000000003300`) | Furnish a Butcher’s Shop | `butchery:green_frog_balloon` | 17 / 3 / 0 | — | Native Frog drop and Breathless advancement |
| Float in a Recovered Shell (`7AD7000000003400`) | Build a Mixed Trophy Wall | `adv/itsafloater` | 18 / 3 / 0 | — | Native turtle shell float and It’s a Floater advancement |
| Finish the Hunt and Trophy Collection (`7AD7000000003500`) | Build a Mixed Trophy Wall | `butchery:dragon_scale_armor_chestplate`, `butchery:ender_dragon_head_mount`, `taxidermy/mount`, `butchery:empty_turtle_shell` | 35 / 5 / 1 | Epic roll | Native dragon, shell and Taxidermy recipes |

The Journal awards 963 Butcher XP, 146 Knowledge, and 2 Power across the chapter.

## Reward tables and additional tips

| Tier | Reusable table | Example rolls |
| --- | --- | --- |
| Common | Butchery · Shop Supplies | Hooks, Salt, a Rag, Glass Bottles or Meat Scraps. |
| Rare | Butchery · Working Kitchen | Butchers Papers, cooked mince, Salt or iron. |
| Epic | Butchery · Workshop Reserve | Metal Butchers Tables, an Apron or an already obtainable trophy. |

Seven manual random rolls use these tables. Sixteen additional tips cover the guide discrepancies and the kitchen, trophy and hunt routes.

## Earlier chapter verification

- AuramCore 1.0.161 passed the reobfuscated Forge build and 138 unit tests. The dedicated fixture verified the exact Patchouli book, a morphed book in the offhand, crafted entry, existing player catch-up and hidden fresh quests. It verified a real Cow carcass drop, hanging, timed draining, grate filling and bottling, cleaver work and the skinning knife.
- The old fixture checked native workshop timers, wetness, salt collection, Grinder work, Taxidermy and Mortar outcomes. Those tests predate the replacement powers.
- Submitted all 53 quests through their typed FTB tasks in dependency order. The fixture supplied some elective evidence, including the End Dragon hunt and float advancement. Seven table rolls and two separate capstone Power payouts passed for the team. XP and Knowledge claims required the player's own enrollment. The dedicated restart retained rank III, native proof, deliberate unassignment, and redeemed Power rewards.
- The muted background client opened the actual Patchouli guide, reviewed the hidden and revealed Journal, verified localized reward names and icons, and loaded all 16 field tips. [Butchers Guide](butchery/book.png) · [Welcome](butchery/welcome.png) · [Full chapter](butchery/overview.png) · [Route detail](butchery/workshop.png) · [Styled quest](butchery/detail.png).
