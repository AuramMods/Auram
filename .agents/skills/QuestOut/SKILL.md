---
name: QuestOut
description: Build or revise an Auram field-guide quest chapter for a named content mod, including its Adapt skill line and ranked adaptations, gameplay XP, tiered FTB rewards, in-game tips, layout review, and delivery.
---

# QuestOut

Use in the Auram pack. In goal mode, carry the named chapter through research, implementation, playtesting, commits, and delivery. A user can supply a gameplay name such as “Thaumcraft” even when the installed mod is called Thaumaturge. If the request names no target and the conversation supplies none, ask which mod to cover.

## Research the installed mod before planning the chapter

Read the [pack quest guide](../../../docs/QUEST_AUTHORING.md) and start the
[progression record](../../../docs/progression/TEMPLATE.md). Complete the
research pass before drafting the quest graph, quests, or reward tables.

1. Identify the exact JAR, loader, and game version in Auram. Check the pack's
   recipes, tags, scripts, and server settings where they affect progression.
   Match the source to that release or revision. Look in the local
   `~/development/workspace/AuramMods` checkouts, then upstream sources or the
   installed JAR. A related mod, previous port, or newer guide can describe a
   different game.
2. Read the actual in-game guide, including localized page text, screenshots,
   recipes, and multiblock diagrams. Trace first contact, a full starter
   workflow, each major branch, and the endgame. Open relevant part, item,
   research, and encounter pages for the examples the chapter will teach.
   A guide index identifies what to read. The pages explain what a player does.
3. Cross-check each planned milestone against installed recipes, tags,
   advancements, loot, world generation where relevant, and the matching
   implementation. Trace the native success path and what it persists.
   Record real costs, prerequisites, output, ownership, and one observable
   sign of success. Distinguish a suggested level or recommended tactic from a
   requirement. If a guide and installed behavior disagree, document which
   version or config causes the difference and test the relevant action.
4. Write down the evidence before choosing the quest sequence. Map every
   major playable system to a cluster, give each branch meaningful examples,
   and record optional, disabled, or unobtainable routes. Turn this into a
   directed progression map with actual prerequisites and independent routes.
   Use the map to decide when a reward is safe and which native actions
   deserve XP or Adapt unlocks. Cite the guide entry, installed data key or
   source revision beside the conclusions.

For example, Ars Magica: Legacy’s Compendium recommends Projectile + Dig.
The installed skill tree also requires Touch, and the recipe requires three
undamaged iron tools. That evidence gives the chapter a cheaper alternative
and makes both tutorials usable. The [Ars Magica progression record](../../../docs/progression/arsmagicalegacy.md#research-before-authoring)
shows how to turn a guide and source discrepancy into a concrete instruction.

## Register the skill and make the chapter playable

- Use the line reserved in the pack guide when one exists. Choose a durable `auram:<path>`, display name, description, recognizable registered item icon and 24-bit RGB color. Declare it once through `AuramSkills.register` at common setup before the first world starts.
- Read AuramCore's `docs/SKILL_API.md` and its implementation. If the active checkout predates it, locate the implementation with `git log --all -- docs/SKILL_API.md` in AuramCore. The assignment API and FTB bridge originated in commits `3a7268b` and `67e7b2d`. Integrate the existing code into the current release line when needed. Validate against the jars that will actually run together.
- Reveal the welcome on the mod's first meaningful discovery by default. Keep flexible task progress for early play and use the chapter's `hide_quest_until_deps_complete: 1b` so players see their next options. Assign the line to each eligible player via `AuramSkills.assign` on discovery so Knowledge can pay. Eligible XP can also assign the line when Adapt credits the award. Reconcile on login from durable evidence and document which progress is personal or shared by FTB teams.
- Build the chapter under `minecraft/config/ftbquests/quests/chapters/`. Use the chapter layout guidance below. Preserve published object IDs as you iterate. Use short, colored section headings, bullets for the player’s steps, and a distinct note or success cue below. Use the [Journal formatting example](../../../docs/QUEST_AUTHORING.md#journal-copy-and-icons). When a task tooltip directs the reader to the description, say “below”. Write in the mod's own vocabulary. Give one concrete action, an observable sign of success and its significance. For example, an infusion quest can teach the player what an instability symptom looks like and how to counter it. For a machine chapter, name the input, the instrument to watch and the output that proves the rig is working. Use the in-game guide for deeper reading.
- Detect natural play with the Journal closed. Prefer a persisted advancement criterion, research flag, statistic, or mod-owned milestone. Use a non-consuming inventory task when possession is the achievement. A consumed ingredient, traded item or teammate's machine can be poor evidence of who did the work. Where needed, add a small server-side signal for the successful action, reconcile existing saves from evidence the mod already keeps, and explain any historical actions that cannot be recovered. A later milestone can establish an earlier one when every valid route required that earlier action. Put native events in a maintained mod when that gives other consumers a clean hook. Use AuramCore for pack policy and integration. Preserve optional dependencies.

## Lay out compact progression trees

Sketch the main progression in one reading direction with a visible welcome,
clear junctions and distinct capstones. Set related machines, spells or
milestones in short branches beside their system. Put a genuine convergence
near the branches that feed it so cross-links stay short.

At fit-to-view, players should be able to trace the main route in one glance.
At playing zoom, they should be able to follow a branch and see its next fork
with little panning. Leave enough room for icons, dependency arrows and
tooltips. A few clear crossings are fine. Move local clusters when links
pass through unrelated icons, form dense intersections, or stack over
each other. Avoid spreading out the whole map to remove
every crossing. Retain the progression graph and stable IDs for a layout-only
revision. Compare the before and after at the same zoom and use the rendered
Journal to judge the balance between clarity and spacing.

## Design alternative discovery routes

Register every installed native guide edition for the chapter in AuramCore’s
`src/main/resources/auram/journal-guides.json`. Use the chapter's published
hexadecimal ID, its full Adapt skill ID, and the exact guide item ID. For
Patchouli and Modonomicon use the exact book ID in the `patchouli` or
`modonomicon` field. Set `mod` when availability depends on a different mod ID.
Check that the entry opens the real guide without a carried copy. If the
installed mod has no readable guide, record which in-game reference the chapter
uses. Keep storage, XP tomes, and other functional items out of the library.

Books saves a guide permanently when the player or their FTB team starts its
chapter, when the player has the assigned skill with at least 1 stored XP, or
when they carry the guide directly, in Curios, or in an Akashic Tome. Test those
paths independently, including zero XP, losing the original, and reconnecting.
When reading is a discovery route, connect the exact item and edition to the
existing discovery callback through `CarriedGuideOpened.listen`. Check that
cataloging alone leaves the reading objective open, and that opening the
archived guide with another item selected completes it. Keep ordinary native use
and any Tome-selection route working. For a guide that normally opens on a block,
use a portable view of its actual pages if possible. Keep the real block
interaction for quests that teach that workstation.

Give players who skip the book an independent route, such as a successful starter
recipe, an accepted workstation input, a first research completion, or carrying
a specific progression item. When possession is the milestone, accept ordinary
inventory and the relevant equipment slots. An incidental guide drop can still
require the player to open it. Reserve a hand or slot requirement for mechanics
that use that hand or slot during the actual action.

Record qualifying work as it happens, even before a quest appears or its
guide is read. Reconcile existing saves from item-specific crafting or pickup
stats, native advancement or research, and durable operation receipts. When a
later accomplishment necessarily proves an earlier step, accept that evidence too.
Keep true prerequisites, and verify a successful action out of the guide’s order
completes once its quest is available, including when the item was already used
or put away.

Choose exact starter items and actions. Ambient plants, naturally generated raw materials, generic ingredients and an entire item namespace are poor signals. Check the first qualifying action gives the player their line and its XP where applicable, that each alternate can reveal the chapter with the Journal closed, and that an incidental pickup keeps it hidden as a normal player. See [welcome and discovery](../../../docs/QUEST_AUTHORING.md#welcome-and-discovery).

For a dimension chapter, use the player's arrival in the exact world as its discovery gate. Keep that gate personal and persistent across returns, including in an FTB party. Books can archive the native guide on their usual paths. Carrying or reading a guide does not reveal a dimension chapter or assign its skill.

## Connect gameplay to skill XP

Make regular play the main way to level the skill. Choose personally attributable actions across early, middle, and advanced play. Cover the mod's characteristic crafting, gathering, discovery, machines, combat or exploration as applicable. Check that a freshly eligible player can earn XP on their first meaningful action.

Award gameplay XP server-side after the mod accepts and finishes the action. Prefer native completion events and durable discovery IDs. When a narrow hook is needed, put it where inputs and results commit and keep the mod optional. Credit the owner or confirmed participants. Leave anonymous automation, previews, failures and fake players unpaid. Use the [pack gameplay XP guidance](../../../docs/QUEST_AUTHORING.md#gameplay-xp) and AuramCore's `docs/SKILL_API.md`.

Record each source in the progression document with its actual hook, player attribution, raw XP and repeat policy. Use durable first-time receipts for discoveries and per-activity budgets for repeatable work that can be farmed. Give completed Journal milestones meaningful one-time XP and use the Journal as the main source of Adapt Knowledge. Verify the two paths independently.

## Implement ranked adaptations

- Design and implement the chapter's adaptations in the first QuestOut delivery by default. Aim for at least three, usually five to eight, that reward different mechanics the player learned. Give each a distinctive texture, a player-facing description, a prerequisite tied to a proven action, and higher ranks with stronger effects. Use the mod's public API or a narrow hook at the successful gameplay action. Apply effects only for eligible players and enforce unlocks on the server.
- Match Auram's current percentage balance. Legacy rank effects of 10%, 20%, and 30% now correspond to 20%, 40%, and 60%. An uneven legacy sequence such as 5%, 15%, and 30% becomes 10%, 30%, and 60%. Express the final magnitude in both the native effect and the rank tooltip. For a multiplier, double its distance from baseline. Treat refunds or extra operations every few actions as rates. Preserve partial progress when the final rate needs an uneven cadence. Cap single-event probabilities at 100% and test rounding, existing limits, and a native operation at its lowest valid cost. Flat units such as blocks, ticks, and item counts follow their own balance.
- Document every delivered adaptation in the progression record with its IDs, exact rank effects, costs, unlock evidence, caps or cooldowns, and how existing saves qualify. Include ideas for later additions when they help plan future progression.

## Budget and wire the rewards

Record each quest's fixed payouts and random reward tier in the progression document, then implement both in FTB Quests. Budget one-time Adapt XP at the current threefold Journal scale. Most existing milestones award 39–75 XP, with smaller discovery payouts and larger payouts for major achievements. Write the final XP directly in `amount`, with the same value in the progression record. Resolve the skill line’s display name and icon from its registration. Give mod-specific research tasks a relevant mod texture or item icon. Reserve permanent Power for a small number of justified capstones. Give the mod's genuine end quests powerful, useful rewards. Set `auto: "no_toast"` on every Adapt skill XP, Knowledge and permanent Power reward. List XP before Knowledge when paired. Use `auto: "disabled"` for items and random rolls so players choose when to collect them. Keep existing reward IDs and the global manual default.

For each mod with obtainable items or block items, build three dedicated FTB reward tables, **Common**, **Rare** and **Epic**. Link all three to appropriate quests and keep them reusable by future quests. Use the [table format, balance rules and linked SNBT example](../../../docs/QUEST_AUTHORING.md#random-rewards-by-progression-tier). Document each entry, count, weight, earliest safe milestone and the quests that draw from the table. For a mod with no eligible items, record that fact and choose fixed progression rewards.

## Add in-game tips

After verifying gameplay, check the installed mod for Tips resources. Add 10–30 original tips when the mod has none. Supplement existing tips where stock coverage leaves gaps or Auram changes the advice. Name actual items and actions from early, middle and advanced progression, give each tip one useful idea, and mix in light satire or humor. Keep major surprises out of the general rotation. Use supported Tips conditions where a reliable contextual requirement exists.

Use [the pack Tips resource format](../../../docs/QUEST_AUTHORING.md#in-game-tips). Confirm the live client loads the new IDs and that unrelated tips still appear in its pool. Document the resource folder in the chapter record.

## Play it, revise it, deliver it

1. Load the chapter and reward tables in an isolated test instance with the relevant pack configs, mods and dependencies. Exercise a fresh start, someone who did the work before opening the Journal, and a returning player with saved progress. Test a branch out of guide order and each teammate's individual assignment and automatic payout. Check IDs and dependency links across chapters and tables, and follow each route through to its capstone. Confirm progress survives reconnect, automatic Adapt amounts pay once on completion or eligible catch-up, and a second claim cannot pay twice. Verify previously completed quests with unclaimed Adapt rewards, including a login while the Adapt profile is loading. Confirm inventory and optional rolls stay pending until the player claims them. Claim each tier in-game and compare **all** possible drops to the earliest awarding quest across branches.
2. Open the Journal on a rendered client in the background. Mute the test instance and disable its narrator prompt. Inspect the whole chapter at fit-to-view and its busiest cluster at playing zoom, with editing off. Capture both views. Check the fresh welcome and the next available branches, plus late milestones on a progressed profile. Open a representative quest to check heading colors, wrapping, bullets, and the actual task and skill-reward icons and tooltips. Check branch direction, overlapping nodes, line crossings and whether capstones stand out. Fix issues in the SNBT and inspect the revised view. Record the screenshots and what you verified in the progression document. Use these Journal views as the visual evidence.
3. Verify adaptation purchases, higher ranks, native milestones, and effects both with the adaptation active and disabled. Confirm saved ranks and eligible historical milestones survive reconnect. Verify native payouts, denied or failed actions, independent player attribution, repeat limits and saved discovery receipts after reconnect. Confirm that native fieldwork XP and the separate automatic Journal Knowledge both pay correctly.
4. Commit the chapter, tables, tips, progression document and any source changes in their owning repos. Use `$deploy-to-modpack` from **each edited mod repository**, including AuramCore when edited, and verify the resulting jars and chapter assets together in Auram. Report the skill ID, chapter and document paths, commits/deployed versions, Journal images, and what the playtests established. Summarize the adaptations shipped, the welcome gate, implemented gameplay XP sources and representative rewards from all three tiers, including which capstones pay them.
