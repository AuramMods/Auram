# Farmer’s Delight in Auram

## Installed version

Auram ships Farmer’s Delight `1.20.1-1.2.9` for Forge. The local SHA-1 `ca9417c369e75d38dacdac59937223e5f6adcc18` matches the August 23, 2025 Modrinth artifact. Its SHA-256 is `45e8e4daf04283fc5a7fec955e6a1e622ee0e9d4e1b5e79dbcf5b095bb510082`. The January 2026 and later 1.3 releases have different recipe and implementation details. Commit `afc79de755ae04d20ed9654ab4056e53a717cf32` is the last commit on the upstream 1.20 branch at the 1.2.9 publication, with the matching version and changelog. The isolated Forge 47.4.10 server reached world-ready with this installed artifact. [Installed release](https://modrinth.com/mod/farmers-delight/version/8rPF1pFi) · [Matching 1.20.1 source](https://github.com/vectorwing/FarmersDelight/tree/afc79de755ae04d20ed9654ab4056e53a717cf32) · [Author’s wiki](https://github.com/vectorwing/FarmersDelight/wiki).

The jar has 346 recipe definitions, including 27 Cooking Pot, 126 Cutting Board, and separate smelting, smoking, and campfire recipes. Some recipes activate only if a compatibility mod is installed. The 21 native main advancements serve as a short in-game guide. The native root uses a generic inventory change, and its knife advancement checks inventory ownership rather than a real craft. The jar contains no Patchouli or other guide item and no Tips entries. Auram’s Book of Holding has no special Farmer’s Delight alias.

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
| Feasts | Chicken, Ham, Pie, Stuffed Pumpkin and the Rice Roll Medley are placeable meals. Native serving checks the held container, pays the portion, and updates remaining servings. A comparator can read them. The installed Master Chef advancement requires consuming the 26 named base meals. |
| Household tools | Cabinets, crates, baskets, canvas blocks and signs, ropes, safety nets and tatami each belong to the installed kitchen and building kit. Sample their functional distinctions alongside ingredient and meal paths. |
| Additional recipes | Auram also ships Delightful 3.7.8, Ocean’s Delight 1.0.2, Ars Delight 1.1.6 and End’s Delight 2.5.1. Farmer’s Delight contains integrations for Create and Immersive Engineering as well. A route with optional add-on ingredients should stay elective so a base Chef can finish with the installed core mod alone. |

See the source for the actual consumption point, recipe roll, crop update and service path. [Cooking Pot](https://github.com/vectorwing/FarmersDelight/blob/afc79de755ae04d20ed9654ab4056e53a717cf32/src/main/java/vectorwing/farmersdelight/common/block/entity/CookingPotBlockEntity.java) · [Cutting Board](https://github.com/vectorwing/FarmersDelight/blob/afc79de755ae04d20ed9654ab4056e53a717cf32/src/main/java/vectorwing/farmersdelight/common/block/entity/CuttingBoardBlockEntity.java) · [Handheld Skillet](https://github.com/vectorwing/FarmersDelight/blob/afc79de755ae04d20ed9654ab4056e53a717cf32/src/main/java/vectorwing/farmersdelight/common/item/SkilletItem.java) · [Feast](https://github.com/vectorwing/FarmersDelight/blob/afc79de755ae04d20ed9654ab4056e53a717cf32/src/main/java/vectorwing/farmersdelight/common/block/FeastBlock.java).

## Chef design

Chef uses `auram:chef` and the Cooking Pot icon. Reveal the chapter after a real Farmer’s Delight craft or a successful native kitchen, crop, or table action. Migrate returning players from actual crafted starter statistics and exact persistent native placement or use advancements. Ignore the generic root, loose wild seeds, and a knife obtained incidentally. Award skill XP for personally committed meals, cuts, ripe harvests, handheld batches, feast servings, and tasting the mod’s food and drinks. Count first actions durably and keep repeating work inside separate five-minute limits.

The Journal starts with independent field branches for planting, soil, cutting and materials, cookware, table food, drinks and household tools. Include skinning and compatible cutting tools, wet rice and raised tomato paths, every base pot meal family, water dough and pasta, container return and cookware, shared feasts, and true kitchen training. Use an optional apron for add-on recipes that the pack actually loads, and include the base Master Chef advancement as a late elective goal. The two independent Power capstones will be the established kitchen and the garden service. Ingredient rewards should help build the next workstation or prepare the next meal. Set Common, Rare and Epic supply tables at meaningful progress points and avoid awarding a whole completed feast in an early roll.

| Adaptation | Demonstrated fieldwork | Ranks I, II and III |
| --- | --- | --- |
| Knife Care | Complete a real knife recipe on the Cutting Board | 12%, 20%, or 30% chance to spare the knife’s normal one durability on a successful manual cut. |
| Stockpot Rhythm | Serve a real Cooking Pot recipe by hand or collect it at the pot | Reduce the native time of a valid heated recipe by 8%, 14%, or 20% while an eligible ranked cook is actively viewing that specific pot. The most recently opened valid menu is the operator. |
| Pan Hand | Finish a handheld Skillet recipe while using its stock heat check | Reduce that handheld use time by 8%, 14%, or 20%. The existing Fire Aspect calculation still applies first. |
| Kitchen Garden | Personally harvest a mature Farmer’s Delight crop or pick a ripe native tomato | Add a 10%, 18%, or 26% chance of one additional unit of the actual crop produce. Keep the native drop count, native replanting state and independent spoilage chance. |
| Sustaining Table | Eat a real Farmer’s Delight dish that gives Comfort or Nourishment | Extend the directly applied Comfort or Nourishment from those dishes by 10%, 18%, or 26%, preserving its amplifier and visibility settings. |

The rank gates check each player's own receipts. Keep automation working at its native rates and preserve live menu validity, ingredient spending, serving containers, and result counts. Test the first rank before learning, all three active ranks, disabled ranks, successful and aborted actions, unsupported ingredients and harvests, and independent teamwork claims. Check the isolated server with and without Farmer’s Delight and capture the read-only Journal and actual kitchen in a muted background client.
