# Thaumcraft progression in Auram

Thaumcraft is the Journal chapter. These powers use the research and
apparatus in Thaumaturge 1.1.28 for Forge 1.20.1.
Auram adds the **Thaumaturge** Adapt line (`auram:thaumaturge`) with a
Thaumonomicon icon and muted violet (`#9367C8`). The description points
players toward aura, essentia and the Outer Lands. FTB Quests is 2001.4.17.

The Thaumonomicon is the authority for recipes, stages and observations.
Its text is authored in the port’s
[English research entries](https://github.com/AuramMods/Thaumaturge/blob/8357b1dbf/src/main/java/com/leclowndu93150/thaumaturge/data/lang/ResearchTextEn.java)
and [additional guide text](https://github.com/AuramMods/Thaumaturge/blob/8357b1dbf/src/main/java/com/leclowndu93150/thaumaturge/data/lang/TTEnglishProvider.java).
The pack’s `config/thaumaturge/aspect_index.json` supplies its item-to-aspect
index. Thaumic Energistics activates alongside the installed AE2. The main
path also works independently of that optional research tab. Server settings
control behaviors such as whether a player needs to sleep for Strange Dreams
and whether labyrinth encounters are available on Peaceful.

## Main branches

```mermaid
flowchart TD
    C[Crystal discovery] --> D[Strange Dreams] --> T[Thaumonomicon]
    T --> F[First Steps]
    T --> N[Read the Aura Nodes]
    F --> R[Research expertise and mastery]
    F --> A[Alchemy]
    A --> H[Hedge alchemy and taint remedies]
    A --> M[Brass and thaumium]
    M --> S[Smeltery and alembics]
    S --> J[Warded jars and tubes]
    J --> X[Centrifuge and thaumatorium]
    J --> AE[Optional Thaumic Energistics]
    M --> I[Artifice]
    I --> K[Devices and mirrors]
    I --> B[Infernal furnace and bellows]
    A --> V[Auromancy]
    V --> W[Wands and foci]
    V --> Q[Recharge and node network]
    A --> U[Infusion]
    U --> P[Successful infusion]
    U --> G[Stabilizers, gear and runes]
    I --> L[Golemancy]
    V --> L
    U --> L
    L --> LL[Clockwork minds, seals and logistics]
    V --> E[Eldritch unlock]
    Cult[Scan cultist and obtain Crimson Rites] --> E
    Seed[Scan a Void Seed] --> E
    M --> E
    E --> O[The Oculus and Outer Lands]
    O --> Y[Labyrinth and Primordial Pearl]
    E --> AF[Void smelting and advanced furnace]
    X --> AF
    W --> PR[Primal staff and major foci]
    E --> PR
    Y --> PR
```

- **Basics and research.** Crystal discovery follows a natural break or an
  item pickup. A dream journal teaches Salis Mundus. Dust a bookshelf for
  the Thaumonomicon and a crafting table for the Arcane Workbench. The early scan
  and Theory loop begins here, while Research Expertise, Mastery and
  Duplication form a side branch. See First Steps and Research.
- **Alchemy.** Crucible catalysts yield Nitor, tallow, metallurgy and
  utility recipes. Salts, soap, the spa and Ethereal Bloom cover player
  Warp management and taint. Alumentum and brass lead to smelting. The
  furnace and alembic separate essentia into jars. Tubes lead to suction
  routing, crystallizing, centrifuging and automated crucible chemistry.
  Void smelting later opens the advanced furnace. See Metallurgy, Warded
  Jars, Essentia Tubes and Thaumatorium.
- **Artifice.** Brass and the Machina/Sensus observations open goggles,
  mechanisms, lighting and redstone instruments. The furnace and bellows
  form one branch. Dioptra, crafting and vis machinery, mirrors, shields,
  lamps, warding and the bore form other projects. Artifice intersects
  Infusion and Auromancy for the more complex devices.
- **Auromancy.** Movement observations unlock wands and foci. Tapping and
  preserving nodes, charging equipment and transduction form a supply
  branch. Material rods and caps lead to sceptres and staves. The
  Focal Manipulator branch teaches casting forms, effects and modifiers
  in successively larger patterns. Elemental rods, Eldritch research
  and infusion converge at the Primal Staff. Greater Foci require the
  Primordial Pearl study.
- **Infusion.** Discover Auram/Praecantatio, collect Infusion Theory and
  Observation, and build a Runic Matrix. Balance the pedestals and supply
  essentia. Stabilization, boosting and alternate altars support further
  infusions. The gear route leads to movement equipment, fortress and
  elemental equipment, runic enchantment and charms.
- **Golemancy.** Artifice, Auromancy, Infusion and scanning a golem open
  the section. The press, materials and minds determine chassis
  capabilities. Seals drive collection, storage and provision, along
  with harvesting, guarding and other work. Advanced minds, movement
  parts and logistics turn a single golem into a maintained workshop.
- **Eldritch.** Scan a cultist and obtain Crimson Rites. Scan a Void Seed,
  study Eldritch Observation and build toward the Oculus. Four Eyes and
  sustained wand vis open an intact obelisk. Explore the Outer Lands,
  scan local growth and follow the tablet, lock and guardian trial to a
  protected reliquary. Study a recovered Primordial Pearl. The pearl
  also has other acquisition routes. Related branches cover rift disposal,
  void extraction, void gear, ancient nodes and linked books.
- **Thaumic Energistics.** The AE2 branch links quartz, essentia cells,
  storage and transport to the main workshop. It extends through
  automation, wireless access, golem connections, vis and an infusion
  provider. These nodes sit beside essentia processing in the Journal.

## Progress evidence and rewards

Thaumaturge records the first crystal discovery when a player breaks a
cluster or picks up an essentia crystal. The Journal reveals the chapter
when its welcome task sees that saved discovery, including on existing
saves. The Journal follows FTB's team visibility rules. AuramCore assigns
the skill when each player makes their own discovery. Existing
assignments are kept, and a manual withdrawal is still honored. Research tasks read each
player’s native persistent research through `PlayerResearchAccess` on
the server. Flexible progression records qualifying evidence from other
branches before their Journal connections are complete. Adapt XP,
Knowledge, Power, items and rolls are all manual claims.

The successful infusion task listens to Thaumaturge’s public
`InfusionCraftedEvent`. It records one successful completion for the
online initiating player. A player with a finished altar from before the
update can run an infusion again to establish success. The Primal Staff
quest requires its research and accepts possession of the crafted core,
including an existing or shared core. The quest tracks the core itself.

Common rolls start after First Steps and only contain early arcane stone
or Salis Mundus. Rare rolls start after a completed infusion, so jars and
pedestals can expand an established altar. Epic rolls start after the
capstone convergence and provide void metal, thaumium, brass or a large
pedestal bundle. None of these entries provides the matrix, furnace,
research, realm entry or a first Primordial Pearl. The overall capstone
guarantees a spare Pearl after the player’s team already earned that
study, plus void metal and one point of permanent Adapt Power.

## Thaumaturge adaptations

Tap **Adapt action** (`;` by default) to use the selected power. Hold Alt
and tap to cycle, or Ctrl and tap to hide or show hints. On Mac, use
Option and Command. Crouch and tap for the alternate action, not to cycle.

Earn each unlock yourself. The Journal can stay closed. Ranks cost 3, 3
and 4 Knowledge before modifiers. Each adaptation takes one Power slot,
regardless of rank. These powers add no cooldown. Save keys stay under
`auram:thaumaturge/`. Thaumic Sense has only two ranks.

| Power and save key | Personal unlock | I | II adds | III adds |
| --- | --- | --- | --- | --- |
| Thaumic Sense `thaumic_sense` | Discover a vis crystal. | See Revealing overlays without goggles. You still need the gear for its discounts. | Finish First Steps to buy II. Toggle Flux Radar on the map and minimap independently of Fallout Survey. Scan new finds as you discover them and 60% of remaining eligible finds each minute, rounded up. | No third rank. |
| Warp Vessel `deep_fortitude` | Experience Warp. | Hold one empty, unlabeled Warded Jar in your offhand. It catches up to 10 temporary Warp. Other Warp still reaches you. | Tap to spend 1 stored Warp and stop the next Warp event. You can hold one ward. | Crouch and tap to shatter the charged jar. Nearby monsters in sight flee for 5 seconds within 8 blocks. |
| Matrix Brake `steady_hand` | Finish an infusion. | Aim at the Matrix and tap to mark unstable positions and unmatched pedestals. | Hold a wand and tap during your infusion to pause for 10 seconds. Pay 0.5 vis of each primal. Tap again to resume early. | Crouch and tap with a matching spare in your offhand. Keep it there to replace one ejected ingredient. Stay within 16 blocks. |
| Essentia Accountant `essentia_accountant` | Finish Warded Jars and Labels. | Use `/auram essentia pin <recipe> <aspect>` for a known infusion. Look at a jar or Matrix to count labeled jars within 8 blocks. | Omit the aspect to see all shortages. Use `/auram essentia clear` to unpin. | Aim a Golem Bell at storage and tap to send an idle golem for a missing labeled jar. Repeat for another jar. |
| Flux Siphon `primal_conservation` | Research a Recharge Pedestal and craft or place one. | Hold a wand in your main hand and one empty, unlabeled Warded Jar in your offhand. Tap to draw up to 5 local Flux for 0.5 vis of each primal. The jar holds 40 Flux. | Aim at a Recharge Pedestal and tap to put the jar there and draw from its chunk and eight loaded neighbors. Tap again for another paid draw. | Hold the charged jar in your offhand and the wand in your main hand. Aim at a monster within 16 blocks, crouch and tap. The bolt spends all stored Flux and halves its magic damage for 10 seconds. |
| Golem Foreman `golem_foreman` | Finish Golem Logistics. | Aim a Golem Bell at your stuck golem and tap to see the reason. | Aim at a walkable detour and tap to retry the route. | Crouch and tap the detour to teach it to your golems on that route for 1 minute. |
| Rift Cartographer `rift_cartographer` | Return from the Outer Lands. | Scan a flux rift with a Thaumometer. Hold a compass to see its bearing. Tap to cycle through up to 16 surveys. | Scan again to see how its size changed. | Crouch and tap with a compass to toggle an alarm. It rings and marks growth while the rift is loaded in your dimension. |

**Reach a distant chunk with Flux Siphon II.** Put a Mana Prism against
one side of a single Recharge Pedestal, toward the dirty chunk. Fit a
Mana Lens in the prism and leave the redstone off. With Mana Steward III
and a Wand of the Forest, tap Adapt action at a bare Mana Spreader, then
at the prism. Once the burst hits, you or a friend with Flux Siphon II
have 20 seconds to draw from the pedestal. One draw reaches two chunks
in that direction first. Keep the path loaded. The burst buys reach only:
the wand still pays 0.5 vis of each primal and the jar still holds 40 Flux.

Thaumic Sense uses Adapt’s server-side discovery events, including
validated pickups, contents of opened chest menus, and blocks and mobs
in view. Historical scans share Thaumaturge’s native item and creature
scan keys. Old block and entity IDs supply base aspects. Aura nodes and
variant-dependent research still require a live subject. Thaumaturge’s
normal component-aspect prerequisites and scan rules apply to both.

## Adaptation checks

The isolated Forge server checked the First Steps gate, Warp capture,
one-use ward, jar break, and a Flux draw from 12 to 7. An empty wand
paid nothing and took nothing. The pedestal drew from a neighboring
chunk, and firing at a zombie consumed the stored Flux. These checks
used staged research. Two reduced-pack clients showed Flux and Fallout
together on the map and minimap, with shaders on and off. Refunding
Thaumic Sense removed Flux without hiding Fallout. Full-pack client
verification remains separate.

`FluxLensIntegration` checked solo and shared draws on a full-pack Forge
server. A Mana Spreader paid for a burst and the prism consumed it. A jar
at 38 Flux drew only 2 more from two chunks away. The wand paid 0.5 vis
of each primal. An empty wand and a full jar each blocked the draw.
The extra reach ended after one draw, after 20 seconds or when the
player broke the prism.

Build the [gameplay fixture](../adapt-coverage.md#run-the-gameplay-checks)
in AuramMagicProgression with `-PauramGameplaySources="$PWD/src/fluxLensTest/java"`.
Use `--playtest fluxlens` with matching candidate jars.

The loading tips live in `minecraft/kubejs/assets/auram/tips/thaumaturge/`.

## Future welcome gates and XP hooks

1. Reveal it on receiving Strange Dreams or the Thaumonomicon. This is
   a stronger commitment signal and would leave initial crystal hints to
   the future main chapter.
2. Accept either a future main-chapter “Investigate the Crystals” milestone
   or existing Thaumonomicon discovery. This keeps self-directed play and
   also gives the main chapter a visible route. Optional later mods can ask
   for a modest Thaumaturge level alongside their own discovery.
3. Visiting the Outer Lands makes sense for a future advanced chapter or
   an Eldritch reveal. It comes after too much Thaumcraft to open the
   introductory chapter.

## Gameplay XP

| Action | Base Thaumaturge XP | Attribution and repeat limit |
| --- | --- | --- |
| Thaumometer scan | 3 per aspect point actually gained | Scan owner. The native scan and aspect pool rules govern repeat gains. |
| Arcane Workbench or Arcane Crafting Terminal | 14 | Crafter, after a successful root transaction. Up to 240 XP per five-minute window. |
| Runic Matrix infusion | 40 | Player recorded on the finished infusion. Up to 240 XP per window. |
| Crucible alchemy | 8 plus 1 per 4 essentia consumed, capped at 20 | Crafter. Shares the 240-XP alchemy budget with the Thaumatorium. |
| Thaumatorium job | 12 | The recipe's attributed player when the batch completes. Shares the Crucible budget. |
| Mine an aspect crystal | 5 | Miner. Up to 60 XP per window. A first crystal can also discover the skill. |
| Defeat a hostile Thaumaturge mob | 8, 16, or 32 | Attributed killer. Higher tiers start at 40 and 100 max health. Up to 120 XP per window. |

These are raw Adapt gameplay amounts for personally assigned, eligible
survival players. An unsuccessful craft or scan that yields no aspect
points pays zero. Journal milestones pay a smaller separate XP bonus and
provide the line's primary supply of Adapt Knowledge.

AuramCore 1.0.114 was verified on headless Forge with the installed
Thaumaturge and Adapt jars. The fixture exercised native crystal mining,
a 27-point scan and repeat scan, Crucible crafting, a hostile mob defeat,
and the Arcane Workbench's preview and committed craft. It also exercised
the successful and denied infusion payouts through the native completion
event. The server loaded all 52 quests and processed manual XP and
Knowledge claims on a representative quest.

## FTB Quests research and aspect fields

Add the **Thaumcraft Milestone** task in the editor, or use the following
task fields with a stable FTB object ID.

```snbt
{type: "auram:thaumcraft_research", research: "thaumaturge:infusion"}
{type: "auram:thaumcraft_research", research: "thaumaturge:gotcrystals", discovered: 1b}
```

By default the task checks completed research. `discovered: 1b` accepts
the saved knowledge flag, for visits and scans the mod stores that way.
The task reads durable Thaumaturge research on the server and works in
any chapter. Use a completed milestone quest as a dependency elsewhere.
Choose linear progression on a dependent quest when its tasks should
wait for that requirement. Flexible progression lets early gameplay count.

Add the **Thaumcraft Aspect Points** reward to credit a specific native
research pool. Give each reward its own stable ID.

```snbt
{type: "auram:thaumcraft_aspect", aspect: "thaumaturge:ordo", amount: 4, auto: "disabled"}
```

Use an aspect from the loaded Thaumaturge registry and a positive amount.
The reward adds the specified points to the claimant’s Thaumonomicon
pool. Each player claims independently. A player who has yet to discover
that aspect can return and claim after discovering it. An unknown aspect
ID or invalid quantity leaves the claim pending. The claimant’s saved
receipt prevents a second grant after switching teams.

The chapter gives small primal notes for workshop and golem milestones.
Infusion and the Pearl study also offer compound points once the player
has discovered Praecantatio or Alienis. The book still handles the
corresponding scans, research stages and unlocks.

## Journal playtest

The overview and workshop detail show the player view with editing disabled.
The first render exposed intersecting connectors through the infusion branch.
The final layout moves the upper Artifice nodes and the Primal Staff and
omits three long sets of cross-branch connector lines. The dependencies
remain visible in the individual quest panels.

- [Full chapter in the Journal](thaumaturge/overview.jpg)
- [Workshop branches at playing zoom](thaumaturge/workshops.jpg)

An isolated Forge client recognized saved discovery before opening the
Journal, assigned Thaumaturge and recorded an out-of-order Warded Jars
task. That task waited for its Journal predecessors. A dedicated Forge
fixture claimed each of the three reward tiers, tested personal claims
for a late-joining teammate, and reloaded the original assignment,
capstone and reward receipt after restart. In a second world with the
same Adapt profile, a real client completed the welcome automatically and
claimed the First Instruments reward through the Journal packet. The
Thaumonomicon pool received exactly four Ordo points. The dedicated
fixture also held an undiscovered compound reward pending, credited it
after discovery and confirmed the saved receipt prevented a second grant
after restart. Tests used Thaumaturge 1.1.16, Adapt 3.0.0 and FTB Quests
2001.4.17.

A second Journal playtest with the release jars verified the first
crystal reveal, the immediate quest frontier, and the exact tooltip
and icon for each side of Raise the Matrix. The task uses Thaumaturge
research art and says to read below. The reward in that capture displays the Thaumaturge name and Thaumonomicon icon.
[Raise the Matrix detail](thaumaturge/quest-detail.jpg)

## Journal milestones and payouts

| Journal quest (ID) | Map position | Evidence | Journal predecessors | XP / Knowledge / Power | Items and table |
| --- | --- | --- | --- | --- | --- |
| The Beginning of Thaumcraft (`7A4A000000000100`) | 0, -12 | Saved crystal discovery | Open | 0 / 0 / 0 | paper:4 |
| A Glint in the Stone (`7A4A000000000200`) | 0, -9.5 | Known gotcrystals | The Beginning of Thaumcraft | 5 / 0 / 0 | — |
| Strange Dreams (`7A4A000000000300`) | 0, -7 | Known gotdream | A Glint in the Stone | 7 / 0 / 0 | — |
| The Thaumonomicon (`7A4A000000000400`) | 0, -4.5 | Known gotthaumonomicon | Strange Dreams | 10 / 0 / 0 | — |
| First Instruments (`7A4A000000000500`) | 0, -2 | first_steps | The Thaumonomicon | 14 / 1 / 0 | salis_mundus:2, Common, 4 ordo points |
| A Working Theory (`7A4A000000000600`) | -4, -5 | research_expertise | First Instruments | 14 / 1 / 0 | paper:12 |
| A Library of Methods (`7A4A000000000700`) | -7, -5 | research_duplication | A Working Theory | 24 / 2 / 0 | paper:16 |
| Read the Aura (`7A4A000000000800`) | 4, -5 | nodes | First Instruments | 10 / 0 / 0 | — |
| Fire Beneath the Crucible (`7A4A000000000900`) | 0, 1 | base_alchemy | First Instruments | 16 / 1 / 0 | salis_mundus:2, 4 ignis points |
| Hedge Alchemy (`7A4A000000000A00`) | -8, 0 | hedge_alchemy | Fire Beneath the Crucible | 17 / 1 / 0 | candle_white:4 |
| A Boundary for Taint (`7A4A000000000B00`) | -11, -1.5 | ethereal_bloom | Hedge Alchemy | 17 / 1 / 0 | — |
| Brass and Thaumium (`7A4A000000000C00`) | -4, 1 | metallurgy | Fire Beneath the Crucible | 19 / 1 / 0 | ingot_brass:4 |
| Essentia by the Jar (`7A4A000000000D00`) | -4, 4 | warded_jars | Brass and Thaumium | 20 / 1 / 0 | jar_normal:2, 4 aqua points |
| Pressure in the Tubes (`7A4A000000000E00`) | -7, 4 | centrifuge | Essentia by the Jar | 21 / 1 / 0 | — |
| The Patient Crucible (`7A4A000000000F00`) | -10, 4 | thaumatorium | Pressure in the Tubes | 27 / 2 / 0 | jar_normal:4 |
| A Furnace Without Fuel (`7A4A000000001000`) | -13, 4 | advanced_alchemical_furnace | The Patient Crucible | 44 / 3 / 0 | ingot_thaumium:16, jar_normal:8 |
| Goggles and Gears (`7A4A000000001100`) | -4, -2 | base_artifice | Brass and Thaumium | 19 / 1 / 0 | ingot_brass:3 |
| Measure the Workshop (`7A4A000000001200`) | -7, -2 | dioptra | Goggles and Gears | 19 / 1 / 0 | — |
| The Infernal Furnace (`7A4A000000001300`) | -10, -5 | infernal_furnace | Goggles and Gears | 22 / 1 / 0 | stone_arcane:12 |
| Across the Glass (`7A4A000000001400`) | -10, -2 | mirror | Measure the Workshop | 24 / 1 / 0 | — |
| A Bore of Your Own (`7A4A000000001500`) | -13, -3.25 | arcane_bore | Measure the Workshop | 32 / 2 / 0 | ingot_thaumium:8 |
| Raise the Matrix (`7A4A000000001600`) | 0, 4 | infusion | Fire Beneath the Crucible | 24 / 1 / 0 | — |
| Hold the Pattern (`7A4A000000001700`) | 0, 7 | Successful InfusionCraftedEvent | Raise the Matrix | 28 / 2 / 0 | jar_normal:3, candle_white:6, Rare, 4 aer points, 3 praecantatio points |
| The Weight of Symmetry (`7A4A000000001800`) | -3, 7 | infusion_stable | Raise the Matrix | 21 / 1 / 0 | — |
| Tuning the Matrix (`7A4A000000001900`) | -3, 10 | infusion_boost | Raise the Matrix | 22 / 1 / 0 | — |
| Gear That Carries Its Weight (`7A4A000000001A00`) | 3, 7 | boots_traveller | Raise the Matrix | 21 / 1 / 0 | — |
| Runes Under the Skin (`7A4A000000001B00`) | 3, 10 | runic_shielding | Gear That Carries Its Weight | 33 / 2 / 0 | pedestal_arcane:4 |
| Primal Husbandry (`7A4A000000001C00`) | 5, 6 | crystal_farmer | Raise the Matrix | 19 / 1 / 0 | — |
| Ink, Fire and Vis (`7A4A000000001D00`) | 4, 1 | base_auromancy | Fire Beneath the Crucible | 21 / 1 / 0 | — |
| Better Conduits (`7A4A000000001E00`) | 7, 1 | rod_greatwood | Ink, Fire and Vis | 17 / 1 / 0 | — |
| A Spell With Somewhere to Go (`7A4A000000001F00`) | 8, 4 | focus_projectile | Ink, Fire and Vis | 20 / 1 / 0 | — |
| Room for Another Pattern (`7A4A000000002000`) | 9, 7 | focus_advanced | A Spell With Somewhere to Go | 24 / 1 / 0 | — |
| The Greater Focus (`7A4A000000002100`) | 10, 10 | focus_primal | Room for Another Pattern | 45 / 3 / 0 | focus_3:1 |
| An Idle Wand Charges (`7A4A000000002200`) | 6, -2 | recharge_pedestal | Ink, Fire and Vis | 17 / 1 / 0 | — |
| An Answer from the Node (`7A4A000000002300`) | 9, -2 | node_transducer | An Idle Wand Charges | 29 / 2 / 0 | — |
| The Cost of Waste (`7A4A000000002400`) | 12, 0 | flux_cleanup | An Idle Wand Charges | 20 / 1 / 0 | — |
| Close What You Opened (`7A4A000000002500`) | 13, 3 | rift_closer | The Cost of Waste | 30 / 2 / 0 | — |
| Give Clay a Mind (`7A4A000000002600`) | -6, 8 | mind_clockwork | Raise the Matrix | 23 / 1 / 0 | ingot_brass:4, 4 terra points |
| A Job Worth Doing (`7A4A000000002700`) | -8.5, 9.5 | seal_store | Give Clay a Mind | 19 / 1 / 0 | — |
| A Mind With Initiative (`7A4A000000002800`) | -6, 11 | mind_biothaumic | Give Clay a Mind | 25 / 1 / 0 | — |
| A Workshop That Runs Itself (`7A4A000000002900`) | -9.5, 13 | golem_logistics | A Job Worth Doing, A Mind With Initiative | 39 / 3 / 0 | ingot_thaumium:12, ingot_brass:12 |
| What the Crimson Cult Knows (`7A4A000000002A00`) | 1, 12.5 | crimson_rites | First Instruments | 22 / 1 / 0 | — |
| A Mind Under Pressure (`7A4A000000002B00`) | -1, 14.5 | warp | What the Crimson Cult Knows | 14 / 1 / 0 | — |
| Metal From the Void (`7A4A000000002C00`) | 2.5, 15 | base_eldritch | What the Crimson Cult Knows | 29 / 2 / 0 | — |
| Working With the Rift (`7A4A000000002D00`) | 0, 17.5 | void_siphon | Metal From the Void | 25 / 1 / 0 | ingot_void:3 |
| Four Eyes in the Keystone (`7A4A000000002E00`) | 4.5, 17.5 | oculus | Metal From the Void | 30 / 1 / 0 | — |
| Beyond the Obelisk (`7A4A000000002F00`) | 6.5, 20 | outer_revelations | Four Eyes in the Keystone | 32 / 2 / 0 | — |
| A Pearl From Beyond (`7A4A000000003000`) | 9, 21.5 | Known primordial_pearl | Beyond the Obelisk | 50 / 3 / 0 | ingot_void:8, 4 alienis points |
| Hold All Six Primals (`7A4A000000003100`) | 10.5, 1 | Possess thaumaturge:staff_rod_primal and finish staff_primal | Better Conduits | 53 / 3 / 0 | ingot_void:12, pedestal_arcane:4 |
| Magister of the Arcane (`7A4A000000003200`) | -0.5, 21 | All attached quests | A Furnace Without Fuel, Runes Under the Skin, A Workshop That Runs Itself, A Pearl From Beyond, Hold the Pattern | 64 / 3 / 1 | primordial_pearl:1, ingot_void:12, Epic, 6 ordo points, 6 aer points |
| Essentia on the Network (`7A4A000000003300`) | -12.5, 9 | ae2_essentia | Pressure in the Tubes | 19 / 1 / 0 | — |
| The Network Runs an Infusion (`7A4A000000003400`) | -13, 12 | ae2_infusion | Essentia on the Network | 28 / 2 / 0 | jar_normal:4 |

Total including optional AE2 nodes is **1,244 XP, 69 Knowledge and 1 Power**, plus **39 Thaumcraft aspect points**.

## Table contents

| Tier and ID | Earliest quest | Item | Count | Relative weight |
| --- | --- | --- | --- | --- |
| Common `7A4A00000000E001` | First Instruments | `thaumaturge:stone_arcane` | 12 | 5 |
| Common `7A4A00000000E001` | First Instruments | `thaumaturge:stone_arcane_brick` | 12 | 4 |
| Common `7A4A00000000E001` | First Instruments | `thaumaturge:salis_mundus` | 2 | 2 |
| Rare `7A4A00000000E002` | Hold the Pattern | `thaumaturge:jar_normal` | 4 | 5 |
| Rare `7A4A00000000E002` | Hold the Pattern | `thaumaturge:pedestal_arcane` | 3 | 3 |
| Rare `7A4A00000000E002` | Hold the Pattern | `thaumaturge:stone_arcane` | 24 | 4 |
| Epic `7A4A00000000E003` | Magister of the Arcane | `thaumaturge:ingot_void` | 12 | 2 |
| Epic `7A4A00000000E003` | Magister of the Arcane | `thaumaturge:ingot_thaumium` | 24 | 4 |
| Epic `7A4A00000000E003` | Magister of the Arcane | `thaumaturge:ingot_brass` | 24 | 5 |
| Epic `7A4A00000000E003` | Magister of the Arcane | `thaumaturge:pedestal_arcane` | 8 | 3 |

## Installed research graph reference

Rows show parent edges and additional stage research. A parent with `@N` requires a stage. A parent with `~` is the original port’s soft link. Use the named entry in the Thaumonomicon for observations, theory, catalysts and warp costs. Entries come from the installed mod’s `data/thaumaturge/thaumaturge/research_entry` and its bundled Thaumic Energistics data.

<details>
<summary>Eldritch (13 research entries)</summary>

| Entry | Parent edges | Additional stage research |
| --- | --- | --- |
| `advanced_alchemical_furnace` | `base_eldritch`, `essentia_smelter_void` | — |
| `base_eldritch` | `metallurgy`, `unlock_eldritch` | — |
| `enter_outer_lands` | `~oculus` | — |
| `essentia_reservoir` | `base_eldritch`, `centrifuge`, `infusion` | — |
| `link_book` | `base_eldritch`, `share_book` | — |
| `oculus` | `base_eldritch`, `~eldritchmajor` | — |
| `outer_revelations` | `enter_outer_lands` | — |
| `primal_crusher` | `base_eldritch`, `elemental_tools` | — |
| `primordial_nodes` | `base_eldritch`, `primordial_pearl` | — |
| `void_robe_armor` | `base_eldritch`, `armor_fortress` | — |
| `void_shield` | `base_eldritch`, `thaumium_shield` | — |
| `void_siphon` | `base_eldritch`, `infusion` | — |
| `voidseer_pearl` | `base_eldritch`, `curiosity_band` | — |

</details>

<details>
<summary>Artifice (26 research entries)</summary>

| Entry | Parent edges | Additional stage research |
| --- | --- | --- |
| `advanced_turret` | `mind_biothaumic`, `basic_turret` | — |
| `arcane_bore` | `infusion`, `basic_turret`, `focus_break` | — |
| `arcane_ear` | `redstone_relay` | `scanned/aspect/thaumaturge/sensus` |
| `arcane_lamp` | `base_artifice` | `scanned/aspect/thaumaturge/lux` |
| `arcane_pattern_crafter` | `dioptra` | `scanned/aspect/thaumaturge/fabrico` |
| `base_artifice` | `unlock_artifice` | — |
| `basic_turret` | `mind_clockwork`, `arcane_ear` | `f_dispenser` |
| `bellows` | `infernal_furnace` | — |
| `dioptra` | `base_artifice` | `scanned/aspect/thaumaturge/auram`, `scanned/aspect/thaumaturge/sensus` |
| `flux_scrubber` | `~infusion`, `vis_relay`, `bellows`, `tubes` | — |
| `grapple_gun` | `base_artifice`, `recharge_pedestal` | — |
| `hungry_chest` | `base_artifice` | — |
| `infernal_furnace` | `base_artifice` | `m_hellandback`, `scanned/aspect/thaumaturge/ignis` |
| `item_grate` | `base_artifice` | — |
| `lamp_fertility` | `arcane_lamp`, `infusion` | `scanned/aspect/thaumaturge/desiderium` |
| `lamp_growth` | `arcane_lamp`, `infusion` | `scanned/aspect/thaumaturge/herba` |
| `levitator` | `hungry_chest`, `metallurgy@3` | `scanned/aspect/thaumaturge/volatus` |
| `mirror` | `arcane_lamp`, `infusion` | `f_teleport` |
| `mirror_essentia` | `mirror` | — |
| `mirror_hand` | `mirror` | — |
| `mirror_shield` | `mirror`, `thaumium_shield` | — |
| `redstone_relay` | `base_artifice` | `scanned/aspect/thaumaturge/machina`, `scanned/aspect/thaumaturge/potentia` |
| `share_book` | `mirror` | — |
| `thaumium_shield` | `base_artifice`, `metallurgy@3` | — |
| `vis_generator` | `redstone_relay` | `scanned/aspect/thaumaturge/potentia` |
| `warded_arcana` | `base_artifice`, `focus_ward` | — |

</details>

<details>
<summary>Alchemy (26 research entries)</summary>

| Entry | Parent edges | Additional stage research |
| --- | --- | --- |
| `alumentum` | `base_alchemy` | — |
| `arcane_spa` | `bath_salts` | — |
| `armor_trims` | `metallurgy@2` | — |
| `base_alchemy` | `unlock_alchemy` | — |
| `bath_salts` | `hedge_alchemy`, `bathsalts` | — |
| `bottle_taint` | `hedge_alchemy`, `f_toomuchflux` | — |
| `candle_holders` | `metallurgy@2` | `base_eldritch` |
| `centrifuge` | `tubes` | — |
| `essentia_crystalizer` | `tubes` | — |
| `essentia_smelter` | `alumentum`, `metallurgy@2` | — |
| `essentia_smelter_thaumium` | `tubes`, `metallurgy@3` | — |
| `essentia_smelter_void` | `essentia_smelter_thaumium`, `base_eldritch` | — |
| `essentia_transport` | `thaumatorium`, `infusion` | — |
| `ethereal_bloom` | `hedge_alchemy`, `~plants` | — |
| `everfull_urn` | `hedge_alchemy` | — |
| `hedge_alchemy` | `base_alchemy` | — |
| `improved_smelting` | `tubes`, `bellows` | — |
| `improved_smelting_2` | `improved_smelting` | — |
| `liquid_death` | `hedge_alchemy` | — |
| `metal_purification` | `metallurgy@3` | — |
| `metallurgy` | `base_alchemy` | — |
| `potion_sprayer` | `hedge_alchemy`, `~tubes` | — |
| `sane_soap` | `bath_salts` | — |
| `thaumatorium` | `centrifuge`, `essentia_smelter_thaumium` | — |
| `tubes` | `warded_jars` | — |
| `warded_jars` | `essentia_smelter` | — |

</details>

<details>
<summary>Infusion (19 research entries)</summary>

| Entry | Parent edges | Additional stage research |
| --- | --- | --- |
| `armor_fortress` | `metallurgy@3`, `boots_traveller` | `scanned/aspect/thaumaturge/praemunio` |
| `base_infusion` | `unlock_infusion` | — |
| `boots_traveller` | `infusion`, `recharge_pedestal` | `m_jumper`, `m_runner`, `m_swimmer`, `m_walker`, `scanned/aspect/thaumaturge/motus` |
| `charm_undying` | `cloud_ring`, `scanned/totemundying` | — |
| `cloud_ring` | `infusion` | — |
| `crystal_farmer` | `ore`, `infusion`, `scanned/orecrystal` | — |
| `curiosity_band` | `cloud_ring` | — |
| `elemental_tools` | `boots_traveller`, `metallurgy@3` | — |
| `fortress_mask` | `armor_fortress` | — |
| `infusion` | `base_infusion` | — |
| `infusion_ancient` | `infusion_boost`, `scanned/orblock1` | — |
| `infusion_boost` | `infusion` | — |
| `infusion_eldritch` | `infusion_boost`, `scanned/orblock2` | — |
| `infusion_enchantment` | `elemental_tools` | — |
| `infusion_stable` | `infusion`, `metallurgy@3`, `instability` | — |
| `paving_stones` | `base_infusion` | — |
| `runic_shielding` | `infusion_enchantment` | — |
| `thaumostatic_harness` | `boots_traveller` | `scanned/aspect/thaumaturge/machina`, `scanned/aspect/thaumaturge/volatus` |
| `verdant_charms` | `cloud_ring` | — |

</details>

<details>
<summary>Basics (35 research entries)</summary>

| Entry | Parent edges | Additional stage research |
| --- | --- | --- |
| `aspects` | `~gotthaumonomicon` | — |
| `crimson_rites` | `scanned/entity/thaumaturge/cultist` | — |
| `deconstructor` | `research_expertise` | — |
| `first_steps` | `gotthaumonomicon` | — |
| `flux` | — | `f_toomuchflux` |
| `flux_cleanup` | `flux`, `f_toomuchflux`, `vis_battery` | — |
| `flux_rift` | `flux`, `scanned/fluxrift` | — |
| `nodes` | `~gotthaumonomicon` | — |
| `ore` | — | — |
| `plants` | — | — |
| `primordial_pearl` | — | — |
| `research` | `~gotthaumonomicon` | — |
| `research_duplication` | `research_mastery` | — |
| `research_expertise` | `first_steps` | — |
| `research_mastery` | `research_expertise` | — |
| `rift_closer` | `flux_rift`, `infusion`, `vis_battery` | — |
| `brainy_zombie` | — | — |
| `cultist` | — | — |
| `eldritch_crab` | — | — |
| `eldritch_guardian` | — | — |
| `firebat` | — | — |
| `pech` | — | — |
| `taint_crawler` | — | — |
| `taint_seed` | — | — |
| `taint_swarm` | — | — |
| `taintacle` | — | — |
| `thaumic_slime` | — | — |
| `wisp` | — | — |
| `unlock_alchemy` | `first_steps` | — |
| `unlock_artifice` | `unlock_alchemy`, `metallurgy@2` | `scanned/aspect/thaumaturge/machina`, `scanned/aspect/thaumaturge/sensus` |
| `unlock_auromancy` | `unlock_alchemy` | `m_deepdown`, `m_uphigh` |
| `unlock_eldritch` | `crimson_rites`, `unlock_auromancy` | `f_voidseed` |
| `unlock_golemancy` | `unlock_artifice`, `unlock_auromancy`, `unlock_infusion` | `f_golem` |
| `unlock_infusion` | `unlock_alchemy` | `scanned/aspect/thaumaturge/auram`, `scanned/aspect/thaumaturge/praecantatio` |
| `warp` | — | — |

</details>

<details>
<summary>Auromancy (63 research entries)</summary>

| Entry | Parent edges | Additional stage research |
| --- | --- | --- |
| `base_auromancy` | `unlock_auromancy` | `f_onfire` |
| `cap_copper` | `base_auromancy`, `infusion` | — |
| `cap_gold` | `base_auromancy` | — |
| `cap_silver` | `cap_gold`, `infusion` | — |
| `cap_thaumium` | `cap_gold`, `metallurgy`, `infusion` | — |
| `cap_void` | `cap_thaumium`, `base_eldritch` | — |
| `focus_advanced` | `base_auromancy`, `infusion` | — |
| `focus_amplify` | `focus_advanced` | — |
| `focus_aura` | `focus_projectile` | — |
| `focus_beam` | `focus_bolt` | — |
| `focus_blink` | `focus_rift`, `base_eldritch` | — |
| `focus_bolt` | `focus_projectile` | `scanned/aspect/thaumaturge/potentia` |
| `focus_break` | `focus_flux` | `scanned/aspect/thaumaturge/perditio` |
| `focus_burst` | `focus_elemental` | — |
| `focus_cloud` | `focus_mine`, `scanned/dragonbreath` | `scanned/aspect/thaumaturge/alkimia` |
| `focus_curse` | `focus_flux`, `scanned/pechwand` | `scanned/aspect/thaumaturge/mortuus` |
| `focus_echo` | `focus_split` | — |
| `focus_elemental` | `base_auromancy` | `scanned/aspect/thaumaturge/aer`, `scanned/aspect/thaumaturge/gelum`, `scanned/aspect/thaumaturge/terra` |
| `focus_exchange` | `focus_break` | `scanned/aspect/thaumaturge/permutatio` |
| `focus_flow` | `focus_split` | — |
| `focus_flux` | `focus_elemental` | `scanned/aspect/thaumaturge/vitium` |
| `focus_greater` | `focus_advanced`, `primordial_pearl` | `f_onfire` |
| `focus_harvest` | `focus_flux` | — |
| `focus_heal` | `focus_flux` | `scanned/aspect/thaumaturge/victus` |
| `focus_hellbat` | `focus_spellbat` | `scanned/entity/thaumaturge/firebat` |
| `focus_imbue` | `focus_heal` | — |
| `focus_lob` | `focus_projectile` | — |
| `focus_mine` | `focus_projectile` | `scanned/aspect/thaumaturge/vinculum` |
| `focus_plan` | `focus_exchange`, `focus_projectile` | `scanned/aspect/thaumaturge/fabrico` |
| `focus_pouch` | `base_auromancy` | — |
| `focus_primal` | `focus_greater` | — |
| `focus_projectile` | `base_auromancy` | `f_arrow`, `f_fireball`, `f_spit`, `scanned/aspect/thaumaturge/motus` |
| `focus_rift` | `focus_break`, `focus_exchange` | `scanned/aspect/thaumaturge/vacuos` |
| `focus_scatter` | `focus_bolt`, `focus_projectile` | — |
| `focus_silk` | `focus_break` | — |
| `focus_spellbat` | `focus_mine`, `f_bat`, `scanned/entity/thaumaturge/firebat` | `scanned/aspect/thaumaturge/bestia` |
| `focus_split` | `focus_scatter` | — |
| `focus_sprite` | `focus_spellbat` | — |
| `focus_trajectory` | `focus_scatter` | — |
| `focus_ward` | `focus_plan` | `scanned/aspect/thaumaturge/ordo` |
| `node_jar` | `node_stabilizer` | — |
| `node_preserve` | `node_tapper_1` | — |
| `node_stabilizer` | `node_preserve`, `recharge_pedestal` | — |
| `node_stabilizer_advanced` | `node_stabilizer`, `infusion` | — |
| `node_tapper_1` | `base_auromancy` | — |
| `node_tapper_2` | `node_tapper_1` | — |
| `node_transducer` | `node_stabilizer` | — |
| `recharge_pedestal` | `base_auromancy` | — |
| `rod_blaze` | `rod_greatwood`, `infusion`, `crystal_farmer` | — |
| `rod_bone` | `rod_greatwood`, `infusion`, `crystal_farmer` | — |
| `rod_greatwood` | `base_auromancy` | — |
| `rod_ice` | `rod_greatwood`, `infusion`, `crystal_farmer` | — |
| `rod_obsidian` | `rod_greatwood`, `infusion`, `crystal_farmer` | — |
| `rod_quartz` | `rod_greatwood`, `infusion`, `crystal_farmer` | — |
| `rod_reed` | `rod_greatwood`, `infusion`, `crystal_farmer` | — |
| `rod_silverwood` | `rod_greatwood`, `infusion`, `crystal_farmer` | — |
| `sceptre` | `rod_silverwood` | — |
| `staff_primal` | `staves`, `rod_obsidian`, `rod_bone`, `rod_quartz`, `rod_reed`, `rod_blaze`, `rod_ice`, `base_eldritch` | — |
| `staves` | `rod_silverwood` | — |
| `vis_amulet` | `recharge_pedestal`, `infusion`, `crystal_farmer` | — |
| `vis_battery` | `recharge_pedestal`, `crystal_farmer`, `paving_stones` | — |
| `vis_relay` | `node_transducer` | — |
| `workbench_charger` | `recharge_pedestal` | — |

</details>

<details>
<summary>Golemancy (31 research entries)</summary>

| Entry | Parent edges | Additional stage research |
| --- | --- | --- |
| `base_golemancy` | `unlock_golemancy` | — |
| `control_seals` | `mind_clockwork` | — |
| `golem_accessories` | `mind_clockwork` | — |
| `golem_breaker` | `mind_clockwork` | — |
| `golem_climber` | `mind_clockwork` | `f_spider` |
| `golem_combat_adv` | `seal_guard` | `f_dispenser`, `scanned/aspect/thaumaturge/aversio` |
| `golem_direct` | `mind_clockwork` | — |
| `golem_fetter` | `mind_clockwork` | — |
| `golem_flyer` | `golem_climber`, `levitator` | `f_fly` |
| `golem_logistics` | `~seal_provide`, `golem_direct` | — |
| `golem_vision` | `mind_clockwork` | `scanned/aspect/thaumaturge/sensus` |
| `jar_brain` | `base_golemancy`, `warded_jars`, `infusion` | `f_brain` |
| `mat_stud_brass` | `mat_stud_iron`, `metallurgy@2` | `f_matbrass` |
| `mat_stud_clay` | `mat_stud_iron` | `f_matclay` |
| `mat_stud_iron` | `mat_stud_wood` | `f_matiron` |
| `mat_stud_thaumium` | `mat_stud_brass`, `metallurgy@3` | `f_matthaumium` |
| `mat_stud_void` | `mat_stud_thaumium`, `base_eldritch` | `f_matvoid` |
| `mat_stud_wood` | — | — |
| `mind_biothaumic` | `mind_clockwork`, `infusion` | `f_brain` |
| `mind_clockwork` | `base_golemancy`, `essentia_smelter`, `hedge_alchemy` | `scanned/aspect/thaumaturge/cognitio`, `scanned/aspect/thaumaturge/victus` |
| `seal_break` | `control_seals`, `infusion`, `golem_breaker` | `scanned/aspect/thaumaturge/perditio` |
| `seal_butcher` | `seal_guard`, `infusion`, `mind_biothaumic` | `scanned/aspect/thaumaturge/bestia` |
| `seal_collect` | `control_seals` | — |
| `seal_empty` | `seal_store` | `scanned/aspect/thaumaturge/vacuos` |
| `seal_guard` | `control_seals` | `scanned/aspect/thaumaturge/mortuus` |
| `seal_harvest` | `seal_use` | `scanned/aspect/thaumaturge/herba` |
| `seal_lumber` | `seal_break`, `mind_biothaumic` | `scanned/aspect/thaumaturge/herba` |
| `seal_provide` | `seal_empty`, `mind_biothaumic` | `scanned/aspect/thaumaturge/desiderium` |
| `seal_stock` | `seal_provide` | — |
| `seal_store` | `seal_collect` | — |
| `seal_use` | `control_seals`, `infusion`, `mind_biothaumic` | `scanned/aspect/thaumaturge/instrumentum` |

</details>

<details>
<summary>Thaumic Energistics (12 research entries)</summary>

| Entry | Parent edges | Additional stage research |
| --- | --- | --- |
| `ae2_arcane` | `ae2_essentia`, `base_auromancy` | — |
| `ae2_automation` | `ae2_arcane` | — |
| `ae2_dense_storage` | `ae2_essentia` | — |
| `ae2_essentia` | `tubes`, `base_artifice` | — |
| `ae2_golems` | `ae2_wireless`, `base_golemancy` | — |
| `ae2_infusion` | `ae2_transport`, `infusion` | — |
| `ae2_machinery` | `ae2_transport`, `essentia_smelter` | — |
| `ae2_quartz` | `ae2_essentia` | — |
| `ae2_transport` | `ae2_essentia` | — |
| `ae2_vis` | `ae2_arcane`, `vis_relay` | — |
| `ae2_wireless` | `ae2_arcane` | — |
| `ae2_wrench` | `ae2_essentia`, `focus_imbue` | — |

</details>
