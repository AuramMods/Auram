# Farmer’s Delight in Auram

## Installed version

Auram ships Farmer’s Delight `1.20.1-1.2.9` for Forge. The local SHA-1 `ca9417c369e75d38dacdac59937223e5f6adcc18` matches the August 23, 2025 Modrinth artifact. Its SHA-256 is `45e8e4daf04283fc5a7fec955e6a1e622ee0e9d4e1b5e79dbcf5b095bb510082`. The January 2026 and later 1.3 releases have different recipe and implementation details. Commit `afc79de755ae04d20ed9654ab4056e53a717cf32` is the last commit on the upstream 1.20 branch at the 1.2.9 publication, with the matching version and changelog. The isolated Forge 47.4.10 server reached world-ready with this installed artifact. [Installed release](https://modrinth.com/mod/farmers-delight/version/8rPF1pFi) · [Matching 1.20.1 source](https://github.com/vectorwing/FarmersDelight/tree/afc79de755ae04d20ed9654ab4056e53a717cf32) · [Author’s wiki](https://github.com/vectorwing/FarmersDelight/wiki).

The jar has 346 recipe definitions, including 27 Cooking Pot, 126 Cutting Board, and separate smelting, smoking, and campfire recipes. Some recipes activate only if a compatibility mod is installed. The 22 native main advancements serve as a short in-game guide. The native root uses a generic inventory change, and its knife advancement checks inventory ownership rather than a real craft. The jar contains no Patchouli or other guide item and no Tips entries. Auram’s Book of Holding has no special Farmer’s Delight alias.

### The farm and prep stations

| System | Installed behavior |
| --- | --- |
| Seed sourcing | Wild Cabbage and Sea Beet use beach tags in this version, and the other wild crops each have biome-specific definitions. Villages can contain cultivated crops and compost heaps. The Wandering Trader sells crop starts under the enabled pack setting. Cabbage and tomatoes use seeds, onions use the crop itself, and Rice grows in shallow water on suitable soil. A ripe upper panicle is the harvest. |
| Tomatoes | The budding bush becomes a tomato vine. Rope above the plant can be occupied by the climbing vine. Bare-hand use picks ripe fruit, leaves the vine in place, and changes its age back to zero. There is a separate small Rotten Tomato roll. Native rope growth reaches three blocks in total. |
| Soil | Organic Compost uses Dirt, Straw, Bone Meal and either Tree Bark or Rotten Flesh. Nearby outdoor light, water and recognized compost activators improve the chance of its eight stages advancing. The block matures into Rich Soil. Hoe it into Rich Soil Farmland. Auram has the native growth chance set to 20% per Rich Soil tick. |
| Mushrooms and straw | Rich Soil can grow mushroom colonies from vanilla mushrooms. A knife collects Straw from eligible vegetation. Cut wheat at the board or use other native straw recipes when available. Tree Bark is a byproduct of stripping logs or wood with the board and axe. |
| Cutting Board | Put down one whole ingredient, then use the recipe’s tool. A successful native cut rolls its output and Fortune contribution, wears the tool, and clears the piece. Results drop toward the side of the board. Knives, axes, shears, and other valid tools each work with their own recipes. Auram enables tool dispensers on Cutting Boards. |

### Cooking and service

| System | Installed behavior |
| --- | --- |
| Cooking Pot | A lit heat source and valid ingredients advance the current recipe. The pot has six ingredient slots, a meal buffer, serving-container slot and an output. It can serve from its menu or from the block with the correct container. A meal can be stored without bowls. The recipe book is enabled in Auram. Portable pots retain their cooked meal and can serve it later. |
| Skillet | Place it over a recognized heat source or hold it near one and cook a compatible item from the other hand. This uses native campfire recipes. Fire Aspect reduces the calculated time with a native 60-tick lower limit. Releasing the handheld skillet early returns the ingredient. |
| Food effects | Comfort provides slow healing when ordinary saturation-based healing and Regeneration permit. Nourishment reduces ordinary hunger loss and leaves room for saturation-based recovery. Food values and duration are defined per recipe result. Apple Cider, Melon Juice, Hot Cocoa and Milk Bottles have distinct uses. Water can make Wheat Dough with a reusable bucket when enabled. |
| Feasts | Chicken, Ham, Pie, Stuffed Pumpkin and the Rice Roll Medley are placeable meals. Native serving checks the held container, pays the portion, and updates remaining servings. A comparator can read them. The installed Master Chef advancement requires consuming the 25 named base meals. |
| Household tools | Cabinets, crates, baskets, canvas blocks and signs, ropes, safety nets and tatami each belong to the installed kitchen and building kit. Sample their functional distinctions alongside ingredient and meal paths. |
| Additional recipes | Auram also ships Delightful 3.7.8, Ocean’s Delight 1.0.2, Ars Delight 1.1.6 and End’s Delight 2.5.1. Farmer’s Delight contains integrations for Create and Immersive Engineering as well. A route with optional add-on ingredients should stay elective so a base Chef can finish with the installed core mod alone. |

See the source for the actual consumption point, recipe roll, crop update and service path. [Cooking Pot](https://github.com/vectorwing/FarmersDelight/blob/afc79de755ae04d20ed9654ab4056e53a717cf32/src/main/java/vectorwing/farmersdelight/common/block/entity/CookingPotBlockEntity.java) · [Cutting Board](https://github.com/vectorwing/FarmersDelight/blob/afc79de755ae04d20ed9654ab4056e53a717cf32/src/main/java/vectorwing/farmersdelight/common/block/entity/CuttingBoardBlockEntity.java) · [Handheld Skillet](https://github.com/vectorwing/FarmersDelight/blob/afc79de755ae04d20ed9654ab4056e53a717cf32/src/main/java/vectorwing/farmersdelight/common/item/SkilletItem.java) · [Feast](https://github.com/vectorwing/FarmersDelight/blob/afc79de755ae04d20ed9654ab4056e53a717cf32/src/main/java/vectorwing/farmersdelight/common/block/FeastBlock.java).

## Chef design

Chef uses `auram:chef` and the Cooking Pot icon. Reveal the chapter after a real Farmer’s Delight craft or a successful native kitchen, crop, or table action. Migrate returning players from actual crafted starter statistics and exact persistent native placement or use advancements. Ignore the generic root, loose wild seeds, and a knife obtained incidentally. Award skill XP for personally committed meals, cuts, ripe harvests, handheld batches, feast servings, and tasting the mod’s food and drinks. Count first actions durably and keep repeating work inside separate five-minute limits.

The Journal starts with independent field branches for planting, soil, cutting and materials, cookware, table food, drinks and household tools. Include skinning and compatible cutting tools, wet rice and raised tomato paths, every base pot meal family, water dough and pasta, container return and cookware, shared feasts, and true kitchen training. Use an optional apron for add-on recipes that the pack actually loads, and include the base Master Chef advancement as a late elective goal. The two independent Power capstones will be the established kitchen and the garden service. Ingredient rewards should help build the next workstation or prepare the next meal. Set Common, Rare and Epic supply tables at meaningful progress points and avoid awarding a whole completed feast in an early roll.

Earn each unlock yourself, even with the Journal closed. A prior personal unlock counts for the same save key. Ranks add to one another and cost 3, 3 and 4 Knowledge before modifiers. Each power uses 1 Power in total. The old bonuses no longer apply.

Press Adapt for the action shown. Alt + Adapt cycles choices. Ctrl + Adapt mutes the prompt. Sneaking changes specific actions. Unless stated otherwise, powers add no cooldown. Tips: `minecraft/kubejs/assets/auram/tips/farmersdelight/`.

#### Mise en Place (`auram:chef/knife_care`)

Cut an ingredient on a Cutting Board. For this power and Seed to Supper, hold **one paper** and press Adapt to cycle Cooking Pot recipes. Hold a finished dish offhand to pick its recipe directly. You keep the sample and can reuse the paper. Move the pinned recipe to your offhand.

- **I:** With a knife, aim at an empty board and press Adapt to cut missing ingredients for one batch. Bring the raw ingredients. Cuts use normal knife durability. Keep the spare pieces.
- **II:** Use Adapt on a pot first to send the cuts there. Repeat to unlink it.
- **III:** Link up to four pots, each with its own recipe. Use the board to prepare all four orders, including whole ingredients. Stay within 8 blocks of each pot. A pot holding another dish is skipped.

#### Soup Run (`auram:chef/stockpot_rhythm`)

Serve or collect a Cooking Pot meal. Close the lid menu before lifting a pot.

- **I:** Aim an empty main hand at a pot with food and press Adapt. Place the pot normally to resume cooking. Ingredients, meals and progress travel with it.
- **II:** Hold the pot and use Adapt with the matching bowl or other container offhand. Each serving takes one container and one portion.
- **III:** With an empty offhand, aim the pot at a lit campfire and press Adapt. One portion shares the soup’s guaranteed timed benefits with you and nearby guests holding bowls within 6 blocks. If nobody benefits, keep the portion.

#### Seed to Supper (`auram:chef/kitchen_garden`)

Harvest a ripe crop. Put a pinned recipe offhand and empty your main hand.

- **I:** Use Adapt to find ripe ingredients within 8 blocks, up to two blocks higher or lower. Thresh rice panicles before cooking.
- **II:** Aim at a placed Basket to harvest missing crops for one batch. Spare drops stay in the garden. Replant broken crops as usual.
- **III:** Place the Basket beside your Harvest Node. Bring your bound Harvester within 4 blocks in Work mode. Aim at the Basket and use Alt + Adapt to choose the Harvester, then press Adapt. It unloads only missing ingredients for one batch when it comes within 4 blocks. Stay within 8 blocks of the Basket. Repeat to cancel, or let the order expire after 5 minutes.

#### Second Course (`auram:chef/sustaining_table`)

Eat a dish with Comfort or Nourishment. Crouch when you finish eating to save an effect instead of using it immediately. Each reserve holds one effect until it triggers or you die.

- **I:** Save Comfort for your next injury.
- **II:** Save Nourishment separately for your next hunger loss.
- **III:** Aim an empty hand at a full feast with one of those effects and press Adapt. For 5 minutes each guest can take a serving normally to bank their own reserve. Setting another feast ends the first invitation.

#### Pan Parry (`auram:chef/pan_hand`)

Finish a Farmer’s Delight recipe in a handheld Skillet to earn the personal `kitchen/pan` milestone. A teammate’s quest completion or a borrowed hot skillet won’t unlock it. Pan Parry replaces Pan Hand under the same `auram:chef/pan_hand` save key. Existing ranks and proof carry over. Cooking takes its normal time at every rank. The three ranks cost 3, 3 and 4 Knowledge before modifiers and use 1 Power in total.

Cooking fills that skillet’s 3 heat charges. Once you learn Pan Parry, you can also hold Use for 1 second next to a lit campfire or soul campfire to refill it. Heat stays on the item. To parry, empty your other hand, face the shot and hold Use in the last 5 ticks (0.25 seconds) before impact. Release and raise again for each shot. A successful parry spends 1 heat. Misses are free. There’s no cooldown.

- **I:** Bat an arrow down and away. The skillet isn’t a shield against other attacks.
- **II:** To return an arrow, aim at the shooter and crouch before impact. Raise in the air to avoid placing the skillet. The return can only hurt the original shooter.
- **III:** On clear, level ground, parry a fireball into a 4-second ring of fire. The ring stays where you stood, ignites hostile mobs 2 blocks from the center and never sets blocks or players on fire. A new ring replaces your previous one. If the rim is blocked, unloaded or protected, the fireball behaves normally and you keep the charge.

The rank gates check each player's own receipts. Keep automation working at its native rates and preserve live menu validity, ingredient spending, serving containers, and result counts. Test the first rank before learning, all three active ranks, disabled ranks, successful and aborted actions, unsupported ingredients and harvests, and independent teamwork claims. Check the isolated server with and without Farmer’s Delight and capture the read-only Journal and actual kitchen in a muted background client.

## Shipped chapter and gameplay XP

The chapter has 62 quests across eight branches. It covers all 27 native Cooking Pot outputs. The service and Master Chef goals use the native named dishes, and the optional Master Chef tasting checks the installed advancement’s 25 criteria. The nearest node pair is 1.854 Journal grid units apart, with no crossing dependency lines. The `7AF7000000000000` range stays separate from other chapters. All future tasks wait for their prerequisites to complete before showing.

| Gameplay action | Source and attribution | First XP | Repeat per five minutes |
| --- | --- | --- | --- |
| Discovery | First personal native work assigns Chef | 10 | Once |
| Crafting | Player’s Farmer’s Delight craft, or a returning player’s recorded crafted starter | 10 for a starter, 6 for each other first recipe result | 1, up to 20 |
| Native fieldwork | Specific work advancements, including first Cutting Board use, Skillet completion, station placement, paddy planting and feasts | 10 per documented advancement | Once each |
| Cutting Board | Successful player-operated cut clears the real ingredient and processes the stock recipe | 10 for the first cut, 6 for the first knife cut, 5 for each first ingredient | 1, up to 22 |
| Pot service | Player collects a real serving by hand, normal result slot removal, or shift-click | 9 for first service and 9 per first meal | 1 each for service and recipes, up to 12 and 20 respectively |
| Portable Skillet | Successful native finish uses the campfire recipe result | 12 for the first completed use plus 5 per distinct first recipe | 1, up to 20 |
| Crops | Real ripe-vine pick or a mature native CropBlock whose player-attributed drop contains the right produce | 9 for the first harvest plus 8 for each first crop, including the two rice harvest paths. First ripe trellis pick adds 10. | 1, up to 20 |
| Tasting and benefits | Consuming a Farmer’s Delight food or drink and successful native application of Comfort or Nourishment | 7 per first consumed item and 10 for the first accepted meal effect | 1, up to 20 for tasting |
| Shared feasts | Native portion reduces the count and spends the required empty container | 14 per first Feast | 1, up to 16 |

Chef XP and unlocks stay personal in a quest team. Cutting still wears the knife. Cooking times, crop drops and effect durations follow the native rules.

### Random rewards

| Tier | Earliest roll | Configured stacks and weights |
| --- | --- | --- |
| Common · Pantry Ingredients | Any starter craft, crop starts, compost placement, or first pantry work | `farmersdelight:straw` ×6 (weight 5), `farmersdelight:cabbage_seeds` ×3 (weight 5), `farmersdelight:tomato_seeds` ×3 (weight 5), `farmersdelight:onion` ×3 (weight 5), `farmersdelight:rice` ×3 (weight 5), `minecraft:bowl` ×4 (weight 3), `minecraft:coal` ×4 (weight 3) |
| Rare · Kitchen Stock | First dish served, real crop harvest, earned prep, or other completed kitchen fieldwork | `farmersdelight:cabbage_leaf` ×6 (weight 5), `farmersdelight:milk_bottle` ×2 (weight 3), `farmersdelight:raw_pasta` ×4 (weight 4), `farmersdelight:minced_beef` ×4 (weight 5), `farmersdelight:salmon_slice` ×4 (weight 4), `minecraft:brick` ×6 (weight 4) |
| Epic · Service Supplies | Working Kitchen, Garden Supper, or the native Master Chef tasting | `farmersdelight:smoked_ham` ×2 (weight 4), `farmersdelight:rich_soil` ×8 (weight 4), `farmersdelight:tomato_sauce` ×5 (weight 5), `farmersdelight:raw_pasta` ×8 (weight 4), `minecraft:honey_bottle` ×5 (weight 3), `farmersdelight:rice` ×16 (weight 5) |

## Quest ledger

| Order | Dependencies | Personal proof or hardware | XP / Knowledge / Power | Supplies | Reference |
| --- | --- | --- | --- | --- | --- |
| Open the Chef Field Guide (`7AF7000000000100`) | — | `discovery` | 10 / 1 / 0 | — | Personal Farmer’s Delight work |
| Find Starts for a Kitchen Garden (`7AF7000000000200`) | Open the Chef Field Guide | `farmersdelight:cabbage_seeds`, `farmersdelight:onion`, `farmersdelight:tomato_seeds`, `farmersdelight:rice` | 14 / 2 / 0 | Common roll | Installed biome modifiers and crop items |
| Plant Cabbage and Onion Beds (`7AF7000000000300`) | Find Starts for a Kitchen Garden | `farmersdelight:cabbage`, `farmersdelight:onion` | 16 / 3 / 0 | — | Cabbage and onion blocks and loot |
| Bring in the First Ripe Crop (`7AF7000000000400`) | Plant Cabbage and Onion Beds | `farm/harvest` | 21 / 4 / 0 | Rare roll | Real crop loot or tomato pick |
| Start a Tomato Trellis (`7AF7000000000500`) | Find Starts for a Kitchen Garden | `farmersdelight:tomato`, `farmersdelight:rope` | 16 / 3 / 0 | — | TomatoVineBlock growth and Rope checks |
| Pick from the Trellis (`7AF7000000000600`) | Start a Tomato Trellis | `farm/trellis` | 21 / 4 / 0 | Rope ×8 | Server-side ripe rope harvest |
| Plant a Shallow Rice Paddy (`7AF7000000000700`) | Find Starts for a Kitchen Garden | `native/plant_rice` | 19 / 3 / 0 | Rice ×3 | Native placed Rice block criterion |
| Harvest the Rice Panicle (`7AF7000000000800`) | Plant a Shallow Rice Paddy | `harvest/rice_panicle`, `farmersdelight:rice_panicle` | 21 / 4 / 0 | — | Actual mature Rice loot |
| Put a Rotten Tomato to Use (`7AF7000000000900`) | Pick from the Trellis | `native/hit_raider_with_rotten_tomato` | 23 / 5 / 0 | — | Native projectile criterion |
| Turn Kitchen Scraps into Compost (`7AF7000000000A00`) | Open the Chef Field Guide | `farmersdelight:organic_compost`, `native/place_organic_compost` | 17 / 2 / 0 | Common roll | Organic Compost recipes and native placement |
| Finish a Rich Soil Batch (`7AF7000000000B00`) | Turn Kitchen Scraps into Compost | `farmersdelight:rich_soil` | 16 / 3 / 0 | Rare roll | Organic Compost maturity and Rich Soil configuration |
| Hoe a Rich Soil Bed (`7AF7000000000C00`) | Finish a Rich Soil Batch | `farm/harvest` | 21 / 4 / 0 | — | Rich Soil Farmland and actual Chef crop receipt |
| Grow a Mushroom Colony (`7AF7000000000D00`) | Finish a Rich Soil Batch | `farmersdelight:brown_mushroom_colony`, `farmersdelight:red_mushroom_colony` | 18 / 4 / 0 | — | Rich Soil mycelium and colony loot |
| Build the Cutting Board (`7AF7000000000E00`) | Open the Chef Field Guide | `farmersdelight:cutting_board`, `farmersdelight:flint_knife` | 14 / 2 / 0 | Common roll | Native board and flint knife recipes |
| Make the First Knife Cut (`7AF7000000000F00`) | Build the Cutting Board | `cutting/knife` | 19 / 3 / 0 | Common roll | Actual Cutting Board receipt |
| Collect and Bundle Straw (`7AF7000000001000`) | Build the Cutting Board | `farmersdelight:straw`, `farmersdelight:straw_bale` | 16 / 3 / 0 | — | Knife harvest tags and crafting recipes |
| Portion the Meat (`7AF7000000001100`) | Make the First Knife Cut | `farmersdelight:bacon`, `farmersdelight:chicken_cuts`, `farmersdelight:minced_beef`, `farmersdelight:mutton_chops`, `farmersdelight:ham` | 18 / 4 / 0 | Rare roll | Base Cutting Board meat recipes and pig loot |
| Slice Cod and Salmon (`7AF7000000001200`) | Make the First Knife Cut | `farmersdelight:cod_slice`, `farmersdelight:salmon_slice`, `farmersdelight:cooked_cod_slice`, `farmersdelight:cooked_salmon_slice` | 18 / 4 / 0 | — | Fish cutting and cooking recipe families |
| Strip Stock for the Workshop (`7AF7000000001300`) | Make the First Knife Cut | `cut/minecraft:oak_log`, `farmersdelight:tree_bark` | 21 / 4 / 0 | — | Native oak cutting recipe |
| Separate Materials on the Board (`7AF7000000001400`) | Strip Stock for the Workshop | `cut/minecraft:leather_helmet`, `farmersdelight:canvas` | 23 / 5 / 0 | — | 126 installed board recipes and Canvas crafting |
| Cut Desserts for the Table (`7AF7000000001500`) | Make the First Knife Cut | `farmersdelight:apple_pie_slice`, `farmersdelight:chocolate_pie_slice`, `farmersdelight:sweet_berry_cheesecake_slice`, `minecraft:cake` | 18 / 4 / 0 | — | Native cake and pie cutting families |
| Upgrade to a Netherite Knife (`7AF7000000001600`) | Make the First Knife Cut | `native/obtain_netherite_knife`, `farmersdelight:netherite_knife` | 21 / 4 / 0 | — | Native knife materials and smithing recipe |
| Install the Cooking Pot (`7AF7000000001700`) | Open the Chef Field Guide | `farmersdelight:cooking_pot`, `native/place_cooking_pot` | 17 / 2 / 0 | Common roll | Native Cooking Pot placement and UI |
| Cook and Serve the First Meal (`7AF7000000001800`) | Install the Cooking Pot | `kitchen/pot` | 19 / 3 / 0 | Rare roll | Actual Cooking Pot serving and result receipt |
| Set Up the Stove (`7AF7000000001900`) | Install the Cooking Pot | `farmersdelight:stove` | 16 / 3 / 0 | minecraft:charcoal ×6 | Native Stove heat and top cooking positions |
| Prepare Rice and Tomato Sauce (`7AF7000000001A00`) | Cook and Serve the First Meal | `meal/farmersdelight:cooked_rice`, `meal/farmersdelight:tomato_sauce` | 21 / 4 / 0 | — | Native 100-tick rice and tomato sauce recipes |
| Practice Rolls and Dumplings (`7AF7000000001B00`) | Cook and Serve the First Meal | `meal/farmersdelight:cabbage_rolls`, `meal/farmersdelight:dumplings` | 21 / 4 / 0 | — | Base rolls and dumplings valid batches |
| Make Broth and Chicken Soup (`7AF7000000001C00`) | Cook and Serve the First Meal | `meal/farmersdelight:bone_broth`, `meal/farmersdelight:chicken_soup` | 21 / 4 / 0 | minecraft:bowl ×8 | Native broths, soup and bowl return |
| Make the Stockroom Stews (`7AF7000000001D00`) | Make Broth and Chicken Soup | `meal/farmersdelight:beef_stew`, `meal/minecraft:mushroom_stew`, `meal/minecraft:rabbit_stew` | 23 / 5 / 0 | — | Native Cooking Pot recipes for all three stews |
| Cook a Coastal Supper (`7AF7000000001E00`) | Make Broth and Chicken Soup | `meal/farmersdelight:fish_stew`, `meal/farmersdelight:baked_cod_stew` | 23 / 5 / 0 | — | Native fish meal pot recipes |
| Use the Vegetable Harvest (`7AF7000000001F00`) | Make Broth and Chicken Soup | `meal/farmersdelight:vegetable_soup`, `meal/farmersdelight:pumpkin_soup`, `meal/minecraft:beetroot_soup` | 23 / 5 / 0 | — | Stock vegetable kitchen recipes |
| Cook Rice Two Ways (`7AF7000000002000`) | Prepare Rice and Tomato Sauce | `meal/farmersdelight:fried_rice`, `meal/farmersdelight:mushroom_rice` | 23 / 5 / 0 | — | Native rice meal families |
| Work the Pasta Station (`7AF7000000002100`) | Prepare Rice and Tomato Sauce | `farmersdelight:wheat_dough`, `farmersdelight:raw_pasta` | 20 / 5 / 0 | Tomato Sauce ×2 | Native dough and pasta definitions |
| Serve Noodles and Soup (`7AF7000000002200`) | Work the Pasta Station | `meal/farmersdelight:vegetable_noodles`, `meal/farmersdelight:noodle_soup`, `meal/farmersdelight:ratatouille` | 25 / 5 / 0 | — | Native three vegetable recipes |
| Finish the Three Pasta Plates (`7AF7000000002300`) | Work the Pasta Station | `meal/farmersdelight:pasta_with_meatballs`, `meal/farmersdelight:pasta_with_mutton_chop`, `meal/farmersdelight:squid_ink_pasta` | 25 / 5 / 0 | — | Three Cooking Pot pasta recipes |
| Finish a Glow Berry Custard (`7AF7000000002400`) | Prepare Rice and Tomato Sauce | `meal/farmersdelight:glow_berry_custard` | 23 / 5 / 0 | — | Installed dessert recipe |
| Prepare Working Animal Feed (`7AF7000000002500`) | Practice Rolls and Dumplings | `meal/farmersdelight:dog_food`, `farmersdelight:horse_feed` | 23 / 5 / 0 | — | Native Dog Food and Horse Feed items |
| Commission the Working Kitchen (`7AF7000000002600`) | Finish the Three Pasta Plates | `kitchen/pot`, `cutting/knife`, `kitchen/pan`, `food/effect` | 44 / 8 / 1 | Epic roll | Independent kitchen Power capstone |
| Set Up the Skillet (`7AF7000000002700`) | Open the Chef Field Guide | `farmersdelight:skillet`, `native/place_skillet` | 17 / 2 / 0 | Common roll | Native Skillet placement and recipe lookup |
| Cook a Handheld Batch (`7AF7000000002800`) | Set Up the Skillet | `kitchen/pan` | 19 / 3 / 0 | Rare roll | Native handheld recipe completion and personal proof |
| Try Eggs and Bacon (`7AF7000000002900`) | Cook a Handheld Batch | `farmersdelight:fried_egg`, `farmersdelight:cooked_bacon`, `farmersdelight:bacon_and_eggs` | 18 / 4 / 0 | — | Food and campfire recipes |
| Set a Local Table (`7AF7000000002A00`) | Open the Chef Field Guide | `farmersdelight:mixed_salad`, `farmersdelight:fruit_salad`, `farmersdelight:nether_salad` | 14 / 2 / 0 | Common roll | Native salad recipes |
| Learn Comfort and Nourishment (`7AF7000000002B00`) | Set a Local Table | `food/effect`, `native/eat_comfort_food`, `native/eat_nourishing_food` | 19 / 3 / 0 | Rare roll | Native food effects and personal use |
| Pack a Field Lunch (`7AF7000000002C00`) | Set a Local Table | `farmersdelight:hamburger`, `farmersdelight:chicken_sandwich`, `farmersdelight:egg_sandwich`, `farmersdelight:mutton_wrap`, `farmersdelight:bacon_sandwich`, `farmersdelight:barbecue_stick` | 16 / 3 / 0 | — | Native sandwich and wrap item recipes |
| Stock a Plated Supper (`7AF7000000002D00`) | Pack a Field Lunch | `farmersdelight:steak_and_potatoes`, `farmersdelight:grilled_salmon`, `farmersdelight:roasted_mutton_chops`, `farmersdelight:stuffed_potato` | 18 / 4 / 0 | — | Native individual plate meals |
| Prepare Fish and Kelp Rolls (`7AF7000000002E00`) | Set a Local Table | `farmersdelight:cod_roll`, `farmersdelight:salmon_roll`, `farmersdelight:kelp_roll_slice` | 16 / 3 / 0 | — | Native rice roll foods and cutting |
| Place a Shared Feast (`7AF7000000002F00`) | Learn Comfort and Nourishment | `native/place_feast` | 21 / 4 / 0 | minecraft:bowl ×8 | Five native Feast block alternatives |
| Serve a Roast Chicken (`7AF7000000003000`) | Place a Shared Feast | `service/roast_chicken_block`, `farmersdelight:roast_chicken` | 23 / 5 / 0 | — | Native roast serving and container |
| Serve a Honey Glazed Ham (`7AF7000000003100`) | Place a Shared Feast | `service/honey_glazed_ham_block`, `farmersdelight:honey_glazed_ham` | 23 / 5 / 0 | — | Native smoked ham and feast serving |
| Serve Shepherd’s Pie (`7AF7000000003200`) | Place a Shared Feast | `service/shepherds_pie_block`, `farmersdelight:shepherds_pie` | 23 / 5 / 0 | — | Native assembled pie and serving |
| Serve Stuffed Pumpkin (`7AF7000000003300`) | Place a Shared Feast | `meal/farmersdelight:stuffed_pumpkin_block`, `service/stuffed_pumpkin_block` | 23 / 5 / 0 | — | Native 400-tick pot and portion recipes |
| Serve the Rice Roll Medley (`7AF7000000003400`) | Prepare Fish and Kelp Rolls | `service/rice_roll_medley_block` | 21 / 4 / 0 | — | Native eight-portion Feast |
| Host a Garden Supper (`7AF7000000003500`) | Serve a Roast Chicken | `farm/harvest`, `farm/trellis`, `service/roast_chicken_block`, `food/effect` | 44 / 8 / 1 | Epic roll | Independent garden and service Power capstone |
| Complete the Master Chef Tasting (`7AF7000000003600`) | Stock a Plated Supper | `native/master_chef` | 23 / 5 / 0 | Epic roll | Native Master Chef consumption criteria |
| Set Up the Drink Shelf (`7AF7000000003700`) | Open the Chef Field Guide | `farmersdelight:milk_bottle`, `farmersdelight:melon_juice` | 14 / 2 / 0 | Common roll | Native milk bottle and juice recipes |
| Brew Warm Drinks (`7AF7000000003800`) | Set Up the Drink Shelf | `meal/farmersdelight:apple_cider`, `meal/farmersdelight:hot_cocoa` | 19 / 3 / 0 | Rare roll | Native cider and cocoa recipes and effects |
| Make a Small Treat Tray (`7AF7000000003900`) | Set Up the Drink Shelf | `farmersdelight:melon_popsicle`, `farmersdelight:honey_cookie`, `farmersdelight:sweet_berry_cookie` | 16 / 3 / 0 | — | Installed treat recipes |
| Organize the Pantry (`7AF7000000003A00`) | Open the Chef Field Guide | `farmersdelight:oak_cabinet`, `farmersdelight:basket`, `farmersdelight:cabbage_crate` | 14 / 2 / 0 | Common roll | Native storage and packing |
| Process Canvas and Tatami (`7AF7000000003B00`) | Organize the Pantry | `farmersdelight:canvas_rug`, `farmersdelight:canvas_sign`, `farmersdelight:full_tatami_mat` | 16 / 3 / 0 | — | Installed textiles and decor recipes |
| Hang Rope and a Safety Net (`7AF7000000003C00`) | Organize the Pantry | `farmersdelight:rope`, `farmersdelight:safety_net` | 16 / 3 / 0 | — | Native rope/net recipes and config |
| Finish the Kitchen Interior (`7AF7000000003D00`) | Process Canvas and Tatami | `farmersdelight:canvas`, `minecraft:packed_mud` | 18 / 4 / 0 | — | Installed straw packed mud and decor |
| Browse the Pack’s Extra Plates (`7AF7000000003E00`) | Cook a Coastal Supper | `farmersdelight:cod_slice` | 22 / 5 / 0 | — | Installed optional recipe extensions |

The Journal awards 1241 Chef XP, 238 Knowledge, and 2 Power across the chapter.

## Earlier chapter verification

The isolated Forge 47.4.10 dedicated test used the exact production jar for AuramCore 1.0.173. Five real server-player profiles verified crafted discovery, discovery by harvesting a ripe crop, migration from the real crafted item statistic, and denial of loose seeds, a loose knife, and the stock inventory root. The fixture placed a Cooking Pot with the native item placement path.

Native knife recipes paid real item drops. The wrong tool, an empty board and a dispenser-style cut failed the personal proof checks. The Skillet ran the actual held use timer, returned the ingredient on cancellation, and produced a real Campfire recipe item on completion. The native Garden checks harvested ripe vines and confirmed their age reset, and verified cabbage and both Rice harvests through normal block destruction. The Feast test rejected a wrong container, then produced the portion and lowered the serving count. Actual Player food consumption checked Comfort and Nourishment, with normal container returns.

The Journal fixture supplied hardware and seeded 39 remaining elective work receipts to validate all 62 quests and all 19 weighted reward links. The native tests used representative actions rather than playing every elective in survival. Two players tested one-time individual Power, Knowledge and XP claims with shared completion. The restart preserved the cook’s work, Rank III, both personal Power receipts and the other player's unassignment. Separate dedicated boots reached world-ready both without Farmer’s Delight and with the four listed add-ons and their required libraries. That add-on fixture logged one unrelated advancement for the absent `sob:prickly_pear` item. All 138 Java tests passed.

The muted background client used the final jar and chapter. It checked 18 loaded Tips, the hidden chapter, the welcome and immediate choices, the full graph, the busy Cooking Pot cluster, and the actual Cooking Pot screen. The representative quest uses the named dish task icons and Chef’s Cooking Pot reward icon. The larger test layout used prepared Journal progress. Captures are in `/private/tmp/auram-chef-qa/client173-final/screenshots`.
