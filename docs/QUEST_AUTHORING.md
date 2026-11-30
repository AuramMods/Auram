# Auram quest authoring

Give each major content mod a chapter that doubles as a field guide. Players
should be able to follow it to learn the mod, or play the mod naturally and
find their completed milestones waiting for them in the Journal. Start with
milestones that reflect using a system, then add optional projects for depth.

From this repository, run `$QuestOut <mod>` in goal mode to author and ship a
chapter. For example, `$QuestOut Thaumaturge` targets the pack's Thaumcraft
gameplay. Start each chapter's research in [the progression template](progression/TEMPLATE.md).

## Chapter and skill plan

| Pack content | Chapter | Adapt skill line |
| --- | --- | --- |
| Thaumcraft gameplay in Thaumaturge | Thaumcraft | Thaumaturge (`auram:thaumaturge`) |
| Astral Sorcery | Astral Sorcery | Astrosorcerer (`auram:astrosorcerer`) |
| [Botania](progression/botania.md) | Botania | Elven (`auram:elven`) |
| [Blood Magic](progression/bloodmagic.md) | Blood Magic | Demonic (`auram:demonic`) |
| [Embers Rekindled](progression/embers.md) | Embers Rekindled | Pyrosmith (`auram:pyrosmith`) |
| [Malum](progression/malum.md) | Malum | Malyk (`auram:malyk`) |
| [Ars Magica: Legacy](progression/arsmagicalegacy.md) | Ars Magica | Archmage (`auram:archmage`) |
| [Ender IO](progression/enderio.md) | Ender IO | Enderneering (`auram:enderneering`) |
| [Arcane Archives](progression/arcanearchives.md) | Arcane Archives | Archival (`auram:archival`) |
| [Imperium](progression/imperium.md) | Imperium | Alteration (`auram:alteration`) |
| [Ars Nouveau](progression/arsnouveau.md) | Ars Nouveau | Nouveoua (`auram:nouveoua`) |
| [Mekanism](progression/mekanism.md) | Mekanism | Mekanist (`auram:mekanist`) |
| [Tinkers’ Construct](progression/tconstruct.md) | Tinkers’ Construct | Forging (`auram:forging`) |
| [Witchery](progression/witchery.md) | Witchery | Witchery (`auram:witchery`) |

Reserve these IDs for the content mods. Extend AuramCore's existing `auram`
Adapt addon when registering the lines. Ship ranked adaptations with each
chapter, using distinct icons and descriptions. Connect rank unlocks to
native milestones, then record exact effects, costs and limits in the mod's
progression document.

Start each curated chapter from the mod’s actual progression. Preserve live
quest, task, and reward IDs when
editing published chapters, and avoid giving two progression payouts for the
same milestone.

## Welcome and discovery

Give each chapter a welcome with no incoming dependencies. By default,
reveal it when the player first encounters the mod through normal play. Introduce
the mod, offer a natural first objective, and let players who have already
started it receive credit without opening the Journal. Assign the personal
skill line before its first skill reward can be claimed. Check a late-joining
teammate too, since FTB team completion and Adapt assignment have different
owners.

Record the chosen gate and any returning-player evidence in the mod's
progression record. Use the following discovery design.

1. Pick a natural first action in the actual pack version. Opening a mod's
   specific guidebook, completing its first research, successfully feeding its
   first workstation, completing a verified recipe, or collecting a deliberate
   progression item are candidates. For any guide entry, register the exact
   item and edition with AuramCore's `CarriedGuideOpened.listen`. Check opening
   through Books and ordinary item use. Use exact items or actions
   so raw ore, random flowers, and common materials stay outside the gate.
   Give players who skip the book an independent entry route when the mod offers
   one. Opening the book from Books counts as reading, including books with
   native client-only screens. For example, Malum’s first undead can drop an unread
   Encyclopedia Arcana, so Malum's gate recognizes using that book, crafting
   it, or taking a separate step such as collecting a spirit.
2. Make the chapter's entry quest complete from that action without requiring
   the Journal to be open. Use an existing advancement, a specific item task, or
   another built-in task when it can distinguish the action accurately. A
   vanilla advancement or another persisted milestone can catch up a player
   who already did the work. Record the action before checking quest visibility.
   For possession, use the full inventory and applicable equipment, or exact
   historical evidence when the item was spent or stored. Require the item in
   hand only when the native action actually needs it. Verify that doing a
   legitimate step early earns credit once the quest is available.
3. Hide the entry quest until the discovery task completes. In FTB Quests
   2001.4.17, a single-task entry quest can use `invisible: 1b` with
   `invisible_until_tasks: 1`. Set `hide_until_deps_complete: 1b` on attached
   nodes that must stay hidden until entry. The chapter appears when it has a
   visible node or link. Keep early backlinks and quest links hidden too, and
   verify visibility as a normal player with quest editing disabled.
4. Set the chapter field `hide_quest_until_deps_complete: 1b`. Reveal the
   next quests as their dependencies complete. Use flexible FTB progression
   so the server can record early work on quests the player has yet to see.
   For a literal ampersand, use a Minecraft text component as the SNBT title
   string, for example `title: "{\"text\":\"Forbidden & Arcanus\"}"`.
   Check the visible chapter and reward-table titles in FTB Quests.

If a mod has no suitable event or persisted state, document the missing signal
and add a small optional server-side hook later. Record the successful action
and attribute it to the responsible player. Prefer a Forge event, advancement,
or documented mod API. Use a targeted mixin when the mod has no equivalent hook.
Prefer one durable record of a milestone over continuous block, inventory, or
entity scans. An authoring handoff should name the event or state, identify
which player gets credit, and describe how returning players are handled.

## In-game tips

Check the installed JAR for `assets/<modid>/tips/`. When the mod has no Tips
resources, add 10–30 original tips about normal use in Auram. Native tips can
stay in the same pool. Supplement them wherever this pack changes a mechanic
or the native tips leave an important stage uncovered.

Create one JSON resource per tip in
`minecraft/kubejs/assets/auram/tips/<modid>/<descriptive_id>.json`. KubeJS
exposes this as a client resource and Tips registers it as
`auram:<modid>/<descriptive_id>`. This gives each tip a stable ID and leaves
ownership of the native namespace with the mod. The game's loading screens
can display the resources with the installed Tips mod.

```json
{
  "title": {"text": "Malum Tip", "color": "#B6A7C4"},
  "tip": {"text": "A cracked impetus has its own repair recipe. Check JEI before making a new one. Your past self already paid for the expensive part."}
}
```

Cover concrete first steps, common mistakes, useful midgame mechanics, and
late projects. Use short standalone lines, exact item names, and occasional
humor. Use Tips' documented screen, biome, dimension or advancement filters
when a real game condition determines whether advice is relevant. Keep
spoilery lore out of tips available to every player. For localized tips, use
translatable components with pack-owned language keys. Check the client’s
loaded tip IDs and make sure stock tips still load. Record the resources and
any conditions in the progression guide.

## Soft prerequisites between chapters

If a cross-chapter gate is selected, put Adapt level checks on the **entry quest**.
Apply them sparingly where experience with another system will help. Make sure
the player can still craft and play the mod before the Journal entry opens.
Avoid Adapt level requirements inside a chapter or on quests that supply the
XP needed to reach that same requirement.

Put all skill requirements into **one** Adapt Skill Level task. A single player
must meet every listed level. When they do, normal FTB Quests team rules share
the entry completion. Two teammates each meeting half the list cannot combine
their levels. A completed entry remains complete if a player later loses levels.

## Coverage and rewards

- Inventory the current mod's guidebook or research tabs, meaningful
  machines, resource loops, milestone recipes, and late-game systems. Record
  which node teaches or demonstrates each system. Group cosmetic variants and
  interchangeable recipes into optional nodes.
- Use a concrete title and a short description of what to do, where to do it,
  and why it matters. Link the relevant in-game guide entry where possible.
  Test that the task distinguishes crafting, owning, placing, and actively
  using a block when that distinction matters.
- Make gameplay the repeatable skill XP source. Use the Journal for one-time
  XP at the current scale and as the main source of skill Knowledge.
  Award Knowledge throughout the major branches so players can afford
  adaptations as they advance. Reserve permanent Ability Power for rare
  capstones, with a chapter-wide budget. Improve a player's next attempt with supplies appropriate to that
  stage. Keep rewards within the progression they've reached.
- For the first successful Thaumcraft infusion, an example reward is
  Thaumaturge XP, Thaumaturge Knowledge, and a few warded jars
  and candles or skulls appropriate for the altar. The guide should explain stabilizer placement and essentia supply.
  Qualify altar construction and successful infusion as distinct milestones if
  the pack exposes both. Check the live item IDs and recipes before assigning
  reward counts.
- For Thaumcraft, begin the coverage audit with discovery and scanning, research,
  arcane crafting, crucible alchemy, essentia processing and storage, infusion
  and stability, and advanced branches exposed by the installed build. Confirm
  each system and any pack-specific additions against the JAR and in-game guide.
  Use separate visual regions for mechanics such as alchemy and infusion, with
  a clear early-game hub and side paths for optional work.

## Register the chapter's guides in Books

Register real, portable guide editions in AuramCore at
`src/main/resources/auram/journal-guides.json`. Each entry uses the chapter's
published FTB ID, the full Adapt skill ID, and the exact item. Shared carrier
items also need the exact `patchouli` or `modonomicon` book ID. Set the optional
`mod` field when the owning mod differs from the item or book namespace.

```json
{"chapter":"7B09000000000000","skill":"auram:theurgy","item":"modonomicon:modonomicon","modonomicon":"theurgy:the_hermetica"}
```

Test with no physical guide. Verify that either chapter progress or the
assigned skill reaching 1 stored XP adds it and that assignment at zero XP
leaves it locked. Independently verify a discovered physical copy, including
an Akashic Tome member, stays readable after the copy is removed and the player
reconnects. Match the installed guide edition and verify its native screen
opens while the player's hand contains something else. Note any chapter
without a readable guide in its progression record and direct players to the
installed reference. Leave functional tomes that change gameplay out of the
catalog.

## Journal copy and icons

Use short section headings for actions and for a useful note, result, or
reference. Write separate bullets for the steps the player can perform. Use
color sparingly to distinguish the headings and any important terms. Put
one Minecraft text component JSON string per SNBT description row.

```snbt
description: [
  "{\"text\":\"Set up the workshop\",\"color\":\"#e5bf76\",\"bold\":true}"
  "{\"text\":\"• Prepare the catalyst and set it on the centre pedestal.\"}"
  ""
  "{\"text\":\"Field note\",\"color\":\"#c4a8e8\",\"bold\":true}"
  "Check that the jars are within reach before starting the matrix."
]
```

Reuse the registered Adapt skill display name and item icon for its XP
and knowledge rewards. Use a native mod texture or item for a research
task’s icon. Tooltips can refer to the description below the task row.

## Chapter-map layout

Sketch the map before assigning coordinates. Give each major system its own
region and use visible entry, junction, and capstone nodes to establish a
reading order. Keep related quests close, leave clear space between regions,
and minimize lines crossing unrelated branches. Place optional projects beside
the system they extend. Preview the entire chapter and each cluster at common
GUI scales. Check that icons, dependency lines, and labels stay readable at the first
welcome, when a new set of choices opens, and late in the chapter.

## Random rewards by progression tier

For a mod with obtainable items or blocks with item forms, create three FTB
Quests tables in `minecraft/config/ftbquests/quests/reward_tables/`. Name them
`<modid>_common.snbt`, `<modid>_rare.snbt` and `<modid>_epic.snbt`. Give
them distinct stable object IDs and titles such as “Thaumcraft · Common”.
Reference each table from an actual quest's Random Reward. A table can serve
several quests. A quest-only table needs no `loot_crate` block or world drop.

| Table | First suitable quest | What the player can roll |
| --- | --- | --- |
| Common | A first working recipe or tool | Mod materials and consumables available at that point, in useful small stacks |
| Rare | Demonstrated use of a midgame system | Reagents, refills or components the milestone proves the player can already produce |
| Epic | Completion of a late branch or capstone | A powerful reward within the mastered branch, a batch of costly supplies, or prestige items |

In the progression document, list every entry's registry ID, count and
positive relative weight. Record which quests award each table. The earliest
reachable claim in **each branch** determines the budget for **every** possible
drop. For example, finishing alchemy can justify a large batch of an expensive
reagent. A device that opens infusion could still bypass another branch.
Check recipe conversions, high-value stack sizes and any drops that would
complete later possession tasks just by claiming. Correct unsafe entries or
move the roll later. Weight only adjusts odds within the eligible pool.
Guarantee a promised capstone prize with a fixed reward alongside the roll.

This miniature example shows the on-disk FTB Quests 2001.4.17 format. The
vanilla items and IDs illustrate the encoding. Use the target mod's real
items and unique IDs for a chapter.

```snbt
{
  id: "000000000000002A",
  title: "Workshop · Common",
  loot_size: 1,
  rewards: [
    {item: "minecraft:paper", count: 3, weight: 3.0f},
    {item: "minecraft:ink_sac", weight: 1.0f}
  ]
}
```

Place this object in a quest's `rewards` list. Its own ID tracks the claim.
The numeric SNBT long `42L` references the table whose hexadecimal ID is
`000000000000002A`. Use the FTB editor to select an existing table by name
or convert its ID to a signed 64-bit integer when writing SNBT directly.

```snbt
{id: "000000000000002B", type: "random", table_id: 42L, auto: "disabled"}
```

In a test world, preview the entries, complete a representative quest for
each tier, verify the reward stays pending, then claim and check the actual
item and quantity. Check the loaded table on each referencing quest. Sampling
can confirm the wiring. Inspecting the entire pool catches a rare skip even
if it never comes up in a test roll.

## FTB Quests authoring fields

The AuramCore bridge adds the following types to the editor and SNBT. Both
client and server need the same bridge build with Adapt and FTB Quests present.

| Type | Fields |
| --- | --- |
| `auram:adapt_skill_xp` | `skill` is a namespaced Adapt skill ID and `amount` is a positive integer. Uses Adapt's administrative award path for the stated quest amount. |
| `auram:adapt_knowledge` | `skill` and positive integer `amount`. Adds knowledge to that skill only. |
| `auram:adapt_power` | Positive integer `amount`. Adds permanent capacity to the player's shared Adapt power budget. |
| `auram:adapt_skill_level` | `requirements` is a list of `namespace:skill=level` strings. All entries must be valid and the level must be positive. |

Illustrative fields for future quests, omitting FTB's required object IDs:

```snbt
{type:"auram:adapt_skill_level", requirements:["auram:elven=5","auram:thaumaturge=5"]}
{type:"auram:adapt_skill_xp", auto:"no_toast", skill:"auram:thaumaturge", amount:150}
{type:"auram:adapt_knowledge", auto:"no_toast", skill:"auram:thaumaturge", amount:2}
{type:"auram:adapt_power", auto:"no_toast", amount:1}
```

Progression rewards are personal and pay once per reward ID per Adapt profile.
Existing Journal XP was tripled. Use the final scale directly in SNBT
and record the same amount in the chapter ledger. Most milestones now award
39–75 XP. Budget separately for discovery and capstones.
Set `auto: "no_toast"` on Adapt XP, Knowledge and permanent Power. List XP
first when paired with Knowledge. Eligible teammates automatically receive their
own share. Auram applies the same policy to already completed quests with
unclaimed Adapt rewards on login and retries deferred payouts after the Adapt
profile loads or the skill is assigned. Keep existing reward IDs to preserve
the once-per-profile ledger.

Auram's `data.snbt` uses `progression_mode: "flexible"` and
`default_autoclaim_rewards: "disabled"`. Set `auto: "disabled"` for items and
random rolls so players can claim them when ready. Use vanilla item or other
repeatable rewards for repeating quests. Flexible progression can record early
work while dependencies are pending. To credit an action that predates the
chapter, select a task that can read durable evidence, such as an earned
advancement.

## Gameplay XP

Use AuramCore's gameplay XP bridge for successful actions that a server can
attribute to a real player. Example sources include a finished starlight
craft, a Thaumometer scan that adds aspect points, and a Gaia defeat with
confirmed participants. Award after the native result commits. Keep XP
independent of the Journal and put Adapt Knowledge in automatically collected
quest rewards. Both can credit the same milestone.

Use the mod's own discovery ledger when it already prevents duplicate credit.
For other discoveries, record a durable first-time receipt. For repeatable
work, set a per-player budget for each activity and use an identifiable
Adapt XP source. Avoid inferring credit from mere proximity, machine output
or pooled team progress. Document what earns XP, who receives it, the
payouts and limits, and what happens when the operation fails or repeats.

## Handoff and testing

- List proposed nodes, detection signals, prerequisites, skill IDs, reward
  amounts, stable quest IDs, and the layout regions in the chapter handoff.
  Identify any event hooks still needed and where they should live.
- Test in an isolated copy of the pack with a fresh player and an existing
  player. Check discovery from natural play, catch-up, out-of-order work,
  chapter visibility, and the full progression path through the pack's
  versions of the mods.
- Verify level thresholds below, exactly at, and above the requirement. Check
  a party with levels split between members. Verify automatic Adapt payouts for
  two eligible players, including catch-up on login, and manual item and roll
  claims. Reconnect and check balance persistence and duplicate prevention.
- Verify the flow in single-player and on a dedicated server. Edit and preview
  the chapter in the Journal and confirm that missing integrations or invalid
  skill IDs are visible in testing before distributing a chapter.
