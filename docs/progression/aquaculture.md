# Aquaculture 2 progression in Auram

## Installed release and evidence

Auram installs Aquaculture 2 1.20.1-2.5.7 under Forge 47.4.10. The pack JAR matches the official Modrinth release at SHA-256 `4c96cf0dd3363a8e15f9ef6b6bfc00ac7d4791e8e9eeebe19b8092c59e800f8f`. The TeamMetallurgy release branch identifies the build as 2.5.7 at `a4a14f636ded6e9daf4be7021b9772b25061b77c`. It ships 63 recipe JSON files, 60 recipe advancements, 39 Forge biome modifiers and 11 fishing loot tables. The JAR has no in-game guidebook or Tips resources. The item tooltips, native Tackle Box interface, recipes, and JEI fillet pages form the installed guide. [Official release](https://modrinth.com/mod/aquaculture/version/wNiFoROs) · [Release source](https://github.com/TeamMetallurgy/Aquaculture/tree/a4a14f636ded6e9daf4be7021b9772b25061b77c).

The pack enables the Neptune's Bounty fishing entry, Neptunium items and armor recipes, JEI fillet display, and fish composting. Fish weights and debug mode are disabled. Recipes and progression use fixed default fillet amounts. Live fish spawns can reach 13 blocks below sea level. The configured bottle message index runs from zero through 29. Crystalcraft Unlimited also supplies a member of `forge:ingots/neptunium`. Recipes using that tag can consume either member, while fishing milestones can track the Aquaculture source independently. No tracked Auram fishing loot override was found.

## Native branches

| Branch | Verified installed behavior |
| --- | --- |
| First cast and retrieve | Aquaculture inserts fish and junk into the stock fishing pool, so a real vanilla rod catch can land its species or junk. The Iron Fishing Rod uses two Iron Ingots, two String and one Stick. Gold, Diamond and Neptunium rods use the corresponding material for the diagonals. Their native durability capacities are 125, 55, 450 and 1,000. The upgraded rods carry independent tackle. A cast can return empty or pull an entity, so fishing work must distinguish those outcomes from actual loot committed to the world. See `AquaFishingRodItem.use`, `AquaFishingBobberEntity.retrieve` and `AquaLootTables`. |
| Tackle Box and accessories | Place and open the box. The rod slot exposes Hook, Bait, Fishing Line and Bobber equipment slots. Place the actual compatible items and return the equipped rod to a hand. Line and Bobber are dyeable. A change in the actual per-rod inventory is stronger evidence than opening the menu or carrying an unused Hook. Bait can be replaced from the cursor, while the dedicated bait slot cannot be picked up normally. The cast snapshots hook, line and bobber and retains the original rod for native bait wear. |
| Hook specialties | Iron and Diamond chance to avoid native rod wear is 20% and 50%. Gold gives +1 fishing luck. Light multiplies horizontal cast velocity by 1.5. Heavy multiplies horizontal velocity by 0.6 and starting vertical velocity by 0.15. Double has a 10% extra loot chance. Redstone opens a bite window of 35–70 ticks, compared with 20–40 stock. Note sounds through the approach. Nether Star combines Diamond wear reduction and Gold luck. All craftable hooks for this build support water. The unused lava hooks and empty lava and Nether sub-tables do not constitute a survival progression route. See `Hooks`, `AquaFishingBobberEntity.catchingFish` and `data/aquaculture/loot_tables/gameplay/fishing/`. |
| Bait production | Build a Worm Farm using four wooden fences, Dirt and three Planks. Feed compostables, then use empty hands or a non-compostable to take one Worm per filled layer. The first positive-chance feed into an empty bed advances immediately. Subsequent feed can be consumed without raising the level. Worm, Leech and Minnow each add one native lure level and have 20, 35 and 50 durability. Minnow is a live and fished species and Leech comes from swamp fishing. The native Neptunium rod contributes another lure level. The cast caps combined lure at five. |
| Inland expeditions | Bluegill, Perch, Carp, Gar, Catfish and the other freshwater species use combinations of biome exclusions. Non-hot river cases also allow Rainbow Trout. Dry and non-cold permits Bayad, Boulti, Capitaine and Synodontis. Jungle permits Piranha, Tambaqui, Arapaima and Arrau Turtle. Swamp permits Leech and Box Turtle. Favor biome and species examples with direct truth in the fishing table, which resolves around the bobber's location. |
| Coasts and rare habitats | Beaches and oceans can yield Jellyfish, Tuna and Red Grouper. Non-hot coasts also allow Atlantic Herring and Atlantic Halibut. Cold beaches and oceans add Blackfish, Atlantic Cod, Pacific Halibut, Pollock and Rainbow Trout. Mushroom biomes can yield red or brown Shrooma. Starshell Turtle tables reference `forge:is_twilight`, which is empty in the installed Aquaculture namespace and had no matching tracked provider in Auram. Keep that collection path optional. Biome modifiers and fish entities have separate conditions from fishing loot. A water bucket can carry compatible live fish and be released by the native bucket item. See `loot_tables/gameplay/fishing/fish.json`, `forge/biome_modifier/` and `AquaFishBucket`. |
| Fish preparation | Combine one accepted whole fish with a Fillet Knife in a crafting grid. A regular knife stays as a remainder and wears one point. The Neptunium knife avoids that wear and adds a quarter of the stock yield, rounded down. The installed fish data gives Atlantic Cod six fillets and Tuna ten, with zero-fillet exceptions such as Minnow, Jellyfish and Shrooma. Cook the fillet by furnace, smoker or campfire. Combine one raw fillet with Seagrass for Sushi. An accepted turtle, Water Bucket and Bowl make Turtle Soup. Preserve the emptied bucket. See `FishFilletRecipe`, `FishWeightHandler` and `recipes/`. |
| Bait and aquarium side uses | Jellyfish plus an Awkward Potion brews Poison, and Leech plus an Awkward Potion brews Healing. Ordinary, splash and lingering variants exist. Using water directly yields Mundane. Shrooma can be crafted into the corresponding mushroom, Jellyfish into Slime Ball, and fish bones into Bone Meal. A supported fish on an empty wall-mounted Fish Mount consumes one held item and displays it. Wood styles have no effect on the catch. See `AquaRecipes`, `FishMountEntity.interact` and `recipes/`. |
| Salvage and caches | Fishing junk includes Driftwood, Tin Can, Fish Bones, Goldfish, Message in a Bottle, Box, Lockbox and Treasure Chest. Open the consumable caches with use to get one actual rolled stack. Box usually provides ordinary supplies, Lockbox extends to metals and components, and Treasure Chest can pay Diamonds or Emeralds. A bottle consumes the held item and displays a message. Driftwood converts to Planks, Tin Can smelts to an Iron Nugget, and Goldfish crafts to a Gold Nugget. |
| Neptune's Bounty | The special open-water pool has weight 1 and luck quality 2 before other Aquaculture and vanilla entries. On that selected branch one of three equal-weight entries gives a filled Bounty, a vanilla treasure roll, or one Neptunium Nugget. A caught Bounty comes with populated container item NBT. Place it and inspect the real contents, which include one weighted Neptunium result amid native junk. A crafted decorative Bounty consumes eight tagged Ingots and starts empty. Nine Aquaculture Nuggets form one Aquaculture Ingot. Generic gear inventory or crafted empty containers cannot prove a fishing find. |
| Neptunium fieldwork | The helmet offers underwater Night Vision, the chestplate Water Breathing, leggings can hold position while the diver is idle, and Boots add 0.5 to the Forge swim speed attribute. The native Pickaxe and Shovel use the wearer’s eye-water state for underwater mining. The Bow replaces ordinary and spectral arrows with their corresponding water projectiles. The Hoe tills native Aquaculture Farmland. The Axe and Sword are ordinary members of the Neptunium tier. Recipe possession and actual field use are separate forms of evidence. See `item/neptunium/` and the exact recipe and loot data. |

Recipe statistics can show deliberate prior rod, Tackle Box, and Worm Farm crafting. Filled Bounty item NBT preserves evidence of acquired treasure while the item is still carried. The stock fishing statistic does not identify species, tackle, native capture site, or who owned a loose fish. New receipts can preserve those distinctions without guessing on returning profiles.

## Fishing design

Use the stable skill ID `auram:fishing`, the localized name **Fishing**, an Iron Fishing Rod icon and a teal accent. Reveal the chapter after a player lands a fish with either rod family or Aquaculture loot, crafts an Aquaculture rod, Tackle Box or Worm Farm, or takes deliberate first contact with a fitted Aquaculture rod. Reconcile durable craft statistics and properly filled Bounty containers on returning profiles. Incidental fish entity loot, a loose raw fish, vanilla rod possession and an empty cast do not count by themselves.

The Journal has four connected strands. The dock teaches casting, usable tackle, specialized hooks and renewable bait. The field survey sends players to accessible inland, dry, jungle, swamp, coastal and cold waters, with unusual catches and live aquariums as electives. The galley covers filleting and paid native recipes, mushrooms, survival cooking and the two aquatic potion ingredients. Salvage leads through real junk and boxes to open-water treasure, gear and underwater work. The two late Power orders require a personally caught field survey and a real Neptune drop plus advanced work. No chapter requires enabled weight values, unavailable lava tackle or the empty Twilight tag.

Enforce one genuine first receipt per event and small wall-clock repeat budgets. Track catch categories from accepted world loot at the bobber, fitted tackle on the returned rod, actual manual Worm extraction, paid crafting and eating, fish placement on a mount, native cache consumption and underwater equipment. Continue to honor cancellations and module absence. Anonymous hopper output, recipe-book previews, spawn eggs and repeated open or close cycles do not earn work credit. Preserve native catch probabilities, the second hook roll, open-water rules, and existing vanilla Fishing XP and Adapt behavior. The Fishing line draws its own XP from successful actions.

Earn each unlock yourself, even with the Journal closed. A prior personal unlock counts for the same save key. Ranks add to one another and cost 3, 3 and 4 Knowledge before modifiers. Each power uses 1 Power in total. The old bonuses no longer apply.

Press Adapt for the action shown. Alt + Adapt cycles choices. Ctrl + Adapt mutes the prompt. Sneaking changes specific actions. Unless stated otherwise, powers add no cooldown. Tips: `minecraft/kubejs/assets/auram/tips/aquaculture/`.

- **Read the Rise** (`auram:fishing/patient_float`): Land a fish. Watch the catch name when something bites. At II, use Adapt to let it go without ending your cast. At III, hold a sample offhand and press Adapt with the rod to toggle alerts for that item. Each rod remembers 16 items.
- **Chum Line** (`auram:fishing/bait_keeper`): Land a fish with bait. Aim bait at open water within 8 blocks and use Adapt. One use draws up to 12 wild fish within 12 blocks for 30 seconds. At II, hold a matching sample offhand. At III, aim string at a second patch within 12 blocks of the first to spend one string and pen the school there for 30 seconds.
- **Rescue Reel** (`auram:fishing/sturdy_ferrule`): Land a catch with a fitted hook. Hook a swimmer with an Aquaculture rod. They press Adapt to accept one tow for 10 seconds. Press Adapt within 24 blocks to pull for one rod wear. At II, reel yourself to a grounded hook. At III, hook a boat and winch it upward after every rider accepts.
- **Live Tackle** (`auram:fishing/worm_cultivator`): Take a Worm from a Worm Farm. Aim your Aquaculture rod at a Tackle Box and use Adapt with a Tin Can offhand. The can links the rod to the box. Stay within 16 blocks for automatic Worm refills between casts. II swaps a single hook and bait from adjacent slots with your current pair before a bite. Hold a matching hook offhand to choose a pair. At III, toggle team supply at the box. Refills move actual Worms into held rods.
- **Catch of the Day** (`auram:fishing/dockside_cook`): Craft Sushi or Turtle Soup. In a boat, use Adapt on a fish you landed in the past minute with seagrass offhand. Spend one of each per Sushi. At II, pack a Turtle Soup on board and keep it in your inventory. It refills your air at one bubble and returns the bowl. At III, serve Sushi aboard for 5 minutes of Water Breathing. Bring one per player who needs it.
- **Undertow** (`auram:fishing/current_rider`): Dive with Water Breathing in a Neptunium Chestplate and Boots. Press Adapt on the bottom for one boot wear to breach the surface. At II, dive back in within 10 seconds to send a current up to 8 blocks where you aim. III lifts swimmers and occupied boats for 10 seconds. Others use Adapt to opt in or out while swimming or aboard. Every rider must agree.

Use Common dock supplies after first work, Rare tackle and galley stock after proven branches, and Epic expedition gear after capstones. Keep Neptunium and unopened high-value treasure out of early rewards. A guaranteed useful supply should complement each capstone. The mod ships no Tips. Add original notes for reliable open-water conditions, the grayed bait slot, manual Worm Farm harvest, habitat clues, the empty decorative Bounty, and submerged gear effects.

Verify in a silent minimal Forge client and dedicated server. Cast and retrieve authentic loot from actual biome-tagged open water. Use real menu clicks and paid crafting. Check branches, native recipe returns, realistic equipment and survival actions, all ranks with their effects off and on, no fake progression from empty casts, all chapter and loot claims, and reload. Compare deliberate craft discovery with first real vanilla rod catch and a returning profile. Use the nonempty Bounty wrapper and a crafted empty Bounty as separate controls.

## Journal rewards and Tips

| Tier | Earliest route | Contents as quantity × relative weight |
| --- | --- | --- |
| Common Dock Supplies | First completed rig, catch, fillet or salvage work | Worms 2 × 5, Iron Hook 1 × 4, Wooden Fillet Knife 1 × 3, String 6 × 5, Seagrass 5 × 4, Driftwood 4 × 4 |
| Rare Expedition Stock | Specialty casting, advanced galley work and habitats beyond the first local water | Gold Hook 1 × 4, Redstone Hook 1 × 4, Double Hook 1 × 3, Minnows 2 × 3, Cooked Fillets 8 × 5, Iron Ingots 6 × 5 |
| Epic Deepwater Stores | The Angler's Field Atlas or The Deepwater Works | Diamond Hook 1 × 5, Treasure Chest 1 × 4, Neptunium Nuggets 3 × 4, Diamond Rod 1 × 4, Heart of the Sea 1 × 2, Minnows 5 × 5 |

The Field Atlas gives a guaranteed Diamond Hook. Deepwater Works gives two guaranteed Aquaculture Neptunium Ingots. Each also grants one individually claimed Power and one Epic roll. All rolls and fixed rewards require a manual claim. The chapter uses the stable prefix `7B03`. Twenty-six new Tips live under `minecraft/kubejs/assets/auram/tips/aquaculture/`.

## Quest ledger

| Order | Dependencies | Personal proof or hardware | XP / Knowledge / Power | Supplies | Reference |
| --- | --- | --- | --- | --- | --- |
| Meet Aquaculture (`7B03000000000100`) | — | `discovery` | 10 / 1 / 0 | — | AquaFishingRodItem and AquaLootTables |
| Outfit a Fishing Rod (`7B03000000000200`) | Meet Aquaculture | `aquaculture:tackle_box`, `tackle/fitted` | 17 / 2 / 0 | Iron Hook ×1, Common roll | TackleBoxContainer |
| Color Your Cast (`7B03000000000300`) | Outfit a Fishing Rod | `tackle/colored` | 19 / 3 / 0 | Common roll | TackleBoxContainer and DyeableItem |
| Take a Fitted Hook Fishing (`7B03000000000400`) | Outfit a Fishing Rod | `catch/hook` | 19 / 3 / 0 | Common roll | Hooks |
| Gold or Diamond (`7B03000000000500`) | Take a Fitted Hook Fishing | `catch/quality_rod` | 21 / 4 / 0 | Rare roll | AquaItems and Hooks |
| Choose a Specialized Hook (`7B03000000000600`) | Take a Fitted Hook Fishing | `catch/special_hook` | 21 / 4 / 0 | Rare roll | Hooks |
| A Star on the Line (`7B03000000000700`) | Choose a Specialized Hook | `catch/nether_star` | 23 / 5 / 0 | Rare roll | Hooks.NETHER_STAR |
| Raise a Worm Bed (`7B03000000000800`) | Outfit a Fishing Rod | `aquaculture:worm_farm`, `bait/harvest` | 19 / 3 / 0 | minecraft:oak_sapling ×6, Common roll | WormFarmBlock |
| Land a Baited Catch (`7B03000000000900`) | Raise a Worm Bed | `catch/baited` | 21 / 4 / 0 | Common roll | AquaFishingRodItem and AquaFishingBobberEntity |
| Try a Leech or Minnow (`7B03000000000A00`) | Land a Baited Catch | `catch/other_bait` | 23 / 5 / 0 | Rare roll | AquaItems |
| Start a Catch Log (`7B03000000000B00`) | Meet Aquaculture | `catch/fish` | 17 / 2 / 0 | Common roll | AquaFishingBobberEntity |
| Inland Water (`7B03000000000C00`) | Start a Catch Log | `survey/inland` | 19 / 3 / 0 | minecraft:water_bucket ×1, Common roll | fish.json |
| Fish a Dry Country (`7B03000000000D00`) | Inland Water | `survey/arid` | 21 / 4 / 0 | Rare roll | fish.json |
| A Jungle Pool (`7B03000000000E00`) | Inland Water | `survey/jungle` | 21 / 4 / 0 | Rare roll | fish.json |
| Swamp Bait and Turtles (`7B03000000000F00`) | Inland Water | `survey/swamp` | 21 / 4 / 0 | Rare roll | fish.json and AquaRecipes |
| Cast from the Coast (`7B03000000001000`) | Start a Catch Log | `survey/coast` | 19 / 3 / 0 | Rare roll | fish.json |
| The Cold Coast (`7B03000000001100`) | Cast from the Coast | `survey/cold` | 21 / 4 / 0 | Rare roll | fish.json |
| A Mushroom Island Line (`7B03000000001200`) | Start a Catch Log | `survey/mushroom` | 19 / 3 / 0 | Rare roll | fish.json and shrooma recipes |
| Bring Home a Live Fish (`7B03000000001300`) | Start a Catch Log | `aquarium/release` | 19 / 3 / 0 | Rare roll | AquaFishBucket |
| Fill a Wall Mount (`7B03000000001400`) | Bring Home a Live Fish | `aquarium/mount` | 21 / 4 / 0 | Rare roll | FishMountEntity |
| The Angler's Field Atlas (`7B03000000001500`) | The Cold Coast | `survey/cold`, `survey/coast`, `survey/inland`, `survey/arid`, `survey/jungle`, `survey/swamp` | 44 / 8 / 1 | Diamond Hook ×1, Epic roll | Survey capstone |
| Prepare a Fish Fillet (`7B03000000001600`) | Meet Aquaculture | `galley/fillet` | 17 / 2 / 0 | minecraft:seagrass ×3, Common roll | FishFilletRecipe |
| Cook the Fillets (`7B03000000001700`) | Prepare a Fish Fillet | `aquaculture:fish_fillet_cooked` | 16 / 3 / 0 | Common roll | fillet recipes |
| Wrap Sushi (`7B03000000001800`) | Prepare a Fish Fillet | `galley/sushi` | 19 / 3 / 0 | Common roll | sushi recipe |
| Serve Turtle Soup (`7B03000000001900`) | Cook the Fillets | `galley/soup` | 21 / 4 / 0 | Rare roll | turtle_soup recipe |
| Make a Living Reagent (`7B03000000001A00`) | Prepare a Fish Fillet | `galley/brew` | 19 / 3 / 0 | Rare roll | AquaRecipes |
| Salvage from the Line (`7B03000000001B00`) | Meet Aquaculture | `catch/junk` | 17 / 2 / 0 | Common roll | junk.json and salvage recipes |
| Read a Message in a Bottle (`7B03000000001C00`) | Salvage from the Line | `salvage/bottle` | 19 / 3 / 0 | Common roll | ItemMessageInABottle |
| Open a Fishing Cache (`7B03000000001D00`) | Salvage from the Line | `salvage/box` | 19 / 3 / 0 | Common roll | LootBoxItem and box loot |
| Find a Filled Neptune's Bounty (`7B03000000001E00`) | Salvage from the Line | `treasure/bounty` | 19 / 3 / 0 | minecraft:glass ×8, Rare roll | open-water Neptunium loot |
| Work Aquaculture Neptunium (`7B03000000001F00`) | Find a Filled Neptune's Bounty | `aquaculture:neptunium_ingot` | 18 / 4 / 0 | Rare roll | Neptunium recipes |
| Assemble a Deepwater Kit (`7B03000000002000`) | Work Aquaculture Neptunium | `aquaculture:neptunium_chestplate`, `aquaculture:neptunium_boots`, `deepwater/dive` | 23 / 5 / 0 | Rare roll | NeptuniumArmor |
| Try the Underwater Tools (`7B03000000002100`) | Assemble a Deepwater Kit | `deepwater/mined` | 25 / 5 / 0 | Rare roll | NeptuniumPickaxe and NeptuniumShovel |
| Loose a Water Arrow (`7B03000000002200`) | Work Aquaculture Neptunium | `deepwater/arrow` | 23 / 5 / 0 | Rare roll | NeptuniumBow |
| Fish with Neptunium (`7B03000000002300`) | Work Aquaculture Neptunium | `catch/neptunium_rod` | 23 / 5 / 0 | Rare roll | AquaFishingRodItem |
| Lay Out Neptunium Farmland (`7B03000000002400`) | Work Aquaculture Neptunium | `deepwater/till` | 23 / 5 / 0 | Rare roll | NeptuniumHoe |
| Cut with Neptunium (`7B03000000002500`) | Work Aquaculture Neptunium | `galley/neptunium_fillet` | 23 / 5 / 0 | Rare roll | FishFilletRecipe |
| The Deepwater Works (`7B03000000002600`) | Try the Underwater Tools | `treasure/bounty`, `deepwater/dive`, `deepwater/mined`, `catch/neptunium_rod`, `galley/neptunium_fillet` | 44 / 8 / 1 | Neptunium Ingot ×2, Epic roll | Neptunium capstone |

The Journal awards 803 Fishing XP, 144 Knowledge, and 2 Power across the chapter.

## Gameplay XP

| Activity | Successful game action | Raw Fishing XP |
| --- | --- | --- |
| Discovery and equipment | Personal enrollment, a paid fishing gear recipe, or a real Tackle Box change | 10 once for discovery, 7 per gear ID, 1 repeat up to 12, 8 for fitting a Hook and 6 for fitting a dyed line or float |
| Retrieve and survey | An Aquaculture rod receives accepted loot, or a vanilla rod receives a fish or Aquaculture loot. Survey uses the bobber's biome and species. | 8 for the first successful retrieve and 2 per repeat up to 40. First Aquaculture fish 9, each surveyed habitat 12 and each newly surveyed species 3 |
| Tackle fieldwork | On accepted loot, inspect the hook snapshot, the live rod and loaded bait | 10 for the first Aquaculture-rod fish, 8 for fitted Hook, 9 for a specialized Hook, 14 for Nether Star, 9 for bait, 8 for Leech or Minnow, 8 for Gold or Diamond rod, and 14 for a Neptunium rod |
| Worms and aquarium | Manual Worm Farm spawn, successful native fish release, or a fish genuinely added to a Mount | 10 / 11 / 9 first. Repeats pay 2 up to 20 for Worms, 2 up to 12 for aquarium releases, and 1 up to 8 for displays |
| Galley | Paid crafting output, manual cooked fillet collection, collected native aquatic brew, or consumed meal | 10 each for dressing fish, Sushi and Soup, 13 for cutting with Neptunium, and 8 for cooked fillets. Cooking repeats pay 1 up to 16. First finished brew 12 and 2 per repeat up to 10. First meal 7 and 1 per repeat up to 12 |
| Salvage and treasure | Native bottle use, real cache roll, and authentic open-water loot | 7 for Aquaculture junk from the line, 8 for reading the bottle, 11 for a rolled cache, 10 for a Nugget find and 26 for a filled Bounty. Junk repeats pay 1 up to 10. Bottle and cache share a budget of 12 |
| Deepwater equipment | Native diving activation, committed underwater harvest, water-arrow spawn, or real native Aquaculture Farmland | 14 / 12 / 10 / 9 first. Mining, archery and tilling repeat at 1 up to 15 / 12 / 10 |

Repeat limits are per five minutes and per activity. Multiple outputs of one retrieve can record new individual discoveries. Repeat payout for the same activity is limited to once per game tick. Gear tasks recognize exact item IDs in inventory or the player's native crafting record. The field, meal and survey receipts are personal even when FTB team progression is shared.

The first fish and first baited fish set personal unlocks without adding another XP payment. Releasing a bite gives neither a catch nor XP.

## Earlier chapter verification and delivery

AuramCore 1.0.185 passed all 139 Gradle tests and the native dedicated scenario on Forge 47.4.10 with Aquaculture 2.5.7. The fixture used the actual native cast, bite branch, reel, fishing tables, Tackle Box clicks, Worm Farm yields, crafting and brewing results, food, both bucket release paths, paid underwater harvesting and Water Arrows. The scenario exercised unassigned and returning profiles, ordinary loot and the filled open-water Bounty, all six perk ranks and disabled controls, seven actual habitat pools, 38 quests, 37 single-stack random claims, and both personal Power rewards. The earned criteria, rank, and stocked Bounty survived world restart. The same jar booted on a dedicated Forge server with Aquaculture absent.

The muted background client used an actual paid Iron Fishing Rod to discover the chapter. The read-only Journal captures cover the welcome, overview, deepwater cluster, and underwater tools detail. The task tooltip referred to instructions below, the milestone showed a native pickaxe, the Fishing reward used the registered rod icon, and all 26 Aquaculture Tips loaded alongside base Tips. The existing Forge NightConfig shutdown exception occurred after world and screenshot save.
