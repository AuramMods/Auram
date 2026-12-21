# Botania in Auram

Botania 1.20.1-450 on Forge 47.4.10. The Journal chapter is **Botania**. Its
Adapt line is **Elven** (`auram:elven`), with the Lexica Botania icon and foliage
green `#549C5C`.

## Discovery and ownership

Collect a Botania Mystical Flower, Shimmering Mushroom or another flower
in its discovery tags, or carry the Lexica Botania. Selecting the Lexica in
Auram's Book of Holding changes the active item into a Lexica. A closed book
and the other books inside it do not award Elven. Astral Sorcery retains its
own Tome selection trigger. Ordinary vanilla flowers and mushrooms do not
discover Botania.

The server records discovery on the player and registers Elven once their
Adapt profile is ready. Login and a short inventory reconciliation cover
existing items, tome selection and selected native achievements such as
Lexica use, a portal achievement or a Gaia victory. The starter Healing
Flask and recipe-book unlocks leave Botania hidden. Discovery and
craft flags persist through death and relogging. A deliberate administrative
unassignment stays withdrawn.

The FTB welcome becomes visible after discovery, and the next quests appear
as dependencies complete. Inventory tasks leave items in place. Native
advancements and the two native craft signals qualify the player who
performed the work. FTB shares completions across teammates. Each player
discovers Elven independently before claiming its Elven XP or Knowledge. Reward
claiming is manual.

## Pack recipe differences

- Golden Oak Logs or Wood from the Aether produce Livingwood Logs or Wood.
  Mossy Holystone produces Livingrock. Each has a ten-tick Pure Daisy recipe
  in Auram. Start with the Diluted Mana Pool built from Livingrock slabs.
  Build the full pool on an Extended Crafting table with Cold Aercloud and
  Ambrosium Shards. [Auram KubeJS recipes](../../minecraft/kubejs/server_scripts/botania.js)
  and [Auram CraftTweaker recipes](../../minecraft/scripts/botania.zs)
- Mana infuses **Thermal Steel** into Manasteel for 10,000 mana. The same
  script adds budding amethyst, budding Tinkers' slime blocks and Mana Cell
  Housing. It also includes a uranium infusion using Fiery Block. The Lexica
  diagrams remain useful for machines and multiblocks. Check JEI for pack
  inputs. [Auram KubeJS recipes](../../minecraft/kubejs/server_scripts/botania.js)
- Use Aether Redux Veridium to glimmer Livingwood. Use the powered combination
  recipe to glimmer Dreamwood with Pixie Dust, Electrotine Dust and Signalum Dust.
  The Elven and Gaia Spreaders use pack table patterns. The native Terrasteel
  Plate still works, alongside an Extended Crafting combination recipe.
  The Blacker Lotus also has a combination recipe. [Auram CraftTweaker recipes](../../minecraft/scripts/botania.zs)
- Enchanting and relics are enabled. The apothecary, surface garden and pool
  sequence assumes Auram's normal worlds. Garden of Glass instructions remain
  in the Lexica for its separate world preset. [Installed Botania config](../../minecraft/config/botania-common.toml)

## Journal routes

```mermaid
flowchart TD
    Encounter["Botania plant or Lexica"] --> First["Petal Apothecary and Pure Daisy"]
    Encounter --> Field["Lexica and Flower Pouch"]
    First --> Aether["Aether inputs → Livingwood and Livingrock"]
    First --> Crystals["Amethyst and slime crystal nurseries"]
    Aether --> Mana["Endoflame → Spreader → Diluted Pool"]
    Mana --> Infusion["Manasteel, Mana Pearl and Mana Diamond"]
    Mana --> Timing["Lenses and timed fuel"]
    Timing --> Garden["Automated planting, collection and ore output"]
    Infusion --> Pool["Full Pool"]
    Infusion --> Runes["Runic Altar → four elements and Mana"]
    Pool --> Transport["Sparks and catalyst pools"]
    Runes --> Seasons["Seasonal Runes"]
    Runes --> Workshop["Brewery and Mana Enchanter"]
    Runes --> Terra["500,000 mana → Terrasteel"]
    Pool --> Terra
    Terra --> Portal["Portal to Alfheim"]
    Portal --> Trade["Elven Lexica and four staple trades"]
    Seasons --> Sins["Seven sin runes"]
    Trade --> Sins
    Portal --> Ender["Bottle Ender Air"]
    Trade --> Corporea["Corporea Index, automation and 65,536-item request"]
    Ender --> Corporea
    Trade --> Industry["Elven Spreader, Luminizers and mana integration"]
    Trade --> Gaia["Gaia I → Gaia II"]
    Gaia --> Rewards["Dice, flight, Gaia Spreader and the unarmored ritual"]
```

Early mana supplies the first infusions. The workshop splits into fuel and
automation experiments, larger mana storage, rune crafting and devices. The
Terrasteel route opens Alfheim, where the Elven Lexica exposes the second
half of Botania. The Corporea challenge and Gaia rituals are independent
capstones. Pack integration projects have their own branches so they never
block the native portal or ritual route.

| Area | Journal coverage | Installed Lexica or native evidence |
| --- | --- | --- |
| Fieldwork | Flower pouch, apothecary, Pure Daisy, growing petals, pack crystal propagation | `basics/flowers`, `flower_bag`, `apothecary`, `pure_daisy` |
| Mana | Endoflame, water and mixed diets, Diluted Pool, full pool, portable mana, spark augments, catalysts and burst lenses | `generating_flowers/intro`, `mana/pool`, `mana/sparks`, `mana/spark_upgrades`, `mana/lens` |
| Runes and metal | Elements, Mana, four seasons, seven sins, Terrasteel and its equipment | `basics/rune_altar`, `basics/terrasteel`, `tools/terra_sword`, `tools/terra_pick` |
| Devices and flowers | Planting, collecting, fuel routing, Orechid, Mana Enchanter, brews, timers and signal routing | `devices/hourglass`, `devices/brewery`, `devices/mana_enchanting`, `functional_flowers/intro`, `challenges/welcome` |
| Alfheim | Frame/pylon construction, successful opening, elven book, trade resources, rare flowers, Luminizers, Mana Mirror and RF/ME storage interfaces | `alfhomancy/intro`, `alfhomancy/elf_resources`, `mana/mana_mirror`, `mana/rf_generator`, `ender/luminizer_transport` |
| Corporea | Dirt-cheap request prototype, storage filtering and automation, then a large native challenge | `ender/corporea`, `corporea_index`, `corporea_funnel`, `corporea_interceptor`, `corporea_retainer`, `challenge/super_corporea_request` |
| Gaia | Both rituals, dice and relic binding, Tiara, Gaia Spreader, unarmored challenge | `alfhomancy/gaia_ritual`, `gaia_ritual_hardmode`, `relics`, `relic_info`, `ender/flight_tiara` |

Seasonal, decorative and challenge variants remain in the Lexica. The Journal
groups alternative generators and functional flowers by system, and uses
specific projects to teach their interfaces. Mechanics and criteria come
from the installed Botania jar and its matching [450 source release](https://github.com/VazkiiMods/Botania/tree/release-1.20.1-450).

## Elven adaptations

Earn the unlock yourself. Ranks I, II and III cost 3, 3 and 4 Knowledge
before modifiers. One power uses one Power slot, even at rank III.
Each rank keeps the earlier effects. Use Alt+Adapt to choose an action
and Ctrl+Adapt to mute prompts. Sneak+Adapt can change the action.

Returning players can open Skills, select a power marked **Review** and
choose **Keep rank** or **Full refund**. The effect waits for your choice.
The refund uses the recorded payment, not the price of a new purchase.

| Power and saved ID | Personal unlock | Control | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| Garden Choir `auram:elven/petal_keeper` | Finish your own Apothecary craft. | Aim at a working flower and press Adapt. Sneak to toggle turns for nearby flowers of its kind. | Ask a flower why it stopped working. | See which flowers compete for the same food or space. | Give them turns, so one flower cannot starve the rest. |
| Mana Steward `auram:elven/mana_steward` | Obtain a Runic Altar. | Adapt with a Wand of the Forest at a pool or spreader. At III select a bare spreader, sneak at a block to route above it, then select a pool or Flux lens. | Read a pool's exact mana and see which bursts reach it. | Trace wasted bursts to the block that stopped them. | Bend a stream around the blockage with the Wand of the Forest. |
| Rune Circle `auram:elven/runescribe` | Craft a rune. | Adapt with petals at a bare spreader, then at each pool. Spend one petal per pool. Sneak at the spreader to clear. | Draw a rune in petals to tell a spreader where to fire. | Switch destinations when the first pool fills. | Split one burst across a ring of pools according to need. |
| Petal Guard `auram:elven/living_armorer` | Obtain Terrasteel. | Block a hit with a shield in Botania armor. A wall costs 200 mana and lasts up to 5 seconds. At III, lower your shield to fire. | Spend armor mana to grow a thorn wall where you block. | Root attackers that strike it. | Release the thorns as a volley when you drop your guard. |
| Bifrost Runner `auram:elven/canopy_step` | Open the Alfheim portal. | Adapt with the Wand of the Forest to start or stop. Sprint to spend 50 mana per step. | Spend mana to run across a rainbow bridge in midair. | Bank into a turn or climb by looking up. | Leave the bridge behind for your companions to cross. |
| Mirror Garden `auram:elven/gaia_resolve` | Defeat Gaia. | Aim a mystical flower at the ground and press Adapt. Stay within 16 blocks for up to 20 seconds. At II, press again to step through. | Plant a decoy that draws the next volley of Gaia missiles. | Step through the flower to dodge the volley. | Bloom a ring of decoys that can also draw ordinary monsters. |

Mana Steward needs the altar itself. Finding a rune or an Elven Lexicon
can earn Botania's advancement, but won't unlock the power on a new save.
For Flux Siphon, aim at an unpowered Mana Prism with a lens beside exactly
one Recharge Pedestal. One burst buys one draw within 20 seconds, two chunks
from the pedestal toward the prism. The operator still needs a vessel and
3 vis in the wand. The gardener and the operator can be different players.

## Gameplay XP

| Action | Base Elven XP | Attribution and repeat limit |
| --- | --- | --- |
| Craft a Botania item in a crafting grid | 4 plus occupied ingredient slots | Crafter. Two or more occupied slots. Up to 120 XP per five-minute window. |
| Petal Apothecary | 12 | Player whose successful seed completes the recipe. Up to 240 XP per window. |
| Obtain a Runic Altar or Terrasteel Ingot | 12 | Once per item type per player. |
| Runic Altar | 16 plus 1 per 1,000 mana, capped at 36 | Player who finishes the recipe. Up to 240 XP per window. |
| Mana Pool infusion | 6 plus 1 per 2,000 mana, capped at 24 | Player attributed by Botania on completion. Up to 240 XP per window. |
| Terrestrial Agglomeration | 45 | Player attributed by Botania on completion. Up to 240 XP per window. |
| Open the funded Alfheim Portal | 45 | Opener, once per player. |
| Deliver a Corporea request | 2 plus the floor of log₂ of items delivered, capped at 12 | Request owner. Up to 36 XP per window across nonempty requests. |
| Defeat a Gaia Guardian | 75 normal / 120 harder | Each confirmed attacking participant still in the dimension. Up to 360 XP per window. |

These are raw Adapt gameplay amounts. Unattended work without native
player attribution has no payout. The Journal supplies the primary Adapt
Knowledge and a smaller personal XP bonus.

AuramCore 1.0.114 was verified on headless Forge with Botania 450.
The fixture completed a native Apothecary recipe and a native Air Rune,
and checked failed and unassigned Apothecary actions. The server loaded
all 46 quests and processed manual XP and Knowledge claims on a
representative quest.


## Journal milestones and payouts

Object IDs below are the full quest IDs. The chapter ID is `7A6A000000000000`.
Item evidence accepts shared equipment and ordinary inventory acquisition.
Native completion evidence and Adapt rewards are personal.

### Fieldwork and Wild Harvest

| Quest | Evidence | Journal prerequisites | Skill XP / Knowledge / Power | Other rewards |
| --- | --- | --- | ---: | --- |
| Field Notes in Green (`7A6A000000000100`) | `discovery` | — | 0 / 0 / 0 | `white_petal` ×2 |
| Open the Lexica (`7A6A000000000200`) | `advancement/main/lexicon_use` | Field Notes in Green | 5 / 0 / 0 | — |
| A Field of Colors (`7A6A000000000300`) | `item/flower_bag` | Field Notes in Green | 7 / 0 / 0 | `minecraft:bone_meal` ×6 |
| Seed the Stone Basin (`7A6A000000000400`) | `item/apothecary_default` | Field Notes in Green | 8 / 0 / 0 | — |
| Four Pale Petals (`7A6A000000000500`) | `apothecary_craft`, `item/pure_daisy` | Seed the Stone Basin | 16 / 1 / 0 | Common |
| Wood and Stone That Grow (`7A6A000000000600`) | `item/livingwood_log`, `item/livingrock` | Four Pale Petals | 20 / 1 / 0 | `minecraft:wheat_seeds` ×12 |
| Grow a Crystal Nursery (`7A6A000000000700`) | `item/tconstruct:earth_slime_crystal`, `item/minecraft:amethyst_shard` | Four Pale Petals | 6 / 0 / 0 | — |
| Teach the Forest a Direction (`7A6A000000000800`) | `item/twig_wand` | Wood and Stone That Grow | 10 / 0 / 0 | — |

### Mana Workshop

| Quest | Evidence | Journal prerequisites | Skill XP / Knowledge / Power | Other rewards |
| --- | --- | --- | ---: | --- |
| Catch the First Mana (`7A6A000000000900`) | `item/diluted_pool`, `item/mana_spreader`, `item/endoflame` | Wood and Stone That Grow | 22 / 2 / 0 | — |
| Metal and Gems in the Bowl (`7A6A000000000A00`) | `item/manasteel_ingot`, `item/mana_pearl`, `item/mana_diamond` | Catch the First Mana | 23 / 2 / 0 | — |
| Flowers With a Different Diet (`7A6A000000000B00`) | `item/hydroangeas`, `item/mana_detector` | Catch the First Mana | 10 / 0 / 0 | `minecraft:redstone` ×8 |
| Bring Mana With You (`7A6A000000000C00`) | `item/mana_tablet` | Metal and Gems in the Bowl | 13 / 1 / 0 | `mana_powder` ×2 |
| A Reservoir for Real Work (`7A6A000000000D00`) | `item/mana_pool` | Metal and Gems in the Bowl | 25 / 2 / 0 | — |
| A Spark Over the Water (`7A6A000000000E00`) | `advancement/main/spark_craft` | A Reservoir for Real Work | 16 / 1 / 0 | — |
| Shape a Mana Burst (`7A6A000000000F00`) | `item/lens_speed`, `item/redstone_spreader` | Catch the First Mana | 14 / 1 / 0 | — |

### Runes and Terrasteel

| Quest | Evidence | Journal prerequisites | Skill XP / Knowledge / Power | Other rewards |
| --- | --- | --- | ---: | --- |
| The Table That Listens (`7A6A000000001000`) | `advancement/main/runic_altar_pickup` | Metal and Gems in the Bowl | 22 / 1 / 0 | — |
| The Four Elements and Mana (`7A6A000000001100`) | `rune_craft`, `item/rune_water`, `item/rune_fire`, `item/rune_earth`, `item/rune_air`, `item/rune_mana` | The Table That Listens | 33 / 3 / 0 | Rare |
| A Rune for Every Season (`7A6A000000001200`) | `item/rune_spring`, `item/rune_summer`, `item/rune_autumn`, `item/rune_winter` | The Four Elements and Mana | 32 / 2 / 0 | `livingrock` ×10 |
| Seven Difficult Runes (`7A6A000000001300`) | `item/rune_lust`, `item/rune_gluttony`, `item/rune_greed`, `item/rune_sloth`, `item/rune_wrath`, `item/rune_envy`, `item/rune_pride` | A Rune for Every Season, Answers From Alfheim | 46 / 3 / 0 | Rare |
| Half a Pool of Green Steel (`7A6A000000001400`) | `advancement/main/terrasteel_pickup` | The Four Elements and Mana, A Reservoir for Real Work | 40 / 3 / 0 | `livingrock` ×8, Rare |
| Tools That Drink Mana (`7A6A000000001500`) | `advancement/main/terrasteel_weapon_craft` | Half a Pool of Green Steel | 26 / 2 / 0 | — |

### Flower Engineering

| Quest | Evidence | Journal prerequisites | Skill XP / Knowledge / Power | Other rewards |
| --- | --- | --- | ---: | --- |
| Keep the Fuel Moving (`7A6A000000001600`) | `item/hourglass`, `item/open_crate`, `item/hopperhock` | Shape a Mana Burst | 20 / 2 / 0 | — |
| The Garden Does the Work (`7A6A000000001700`) | `item/agricarnation`, `item/rannuncarpus` | Keep the Fuel Moving | 19 / 1 / 0 | — |
| A Flower That Finds Ore (`7A6A000000001800`) | `item/orechid` | Keep the Fuel Moving, The Four Elements and Mana | 25 / 1 / 0 | `minecraft:stone` ×32 |
| A Pool With a Catalyst (`7A6A000000001900`) | `item/alchemy_catalyst` | A Reservoir for Real Work | 18 / 1 / 0 | — |
| Bottle a Garden Remedy (`7A6A000000001A00`) | `item/brewery`, `item/brew_vial` | The Four Elements and Mana | 22 / 2 / 0 | `vial` ×3 |
| Keep the Enchanted Book (`7A6A000000001B00`) | `advancement/main/enchanter_make` | The Four Elements and Mana | 27 / 2 / 0 | — |
| A Burst Carries a Signal (`7A6A000000001C00`) | `item/animated_torch`, `item/crafty_crate` | Keep the Fuel Moving | 18 / 1 / 0 | — |
| Feed the Hungrier Flowers (`7A6A000000001D00`) | `item/gourmaryllis`, `item/munchdew` | Keep the Fuel Moving | 21 / 1 / 0 | — |

### Alfheim and Corporea

| Quest | Evidence | Journal prerequisites | Skill XP / Knowledge / Power | Other rewards |
| --- | --- | --- | ---: | --- |
| A Door to Trade (`7A6A000000001E00`) | `alfheim` | Half a Pool of Green Steel | 45 / 3 / 0 | — |
| Answers From Alfheim (`7A6A000000001F00`) | `advancement/main/elf_lexicon_pickup`, `item/elementium_ingot`, `item/dragonstone`, `item/pixie_dust`, `item/dreamwood_log` | A Door to Trade | 46 / 3 / 0 | Rare |
| Spreading Power After Alfheim (`7A6A000000002000`) | `item/elven_spreader` | Answers From Alfheim | 33 / 2 / 0 | — |
| Route Mana Into Tools (`7A6A000000002100`) | `item/mana_mirror`, `item/spark_upgrade_dominant` | A Door to Trade, Bring Mana With You | 25 / 1 / 0 | — |
| Let Storage Answer (`7A6A000000002200`) | `item/corporea_index`, `item/corporea_spark_master`, `item/corporea_spark` | Answers From Alfheim, Bottle the Air of the End | 32 / 2 / 0 | — |
| Make a Request Physical (`7A6A000000002300`) | `item/corporea_funnel`, `item/corporea_interceptor`, `item/red_string_container` | Let Storage Answer | 30 / 2 / 0 | — |
| A Thousand Stacks by Corporea (`7A6A000000002400`) | `advancement/challenge/super_corporea_request` | Let Storage Answer | 52 / 3 / 0 | Epic |
| A Flower With an Unusual Harvest (`7A6A000000002500`) | `item/loonium`, `item/spectranthemum` | Answers From Alfheim | 28 / 2 / 0 | — |
| Travel by Living Light (`7A6A000000002600`) | `advancement/main/luminizer_ride`, `item/travel_belt` | Answers From Alfheim | 23 / 1 / 0 | — |
| Export Mana to the Rest of Auram (`7A6A000000002700`) | `item/mana_fluxfield`, `item/appbot:mana_cell_housing` | Answers From Alfheim | 27 / 1 / 0 | — |
| Bottle the Air of the End (`7A6A000000002E00`) | `advancement/main/ender_air_make` | A Door to Trade | 18 / 1 / 0 | `minecraft:glass_bottle` ×6 |

### The Gaia Trials

| Quest | Evidence | Journal prerequisites | Skill XP / Knowledge / Power | Other rewards |
| --- | --- | --- | ---: | --- |
| A Garden Worth Defending (`7A6A000000002800`) | `advancement/main/gaia_guardian_kill` | Answers From Alfheim | 56 / 3 / 0 | — |
| Call the Guardian Back (`7A6A000000002900`) | `advancement/challenge/gaia_guardian_hardmode` | A Garden Worth Defending | 68 / 3 / 1 | Epic |
| A Roll of Your Own (`7A6A000000002A00`) | `item/dice` | Call the Guardian Back | 28 / 2 / 0 | `life_essence` ×3 |
| Wings With a Time Limit (`7A6A000000002B00`) | `item/flight_tiara`, `advancement/main/tiara_wings` | A Garden Worth Defending | 34 / 2 / 0 | — |
| Larger Bursts for a Larger Garden (`7A6A000000002C00`) | `item/gaia_spreader` | A Garden Worth Defending, Spreading Power After Alfheim | 40 / 2 / 0 | — |
| A Guardian Without Armor (`7A6A000000002D00`) | `advancement/challenge/gaia_guardian_no_armor` | Call the Guardian Back | 56 / 3 / 0 | Epic |

## Tiered rewards

| Table and ID | Earliest claim | All quests with this roll |
| --- | --- | --- |
| [Common](../../minecraft/config/ftbquests/quests/reward_tables/botania_common.snbt) `7A6A00000000F001` | Four Pale Petals | Four Pale Petals |
| [Rare](../../minecraft/config/ftbquests/quests/reward_tables/botania_rare.snbt) `7A6A00000000F002` | The Four Elements and Mana | The Four Elements and Mana, Seven Difficult Runes, Half a Pool of Green Steel, Answers From Alfheim |
| [Epic](../../minecraft/config/ftbquests/quests/reward_tables/botania_epic.snbt) `7A6A00000000F003` | A Thousand Stacks by Corporea | A Thousand Stacks by Corporea, Call the Guardian Back, A Guardian Without Armor |

| Tier | Drop | Count | Relative weight | Balance |
| --- | --- | ---: | ---: | --- |
| Common | `botania:white_petal` | 5 | 4 | Refills the color already used in the apothecary. |
| Common | `botania:green_petal` | 5 | 3 | A garden supply with no whole flower or workshop evidence. |
| Common | `botania:fertilizer` | 3 | 2 | Produces more world flowers after first discovery. |
| Rare | `botania:livingwood_twig` | 12 | 3 | Refills ordinary crafting material unlocked in fieldwork. |
| Rare | `botania:livingrock` | 16 | 4 | Provides additional altar reagents and structure blocks after the Garden loop. |
| Rare | `botania:mana_powder` | 6 | 3 | Ordinary low-cost infusion material used for runes and gadgets. |
| Rare | `botania:livingrock_slab` | 12 | 2 | Building supplies already available from Livingrock. |
| Epic | `botania:livingrock` | 48 | 3 | Extra workshop construction and altar supply. |
| Epic | `botania:manasteel_ingot` | 12 | 3 | Refills a metal every eligible route already taught. |
| Epic | `botania:elementium_ingot` | 8 | 2 | A refill of the Alfheim trade required by all Epic routes. |
| Epic | `botania:dreamwood_log` | 16 | 2 | A refill of the same trade material, before its later combination recipe. |

The chapter grants 1,205 Skill XP, 72 Knowledge, and 1 permanent Ability Power in total.
Each table contains repeat supplies from its own progression bracket.
The native milestones follow the player and the Journal shares completion with their FTB team.

## Playtest and delivery before the redesign

The Forge 47.4.10 production build passed all 101 unit tests. AuramCore
1.0.110 was tested with the installed Botania, Adapt, FTB Quests and
Akashic Tome jars. Its published and deployed jars matched the tested build.
The subsequent 1.0.111 pack jar contains the same Elven and Botania gameplay
classes and sprites. It passed a fresh dedicated-server check for plant
discovery, native Apothecary completion and personal party claims.
[Botania release](https://github.com/AuramMods/AuramCore/releases/tag/1.0.110)
[Installed release](https://github.com/AuramMods/AuramCore/releases/tag/1.0.111)

- **Discovery.** On a fresh profile the welcome stayed hidden with the
  closed Book of Holding, vanilla plants and the starting Healing Flask.
  Selecting the Astral Tome discovered that chapter. Selecting the Lexica
  then discovered Botania and assigned Elven. The first view showed just the
  welcome and its three next options.
- **Gameplay.** A background client exercised real seed and Livingrock
  consumption, rank purchases and inactive baselines, armor wear, the funded
  portal and Lexica exchange, fall damage with a worn sash, Guardian
  damage and an actual pool readout. A dedicated server with Auram's recipe
  scripts confirmed the Golden Oak and Mossy Holystone conversions, the
  10,000-mana Thermal Steel infusion and the full Mana Pool recipe.
- **Journal and claims.** An early hard-mode milestone stayed locked behind
  its prerequisites. A staged walkthrough with native items and flags
  completed all 46 quests through FTB's detection path. Claims from the
  Pure Daisy, Terrasteel and Gaia II quests each granted one correctly sized
  roll from their tier. The dedicated party shared quest progress, and each
  player discovered Elven to claim their XP. Restarting with 1.0.110
  preserved the assignments, learned rank and claim receipts.

Rendered in a muted background client with the narrator prompt disabled
and Journal editing off. The [welcome](botania/welcome.jpg) shows discovery
and its first choices. The [full map](botania/overview.jpg), [workshop
cluster](botania/workshop.jpg) and [rune lesson](botania/rune-lesson.jpg)
show the fitted chapter, branch spacing at playing zoom and the formatted
quest panel with Lexica icons.
