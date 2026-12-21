# Malum progression in Auram

Auram installs **Malum 1.20.1-1.6.7** with Lodestone 1.6.4.1 and Curios.
The Journal chapter is **Malum** and its Adapt skill is **Malyk**
(`auram:malyk`, pronounced *Mallic*). The line uses the Encyclopedia
Arcana icon and dark, desaturated purpur `#555060`. This guide follows the
installed recipes, spirit data, and both views of the Encyclopedia. [Installed build](https://www.curseforge.com/minecraft/mc-mods/malum/files/6646111) · [Matching Forge source](https://github.com/SammySemicolon/Malum-Mod/tree/c62ce3e2b51ac8daa4d700bed2df9404a68bbce1)

## Auram settings and available content

The common config enables the first-undead Codex drop, source-category spirit
fallbacks, and soul-bearing spawner mobs. It keeps native floating spirits
for entity harvesting and item drops for the totem output path. Soul Ward
keeps the configured 0.70 physical and 0.10 magic damage multipliers with
a base recharge interval of 100 ticks. Iron's Spellbooks can provide spirit
drops through spell damage in this pack. The Journal uses the ordinary
scythe route as its reliable tutorial.

The installed jar has code for experimental Ritual Plinth rituals but lacks
a survival Plinth recipe. The relevant Encyclopedia pages are unfinished.
The chapter covers both obtainable Runewood and corrupted Soulwood Totem
Rites. Curios, Void equipment, the Weeping Well, and the material, focusing,
rune, and artifice paths are present. Optional industrial metals and recipe
integrations are described through the installed JEI catalog.

## Progression map

```mermaid
flowchart LR
    Discovery["Codex use, meaningful material, craft, harvest or workstation"]
    Discovery --> Ore["Process Soulstone"]
    Discovery --> Timber["Runewood, sap and Arcane Charcoal"]
    Ore --> Scythe["Craft a Crude Scythe"]
    Scythe --> Spirits["Reap, collect spirits and identify altered drops"]
    Spirits --> Stock["Spirit Pouch, elemental and exotic reagents"]
    Ore --> Altar["Spirit Altar and nearby holder"]
    Timber --> Altar
    Spirits --> Infusion["First hand-fed infusion"]
    Altar --> Infusion
    Infusion --> Steel["Soulstained Steel"]
    Infusion --> Gold["Hallowed Gold"]
    Infusion --> Rock["Tainted and Twisted Rock"]
    Infusion --> Totem["Runewood Totem Rite"]
    Infusion --> Well["Successful Weeping Well offering"]
    Steel --> ScytheGear["Soulstained scythe and Soulhunter gear"]
    Rock --> Ward["Soulstained armour and Soul Ward"]
    Steel --> Ward
    Gold --> Workbench["Runic Workbench and basic runes"]
    Gold --> Curios["Active spirit trinkets"]
    Rock --> Crucible["Crucible and impetus"]
    Crucible --> Focus["Focusing, nodes, Catalyzer and Pylon"]
    Totem --> Blight["Unchained Rite and Blight"]
    Blight --> Soulwood["Soulwood and corrupted rites"]
    Soulwood --> Tyrving["Optional Tyrving infusion"]
    Well --> Book["Esoterica and Void view"]
    Well --> Umbral["First Well rejection and Umbral Spirit"]
    Well --> Design["Complete Design and Fused Consciousness"]
    Well --> Vessel["The Device and The Vessel"]
    Rock --> Vessel
    Well --> Materials["Null Slate, Malignant Lead, Void Salts and mnemonic materials"]
    Materials --> VoidRune["Void Tablet and Void runes"]
    Workbench --> VoidRune
    Materials --> Staves["Hex Staff, Auric Flame and Erosion Scepter"]
    Materials --> Pewter["Personally infuse Malignant Pewter"]
    Pewter --> Armour["Malignant Stronghold armour"]
    Ward --> Armour
    Pewter --> Weight["Weight of Worlds"]
    Pewter --> Edge["Edge of Deliverance and permanent Power"]
    ScytheGear --> Edge
```

Equipment, focusing, and rites can advance in parallel. A Weeping Well
can be discovered early from a valid offering. The chapter introduces it
after the player understands infusion. The Void's tools, furniture, and
spellcraft have their own branches. The Edge and the Weight are separate
late weapons and the strongest melee projects shown in Esoterica.

## Discovery and evidence

AuramCore recognizes the native use statistic for either Encyclopedia and
records new server-side book uses immediately. A naturally dropped,
unread Arcana book does not reveal the chapter by itself. Crafting the
book does count. Other entry routes are crafting or smelting a qualifying
result, obtaining a qualifying spirit, reagent, tool, or machine, placing
core apparatus, hand-feeding the Spirit Altar or Crucible, and successfully
working another supported machine or rite. Untreated ore, decorative
timber, random vegetation, and bulk building blocks are outside the
discovery set. Players can progress without opening the Journal.

A returning player may qualify from an old book-use statistic or
substantive items still in their inventory. Forge's persisted player
data holds discovery and fieldwork receipts. The installed Malum
capability holds the first Weeping Well rejection, so losing its
one-time Umbral Spirit does not strand the quest. Adapt keeps a separate
enrollment receipt, preserving deliberate skill removal. FTB can share
chapter completion with teammates. Individual Malyk XP and Knowledge
rewards still require the player's own enrollment.

Personal workstation evidence comes from committed recipes. At the Altar
and Crucible the actor is the hand supplier of the primary input still in
the machine, including multiple crafts from a manually supplied stack.
Automation cannot claim an actor merely by adding fuel or having a player
stand nearby. Machine and Well input attribution lives for the loaded
block entity. Recipes can finish after a reload and produce their stock
output. To record a new personally attributed recipe, hand-feed a fresh
input. The native output, direct source player, or explicit thrower
provides attribution for runework, reaping, and Well exchanges.

## Gameplay XP

The amounts below are raw XP before Adapt's gameplay modifiers. Each
repeat budget is a five-minute per-player window for that activity.
First awards have one durable receipt. Failed recipes, creative and fake
players, and unattributed automation receive no personal XP.

| Activity and hook | Raw XP |
| --- | --- |
| First qualifying discovery | 20 once |
| Forge craft or smelt of a curated progression result | 9 once per distinct item |
| Obtained spirit or first carried spirit reconciled from inventory | 12 once |
| Native flying spirit collection | 3 per collected entity, capped at 90 per window |
| Malum scythe kill | 18 once plus 7 for the first kill and each later hostile kill, capped at 105 repeat XP per window |
| Native Spirit Altar output from player-supplied input | 22 once plus 13 per craft, capped at 156 per window |
| Native Spirit Crucible output from a player-supplied impetus | 24 once plus 15 per craft, capped at 150 per window |
| Successful Runic Workbench craft | 18 once plus 10 per craft, capped at 120 per window |
| Successful Runewood Totem Rite | 18 once plus 11 per rite, capped at 110 per window |
| Successful corrupted Soulwood Totem Rite | 24 once plus 14 per rite, capped at 112 per window |
| Successful Weeping Well exchange for the player who threw the offering | 26 once plus 16 per exchange, capped at 128 per window |
| Native Soul Ward absorption | 12 once |

## Malyk adaptations

Earn each unlock yourself, with or without the Journal open. Ranks cost
3, 3 and 4 Knowledge before modifiers. Each power uses one Power at any
rank. Tap **Adapt action** (`;` by default). Alt cycles actions and Ctrl
toggles the hint when held with that key. Ordinary item use stays separate.

| Power and save key | Unlock | I | II | III |
| --- | --- | --- | --- | --- |
| Reaper's Hook · `scythecraft` | Kill a mob with a Malum scythe | Throw it 14 blocks to gather loose spirits. Costs 1 durability. | Drag back the first monster you hook. | Crouch with a spirit in your off hand to spend it on a second sweep. Aim again as the blade returns. |
| Soul Chorus · `infusion_rhythm` | Finish a Spirit Altar recipe | Place the main ingredient yourself. Tap with your Spirit Pouch to supply the missing spirits. Crouch to cycle recipes. | Keep hunting within 64 blocks. The altar takes only what it needs for 5 minutes. | The finished item comes back to you. |
| Borrowed Impetus · `steady_focus` | Focus an impetus in a Spirit Crucible | Within 30 seconds of a hostile spell hitting you, aim at a monster within 24 blocks and tap with an impetus. Costs 1 durability. | Hold a Malum staff offhand to store the spell instead. Tap with the staff to fire it once. | Crouch and aim at solid ground to set a 1-minute trap. Stay within 16 blocks. The trap answers the next hostile cast within 8 blocks. |
| Ward Break · `wardweaver` | Let Soul Ward absorb a hit | When the ward breaks, knock attackers within 6 blocks back. | Catch up to 12 incoming shots over 2 seconds. | When your ward returns, fire the shots back at their attackers. |
| Palimpsest · `careful_etching` | Etch a rune at a Runic Workbench | Tap at the bench with one rune in each hand to pair them. Tap with the pair to flip. Crouch at the bench with an empty off hand to separate them. | The first equipped pair flips when your ward breaks. | Crouch and tap away from the bench to link or unlink a pair. All linked pairs flip when your ward returns. |
| Well of Tears · `void_temper` | Throw a successful offering into a Weeping Well | Aim at the ground and spend one valid offering to catch up to 12 hostile spells in a 3-block radius for 30 seconds. Stay within 24 blocks. | Stand in the pool and tap with an empty hand to drink it and refill Soul Ward. | Crouch instead to rain captured spells on monsters within 10 blocks. |

Wait for the scythe to return before throwing again. You can keep one altar
link, one trap and one pool at a time. No other cooldown applies. Spell
echoes carry damage (up to 40) and effects such as fire, Wither or Levitation.
They don't copy explosions or terrain damage. Arrows count for Ward Break,
not Well of Tears.

## Tiered rewards

Each table is one weighted roll on claim. The chapter offers 658 manual
Malyk XP, 112 Malyk Knowledge and one permanent Adapt Power. **The Edge
of Deliverance** pays the Power after the personal successful endgame
infusion. The two late weapon paths have useful fixed restocking rewards.

| Tier and earliest linked quest | Choice × count (weight) |
| --- | --- |
| Common · The Work of a Reaper, after a scythe kill and spirit collection | Processed Soulstone ×6 (5), Runewood Log ×8 (4), Wicked Spirit ×4 (4), Earthen Spirit ×4 (3) |
| Rare · Weave a Second Defence, after Soulstained steel, stone and ward activation | Soulstained Steel Ingot ×4 (5), Processed Soulstone ×16 (3), Wicked Spirit ×12 (3), Twisted Rock ×12 (4) |
| Epic · The Edge of Deliverance, after successful personal Edge infusion | Malignant Pewter Ingot ×5 (5), Null Slate ×20 (4), Eldritch Spirit ×20 (3), Malignant Lead ×16 (4) |

The Common roll tops up starter inputs already within reach. Rare stocks
ingredients used to create the armour. Epic funds another Void project
after the player has acquired those materials to produce the Edge.

## Quest and reward ledger

| Quest | Journal prerequisites | Evidence | XP / Knowledge / Power | Other rewards | Encyclopedia Arcana or Esoterica entry |
| --- | --- | --- | --- | --- | --- |
| Something in the Soul (`7A9A000000000100`) |  | `discovery` | 0 / 0 / 0 | — | `introduction` |
| Ore Out of Phase (`7A9A000000000200`) | Something in the Soul | `item:processed_soulstone` | 7 / 1 / 0 | minecraft:coal ×4 | `soulstone` |
| The Amber Canopy (`7A9A000000000300`) | Something in the Soul | `item:runewood_log` | 7 / 1 / 0 | minecraft:glass_bottle ×4 | `runewood` |
| A Blade for Two Worlds (`7A9A000000000400`) | Ore Out of Phase | `item:crude_scythe` | 9 / 1 / 0 | minecraft:iron_ingot ×3 | `scythes` |
| The Work of a Reaper (`7A9A000000000500`) | A Blade for Two Worlds | `reap`, `spirit` | 11 / 2 / 0 | Common roll | `primary_arcana` |
| Count the Lights (`7A9A000000000600`) | The Work of a Reaper | `item:spirit_pouch` | 9 / 1 / 0 | Runewood Log ×4 | `spirit_crystals` |
| What the Body Leaves (`7A9A000000000700`) | The Work of a Reaper | `item:rotting_essence`, `item:grim_talc` | 11 / 2 / 0 | — | `esoteric_reaping` |
| Four Ways to Read a Soul (`7A9A000000000800`) | The Work of a Reaper | `item:aerial_spirit`, `item:aqueous_spirit`, `item:earthen_spirit`, `item:infernal_spirit` | 10 / 2 / 0 | minecraft:bread ×4 | `elemental_arcana` |
| Set a Table for Spirits (`7A9A000000000900`) | Ore Out of Phase, The Amber Canopy | `item:spirit_altar`, `item:runewood_item_pedestal` | 10 / 2 / 0 | Runewood Planks ×8 | `spirit_infusion` |
| First Infusion (`7A9A000000000A00`) | Set a Table for Spirits, The Work of a Reaper | `infusion` | 14 / 2 / 0 | Processed Soulstone ×6 | `spirit_infusion` |
| Metal Between Worlds (`7A9A000000000B00`) | First Infusion | `item:soul_stained_steel_ingot` | 13 / 2 / 0 | minecraft:iron_ingot ×6 | `spirit_metals` |
| Gold, Receptive to Arcana (`7A9A000000000C00`) | First Infusion | `item:hallowed_gold_ingot` | 11 / 2 / 0 | minecraft:quartz ×5 | `spirit_metals` |
| Stone of Opposite Natures (`7A9A000000000D00`) | First Infusion | `item:tainted_rock`, `item:twisted_rock` | 12 / 2 / 0 | minecraft:stone ×12 | `spirit_stones` |
| The Soulstained Edge (`7A9A000000000E00`) | Metal Between Worlds | `item:soul_stained_steel_scythe` | 14 / 2 / 0 | Processed Soulstone ×5 | `soulstained_scythe` |
| Weave a Second Defence (`7A9A000000000F00`) | Metal Between Worlds, Stone of Opposite Natures | `item:soul_stained_steel_chestplate`, `ward` | 15 / 3 / 0 | Soulstained Steel Ingot ×2, Rare roll | `soulstained_armor` |
| Weft and Spirit (`7A9A000000001000`) | Metal Between Worlds | `item:spirit_fabric`, `item:weavers_workbench` | 10 / 2 / 0 | — | `spirit_fabric` |
| Trinkets that Listen (`7A9A000000001100`) | Gold, Receptive to Arcana | `item:gilded_ring` | 10 / 2 / 0 | — | `reactive_trinkets` |
| Letters into Stone (`7A9A000000001200`) | Gold, Receptive to Arcana | `runework` | 14 / 3 / 0 | Runewood Tablet ×2 | `runeworking` |
| Make the Protection Wearable (`7A9A000000001300`) | Letters into Stone | `item:rune_of_warding` | 10 / 2 / 0 | Earthen Spirit ×5 | `rune_of_warding` |
| An Obelisk at Every Corner (`7A9A000000001400`) | Stone of Opposite Natures | `item:runewood_obelisk` | 10 / 1 / 0 | Runewood Log ×4 | `altar_acceleration` |
| A Furnace with an Opinion (`7A9A000000001500`) | Stone of Opposite Natures | `item:spirit_crucible`, `item:alchemical_impetus` | 12 / 3 / 0 | Hex Ash ×4 | `spirit_focusing` |
| The First Focus (`7A9A000000001600`) | A Furnace with an Opinion | `focusing` | 15 / 2 / 0 | Arcane Spirit ×4 | `spirit_focusing` |
| More Than an Ore (`7A9A000000001700`) | The First Focus | `item:iron_impetus`, `item:iron_node` | 14 / 2 / 0 | Earthen Spirit ×4 | `focus_metals` |
| Put a Tune to It (`7A9A000000001800`) | The First Focus | `item:spirit_catalyzer`, `item:tuning_fork` | 12 / 2 / 0 | — | `crucible_augmentation` |
| When the Impetus Cracks (`7A9A000000001900`) | More Than an Ore | `item:repair_pylon` | 11 / 2 / 0 | Tainted Rock ×6 | `arcane_restoration` |
| Raise the First Totem (`7A9A000000001A00`) | First Infusion | `item:runewood_totem_base` | 11 / 2 / 0 | Runewood Log ×6 | `totem_magic` |
| Rite of First Resonance (`7A9A000000001B00`) | Raise the First Totem | `rite` | 14 / 3 / 0 | Arcane Spirit ×4 | `managing_totems` |
| Arcana Unchained (`7A9A000000001C00`) | Rite of First Resonance | `item:blighted_gunk` | 14 / 2 / 0 | Runewood Log ×6 | `arcane_rite` |
| The Crooked Grove (`7A9A000000001D00`) | Arcana Unchained | `item:soulwood_log` | 13 / 2 / 0 | minecraft:bone_meal ×5 | `soulwood` |
| A Rite Reversed (`7A9A000000001E00`) | The Crooked Grove | `eldritch_rite` | 17 / 3 / 0 | Soulwood Log ×5 | `corrupted_resonance` |
| What the Night Leaves (`7A9A000000001F00`) | What the Body Leaves | `item:astral_weave`, `item:warp_flux` | 12 / 2 / 0 | — | `esoteric_reaping` |
| A Fire from Runewood (`7A9A000000002000`) | The Amber Canopy | `item:arcane_charcoal` | 8 / 1 / 0 | Runewood Log ×4 | `runewood` |
| Light in Hand (`7A9A000000002100`) | First Infusion | `item:lamplighters_tongs`, `item:spirit_mote` | 9 / 1 / 0 | Aerial Spirit ×4 | `mote_making` |
| A Blade with a Past (`7A9A000000002200`) | The Crooked Grove, The Soulstained Edge | `made/tyrving` | 16 / 3 / 0 | Twisted Rock ×8 | `tyrving` |
| Something Answers Below (`7A9A000000002300`) | First Infusion | `well` | 18 / 3 / 0 | Processed Soulstone ×5 | `void.the_weeping_well` |
| The Other Encyclopedia (`7A9A000000002400`) | Something Answers Below | `item:encyclopedia_esoterica` | 10 / 2 / 0 | — | `chronicles_of_the_void` |
| Three New Reagents (`7A9A000000002500`) | Something Answers Below | `item:null_slate`, `item:malignant_lead`, `item:void_salts` | 14 / 3 / 0 | Hex Ash ×4 | `void.material_study_null_slate` |
| What Brilliance Remembered (`7A9A000000002600`) | Something Answers Below | `item:mnemonic_fragment`, `item:auric_embers` | 13 / 2 / 0 | Chunk of Brilliance ×3 | `void.material_study_mnemonic_fragment` |
| A Shape that Should Not Fit (`7A9A000000002700`) | Something Answers Below | `item:anomalous_design`, `item:complete_design`, `item:fused_consciousness` | 13 / 2 / 0 | minecraft:iron_ingot ×6 | `intricate_assembly` |
| A Device on the Other Side (`7A9A000000002800`) | Something Answers Below, Stone of Opposite Natures | `item:the_vessel` | 16 / 3 / 0 | Null Slate ×3 | `the_device` |
| A Crystal of Absence (`7A9A000000002900`) | Something Answers Below | `umbral` | 16 / 3 / 0 | — | `void.umbral_arcana` |
| A Tablet that Unwrites (`7A9A000000002A00`) | Three New Reagents, Letters into Stone | `item:void_tablet` | 13 / 2 / 0 | Tainted Rock Tablet ×2 | `void.runes` |
| Bend the Alphabet (`7A9A000000002B00`) | A Tablet that Unwrites | `item:rune_of_spell_mastery` | 15 / 3 / 0 | Void Salts ×3 | `void.rune_of_spell_mastery` |
| Alloy of the Impossible (`7A9A000000002C00`) | Three New Reagents | `made/malignant_pewter_ingot` | 18 / 3 / 0 | Null Slate ×5 | `void.malignant_pewter` |
| Wear the Stronghold (`7A9A000000002D00`) | Alloy of the Impossible, Weave a Second Defence | `item:malignant_stronghold_chestplate` | 17 / 3 / 0 | Malignant Pewter Plating ×3 | `void.malignant_stronghold_armor` |
| The Weight of Worlds (`7A9A000000002E00`) | Alloy of the Impossible | `made/weight_of_worlds` | 18 / 3 / 0 | Mnemonic Fragment ×4 | `void.weight_of_worlds` |
| The Edge of Deliverance (`7A9A000000002F00`) | Alloy of the Impossible, The Soulstained Edge | `made/edge_of_deliverance` | 20 / 4 / 1 | Malignant Pewter Ingot ×3, Epic roll | `void.edge_of_deliverance` |
| Memory as a Focus (`7A9A000000003000`) | What Brilliance Remembered | `item:mnemonic_hex_staff` | 15 / 3 / 0 | Mnemonic Fragment ×4 | `void.staves_as_foci` |
| A Different Kind of Blaze (`7A9A000000003100`) | Memory as a Focus | `item:staff_of_the_auric_flame` | 15 / 2 / 0 | Auric Embers ×3 | `void.material_study_auric_embers` |
| Aiming at the Arcana (`7A9A000000003200`) | Memory as a Focus, Alloy of the Impossible | `item:erosion_scepter` | 15 / 2 / 0 | Mnemonic Fragment ×4 | `void.erosion_scepter` |
| The Void Looks Back (`7A9A000000003300`) | Bend the Alphabet | `item:necklace_of_the_watcher` | 15 / 2 / 0 | — | `void.necklace_of_the_watcher` |
| Cloth for a Soulhunter (`7A9A000000003400`) | Weft and Spirit | `item:soul_hunter_robe` | 12 / 2 / 0 | Spirit Fabric ×3 | `soulhunter_gear` |

## Journal layout

The background Forge client opened the native Encyclopedia Arcana,
enrolled a fresh player, and exposed the welcome and its next options.
The fixture staged complete task progress to review the fully explored
chapter at fit-to-view and the infusion cluster at playing zoom. It also
checked the quest’s native altar icon, the Malyk Codex reward icon and
display name, and the styled headings and steps. [New player welcome](malum/welcome.jpg) · [Chapter overview](malum/overview.jpg) · [Infusion at playing zoom](malum/alchemy.jpg) · [Quest detail](malum/detail.jpg)

## Forge playtest

`MalykIntegration` uses two players on a disposable Forge server. It checks
personal unlocks, XP, purchases, all three ranks and disabled powers. It
uses Malum's scythe damage, altar, crucible, ward, workbench, Curios slots
and Well exchanges. It also checks protected drops, excess spirits, item
data on both rune faces, saved staff charges and friendly shots.

Earlier chapter checks confirmed that Codex use, a starter craft, accepted
altar input and native spirit pickup revealed Malum. An unread dropped
book and raw finds left it hidden. Anonymous altar output paid no personal
credit. The spirit test hit its repeat XP cap.

The dedicated fixture ran the actual Edge of Deliverance infusion and used
its receipt for the capstone. It staged the other quests' progress to
check the full reward ledger. FTB Quests rolled each tier, correctly
required separate Malyk enrollment from a teammate, paid Knowledge and
capstone Power on claim, and rejected a duplicate Knowledge claim.
Restarting the actual server preserved enrollment, a purchased rank,
and the manual XP claim. Deliberate skill removal also survived the restart.

The minimal integrated client logged the same Forge config shutdown
exception previously observed in the Embers fixture, after it captured the
Journal and saved the world.

## Loading screen tips

The [Malum tips](../../minecraft/kubejs/assets/auram/tips/malum) cover
the six powers, reaping, infusion, wards, focusing, totems and Well trades.
