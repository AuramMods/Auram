# Fancy Trinkets in Auram

## Installed version

Auram ships Fancy Trinkets `1.20-3.0.5` for Forge 1.20.1 with McJtyLib `1.20-8.0.7` and Curios `5.14.1+1.20.1`. The installed SHA-1 `3456f63a1ae20b72fc05013cf3abb779594fe8a5` and SHA-256 `64569457c5556d770f6d0573ac4168c863c92a24b603c17aeaf0bd95125e5f41` identify the January 28, 2025 build. Its timestamp and changelog match source commit `ec47033ad15360d5337390602d4930a462bd34ac`. The June 2026 upload has the same version label and a different artifact. The isolated exact stack reached world-ready on Forge 47.4.10. [Installed distribution](https://modrinth.com/mod/fancy-trinkets/version/cGuOaXzf) · [Matching source](https://github.com/McJtyMods/FancyTrinkets/tree/ec47033ad15360d5337390602d4930a462bd34ac) · [Author's guide](https://mcjty.eu/docs/mods/fancy-trinkets).

The jar defines 20 named trinkets on shared registered item models, 153 effect definitions, one starter trinket set, one 55-entry bonus table, 37 recipes, 42 global loot modifiers, and one automatic crafting-recipe advancement. It contains no Patchouli handbook or Tips entries, and Auram's Book of Holding carries no Fancy Trinkets book. Use the Experience Crafter, items actually generated from native work, and real Curios activity as the player entry points.

### Crafting and reforging

The Experience Crafter uses six Iron Ingots, two Glowstone Dust, and a Crafting Table in an ordinary table. Its own crafting screen has a 5 × 5 grid, preview, output slot, and vanilla XP reservoir. JEI exposes the native recipes. In that grid, material counts, the arrangement, and named input variants all matter. Crafting consumes the matched materials and writes one actual output after the output slot becomes available. The preview exposes the intended item.

One fill transfers up to 1,395 points at default settings, the vanilla XP total at level 30. The installed jar adds that amount to the reserve and draws the points from the player’s current levels and progress. Rolling quality uses `100 × (stored XP + 150) / (1,395 + 150)` with the default offset. A 0-XP craft can still roll some bonuses. The success path resets the XP reservoir when the result has an applicable bonus table. The native tiered bonus chances are 100%, 55%, 30%, and 2%, each rolled after the preceding success. The quality table includes positive effects and drawbacks. Compare the core ability and the rolled effect list in the tooltip.

A native reforge recipe accepts a matching named trinket in its center and its specific surrounding material. This recreates the same named variant with a newly rolled effect list. Base Gold Rings, Base Golden Rings with Diamonds, Base Hearts and Base Stars serve as precursors. The Heart of Health path changes the underlying item model to the Body slot form. Some registered variants share the same generic gold-ring item, so a Journal task or reward icon must retain the named `id` NBT. Bonuses use the `effects` list. Validate the ID against the installed trinket capabilities before treating an item as a real variant. [Experience Crafter implementation](https://github.com/McJtyMods/FancyTrinkets/blob/ec47033ad15360d5337390602d4930a462bd34ac/src/main/java/com/mcjty/fancytrinkets/modules/xpcrafter/blocks/ExperienceCrafterBE.java) · [Item and bonus implementation](https://github.com/McJtyMods/FancyTrinkets/blob/ec47033ad15360d5337390602d4930a462bd34ac/src/main/java/com/mcjty/fancytrinkets/modules/trinkets/items/TrinketItemData.java).

### Loot and equipped gameplay

| Path | Native mechanics |
| --- | --- |
| Gather essences | Match mobs to their own essence loot entries. Hostile mob, animal, and boss recipes use different ingredients. Most native essence modifiers require a credited player kill and combine their own chance with the stock Looting contribution. The actual native roll decides whether the added stack exists. |
| Explore structures | The stock chest entries can add Shiny with a rolled quality range. Common structure entries give a 2% chance and ancient cities, bastion treasure rooms, desert pyramids, and End City treasure use a 10% entry. The exact table decides the result. |
| Ring work | Regeneration and Absorption provide distinct vanilla effects. Strength has its own costly recipe. Ring of Lightness applies the native 0.25 fall-damage multiplier. Ring of Coolness covers its configured heat damage messages. Night Vision is a toggle and Step Assist applies a native step attribute. |
| Charms, feathers and hearts | The Growth Charm triggers native random ticks in a local box. The Golden Feather supplies Slow Falling. Heart of Curing clears nonbeneficial effects through its own effect handler. The Body-slot health trinket combines regeneration and a maximum-health modifier. |
| Travel and stars | The Warp Pearl uses hotkey index 2 and traces up to 40 blocks. Sneaking halves that distance. The native destination path uses the hit face and available space. The Sky Star grants native flight. Power Star and Star of Swiftness apply different combat, reach or movement attribute families. These are engineered from Base Stars. |
| Curios | Active item stacks resolve through the Curios slot capability. The mod's tags choose which rings, charms, belts, hearts, stars or feathers fit which slot types. The pack's active slot providers decide usable slots and counts. Cosmetic copies are separate from active equipment. The standard trinket set is a data list, and the equipped effects come from each item. |

The running recipe manager resolved `forge:dusts/prismarine` to vanilla Prismarine Shard, using the loaded pack dependencies. Use shards in the stock Base Star pattern. The same server exposed the Ring, Charm, Body, Belt, Bracelet, Head, Klein Star and Necklace equipment slots. [Curios 1.20 slots and validators](https://docs.illusivesoulworks.com/1.20.x/curios/items/assign-slots).

## Journal and Adapt design

Register **Trinkster** as `auram:trinkster`. Open the chapter after crafting and operating the Experience Crafter, directly earning a native Fancy Trinkets essence, or putting a valid named Fancy Trinket in an active Curios slot. Reconcile returning players from a recorded Experience Crafter craft or real equipped variant. The native recipe advancement can unlock from Redstone alone, so its criterion is too broad for discovery. An ordinary ring from another mod, an empty Fancy Trinkets model, or an unidentified cosmetic copy cannot establish the activity. Check live registry and capability data for quest proofs, and use the variant's localized text and tagged icon.

Lay out the chapter around early workstation and essence gathering sections. Open elective branches for ring construction, exploration, mobility and stars, charms and treatment, and completion of a reforging cycle. Write one clear field note about crafting precursors and experience quality, another about comparing core abilities and bonus effects, and another about keeping proof tied to the correct active slot. See the first available jobs before the advanced gear appears. Cover all twenty named native variants and their actual equipment or crafting paths. The Adventure and Workshop capstones require independent completed activity and pay one personal Power each.

The 42 stock global loot modifiers and 20 definitions remain the source of native behavior. Give common supplies from readily attainable essences and metals, rare supplies from established exploration and workshop routes, and epic reforging material after real late work. Avoid awarding a finished flight, health, warp, or strength trinket through an early random roll. Add original Tips for the recipe grid, Curios, the vanilla XP reservoir, practical activity and real bonus differences.

### Adaptations

Earn each unlock yourself, even with the Journal closed. A prior personal unlock counts for the same save key. Ranks add to one another and cost 3, 3 and 4 Knowledge before modifiers. Each power uses 1 Power in total. The old bonuses no longer apply.

Press Adapt for the action shown. Alt + Adapt cycles choices. Ctrl + Adapt mutes the prompt. Sneaking changes specific actions. Unless stated otherwise, powers add no cooldown. Tips: `minecraft/kubejs/assets/auram/tips/fancytrinkets/`.

- **Essence Hunt** (`auram:trinkster/essence_eye`): Kill a mob that drops essence. Hold the essence to see the species and directions to nearby matches within 24 blocks. At II, press Adapt to mark the nearest for 20 seconds for teammates within 48 blocks of it. At III, Call spends one essence if a matching mob can start a path to you. A blocked route costs nothing.
- **Second Opinion** (`auram:trinkster/reforge_recovery`): Spend stored XP to reforge a trinket. Hold the result and press Adapt to keep its original bonuses or the new roll. II adds another roll for the same price. Choosing erases the alternatives. At III, hold two matching, settled trinkets and press Adapt to exchange their bonuses.
- **Ward Reversal** (`auram:trinkster/ward_polish`): Block damage with a Fancy Trinkets ward. The blocked amount knocks back attackers within 16 blocks. At II, crouch to store the force for 30 seconds instead. Press Adapt empty-handed to push enemies within 6 blocks. At III, aim at a teammate to pass the stored block to them for their next hit of the same type. A new block replaces the old one.
- **Pearl Tether** (`auram:trinkster/warp_attunement`): Jump with a Warp Pearl. Tap its hotkey again within 5 seconds to return, or crouch to jump elsewhere. Keep the same pearl equipped. II extends the window until landing. At III, one passenger within 4 blocks can aim at you and press Adapt empty-handed to join or cancel. They need a safe space beside the destination.
- **Walking Orchard** (`auram:trinkster/growth_tending`): Grow a crop with a worn Growth Charm. Aim at a crop and press Adapt empty-handed to tend only that crop. Crouch to reset. At II, walk 4 blocks per growth step, up to 16. Use Adapt again to spend one step per plant along a row of up to 8. At III, remove the charm and hold it. Press Adapt at a pumpkin-headed armor stand to leave it tending the selected crop within 4 blocks at foot height. Stay online in that dimension and keep the plot loaded. Press Adapt empty-handed to retrieve it.

Use bounded native work XP for actual essence results, a paid vanilla XP deposit, a committed craft and reforge, first active use of each named variant, a successful Warp, a real partial ward, and growth credited after the block state advances. Require proof in survival and apply all active levels through Adapt's preference and ownership checks. A preview, an occupied output, an empty or wrong Curios slot, and an unchanged destination pay nothing. The Second Opinion check observes the real player sending the native Craft command and the same machine's committed output. The rank must never carry through a different player, a canceled job, or an ordinary zero-XP craft.

Use the pack's existing Curios providers. Botania assigns the needed Ring, Charm, Body, Belt, Head and Necklace slots, with other installed mods contributing overlapping assignments. For minimal testing, use exact slot definitions from the installed stack. Cover real command crafting, effects and a saved variant, three reward tiers and party claims, and muted gameplay or Journal captures from the exact release jar.

## Shipped chapter and gameplay XP

The authored graph contains 38 quests across seven branches. Dependency-gated visibility reveals immediate choices. The cluster layout has 2.636 grid units between the nearest markers and no crossing dependency lines. The node IDs occupy the `7AF6000000000000` range and leave the other chapters’ IDs intact. Task icons for the 20 named variants keep the native NBT, and their tooltips resolve the installed names. All 16 Tips are in the Fancy Trinkets folder.

| Gameplay receipt | Verified player action | First XP | Repeat policy per five-minute window |
| --- | --- | --- | --- |
| Discovery | The first accepted native activity assigns the line | 10 | Once |
| Bench craft | A real Experience Crafter craft or the player’s recorded native craft | 10 | Once |
| Named equipment | An actual Curios change or returning active equipped variant | 10 per variant | Once per variant |
| Essence loot | The player credited by both the native killer and last-hit loot fields receives a matching added Essence | 10 | 1, up to 22 |
| Vanilla experience | Real nearby Fill increases the machine’s reserve and spends the player’s vanilla XP | 8 | 1, up to 12 |
| Named recipe | A native Craft command commits the matching trinket output in the nearby machine | 12 per variant plus 9 for the first committed bench craft | 1, up to 18 for named recipe work |
| Reforging | The native matching reforge recipe writes the new trinket | 14 plus 16 for the first funded reforge | 1, up to 18 for reforging |
| Ward | A matching equipped Fancy Trinkets ward partially reduces a positive damage event | 12 | 1, up to 10 |
| Warp | The active Warp Pearl resolves an actual move of at least a block | 14 | 1, up to 12 |
| Growth | An eligible crop advances after an equipped Charm of Growth samples it | 14 | 1, up to 16 |

Advancement, learning authorization and repeat limits are server-side. Curios interactions and exact native recipe results establish proof before quest rewards. Skill XP, Knowledge, and the two independent Power rewards are manual personal claims.

### Random supplies

Each manual roll gives one stack. Worktable Supplies first becomes available with the Experience Crafter. The first Accessory Materials roll can come from the named diamond ring setting or the Base Star. Trinkster Spares require a finished Workshop or Adventure capstone. The common pool supplies early ingredients, the rare pool supplies intermediate components, and the epic pool supplies materials for continuing to craft and reforge.

| Tier | Eligibility | Configured stacks and weights |
| --- | --- | --- |
| Common · Worktable Supplies | Experience Crafter complete | `fancytrinkets:zombie_essence` ×2 (weight 5), `fancytrinkets:chicken_essence` ×2 (weight 4), `minecraft:iron_ingot` ×6 (weight 5), `minecraft:glowstone_dust` ×6 (weight 4), `minecraft:gold_ingot` ×4 (weight 4), `minecraft:bone` ×6 (weight 3) |
| Rare · Accessory Materials | Diamond setting or Base Star complete | `fancytrinkets:spider_essence` ×3 (weight 5), `fancytrinkets:skeleton_essence` ×3 (weight 4), `minecraft:ender_pearl` ×3 (weight 5), `minecraft:prismarine_shard` ×8 (weight 4), `minecraft:gold_ingot` ×8 (weight 4), `minecraft:quartz` ×10 (weight 3) |
| Epic · Trinkster Spares | Commission the Trinket Workshop or Commission an Adventuring Kit complete | `minecraft:diamond` ×4 (weight 4), `minecraft:gold_ingot` ×16 (weight 5), `minecraft:amethyst_shard` ×12 (weight 4), `minecraft:glowstone_dust` ×16 (weight 3), `minecraft:ender_pearl` ×8 (weight 5), `minecraft:lapis_lazuli` ×24 (weight 3) |

## Quest ledger

| Order | Dependencies | Personal proof or hardware | XP / Knowledge / Power | Supplies | Reference |
| --- | --- | --- | --- | --- | --- |
| Open the Trinkster Field Guide (`7AF6000000000100`) | — | `discovery` | 10 / 1 / 0 | — | Verified native discovery |
| Build the Experience Crafter (`7AF6000000000200`) | Open the Trinkster Field Guide | `fancytrinkets:experience_crafter` | 14 / 2 / 0 | Common roll | Native vanilla starter recipe |
| Deposit Vanilla Experience (`7AF6000000000300`) | Build the Experience Crafter | `bench/deposit` | 19 / 3 / 0 | minecraft:lapis_lazuli ×6, Common roll | Native paid transfer |
| Complete a Real Trinket Pattern (`7AF6000000000400`) | Deposit Vanilla Experience | `bench/craft` | 21 / 4 / 0 | minecraft:gold_ingot ×4 | Native committed craft |
| Read a Reforge Pattern (`7AF6000000000500`) | Complete a Real Trinket Pattern | `bench/reforge` | 23 / 5 / 0 | Rare roll | Stock named reforge patterns |
| Complete a Funded Reforge (`7AF6000000000600`) | Read a Reforge Pattern | `bench/reforge_paid` | 25 / 5 / 0 | — | Actual funded native reforge |
| Commission the Trinket Workshop (`7AF6000000000700`) | Complete a Funded Reforge | `bench/craft`, `bench/reforge_paid`, `equip/stepassist_ring` | 44 / 8 / 1 | Epic roll | Independent Workshop Power capstone |
| Find Your First Native Essence (`7AF6000000000800`) | Open the Trinkster Field Guide | `loot/essence` | 17 / 2 / 0 | — | Player-attributed native loot effect |
| Collect Surface Essence (`7AF6000000000900`) | Find Your First Native Essence | `fancytrinkets:zombie_essence`, `fancytrinkets:skeleton_essence`, `fancytrinkets:spider_essence`, `fancytrinkets:chicken_essence` | 16 / 3 / 0 | Common roll | Exact stock mob ingredients |
| Bring Back Enderman Essence (`7AF6000000000A00`) | Find Your First Native Essence | `fancytrinkets:enderman_essence`, `minecraft:ender_pearl` | 16 / 3 / 0 | minecraft:ender_pearl ×2, Common roll | Native Enderman ingredient and Warp route |
| Gather a Nether Workshop Supply (`7AF6000000000B00`) | Find Your First Native Essence | `fancytrinkets:blaze_essence`, `fancytrinkets:ghast_essence`, `fancytrinkets:wither_skeleton_essence` | 16 / 3 / 0 | Rare roll | Native Nether loot families |
| Keep the Advanced Essence Samples (`7AF6000000000C00`) | Gather a Nether Workshop Supply | `fancytrinkets:wither_essence`, `fancytrinkets:dragon_essence`, `fancytrinkets:iron_golem_essence` | 18 / 4 / 0 | — | Native boss and Golem loot |
| Cast a Base Golden Ring (`7AF6000000000D00`) | Open the Trinkster Field Guide | `variant/base_gold_ring` | 14 / 2 / 0 | Common roll | Exact base gold variant |
| Make a Diamond Ring Setting (`7AF6000000000E00`) | Cast a Base Golden Ring | `variant/base_gold_ring_diamond` | 16 / 3 / 0 | Rare roll | Exact diamond precursor variant |
| Equip the Step Assist Ring (`7AF6000000000F00`) | Cast a Base Golden Ring | `variant/stepassist_ring`, `equip/stepassist_ring` | 19 / 3 / 0 | — | Native step assistance |
| Make a Ring of Lightness (`7AF6000000001000`) | Cast a Base Golden Ring | `variant/lightness_ring`, `equip/lightness_ring` | 19 / 3 / 0 | — | Native partial fall ward |
| Test an Active Partial Ward (`7AF6000000001100`) | Make a Ring of Lightness | `effects/ward` | 21 / 4 / 0 | — | Actual native reduction receipt |
| Toggle Night Vision (`7AF6000000001200`) | Cast a Base Golden Ring | `variant/nightvision_ring`, `equip/nightvision_ring` | 19 / 3 / 0 | — | Native toggled vision variant |
| Wear a Ring of Coolness (`7AF6000000001300`) | Cast a Base Golden Ring | `variant/fireresist_ring`, `equip/fireresist_ring` | 19 / 3 / 0 | Rare roll | Native heat protection variant |
| Fit the Ring of Regeneration (`7AF6000000001400`) | Make a Diamond Ring Setting | `variant/regeneration_ring`, `equip/regeneration_ring` | 21 / 4 / 0 | — | Native regeneration variant |
| Wear the Ring of Absorption (`7AF6000000001500`) | Make a Diamond Ring Setting | `variant/absorption_ring`, `equip/absorption_ring` | 21 / 4 / 0 | — | Native absorption variant |
| Equip Strength (`7AF6000000001600`) | Make a Diamond Ring Setting | `variant/strength_ring`, `equip/strength_ring` | 21 / 4 / 0 | — | Native strength variant |
| Shape a Golden Feather (`7AF6000000001700`) | Open the Trinkster Field Guide | `variant/slowfalling_feather`, `equip/slowfalling_feather` | 17 / 2 / 0 | Common roll | Native Slow Falling accessory |
| Fit the Warp Pearl (`7AF6000000001800`) | Shape a Golden Feather | `variant/warp_pearl`, `equip/warp_pearl` | 19 / 3 / 0 | Rare roll | Native Warp accessory |
| Complete a Real Warp (`7AF6000000001900`) | Fit the Warp Pearl | `effects/warp` | 21 / 4 / 0 | — | Native destination movement receipt |
| Assemble a Base Star (`7AF6000000001A00`) | Shape a Golden Feather | `variant/base_star` | 16 / 3 / 0 | Rare roll | Runtime-verified native prismarine tag |
| Wear the Star of Swiftness (`7AF6000000001B00`) | Assemble a Base Star | `variant/swift_star`, `equip/swift_star` | 21 / 4 / 0 | — | Native Swift Star variant |
| Equip the Power Star (`7AF6000000001C00`) | Assemble a Base Star | `variant/power_star`, `equip/power_star` | 21 / 4 / 0 | — | Native Power Star variant |
| Commission the Sky Star (`7AF6000000001D00`) | Assemble a Base Star | `variant/flight_star`, `equip/flight_star` | 21 / 4 / 0 | — | Native flight variant |
| Commission an Adventuring Kit (`7AF6000000001E00`) | Complete a Real Warp | `effects/warp`, `effects/ward`, `equip/slowfalling_feather` | 44 / 8 / 1 | Epic roll | Independent Adventure Power capstone |
| Craft the Charm of Growth (`7AF6000000001F00`) | Open the Trinkster Field Guide | `variant/grow_charm`, `equip/grow_charm` | 17 / 2 / 0 | Common roll | Native growth variant |
| Advance a Crop with the Charm (`7AF6000000002000`) | Craft the Charm of Growth | `effects/growth` | 19 / 3 / 0 | minecraft:bone_meal ×8 | Actual crop state growth receipt |
| Make a Base Heart (`7AF6000000002100`) | Open the Trinkster Field Guide | `variant/base_heart` | 14 / 2 / 0 | — | Exact base heart variant |
| Equip the Heart of Curing (`7AF6000000002200`) | Make a Base Heart | `variant/cure`, `equip/cure` | 19 / 3 / 0 | — | Native curing effect and variant |
| Fit the Heart of Health (`7AF6000000002300`) | Make a Base Heart | `variant/super_health`, `equip/super_health` | 19 / 3 / 0 | — | Native health effect and Body slot |
| Recover or Make a Shiny (`7AF6000000002400`) | Open the Trinkster Field Guide | `variant/shiny` | 14 / 2 / 0 | — | Native loot and craft variants |
| Compare a Shiny Reforge (`7AF6000000002500`) | Recover or Make a Shiny | `variant/shiny`, `bench/reforge` | 19 / 3 / 0 | — | Native Shiny reforge family |
| Equip the Recovered Trinket (`7AF6000000002600`) | Recover or Make a Shiny | `equip/shiny` | 19 / 3 / 0 | — | Native actual Curios equipment |

The Journal awards 749 Trinkster XP, 129 Knowledge, and 2 Power across the chapter.

## Earlier chapter verification

The Forge 47.4.10 dedicated fixture used the exact Fancy Trinkets and McJtyLib jars and the AuramCore 1.0.172 release build. Fresh player profiles hid the chapter. The fixture exercised the same Forge crafting event used by the starter, a real active Curios equip, and the returning-player crafted statistic. Holding loose essence, unlocking the recipe advancement, and holding a mismatched ring left the chapter hidden. It drove the native Experience Crafter command callbacks, stock zombie loot tables under fixed seeds, an active partial ward through the Forge damage event, the equipped Warp Pearl’s native effect, and actual native CropBlock growth.

FTB Quests accepted all 38 quests in dependency order. The route fixture supplied the relevant crafted items and seeded 16 accessory equip receipts to traverse elective branches where it did not equip that trinket. A plain copy of the shared gold ring model failed the Night Vision task. The fixture manually claimed each of the 15 linked weighted rolls and verified that each paid exactly one configured stack. Both players received two independent capstone Power claims. XP required a personal assignment and paid once per player, and Knowledge paid once per claim. The restart preserved the crafter’s work, highest reforge rank, and both Power receipts, and preserved an explicit unassignment. A separate Forge boot without Fancy Trinkets also reached world-ready. All 138 Java tests passed.

A muted background client used the same jar, with the narrator prompt disabled. It rendered the fresh welcome and immediate branches, all quests at fit-to-view, the ring cluster at playing zoom, the Night Vision task, and the actual Experience Crafter screen. The client verified the exact Night Vision tooltip and tagged icon, the Trinkster XP name and Experience Crafter reward icon, the styled descriptions, and all 16 Tips through the Tips API. Screenshots are in the verification workspace under `/private/tmp/auram-trinkster-qa/client172/screenshots`. The expanded Journal view uses prepared quest progress, and the dedicated fixture verifies the submission and claim rules.
