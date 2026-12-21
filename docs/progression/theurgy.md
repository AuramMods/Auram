# Theurgy progression in Auram

## Installed version and exact sources

Auram runs Theurgy 1.26.0 on Forge 1.20.1. Its SHA-256 is `f7515ad88fd8c446fe6b73da761ca57a93287b5749ccf3ed875c9bb7a10c5756`, and it matches the author’s published jar byte for byte. The corresponding source revision is `8abfb82e7360542c50c0fd2876e8371741e4d7f8`. The installed Modonomicon is 1.79.3 and GeckoLib is 4.8.3. Theurgy KubeJS 1.1.0 exposes scripting support for apparatus recipes. Auram’s pack scripts contain no Theurgy recipe overrides, and the extension adds no separate obtainable items. Installed Almost Unified can affect tag-backed outputs. Use the recipe’s tag and the actual recipe viewer when another mod supplies the same material. [Theurgy 1.26.0 release](https://modrinth.com/mod/theurgy/version/6qwRc7bV) · [Tagged source](https://github.com/klikli-dev/theurgy/tree/release/v1.20.1-1.26.0) · [Theurgy KubeJS files](https://www.curseforge.com/minecraft/mc-mods/theurgy-kubejs/files)

**The Hermetica** is specifically the item `modonomicon:modonomicon` with string NBT `"modonomicon:book_id":"theurgy:the_hermetica"`. Craft a Book with two items in the Sand tag. The native model is `theurgy:the_hermetica_icon`. The server data bundle contains 47 Getting Started and 22 Apparatus entries, including diagrams for the vessels and pedestals. The `theurgy:book_root` advancement only tests that the mod is present. For returning-player discovery, use specific rod or Cauldron milestones and relevant crafts. The installed jar supplies no Tips entries. [Hermetica crafting data and source](https://github.com/klikli-dev/theurgy/blob/release/v1.20.1-1.26.0/src/main/java/com/klikli_dev/theurgy/datagen/recipe/ShapelessRecipeProvider.java)

## Native routes and observable results

| Route | Installed progression and evidence |
| --- | --- |
| Divination and field resources | The retunable Glass, Iron, Diamond and Netherite rods last 8, 16, 32 and 128 charged scans at stock wear. Their craft NBT has a 96-block range and 40-tick duration. The tier and block tags determine what can be attuned. Sneak-use the rod on an eligible block, hold Use for a charged search, and briefly reuse it to display a previously stored result. Forge ore tags and fallback deepslate matching matter to the search. The Amethyst rod targets budding Amethyst. Sulfur-attuned rods retain the source target of the sulfur in their recipe, with Abundant, Common, Rare and Precious versions. The shipped tier-four test recipe is disabled by `forge:false`. See the book’s Divination entries, native rod NBT and `DivinationRodItem`. |
| Solvent and crystalline storage | Sal Ammoniac ore generates in stone and deepslate across the Overworld range from Y−64 to 200. The accumulator sits directly above a Sal Ammoniac Tank, and accepts water up to 10,000 mB. In 100 ticks, `accumulation/sal_ammoniac_from_water` spends 1,000 mB water and produces 100 mB solvent. The crystal-assisted recipe produces 1,000 mB with one crystal and the same water and duration. Drain a bucket from the lower tank. A solvent bucket can be converted into its crystal with the crafting recipe. Portable crystallized water and lava return to buckets through their installed shapeless recipes. Forge rejects the two shipped crystal-only Accumulator recipes because their required evaporant fields are missing. The Journal uses the working crafting routes. |
| Heat and basic spagyrics | Put a Pyromantic Brazier below a compatible Calcination Oven, Distiller, Liquefaction Cauldron or Incubator. Fuel goes in the Brazier. The workpiece goes in its own apparatus. Boilers or other mods’ heat concepts do not substitute for this native heat capability. `distillation/cobblestone` costs ten Cobblestone per Mercury Shard. Two logs are another early route. `calcination/mineral_from_other_minerals` gives two Mineral Salt from a supported ingredient such as Charcoal. Calcine Cobblestone for Strata Salt, then use **five** Strata Salts for one Mineral Salt in this version. The book’s Strata chapter still says twenty. |
| Triple a raw iron input | The Cauldron’s `liquefaction/alchemical_sulfur_iron_from_raw_materials_iron` consumes one raw iron and 10 mB Sal Ammoniac and yields three Iron Sulfur. The amount varies by recipe and material form. Feed the Incubator’s separate Salt, Sulfur and Mercury vessels on its sides, and supply heat to the central block. `incubation/ingots_iron_from_alchemical_sulfur_iron` uses one of each and returns one Iron Ingot. Three incubation cycles turn the earlier three Sulfur into three ingots. Count the salt and mercury costs as part of the process. The normal heat, tank and output checks explain when an apparatus pauses. |
| Mercury Flux and linked heating | A Mercury Catalyst consumes a shard and converts its budget to 800 Mercury Flux at up to 20 per tick while storage can accept it. Distribution is a distinct native action. Redstone disables the output while conversion can continue. Bind a Caloric Flux Emitter to a compatible nearby device before placing it beside a native Flux source. Maximum linking distance is eight blocks. The emitter pays 100 flux for 120 ticks of heat on the target. Inspect the link and the target’s active recipe. Keep the Caloric heat receiver and the Sulfuric apparatus distinct. |
| Basic reformation | Bind one target pedestal, one result pedestal and each required source pedestal to the Sulfuric Flux Emitter. Bind while the emitter is held. Place it close enough to its linked pedestals and beside a Mercury Flux supply. The device can be clicked to inspect the assembled array. Source items are consumed one per required pedestal, including when several sources have the same material. The target sample remains. For the Lapis-to-Quartz route, use Lapis Sulfur as an eligible Common Gem source and Quartz Sulfur as the target. The installed `reformation/alchemical_sulfur_quartz_from_alchemical_sulfurs_gems_common` costs 100 flux and yields one Quartz Sulfur. Incubate it with its prescribed salt and mercury. |
| Fermentation and type changes | Load a Fermentation Vat with sulfur, a matching starter such as Sugar or a crop, and water. Crouch-use with an empty hand to seal it. The recipe can repeat in bulk while closed and the stage concludes when the vat reopens or the operator stops it. A representative Common Gems or Common Metals batch costs 250 mB of water and takes 200 ticks. Niter items retain the legacy registry prefix `alchemical_sulfur_`. Reformation can move between types of the same tier if the target sample and source pedestals match. The exact Common Gem Niter → Common Metal Niter recipe yields two. Common Metal Niter → Iron Sulfur requires an Iron Sulfur target sample. Use the native recipes for input ratios in other directions. |
| Digestion and changing tiers | The Digestion Vat also works sealed. Purify a Gold Ingot with one Alchemical Salt and 1,000 mB water to obtain 20 Purified Gold, which is a separate catalyst. The named Common → Rare Metals Niter recipe consumes four Common Niter, one Purified Gold and **15 mB** Sal Ammoniac, and takes 1,000 ticks. A reverse recipe has its own costs and output. The Guide describes using a bucket to fill the vat. Rare Metals Niter plus the target Gold Sulfur produces a new Gold Sulfur in the array for 150 flux. One Mineral Salt and one Mercury Shard then incubate it into a Gold Ingot. |
| Renewable and advanced supply | Charcoal can be liquefied into Coal Sulfur for a renewable starting substance. Use Fermentation, same-tier type conversion and Digestion with actual documented recipes to reach the intended grade. The `AlchemicalSulfurTier` classes are Abundant, Common, Rare, Precious. Other sulfur families include earth, plants, creatures, gems, metals and other minerals; the available recipes decide which transformations are valid. The endgame recipes include Diamond and Netherite incubation. The corresponding high-tier target samples and types still govern reformation. Retain a sample before converting the rest of the stock. |

## Native evidence and safe integration points

`CraftingBehaviour.tickServer` checks whether there is a matching recipe, work inputs, fuel or heat when required, and output space. `tryFinishProcessing` calls the overriding `craft(Recipe)` method. Its successful return is a single point after committed input and output, covering the accumulator, calcination, distillation, liquefaction, incubation, fermentation, digestion and the array. The Catalyst uses its own tick flow and exposes a separately identifiable positive store fill. The Caloric Emitter spends its flux before extending the target’s heat interval. Record native recipe IDs where the chapter teaches a specific conversion, while a general apparatus receipt is suitable for an introductory task.

For a divination milestone, use accepted native attunement and the server’s charged-use durability branch. The native search visual runs on the client and the previous indicator can be replayed. A charged survey is a personally attributable action, even when the search comes up empty. Actual ore gathering can separately demonstrate the found material. For apparatus effects, associate world placement with an authenticated survival player. For returning players, retain existing recipe mechanics and read genuine native equipment or crafting milestones before assigning the new skill. Never infer a personal owner from physical proximity to an automated array.

## Journal design

Use the Theurgy Adapt line `auram:theurgy`, colored amber (`#ECA869`), with
the registered Hermetica icon. The opening node uses the tagged book itself.
The Journal exposes only quests whose prerequisites are complete. Use blank
space between nine regions so the equipment branches remain readable when
beside the two high-tier workflows. Paid transformations can follow independent routes when their native inputs and apparatus are already available.

- Hermetica opens the chapter. The west and north arcs cover
  the retunable rods and crystals.
- Sal Ammoniac and Brazier heat feed the three material principles. The two
  Mineral Salt routes are independent. Shards can go to the Incubator or the
  Catalyst. Quartz, gold, diamond and Netherite rejoin the Incubator at their
  output stages.
- Mercury Flux splits between long-run heat and the Reformation Array. A
  quartz sample teaches Source, Target and Result before higher tiers.
- Fermentation starts with metals and gems and expands to mob and renewable
  mineral examples. Digestion raises or lowers grade. The renewable charcoal
  route meets the metal route after a genuine two-source conversion.
- Precious Metals and Precious Gems have separate capstones. Each requires
  its own successful high-tier conversion and Incubator output.

Hold the exact guide in either hand, including the active Akashic form.
An owned rod attunement, charged scan, Cauldron placement or successful
apparatus run can also enroll. Craft statistics for the Glass or Iron Rod
or the Cauldron, or the matching native possession advancements, allow
historic entry. Bare books, inactive tome contents, ambient quartz and
incidental raw crystals do not qualify. Gear tasks accept carried pieces or
past crafting stats. Award actual transformations from committed recipes and
durable personal receipts. Past paid batches that left no native history
can be demonstrated again.

Paid progress goes to the survival player who placed the active apparatus when
they are online in the same dimension. The placement owner saves in the block
entity. Keep these effects out of another player's machine and native
simulations. The Journal shares its completion via FTB Teams and pays Adapt
rewards to each player through the existing personal receipt path.

| Milestone / object ID | Requires | Region | Personal signal | XP / Knowledge / Power | Manual item / roll | Installed source |
| --- | --- | --- | --- | --- | --- | --- |
| 1. Hold the Hermetica / `7B09000000000100` | Discovery | Hermetica | `discovery` | 24 / 1 / — | 8 × `minecraft:sand` | crafting/shapeless/the_hermetica |
| 2. Shape the Glass Rod / `7B09000000000200` | 1 | Divination | `gear/divination_rod_t1` | 36 / 1 / — | 8 × `minecraft:stick` | crafting/shaped/divination_rod_t1 |
| 3. Set a Sample / `7B09000000000300` | 2 | Divination | `rod/attune` | 42 / 2 / — | 8 × `minecraft:torch` | Divination Rods · DivinationRodItem.useOn |
| 4. Dowsing by Distance / `7B09000000000400` | 3 | Divination | `rod/scan` | 48 / 2 / — | 8 × `minecraft:glass` + Common | Divination Rods · DivinationRodItem.finishUsingItem |
| 5. Listen for Amethyst / `7B09000000000500` | 4 | Divination | `rod/amethyst` | 45 / 1 / — | 12 × `minecraft:torch` | crafting/shaped/amethyst_divination_rod |
| 6. Better Conductors / `7B09000000000600` | 4 | Divination | `gear/divination_rod_t2` | 51 / 2 / — | 9 × `minecraft:iron_nugget` | crafting/shaped/divination_rod_t2 |
| 7. Beyond the Iron Rod / `7B09000000000700` | 6 | Divination | `gear/divination_rod_t3` | 54 / 2 / — | 12 × `minecraft:glass` | crafting/shaped/divination_rod_t3 |
| 8. A Surveyor's Reserve / `7B09000000000800` | 7 | Divination | `rod/netherite` | 72 / 3 / — | 2 × `theurgy:mercury_crystal` | crafting/shaped/divination_rod_t4 |
| 9. A Solvent in the Rock / `7B09000000000900` | 1 | Sal Ammoniac | `mine/sal_ammoniac` | 42 / 1 / — | 8 × `minecraft:glass` | worldgen/placed_feature/sal_ammoniac_ore |
| 10. Build a Two-Tier Tank / `7B09000000000A00` | 1 | Sal Ammoniac | `gear/sal_ammoniac_accumulator`, `gear/sal_ammoniac_tank` | 39 / 1 / — | 2 × `minecraft:bucket` | crafting/shaped/sal_ammoniac_accumulator · sal_ammoniac_tank |
| 11. Condense the Solvent / `7B09000000000B00` | 10 | Sal Ammoniac | `batch/accumulation/sal_ammoniac_from_water` | 48 / 2 / — | 8 × `minecraft:glass` | accumulation/sal_ammoniac_from_water |
| 12. Seed the Accumulator / `7B09000000000C00` | 11 | Sal Ammoniac | `batch/accumulation/sal_ammoniac_from_water_and_sal_ammoniac_crystal` | 54 / 2 / — | 3 × `theurgy:sal_ammoniac_crystal` + Common | accumulation/sal_ammoniac_from_water_and_sal_ammoniac_crystal |
| 13. Water on the Shelf / `7B09000000000D00` | 11 | Sal Ammoniac | `gear/crystallized_water` | 42 / 1 / — | 2 × `minecraft:bucket` | crafting/shapeless/crystallized_water_from_water_bucket · water_bucket_from_crystallized_water |
| 14. Carry a Pocket of Lava / `7B09000000000E00` | 13 | Sal Ammoniac | `gear/crystallized_lava` | 48 / 1 / — | 2 × `minecraft:bucket` | crafting/shapeless/crystallized_lava_from_lava_bucket · lava_bucket_from_crystallized_lava |
| 15. Light the Brazier / `7B09000000000F00` | 1 | Three Principles | `heat/brazier` | 39 / 1 / — | 8 × `minecraft:charcoal` | crafting/shaped/pyromantic_brazier · PyromanticBrazierBlockEntity.tickServer |
| 16. Salt from Stone / `7B09000000001000` | 15 | Three Principles | `batch/calcination/strata_from_cobblestone` | 45 / 2 / — | 24 × `minecraft:cobblestone` | calcination/strata_from_cobblestone |
| 17. Refine the White Salt / `7B09000000001100` | 16 | Three Principles | `batch/calcination/mineral_from_strata_salt` | 48 / 2 / — | 10 × `theurgy:alchemical_salt_strata` | calcination/mineral_from_strata_salt |
| 18. A Shortcut through Charcoal / `7B09000000001200` | 15 | Three Principles | `batch/calcination/mineral_from_other_minerals` | 48 / 2 / — | 8 × `minecraft:charcoal` + Common | calcination/mineral_from_other_minerals |
| 19. Distill a Mercury Shard / `7B09000000001300` | 15 | Three Principles | `batch/distillation/cobblestone` | 48 / 2 / — | 24 × `minecraft:cobblestone` + Common | distillation/cobblestone |
| 20. Pour the First Iron Sulfur / `7B09000000001400` | 11, 15 | Three Principles | `batch/liquefaction/alchemical_sulfur_iron_from_raw_materials_iron` | 60 / 2 / — | 2 × `theurgy:sal_ammoniac_crystal` | liquefaction/alchemical_sulfur_iron_from_raw_materials_iron |
| 21. Seat the Three Vessels / `7B09000000001500` | 15 | Three Principles | `gear/incubator`, `gear/incubator_salt_vessel`, `gear/incubator_sulfur_vessel`, `gear/incubator_mercury_vessel` | 48 / 2 / — | 8 × `minecraft:charcoal` | crafting/shaped/incubator · three vessel recipes |
| 22. Rebuild an Iron Ingot / `7B09000000001600` | 20, 21 | Three Principles | `batch/incubation/ingots_iron_from_alchemical_sulfur_iron` | 69 / 3 / — | 4 × `theurgy:alchemical_salt_mineral` + Common | incubation/ingots_iron_from_alchemical_sulfur_iron |
| 23. Tune from a Sulfur / `7B09000000001700` | 4 | Divination | `rod/sulfur` | 54 / 2 / — | 8 × `minecraft:glass` | crafting/shaped/sulfur_attuned_divination_rod_common |
| 24. Burn Mercury into Flux / `7B09000000001800` | 19 | Mercury Flux | `energy/catalyst` | 54 / 2 / — | 6 × `theurgy:mercury_shard` | crafting/shaped/mercury_catalyst · MercuryCatalystBlockEntity.tickServer |
| 25. Light from a Connection / `7B09000000001900` | 24 | Mercury Flux | `heat/caloric` | 60 / 3 / — | 6 × `theurgy:mercury_shard` + Rare | Caloric Flux Emitter · CaloricFluxEmitterBlockEntity.tickServer |
| 26. Lay Out an Array / `7B09000000001A00` | 24 | Reformation | `gear/sulfuric_flux_emitter`, `gear/reformation_target_pedestal`, `gear/reformation_source_pedestal`, `gear/reformation_result_pedestal` | 54 / 2 / — | 1 × `theurgy:reformation_source_pedestal` | Sulfuric Flux Emitter · Reformation Array |
| 27. Extract a Pair of Gem Samples / `7B09000000001B00` | 20 | Reformation | `batch/liquefaction/alchemical_sulfur_lapis_from_gems_lapis`, `batch/liquefaction/alchemical_sulfur_quartz_from_gems_quartz` | 54 / 2 / — | 4 × `minecraft:lapis_lazuli` | liquefaction/alchemical_sulfur_lapis_from_gems_lapis · alchemical_sulfur_quartz_from_gems_quartz |
| 28. Direct One Gem into Another / `7B09000000001C00` | 26 | Reformation | `batch/reformation/alchemical_sulfur_quartz_from_alchemical_sulfurs_gems_common` | 72 / 3 / — | 8 × `theurgy:mercury_shard` + Rare | reformation/alchemical_sulfur_quartz_from_alchemical_sulfurs_gems_common |
| 29. Quartz out of the Incubator / `7B09000000001D00` | 28 | Reformation | `batch/incubation/gems_quartz_from_alchemical_sulfur_quartz` | 60 / 2 / — | 6 × `theurgy:alchemical_salt_mineral` | incubation/gems_quartz_from_alchemical_sulfur_quartz |
| 30. Seal the Ferment / `7B09000000001E00` | 20 | Living Spagyrics | `gear/fermentation_vat` | 45 / 2 / — | 8 × `minecraft:sugar` | crafting/shaped/fermentation_vat |
| 31. Common Metal Niter / `7B09000000001F00` | 30 | Living Spagyrics | `niter/metals_common` | 57 / 2 / — | 8 × `minecraft:sugar` | fermentation/alchemical_sulfur_metals_common_using_sugars |
| 32. Common Gem Niter / `7B09000000002000` | 30 | Living Spagyrics | `niter/gems_common` | 57 / 2 / — | 8 × `minecraft:sugar` | fermentation/alchemical_sulfur_gems_common_using_sugars |
| 33. Trade Families, Keep the Grade / `7B09000000002100` | 31, 32 | Living Spagyrics | `batch/reformation/alchemical_sulfur_metals_common_from_alchemical_sulfur_gems_common` | 75 / 3 / — | 8 × `theurgy:mercury_shard` + Rare | reformation/alchemical_sulfur_metals_common_from_alchemical_sulfur_gems_common |
| 34. Turn Niter Back into Iron / `7B09000000002200` | 33 | Living Spagyrics | `batch/reformation/alchemical_sulfur_iron_from_alchemical_sulfur_metals_common` | 66 / 3 / — | 6 × `theurgy:alchemical_salt_mineral` | reformation/alchemical_sulfur_iron_from_alchemical_sulfur_metals_common |
| 35. Bone in the Alchemist's Jar / `7B09000000002300` | 30 | Living Spagyrics | `batch/liquefaction/alchemical_sulfur_bone_from_bone` | 45 / 1 / — | 6 × `minecraft:sugar` | liquefaction/alchemical_sulfur_bone_from_bone |
| 36. Use a Mob Starter / `7B09000000002400` | 35 | Living Spagyrics | `niter/mobs_abundant` | 48 / 2 / — | 6 × `minecraft:bone` | fermentation/alchemical_sulfur_mobs_abundant_using_sugars |
| 37. Recover the Bone Sample / `7B09000000002500` | 36 | Living Spagyrics | `batch/reformation/alchemical_sulfur_bone_from_alchemical_sulfur_mobs_abundant` | 54 / 2 / — | 4 × `theurgy:mercury_shard` | reformation/alchemical_sulfur_bone_from_alchemical_sulfur_mobs_abundant |
| 38. Build the Digestion Vat / `7B09000000002600` | 31 | Digestion | `gear/digestion_vat` | 51 / 2 / — | 2 × `minecraft:bucket` | crafting/shaped/digestion_vat · Digestion Vat |
| 39. Prepare Purified Gold / `7B09000000002700` | 38 | Digestion | `batch/digestion/purified_gold` | 63 / 3 / — | 4 × `theurgy:alchemical_salt_mineral` | digestion/purified_gold |
| 40. Raise Common Metal to Rare / `7B09000000002800` | 39 | Digestion | `batch/digestion/alchemical_sulfur_metals_rare_from_common` | 78 / 3 / — | 4 × `theurgy:purified_gold` + Rare | digestion/alchemical_sulfur_metals_rare_from_common |
| 41. Bring a Tier Back Down / `7B09000000002900` | 40 | Digestion | `batch/digestion/alchemical_sulfur_metals_common_from_rare` | 57 / 2 / — | 3 × `theurgy:sal_ammoniac_crystal` | digestion/alchemical_sulfur_metals_common_from_rare |
| 42. Make a New Gold Sulfur / `7B09000000002A00` | 40 | Digestion | `batch/reformation/alchemical_sulfur_gold_from_alchemical_sulfur_metals_rare` | 75 / 3 / — | 8 × `theurgy:mercury_shard` | reformation/alchemical_sulfur_gold_from_alchemical_sulfur_metals_rare |
| 43. Return Gold to the World / `7B09000000002B00` | 42 | Digestion | `batch/incubation/ingots_gold_from_alchemical_sulfur_gold` | 84 / 3 / — | 6 × `theurgy:purified_gold` + Rare | incubation/ingots_gold_from_alchemical_sulfur_gold |
| 44. Start from Renewable Charcoal / `7B09000000002C00` | 20 | Living Spagyrics | `batch/liquefaction/alchemical_sulfur_coal_from_charcoal` | 45 / 2 / — | 12 × `minecraft:charcoal` | liquefaction/alchemical_sulfur_coal_from_charcoal |
| 45. An Abundant Supply of Niter / `7B09000000002D00` | 44 | Living Spagyrics | `niter/other_minerals_abundant` | 51 / 2 / — | 12 × `minecraft:sugar` | fermentation/alchemical_sulfur_other_minerals_abundant_using_sugars |
| 46. Turn Renewable Stock into Metal / `7B09000000002E00` | 45, 39 | Digestion | `batch/digestion/alchemical_sulfur_other_minerals_common_from_abundant`, `batch/reformation/alchemical_sulfur_metals_common_from_alchemical_sulfur_other_minerals_common` | 90 / 3 / — | 12 × `theurgy:alchemical_salt_mineral` + Rare | digestion/alchemical_sulfur_other_minerals_common_from_abundant · reformation/alchemical_sulfur_metals_common_from_alchemical_sulfur_other_minerals_common |
| 47. A Precious Metals Charge / `7B09000000002F00` | 40 | Precious Matter | `batch/digestion/alchemical_sulfur_metals_precious_from_rare` | 90 / 4 / — | 6 × `theurgy:purified_gold` | digestion/alchemical_sulfur_metals_precious_from_rare |
| 48. An Anchor for Netherite / `7B09000000003000` | 47 | Precious Matter | `batch/reformation/alchemical_sulfur_netherite_from_alchemical_sulfur_metals_precious` | 108 / 4 / — | 12 × `theurgy:mercury_shard` | reformation/alchemical_sulfur_netherite_from_alchemical_sulfur_metals_precious |
| 49. The Netherite Principle / `7B09000000003100` | 48 | Precious Matter | `batch/incubation/ingots_netherite_from_alchemical_sulfur_netherite` | 144 / 5 / 1 | 12 × `theurgy:purified_gold` + Epic | incubation/ingots_netherite_from_alchemical_sulfur_netherite |
| 50. From Rare Metal to Rare Gem / `7B09000000003200` | 40 | Precious Matter | `batch/reformation/alchemical_sulfur_gems_rare_from_alchemical_sulfur_metals_rare` | 78 / 3 / — | 8 × `theurgy:mercury_shard` | reformation/alchemical_sulfur_gems_rare_from_alchemical_sulfur_metals_rare |
| 51. A Precious Gem Charge / `7B09000000003300` | 50 | Precious Matter | `batch/digestion/alchemical_sulfur_gems_precious_from_rare` | 90 / 4 / — | 6 × `theurgy:purified_gold` | digestion/alchemical_sulfur_gems_precious_from_rare |
| 52. Keep a Diamond Template / `7B09000000003400` | 51 | Precious Matter | `batch/reformation/alchemical_sulfur_diamond_from_alchemical_sulfur_gems_precious` | 108 / 4 / — | 12 × `theurgy:mercury_shard` | reformation/alchemical_sulfur_diamond_from_alchemical_sulfur_gems_precious |
| 53. The Diamond Principle / `7B09000000003500` | 52 | Precious Matter | `batch/incubation/gems_diamond_from_alchemical_sulfur_diamond` | 132 / 5 / 1 | 8 × `theurgy:mercury_crystal` + Epic | incubation/gems_diamond_from_alchemical_sulfur_diamond |
The chapter budgets **3,249 skill XP**, **123 Knowledge**
and **2 permanent Power**. The native batch costs and
retained target samples remain the player's progression gates. The Diamond
and Netherite capstones each offer one Power, a fixed supply of useful
reagents and one Epic draw. Adapt progression uses quiet automatic
collection. The guaranteed item and all 13 draws stay manual.

## Reward table design

The chapter and reward tables are under [chapters/theurgy.snbt](../../minecraft/config/ftbquests/quests/chapters/theurgy.snbt)
and [the Common](../../minecraft/config/ftbquests/quests/reward_tables/theurgy_common.snbt),
[Rare](../../minecraft/config/ftbquests/quests/reward_tables/theurgy_rare.snbt)
and [Epic](../../minecraft/config/ftbquests/quests/reward_tables/theurgy_epic.snbt)
tables. The 25 tips are under [Auram's Theurgy tips](../../minecraft/kubejs/assets/auram/tips/theurgy).

**Theurgy Common Stock** (`7B09F00000000100`) draws at milestones 4, 12, 18, 19, 22.

| Item per draw | Weight | Available by the first draw |
| --- | --- | --- |
| 8 × `minecraft:glass` | 24 | Pre-survey Overworld supplies or naturally obtainable Sal Ammoniac. |
| 8 × `minecraft:charcoal` | 22 | Pre-survey Overworld supplies or naturally obtainable Sal Ammoniac. |
| 24 × `minecraft:cobblestone` | 20 | Pre-survey Overworld supplies or naturally obtainable Sal Ammoniac. |
| 8 × `minecraft:sugar` | 16 | Pre-survey Overworld supplies or naturally obtainable Sal Ammoniac. |
| 1 × `minecraft:bucket` | 12 | Pre-survey Overworld supplies or naturally obtainable Sal Ammoniac. |
| 1 × `theurgy:sal_ammoniac_crystal` | 6 | Pre-survey Overworld supplies or naturally obtainable Sal Ammoniac. |

**Theurgy Rare Stock** (`7B09F00000000200`) draws at milestones 25, 28, 33, 40, 43, 46.

| Item per draw | Weight | Available by the first draw |
| --- | --- | --- |
| 8 × `theurgy:mercury_shard` | 24 | Early stock or an interchangeable form of the shard already used in Mercury Flux. |
| 4 × `theurgy:sal_ammoniac_crystal` | 21 | Early stock or an interchangeable form of the shard already used in Mercury Flux. |
| 6 × `theurgy:alchemical_salt_mineral` | 20 | Early stock or an interchangeable form of the shard already used in Mercury Flux. |
| 2 × `theurgy:mercury_crystal` | 15 | Early stock or an interchangeable form of the shard already used in Mercury Flux. |
| 12 × `minecraft:copper_ingot` | 12 | Early stock or an interchangeable form of the shard already used in Mercury Flux. |
| 6 × `minecraft:iron_ingot` | 8 | Early stock or an interchangeable form of the shard already used in Mercury Flux. |

**Theurgy Epic Stock** (`7B09F00000000300`) draws at milestones 49, 53.

| Item per draw | Weight | Available by the first draw |
| --- | --- | --- |
| 16 × `theurgy:purified_gold` | 24 | Reusable equipment and inputs or gems the player already handled on the capstone route. |
| 12 × `theurgy:mercury_crystal` | 22 | Reusable equipment and inputs or gems the player already handled on the capstone route. |
| 24 × `theurgy:alchemical_salt_mineral` | 20 | Reusable equipment and inputs or gems the player already handled on the capstone route. |
| 16 × `theurgy:sal_ammoniac_crystal` | 14 | Reusable equipment and inputs or gems the player already handled on the capstone route. |
| 2 × `minecraft:diamond` | 12 | Reusable equipment and inputs or gems the player already handled on the capstone route. |
| 1 × `theurgy:mercury_catalyst` | 8 | Reusable equipment and inputs or gems the player already handled on the capstone route. |

## Theurgy adaptations

Tap **Adapt action** (`;` by default) to use the selected power. Hold Alt
and tap to cycle, or Ctrl and tap to hide or show hints. On Mac, use
Option and Command. Crouch and tap for the alternate action, not to cycle.

Earn each unlock yourself. The Journal can stay closed. Ranks cost 3, 3
and 4 Knowledge before modifiers. Each adaptation takes one Power slot,
regardless of rank. These powers add no cooldown. Save keys stay under
`auram:theurgy/`. Use the apparatus you placed. Stock rod wear, processing
times and recipe costs still apply. Theurgy’s Mercury Flux is fuel, not
Thaumcraft pollution.

| Power and save key | Personal unlock | I | II adds | III adds |
| --- | --- | --- | --- | --- |
| Assay Map `steady_dowsing` | Finish a charged Divination Rod survey. | Survey with a filled map in your offhand. A red pin marks the nearest match and the map lists the count within 12 blocks on the map. | Survey the same material again. Blue marks estimate the vein between finds. | Tap with the rod and map to mark the shortest clear vertical shaft to a surveyed site below you. Check the ground before digging. |
| Fire Carrier `banked_embers` | Burn fuel in a Pyromantic Brazier. | Hold one coal. Tap a burning Brazier to lift its remaining burn time. Tap an unlit one to return it. | Tap a heat receiver such as an Incubator to spend the stored heat there. | Crouch and tap to split the same heat across up to eight nearby apparatuses. |
| Field Separation `solvent_steward` | Liquefy a material in a Cauldron. | Tap the Cauldron with one offhand glass bottle to pack up to 250 mB. Away from the Cauldron, hold raw ore and tap to separate it. One raw iron costs 10 mB and makes three iron sulfur jars. | Keep the charge in your offhand to bottle sulfur as you pick up ore. Each type keeps its source. | Put storage above the Cauldron lid. Crouch and tap the Cauldron with the bottle to link or unlink it. If the receiver is full, unloaded or in another dimension, you keep the output. |
| Mother Culture `measured_vats` | Ferment or digest a batch. | Tap the open Vat to repeat its last recipe. Empty the input slots, fill the tank and carry the ingredients. | Tap without opening the sealed Vat. | Crouch and tap to pass output into an adjacent Digestion Vat. |
| Prospector’s Bargain `flux_economy` | Reform sulfur in a Reformation Array. | Tap the Sulfuric Flux Emitter to see affordable swaps for its current pedestals. | Tap to reserve the Array for 5 minutes. Aim a Divination Rod at ore. Tap for a quote and again within 10 seconds to pay. Crouch and tap the Emitter to release it. | Crouch and tap twice for a seam, up to 64 matching blocks joined face to face. The first tap shows the total. The Array pays sulfur and Mercury Flux per swap. You keep the ore and target sample. |
| Sample Cabinet `patient_recombination` | Finish an Incubator batch. | Leave your offhand empty and tap the Incubator to keep one output sample. | Tap with the sample in your offhand to load the three empty vessels from your inventory. | Tap with a Book and Quill listing up to 16 output IDs, one per line, such as `minecraft:iron_ingot`. Stay within 12 blocks with supplies and heat. It grows items missing from your inventory. Tap again with the book to cancel. |

## Gameplay XP design

Durable discovery and the first paid sample reward personal gameplay XP.
Repetition budgets below are raw XP per five minutes. Grade-dependent
examples stay bounded to authored transitions or fixed grade families.

| Activity | Successful action | First / repeat (cap) |
| --- | --- | --- |
| Hermetica and equipment | Hold the exact book, craft it, craft an eligible rod or apparatus, or demonstrate historical equipment ownership | 8–10 on each distinct source |
| Fieldwork | Break harvestable Sal Ammoniac Ore, complete attunement, or use a charged rod | 8–9 by action or rod family / 1 (18–24) |
| Thermal apparatus | Consume valid Brazier fuel or spend Flux to extend a real linked receiver's heat | 9–12 by apparatus / 1 (18) |
| Solvent and principles | Successful accumulator, calcination, distillation, Cauldron and Incubator completion | 10–14 per apparatus, 6 more per authored transition / 1 (25) |
| Flux conversion | First genuine Catalyst buffer fill from a paid shard, then repeated conversion with a bounded interval | 12 / 1 (20) |
| Sealed vats and array | Native Fermentation, Digestion and paid Reformation output | 12–16 per apparatus, 6 more per authored transition / 1 (25) |

The book gives XP without requiring the Journal. Test distinct XP evidence
from normal play, one-time Journal rewards, and returning-player discovery.
Equipment and fluids stay in their stock inventories. Inspect an exact
runtime receipt for each native apparatus and verify that invalid or
simulated actions give no receipt or XP.

## Adaptation checks

The isolated Forge server checked charged rod wear and map pins, a
1,600-tick heat transfer and split, the 10 mB raw iron recipe, open and
sealed Vat refills, and transfer into a Digestion Vat. A one-block order
and a two-block seam spent 300 Mercury Flux and three source items in
total. The target stayed in place. Some completion proofs were staged.
Loading tips live in `minecraft/kubejs/assets/auram/tips/theurgy/`.

## Earlier Journal playtest

These observations cover the original AuramCore 1.0.207 Journal fixture,
not the revised powers or their new tips.

A fresh player stayed undiscovered until holding the exact Hermetica. The
active Akashic form, a prior Iron Rod craft, and actual survival placement
of a Cauldron enrolled eligible players independently. A different
Modonomicon book, raw crystal possession, and the inactive Tome did not
reveal it. The welcome paid 24 Journal XP once, alongside a separate
gameplay XP award. All 53 nodes resolved from their real operation
receipts or staged gear inventories. The fixture checked 108 automatic
Adapt entries with separate receipts for two teammates and 13 real draws
against all possible outcomes from the three manual tables. Both capstones,
all six ranks, claim receipts, and the Cauldron's owner survived restart.

The background client ran muted with its narrator and onboarding prompt
disabled. The welcome showed the first available branches to a fresh
player. The advanced view used a staged complete fixture. After removing
unnecessary dependencies, the fit-to-view graph had continuous links
and the playing view kept quest labels, native task icons, skill icons
and colored descriptions readable. The exact transformed book opened
in Modonomicon. The Tips API loaded all 25 authored entries alongside
81 base entries.

- [Fresh welcome](/private/tmp/auram-theurgy-qa/client-release207/screenshots/theurgy-welcome.png)
- [Journal overview](/private/tmp/auram-theurgy-qa/client-release207/screenshots/theurgy-overview.png)
- [Digestion cluster at playing zoom](/private/tmp/auram-theurgy-qa/client-release207/screenshots/theurgy-digestion-cluster.png)
- [Digestion quest and skill icons](/private/tmp/auram-theurgy-qa/client-release207/screenshots/theurgy-detail.png)
- [Native Hermetica](/private/tmp/auram-theurgy-qa/client-release207/screenshots/theurgy-native-field-guide.png)
