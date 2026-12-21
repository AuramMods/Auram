# Ars Magica: Legacy progression in Auram

This chapter follows **Ars Magica: Legacy 1.20.1-1.5.0** for Forge.
The Adapt line is **Archmage** (`auram:archmage`). Its icon is the
Occulus and its color is deep etherium blue-green, `#297C85`.
[Installed release](https://www.curseforge.com/minecraft/mc-mods/ars-magica-legacy/files/5581795) · [Matching source revision](https://github.com/MinecraftschurliMods/Ars-Magica-Legacy/tree/ed2d9ff8de6b10c434fa1d4b800e53f5e7eb3dc7)

## Research before authoring

The installed Arcane Compendium contains 164 English entries. Read the guide's
getting-started sequence, altar and Etherium diagrams, tool and gear pages,
affinity rules, talents, and ten guardian pages alongside the installed
`spell_parts`, `arsmagicalegacy/skill`, `arsmagicalegacy/ritual`, recipe, loot,
and worldgen data. The shape, component, and modifier entries explain which
targets and stats an example can use. The installed skill data establishes
the cost and parents for each example. The code resolves when a cast was
paid, when an effect actually landed, and when a ritual completed.
[Compendium data provider](https://github.com/MinecraftschurliMods/Ars-Magica-Legacy/blob/ed2d9ff8de6b10c434fa1d4b800e53f5e7eb3dc7/src/data/java/com/github/minecraftschurlimods/arsmagicalegacy/data/AMPatchouliBookProvider.java) · [Ritual data provider](https://github.com/MinecraftschurliMods/Ars-Magica-Legacy/blob/ed2d9ff8de6b10c434fa1d4b800e53f5e7eb3dc7/src/data/java/com/github/minecraftschurlimods/arsmagicalegacy/data/AMRitualProvider.java)

### Findings that change the chapter

| Question | Installed evidence and consequence |
| --- | --- |
| Does reading the book teach magic? | The Journal can open from holding or using the exact Arcane Compendium, including a matching transformed Akashic Tome. Legacy's default world configuration awards the first native magic level on **crafting** the exact guidebook. A borrowed copy or early workstation can expose the guide and Archmage before the native Occulus allows learning. The first tutorial explains both. |
| What makes a viable first spell? | The guide's Projectile + Dig example requires Touch before Dig in the installed skill tree. The recipe consumes new iron axe, pickaxe and shovel, plus a snowball and rune. Projectile + Physical Damage is a two-point alternative. It uses an iron ingot, two Vinteum Dust, red and yellow runes, an arrow, and a snowball between the Blank Rune and Spell Parchment. Neither first spell needs Etherium. |
| What is altar power? | Structure and corner cap materials contribute separate values that add together. The HUD uses the required ingredient slots to report sufficient power. The guide teaches the supported multiblock and its capacity. For a nine-step starter spell, cobblestone with lapis caps gives 10. Use the same cap block at the four corners and the center of the floor. Replacing those five blocks can increase capacity without rebuilding the platform. |
| How does a first cast work? | A validated crafting altar consumes ingredients in recipe order. The written recipe stays on the lectern. The spell itself appears as an item after the final ingredient. Shape groups alter delivery. The Spell Book stores and selects actual spells. Mana, Burnout, reagent requirements and whether an effect hit are separate facts. |
| How do the Etherium variants differ? | The Obelisk takes Vinteum Dust or a bucket of Liquid Essence for neutral Etherium. The Crystal Wrench records a provider with sneak-use, then links it on the Altar Core within 32 blocks. The lever permits Etherium draw. Purification and corruption turn diagrammed Obelisks into the light and dark generator respectively. Drop Moonstone or Sunstone near the structure and cast the installed Light or Fire Damage trigger at the bottom of the Obelisk. The Compendium supplies diagrams and the installed ritual supplies the spell trigger. |
| When can players duplicate an affinity essence? | The guardian drops a specific essence encoded in the item's NBT. Duplication yields two from the original essence plus the matching materials and Arcane Ash. Other colors are distinct. An affinity is a separate personal meter influenced by casting. An Affinity Tome can shift it or return the caster to neutrality with the matching tome. |
| Are guardian levels gates? | The Compendium recommends levels 10 through 100 as preparation. The installed rituals check the structure, offering, event, biome, dimension, or height instead. Fire requires a Water Essence, Ender requires a Black Aurem and End dimension type, and Lightning requires a real strike on the ritual rod. The Journal uses those dependencies. |
| Do secret skills come from an Occulus purchase? | Eleven installed rituals check for particular components and modifiers in the same spell grammar. Their effects teach the corresponding hidden skill. The native skill record proves completion. The chapter teaches examples and groups the optional advanced experiments by theme. |
| What did Auram change? | The pack ships client HUD settings and AuramCore HUD hooks. An existing Core compat alters specific water-affinity damage behavior. The checked local saves have `require_compendium_crafting = true`. The pack supplies no Ars Magica: Legacy server config override or progression recipe replacement. |

The casting API's `Cast.Post` also fires after some unsuccessful results.
The confirmed cast result and finished components are stronger evidence.
Native save data retains magic level, skills, affinities, and some statistics.
Detailed guardian or ritual history and altar craft origin require explicit
receipts going forward. The visible book-root advancement matches any
Patchouli guidebook, so it is unsuitable for chapter entry.
[Native cast implementation](https://github.com/MinecraftschurliMods/Ars-Magica-Legacy/blob/ed2d9ff8de6b10c434fa1d4b800e53f5e7eb3dc7/src/main/java/com/github/minecraftschurlimods/arsmagicalegacy/common/spell/Spell.java)

## Progression map

```mermaid
flowchart LR
    Book["Arcane Compendium"]
    Workshop["First Legacy workstation or native advancement"]
    Book --> Entry["Archmage discovery"]
    Workshop --> Entry
    Entry --> Resources["Vinteum, Topaz, Witchwood and runes"]
    Entry --> Awaken["Craft Compendium / unlock native magic"]
    Resources --> Occulus["Occulus and skill trees"]
    Awaken --> Occulus
    Occulus --> Draft["Write a spell at the Inscription Table"]
    Resources --> Altar["Form a Crafting Altar"]
    Draft --> Spell["Collect and cast the first spell"]
    Altar --> Spell
    Spell --> Study["Shape groups, book slots, talents, focus and affinities"]
    Spell --> Gear["Mage and Battlemage equipment"]
    Spell --> Practical["Attack, healing, utility and movement spell projects"]
    Altar --> Neutral["Neutral Etherium and a working link"]
    Neutral --> Light["Moonstone purification"]
    Neutral --> Dark["Sunstone corruption"]
    Practical --> Light
    Practical --> Dark
    Spell --> Water["Water Guardian"]
    Spell --> Hunts["Independent Overworld guardian trials"]
    Water --> Fire["Fire Guardian"]
    Dark --> Ender["Ender Guardian"]
    Hunts --> Practice["Affinity essence duplication"]
    Water --> Practice
    Fire --> Hidden["Advanced grammar and hidden skills"]
    Practice --> Hidden
    Fire --> Mastery["All ten Guardians"]
    Ender --> Mastery
    Hunts --> Mastery
```

## Discovery and fieldwork

An exact Arcane Compendium in a hand or the inventory reveals the Journal.
The tag is `patchouli:book = arsmagicalegacy:arcane_compendium`.
Akashic Tome carries the same ID when transformed into that entry. A base
Tome holding other books and other Patchouli manuals do not enroll the
player. An independently crafted, obtained, placed, or used Occulus,
Inscription Table, Altar Core, or Obelisk also qualifies. Native learning,
a saved native magic level, a confirmed cast, and meaningful workshop
results can establish entry. Ambient flowers, loose ores, simple bulk
materials, and wood do not establish entry by themselves.

AuramCore records discovery and personal fieldwork in Forge's persisted
player data. Adapt saves enrollment separately. This lets deliberate
unassignment survive login even if the player still owns their book.
Native magic level, known parts, affinity depth, and the successful-cast
statistic let older characters qualify. An old written formula can be
presented at a lectern. Detailed spell impacts, advanced altar pickups,
rituals, and Guardian victories establish new personal receipts. The
Journal shares task progress across FTB teams. An Archmage reward still
requires the claimant's own assignment.

Successful paid casts use the native result, and successful components
use the native component result. Heal additionally checks actual health
gain. The altar origin and power live on the finished item entity until
pickup. The spell stack keeps its original data and can be stored or traded
normally. The collector receives altar credit. The Crystal Wrench
requires an actual bound provider at the original position. Native
rituals are recorded after the effect commits. The Water Guardian's
illusions are excluded. The Life Guardian uses the credited minion
killer when the minion death inflicts the finishing damage.

## Gameplay XP

Amounts below are raw Archmage XP. Repeat budgets use a personal
five-minute window. Adapt's ordinary gameplay modifiers still apply.

| Action and attribution | Raw XP |
| --- | --- |
| First valid discovery | 20 once |
| Compendium and each of the four starter workstation crafts | 10 per distinct milestone |
| Selected advanced crafted or smelted items after discovery | 8 each, once |
| Confirmed affinity essence duplication at a crafting grid | 16 once |
| Native magic level increases | 5 per distinct level |
| Learning an installed Legacy skill tied to an advancement | 8 per distinct skill |
| Written spell from an Inscription Table or a valid written formula presented at a lectern | 14 once |
| First paid successful cast | 18 once, then 4 per normal cast or 1 per continuous tick, up to 96 XP per window |
| First effective projectile hit | 12 once |
| First successful use of a useful spell component | 10 per tracked component |
| Retrieve a completed native altar spell | 24 once, then 12 per spell, up to 120 XP per window |
| Retrieve a spell made at a power-12 altar, with two configured shape groups, or with Etherium | 20, 16, or 20 once respectively |
| Open a Tier III Inscription Table | 15 once |
| Confirm an Etherium provider link | 16 once |
| Successful installed ritual | 22 once per ritual |
| Defeat a true Guardian | 32 once per kind, then 14 per victory, up to 84 XP per window |

## Archmage adaptations

Earn the unlock yourself. Ranks I, II and III cost 3, 3 and 4 Knowledge
before modifiers. One power uses one Power slot, even at rank III.
Each rank keeps the earlier effects. Use Alt+Adapt to choose an action
and Ctrl+Adapt to mute prompts. Sneak+Adapt can change the action.

Returning players can open Skills, select a power marked **Review** and
choose **Keep rank** or **Full refund**. The effect waits for your choice.
The refund uses the recorded payment, not the price of a new purchase.

| Power and saved ID | Personal unlock | Control | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| Held Spell `auram:archmage/mana_discipline` | Pay for a spell cast. | Press Adapt with a single-cast spell to pay its full cost. Release it with Adapt before death, logout or dimension travel. | Pay for a spell now and release it while your hands are full. | Set it to fire when you land or block. | Hold two spells and pick one to release. The other stays ready. |
| Burnout Nova `auram:archmage/cool_casting` | Reach magic level 10. | Press Adapt with at least 1 Burnout. Look down to launch. Hold a spell to add your strongest element. | Vent half your Burnout in a blast that knocks enemies away. | Aim the blast down to launch yourself. | Pour it into a spell to give the blast your dominant element. |
| Bent Light `auram:archmage/true_aim` | Land a projectile spell. | Hold a spell and press Adapt before casting. Aim for up to 8 seconds. Press again to release. | Steer a spell projectile while it flies. | Hold it still in midair until you release it. | Keep three shots circling you and fire them as a volley. |
| Life Thread `auram:archmage/restorative_weave` | Heal an injury. | Aim at a crouching ally facing you and press Adapt. Cast Heal on yourself while they are hurt and within 48 blocks. | Link your Heal spell to a distant ally before they run into danger. | Keep healing through cover until the thread breaks. | Split each heal between the two most injured allies on the thread. |
| Spell Catcher `auram:archmage/aegis_layer` | Cast Shield. | Keep Shield active. At II, hit a monster in melee. At III, press Adapt to spend the Shield on a wave instead. | Catch a hostile spell on your Shield to block its damage. | Add the captured element to your next hit. | Crack the Shield to release a wave of the captured element. |
| Guardian's Lesson `auram:archmage/elemental_instinct` | Defeat a Guardian. | Press Adapt with a Crystal Wrench to choose or cast. Each attack costs 50 mana. Wait 5 seconds between attacks. | Spend mana to cast a signature attack from a Guardian you defeated. | Infuse the attack with your own affinity. | Combine two learned attacks, such as a blizzard inside a whirlwind. |

## Tiered Journal rewards

The chapter offers 900 Archmage XP, 180 Archmage Knowledge, and one
permanent Adapt Power. All are separate manual claims. The last Guardian
quest awards the Power and a matching Ender Essence restock. The hidden
spell research end quest supplies materials for another advanced spell.

| Tier and earliest drawer | One weighted choice |
| --- | --- |
| Common · Cost of a First Cast | Vinteum Dust ×8 (6), Blank Rune ×6 (5), Spell Parchment ×5 (4), Arrow ×8 (3) |
| Rare · Keep a Working Reserve, after a completed Etherium recipe and material refining | Purified Vinteum Dust ×5 (5), Arcane Ash ×8 (5), Topaz ×6 (4), Chimerite ×6 (4) |
| Epic · Master of the Ten Affinities, after all ten true Guardian encounters | Arcane Essence ×3 (5), Lightning Essence ×3 (4), Fire Essence ×3 (4), Ender Essence ×3 (3) |

The Common supplies are available before the first cast. Rare restocks
materials already used or obtainable in the workshop. Every Epic entry
retains its affinity NBT and follows the player's opportunity to earn
that exact essence through its guardian.

## In-game tips

The pack adds 22 [Ars Magica tips](../../minecraft/kubejs/assets/auram/tips/arsmagicalegacy)
for the Tips mod. They cover the Compendium, early runes, altar work,
Etherium, affinity, and the Guardian hunts. Some also appear in the loading
rotation before a player discovers the chapter.

## Verification before the redesign

AuramCore 1.0.128 passed 123 automated tests. An isolated Minecraft
1.20.1 Forge 47.4.10 client ran in the background with audio and the
narrator prompt disabled. It opened the actual Compendium from a
transformed Akashic Tome, showed the welcome and immediate choices,
kept the capstone hidden on fresh progress, and loaded the 22 new tips
alongside 81 existing ones. Forge logged a NightConfig exception during
integrated-server shutdown after the world had saved.

The dedicated Forge fixture verified independent discovery, native
inscription and first altar pickup, paid casts and failed casts, the
Crystal Wrench link, both generator conversions, all six adaptations
at every rank and disabled, all ten Guardian defeat credits, and one
manual roll from each loot table. It checked per-player rewards and
repeat claims, then restarted the server to verify discovery, deliberate
unassignment, purchased rank and the claimed capstone Power persisted.
The full-map image uses staged quest progress. Guardian defeat checks
used prepared encounters, and the capstone test staged the preceding
Journal progress.

- [Fresh welcome and available choices](arsmagicalegacy/welcome.jpg)
- [Whole chapter overview](arsmagicalegacy/overview.jpg)
- [Spellcraft cluster at playing zoom](arsmagicalegacy/alchemy.jpg)
- [First completed spell instructions and Archmage reward icons](arsmagicalegacy/detail.jpg)

## Quest and reward ledger

| Quest | Journal prerequisites | Evidence | XP / Knowledge / Power | Other rewards | Arcane Compendium entry |
| --- | --- | --- | --- | --- | --- |
| A Study in Etherium (`7AAA000000000100`) |  | `discovery` | 0 / 0 / 0 | — | `mechanics/liquid_essence` |
| The First Spark (`7AAA000000000200`) | A Study in Etherium | `native_magic` | 8 / 2 / 0 | Blank Rune ×2 | `mechanics/liquid_essence` |
| Two Ores for the Workshop (`7AAA000000000300`) | A Study in Etherium | `item:vinteum_dust`, `item:topaz` | 7 / 1 / 0 | minecraft:torch ×8 | `blocks/ores` |
| Press a Field Guide (`7AAA000000000400`) | A Study in Etherium | `item:aum`, `item:cerublossom`, `item:desert_nova`, `item:tarma_root`, `item:wakebloom` | 7 / 1 / 0 | — | `blocks/flowers` |
| The Witchwood Grain (`7AAA000000000500`) | Two Ores for the Workshop | `item:witchwood_log`, `item:witchwood_planks` | 8 / 1 / 0 | minecraft:bone_meal ×4 | `blocks/witchwood` |
| The Four Studies (`7AAA000000000600`) | The First Spark, Two Ores for the Workshop | `item:occulus` | 10 / 2 / 0 | — | `blocks/occulus` |
| From Cobble to Color (`7AAA000000000700`) | Two Ores for the Workshop | `item:blank_rune`, `item:spell_parchment` | 8 / 1 / 0 | minecraft:paper ×5 | `items/runes` |
| A Bag, a Chalk Line (`7AAA000000000800`) | From Cobble to Color | `item:rune_bag`, `item:wizards_chalk` | 8 / 1 / 0 | Blank Rune ×4 | `blocks/wizards_chalk` |
| A Table for Two Blocks (`7AAA000000000900`) | The Four Studies, From Cobble to Color | `item:inscription_table` | 9 / 2 / 0 | minecraft:feather ×3 | `blocks/inscription_table` |
| Pick a First Pattern (`7AAA000000000A00`) | A Table for Two Blocks | `inscription` | 12 / 3 / 0 | minecraft:snowball ×4, minecraft:arrow ×4 | `mechanics/getting_started` |
| A Room for the Altar (`7AAA000000000B00`) | From Cobble to Color | `item:altar_core`, `item:magic_wall` | 10 / 2 / 0 | minecraft:cobblestone ×16 | `mechanics/crafting_altar` |
| The First Spell Comes Out (`7AAA000000000C00`) | Pick a First Pattern, A Room for the Altar | `altar` | 16 / 3 / 0 | Spell Parchment ×3 | `mechanics/crafting_altar` |
| Cost of a First Cast (`7AAA000000000D00`) | The First Spell Comes Out | `cast` | 13 / 3 / 0 | Common roll | `mechanics/getting_started` |
| Lunch for the Mana Bar (`7AAA000000000E00`) | Press a Field Guide, The First Spell Comes Out | `item:mana_cake`, `item:mana_martini` | 9 / 2 / 0 | minecraft:sugar ×6 | `items/mana_food` |
| A Book That Casts (`7AAA000000000F00`) | Cost of a First Cast | `item:spell_book` | 9 / 2 / 0 | Spell Parchment ×3 | `items/spell_book` |
| A Spell Has to Land (`7AAA000000001000`) | Cost of a First Cast | `projectile_hit` | 12 / 2 / 0 | minecraft:arrow ×5 | `shapes/projectile` |
| A Better Mining Tool (`7AAA000000001100`) | Cost of a First Cast | `effect/dig` | 10 / 2 / 0 | Brown Rune ×3 | `components/dig` |
| The Wounded Volunteer (`7AAA000000001200`) | Cost of a First Cast | `effect/heal` | 12 / 3 / 0 | Pink Rune ×4 | `components/heal` |
| A Talent of Your Own (`7AAA000000001300`) | Cost of a First Cast | `learn/mana_regen_boost_1` | 9 / 2 / 0 | — | `talents/mana_regen_boost_1` |
| Green Ink (`7AAA000000001400`) | Cost of a First Cast | `native_level_10` | 12 / 3 / 0 | Mana Cake ×3 | `mechanics/getting_started` |
| Make Room for Red (`7AAA000000001500`) | Green Ink | `native_level_20` | 14 / 3 / 0 | Red Rune ×5 | `mechanics/shape_groups` |
| Read Your Affinity (`7AAA000000001600`) | Cost of a First Cast | `affinity` | 11 / 2 / 0 | — | `affinities/affinities` |
| Stone from Above and Below (`7AAA000000001700`) | Two Ores for the Workshop | `item:moonstone`, `item:sunstone` | 11 / 2 / 0 | minecraft:obsidian ×4 | `blocks/ores` |
| An Ash That Copies (`7AAA000000001800`) | From Cobble to Color | `item:arcane_ash` | 10 / 2 / 0 | minecraft:coal ×8 | `items/arcane_ash` |
| Useful Impurities Removed (`7AAA000000001900`) | Two Ores for the Workshop, An Ash That Copies | `item:purified_vinteum_dust` | 9 / 2 / 0 | Vinteum Dust ×5 | `items/purified_vinteum_dust` |
| The Mage’s Working Clothes (`7AAA000000001A00`) | From Cobble to Color | `item:mage_helmet`, `item:mage_chestplate`, `item:mage_leggings`, `item:mage_boots` | 11 / 2 / 0 | White Rune ×4 | `items/mage_armor` |
| Fuel for the Neutral Line (`7AAA000000001B00`) | A Room for the Altar | `item:obelisk`, `item:crystal_wrench` | 10 / 2 / 0 | Vinteum Dust ×6 | `blocks/obelisk` |
| Two Lenses and a Fuel Gauge (`7AAA000000001C00`) | Fuel for the Neutral Line | `item:magitech_goggles` | 8 / 1 / 0 | Chimerite ×3 | `items/magitech_goggles` |
| Follow the Crystal Wrench (`7AAA000000001D00`) | Fuel for the Neutral Line | `etherium_link` | 12 / 3 / 0 | — | `mechanics/etherium` |
| Watch the Lever (`7AAA000000001E00`) | Follow the Crystal Wrench, Cost of a First Cast | `etherium_spell` | 16 / 3 / 0 | Vinteum Dust ×8 | `mechanics/etherium` |
| A Lamp with No Torch (`7AAA000000001F00`) | A Better Mining Tool | `effect/light` | 11 / 2 / 0 | Vinteum Torch ×6 | `components/light` |
| A Precise Flame (`7AAA000000002000`) | A Spell Has to Land | `learn/fire_damage` | 10 / 2 / 0 | Red Rune ×4 | `components/fire_damage` |
| Invite the Sun (`7AAA000000002100`) | Follow the Crystal Wrench, Stone from Above and Below, A Lamp with No Torch | `ritual/purification` | 17 / 4 / 0 | Wizard's Chalk ×2 | `blocks/celestial_prism` |
| The Obelisk’s Shadow (`7AAA000000002200`) | Follow the Crystal Wrench, Stone from Above and Below, A Precise Flame | `ritual/corruption` | 17 / 4 / 0 | Wizard's Chalk ×2 | `blocks/black_aurem` |
| Keep a Working Reserve (`7AAA000000002300`) | Watch the Lever, An Ash That Copies, Useful Impurities Removed | `etherium_spell` | 12 / 2 / 0 | Rare roll | `mechanics/etherium` |
| The Fourth Line Can Wait (`7AAA000000002400`) | A Table for Two Blocks | `item:inscription_table_upgrade_tier_1` | 8 / 1 / 0 | — | `mechanics/shape_groups` |
| Room for Every Angle (`7AAA000000002500`) | The Fourth Line Can Wait | `master_table` | 12 / 2 / 0 | Spell Parchment ×4 | `mechanics/shape_groups` |
| One Formula, Two Deliveries (`7AAA000000002600`) | A Book That Casts, The Wounded Volunteer | `multi_shape` | 14 / 3 / 0 | Pink Rune ×4 | `mechanics/shape_groups` |
| Twelve Measures of Power (`7AAA000000002700`) | A Room for the Altar, Watch the Lever | `advanced_altar` | 15 / 3 / 0 | Topaz ×6 | `mechanics/crafting_altar` |
| The River’s Double (`7AAA000000002800`) | A Spell Has to Land | `guardian/water` | 18 / 3 / 0 | Blue Rune ×4 | `bosses/water_guardian` |
| An Answer in Stone (`7AAA000000002900`) | A Spell Has to Land | `guardian/earth` | 18 / 3 / 0 | Chimerite ×3 | `bosses/earth_guardian` |
| Wind over the Ridge (`7AAA000000002A00`) | A Spell Has to Land | `guardian/air` | 18 / 3 / 0 | Tarma Root ×3 | `bosses/air_guardian` |
| Face the Dawn (`7AAA000000002B00`) | A Spell Has to Land | `guardian/arcane` | 19 / 4 / 0 | Purple Rune ×4 | `bosses/arcane_guardian` |
| The Circle of Dependents (`7AAA000000002C00`) | A Spell Has to Land | `guardian/life` | 19 / 4 / 0 | Pink Rune ×5 | `bosses/life_guardian` |
| Frost Answers the Golem (`7AAA000000002D00`) | A Spell Has to Land | `guardian/ice` | 19 / 4 / 0 | minecraft:snowball ×8 | `bosses/ice_guardian` |
| The Wood’s Reply (`7AAA000000002E00`) | A Spell Has to Land | `guardian/nature` | 19 / 4 / 0 | Green Rune ×4 | `bosses/nature_guardian` |
| The Rod Must Ring (`7AAA000000002F00`) | A Spell Has to Land | `guardian/lightning` | 20 / 4 / 0 | Yellow Rune ×5 | `bosses/lightning_guardian` |
| Give the Furnace Water (`7AAA000000003000`) | The River’s Double | `guardian/fire` | 22 / 4 / 0 | Arcane Ash ×4 | `bosses/fire_guardian` |
| An Eye at the Last Altar (`7AAA000000003100`) | The Obelisk’s Shadow | `guardian/ender` | 24 / 5 / 0 | Sunstone ×2 | `bosses/ender_guardian` |
| Keep One in the Jar (`7AAA000000003200`) | An Ash That Copies, The River’s Double | `duplicate_essence` | 13 / 3 / 0 | Arcane Ash ×4 | `affinities/affinities` |
| Four Essences to Wear (`7AAA000000003300`) | The Mage’s Working Clothes, An Answer in Stone, Wind over the Ridge, Give the Furnace Water, The River’s Double | `item:battlemage_helmet`, `item:battlemage_chestplate`, `item:battlemage_leggings`, `item:battlemage_boots` | 17 / 4 / 0 | minecraft:obsidian ×12, Red Rune ×6 | `items/mage_armor` |
| Forty Levels in the Field (`7AAA000000003400`) | Make Room for Red | `native_level_40` | 15 / 3 / 0 | Mana Martini ×3 | `mechanics/getting_started` |
| A Spell for Deep Water (`7AAA000000003500`) | A Better Mining Tool | `effect/water_breathing` | 10 / 2 / 0 | Wakebloom ×4 | `components/water_breathing` |
| The Field Tests Back (`7AAA000000003600`) | A Better Mining Tool, Press a Field Guide | `effect/harvest` | 11 / 2 / 0 | Aum ×4 | `components/harvest` |
| Where You Started (`7AAA000000003700`) | A Better Mining Tool, Green Ink | `effect/recall` | 13 / 3 / 0 | Lime Rune ×3 | `components/recall` |
| A Place for Later (`7AAA000000003800`) | Green Ink, A Lamp with No Torch | `effect/rift` | 13 / 2 / 0 | Purple Rune ×3 | `components/rift` |
| Learning the Way Down (`7AAA000000003900`) | Make Room for Red, The Wounded Volunteer | `effect/flight` | 14 / 3 / 0 | White Rune ×5 | `components/flight` |
| Geometry of a Shield (`7AAA000000003A00`) | Make Room for Red, The Wounded Volunteer | `effect/shield` | 13 / 3 / 0 | Brown Rune ×4 | `components/shield` |
| Put Safety in the Grammar (`7AAA000000003B00`) | Geometry of a Shield, Watch the Lever | `learn/contingency_damage` | 13 / 3 / 0 | Mana Cake ×3 | `shapes/contingency_damage` |
| A Result Outside the Tree (`7AAA000000003C00`) | Make Room for Red, Keep One in the Jar | `learn/health_boost` | 17 / 4 / 0 | Arcane Ash ×5 | `components/health_boost` |
| A Forecast You Wrote (`7AAA000000003D00`) | A Result Outside the Tree, A Precise Flame | `learn/blizzard`, `learn/fire_rain` | 20 / 4 / 0 | Yellow Rune ×5 | `components/fire_rain` |
| Shields and Other Batteries (`7AAA000000003E00`) | A Result Outside the Tree, Geometry of a Shield | `learn/shield_overload`, `learn/mana_blast` | 20 / 4 / 0 | Mana Martini ×4 | `talents/shield_overload` |
| A More Complicated Pick (`7AAA000000003F00`) | A Result Outside the Tree, A Better Mining Tool, Keep One in the Jar | `learn/prosperity`, `learn/dismembering` | 19 / 4 / 0 | Arcane Ash ×6 | `modifiers/prosperity` |
| Light over Two Horizons (`7AAA000000004000`) | A Result Outside the Tree, Invite the Sun | `learn/daylight`, `learn/moonrise`, `learn/falling_star` | 23 / 4 / 0 | Moonstone ×3 | `components/falling_star` |
| An Effect Beyond the Formula (`7AAA000000004100`) | Shields and Other Batteries, A More Complicated Pick, A Forecast You Wrote, Light over Two Horizons, Learning the Way Down, Twelve Measures of Power | `learn/effect_power` | 26 / 5 / 0 | Purified Vinteum Dust ×8, Spell Parchment ×6 | `modifiers/effect_power` |
| Master of the Ten Affinities (`7AAA000000004200`) | The River’s Double, An Answer in Stone, Wind over the Ridge, Face the Dawn, The Circle of Dependents, Frost Answers the Golem, The Wood’s Reply, The Rod Must Ring, Give the Furnace Water, An Eye at the Last Altar | `guardian/water`, `guardian/earth`, `guardian/air`, `guardian/arcane`, `guardian/life`, `guardian/ice`, `guardian/nature`, `guardian/lightning`, `guardian/fire`, `guardian/ender` | 30 / 6 / 1 | Ender Essence ×2, Epic roll | `affinities/affinities` |
