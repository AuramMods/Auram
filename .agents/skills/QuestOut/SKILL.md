---
name: QuestOut
description: Build or revise an Auram field-guide quest chapter for a named content mod, including its Adapt skill line and ranked adaptations, gameplay XP, tiered FTB rewards, in-game tips, layout review, and delivery.
---

# QuestOut

Use in the Auram pack. In goal mode, carry the named chapter through research, implementation, playtesting, commits, and delivery. A user can supply a gameplay name such as “Thaumcraft” even when the installed mod is called Thaumaturge. If the request names no target and the conversation supplies none, ask which mod to cover.

## Trace the mod as it plays in Auram

Read the [pack quest guide](../../../docs/QUEST_AUTHORING.md) and start or update [the progression record](../../../docs/progression/TEMPLATE.md) at `docs/progression/<modid>.md`. Record the installed version and which Auram configs, scripts, recipes, or disabled features change its progression.

Look in the local `AuramMods` organization checkout, usually `~/development/workspace/AuramMods`. Match the source to the installed Forge port and release. For example, there are both historical and ported Astral Sorcery sources. Use the mod's actual guidebook, research entries, advancements, recipes and code to trace the path from first contact through endgame. Use the installed JAR for third-party mods or where a checkout differs. Cite the guide entry, source file at a revision, or first-party documentation beside the mechanics it supports.

Draw a directed graph with meaningful milestones as nodes. Show true prerequisites, alternative routes, optional projects, parallel systems and genuine endpoints. Describe what changes for the player at each junction. Map every playable major system to a quest or cluster and account for any pack-disabled content. Use this graph when designing the Journal layout and deciding when rewards are safe.

## Register the skill and make the chapter playable

- Use the line reserved in the pack guide when one exists. Choose a durable `auram:<path>`, display name, description, recognizable registered item icon and 24-bit RGB color. Declare it once through `AuramSkills.register` at common setup before the first world starts.
- Read AuramCore's `docs/SKILL_API.md` and its implementation. If the active checkout predates it, locate the implementation with `git log --all -- docs/SKILL_API.md` in AuramCore. The assignment API and FTB bridge originated in commits `3a7268b` and `67e7b2d`. Integrate the existing code into the current release line when needed. Validate against the jars that will actually run together.
- Reveal the welcome on the mod's first meaningful discovery by default. Keep flexible task progress for early play and use the chapter's `hide_quest_until_deps_complete: 1b` so players see their next options. Assign the line to each eligible player via `AuramSkills.assign` before they can claim XP or knowledge. Reconcile on login from durable evidence and document which progress is personal or shared by FTB teams.
- Build the chapter under `minecraft/config/ftbquests/quests/chapters/`. Give each cluster a distinct part of the map. Use readable forks, side paths and convergence where the mod earns them. Preserve published object IDs as you iterate. Use short, colored section headings, bullets for the player’s steps, and a distinct note or success cue below. Use the [Journal formatting example](../../../docs/QUEST_AUTHORING.md#journal-copy-and-icons). When a task tooltip directs the reader to the description, say “below”. Write in the mod's own vocabulary. Give one concrete action, an observable sign of success and its significance. For example, an infusion quest can teach the player what an instability symptom looks like and how to counter it. For a machine chapter, name the input, the instrument to watch and the output that proves the rig is working. Use the in-game guide for deeper reading.
- Detect natural play with the Journal closed. Prefer a persisted advancement criterion, research flag, statistic, or mod-owned milestone. Use a non-consuming inventory task when possession is the achievement. A consumed ingredient, traded item or teammate's machine can be poor evidence of who did the work. Where needed, add a small server-side signal for the successful action, reconcile existing saves from evidence the mod already keeps, and explain any historical actions that cannot be recovered. A later milestone can establish an earlier one when every valid route required that earlier action. Put native events in a maintained mod when that gives other consumers a clean hook. Use AuramCore for pack policy and integration. Preserve optional dependencies.

## Design alternative discovery routes

Match entry to ordinary play in the installed build. Test the mod’s guidebook opening or a transformed Akashic Tome when that shares the intended interaction. Add an independent route for players who skip the book, such as a successful starter recipe, an accepted workstation input, a first research completion, or possession of a deliberately chosen progression item. Honor an explicit holding trigger for a named book. A guidebook that drops incidentally can use an actual reading trigger. Look up the exact book, held stack, recipe, block and accepted interaction in source.

Use stable native evidence on returning saves. Choose exact starter items and actions. Ambient plants, naturally generated raw materials, generic ingredients and an entire item namespace are poor signals. Check the first qualifying action gives the player their line and its XP where applicable, that each alternate can reveal the chapter with the Journal closed, and that an incidental pickup keeps it hidden as a normal player. See [welcome and discovery](../../../docs/QUEST_AUTHORING.md#welcome-and-discovery).

## Connect gameplay to skill XP

Make regular play the main way to level the skill. Choose personally attributable actions across early, middle, and advanced play. Cover the mod's characteristic crafting, gathering, discovery, machines, combat or exploration as applicable. Check that a freshly eligible player can earn XP on their first meaningful action.

Award gameplay XP server-side after the mod accepts and finishes the action. Prefer native completion events and durable discovery IDs. When a narrow hook is needed, put it where inputs and results commit and keep the mod optional. Credit the owner or confirmed participants. Leave anonymous automation, previews, failures and fake players unpaid. Use the [pack gameplay XP guidance](../../../docs/QUEST_AUTHORING.md#gameplay-xp) and AuramCore's `docs/SKILL_API.md`.

Record each source in the progression document with its actual hook, player attribution, raw XP and repeat policy. Use durable first-time receipts for discoveries and per-activity budgets for repeatable work that can be farmed. Use the Journal for a smaller one-time XP bonus and as the main source of Adapt Knowledge. Verify the two paths independently.

## Implement ranked adaptations

- Design and implement the chapter's adaptations in the first QuestOut delivery by default. Aim for at least three, usually five to eight, that reward different mechanics the player learned. Give each a distinctive texture, a player-facing description, a prerequisite tied to a proven action, and higher ranks with stronger effects. Use the mod's public API or a narrow hook at the successful gameplay action. Apply effects only for eligible players and enforce unlocks on the server.
- Document every delivered adaptation in the progression record with its IDs, exact rank effects, costs, unlock evidence, caps or cooldowns, and how existing saves qualify. Include ideas for later additions when they help plan future progression.

## Budget and wire the rewards

Record each quest's fixed payouts and random reward tier in the progression document, then implement both in FTB Quests. Use fixed thematic supplies or a signature prize, modest one-time Adapt XP, and skill Knowledge throughout meaningful progression. Resolve the skill line’s display name and icon from its registration. Give mod-specific research tasks a relevant mod texture or item icon. Reserve permanent Power for a small number of justified capstones. Give the mod's genuine end quests powerful, useful rewards. Keep every payout manually claimable, including random rolls.

For each mod with obtainable items or block items, build three dedicated FTB reward tables, **Common**, **Rare** and **Epic**. Link all three to appropriate quests and keep them reusable by future quests. Use the [table format, balance rules and linked SNBT example](../../../docs/QUEST_AUTHORING.md#random-rewards-by-progression-tier). Document each entry, count, weight, earliest safe milestone and the quests that draw from the table. For a mod with no eligible items, record that fact and choose fixed progression rewards.

## Add in-game tips

After verifying gameplay, check the installed mod for Tips resources. Add 10–30 original tips when the mod has none. Supplement existing tips where stock coverage leaves gaps or Auram changes the advice. Name actual items and actions from early, middle and advanced progression, give each tip one useful idea, and mix in light satire or humor. Keep major surprises out of the general rotation. Use supported Tips conditions where a reliable contextual requirement exists.

Use [the pack Tips resource format](../../../docs/QUEST_AUTHORING.md#in-game-tips). Confirm the live client loads the new IDs and that unrelated tips still appear in its pool. Document the resource folder in the chapter record.

## Play it, revise it, deliver it

1. Load the chapter and reward tables in an isolated test instance with the relevant pack configs, mods and dependencies. Exercise a fresh start, someone who did the work before opening the Journal, and a returning player with saved progress. Test a branch out of guide order and a teammate's individual assignment and reward claim. Check IDs and dependency links across chapters and tables, and follow each route through to its capstone. Confirm progress survives reconnect, balances/inventory change only on claim, and a second claim cannot pay twice. Claim each tier in-game and compare **all** possible drops to the earliest awarding quest across branches.
2. Open the Journal on a rendered client in the background. Mute the test instance and disable its narrator prompt. Inspect the whole chapter at fit-to-view and its busiest cluster at playing zoom, with editing off. Capture both views. Check the fresh welcome and the next available branches, plus late milestones on a progressed profile. Open a representative quest to check heading colors, wrapping, bullets, and the actual task and skill-reward icons and tooltips. Check branch direction, overlapping nodes, line crossings and whether capstones stand out. Fix issues in the SNBT and inspect the revised view. Record the screenshots and what you verified in the progression document. Use these Journal views as the visual evidence.
3. Verify adaptation purchases, higher ranks, native milestones, and effects both with the adaptation active and disabled. Confirm saved ranks and eligible historical milestones survive reconnect. Verify native payouts, denied or failed actions, independent player attribution, repeat limits and saved discovery receipts after reconnect. Confirm that completing fieldwork still leaves its separate Journal Knowledge available for manual claim.
4. Commit the chapter, tables, tips, progression document and any source changes in their owning repos. Use `$deploy-to-modpack` from **each edited mod repository**, including AuramCore when edited, and verify the resulting jars and chapter assets together in Auram. Report the skill ID, chapter and document paths, commits/deployed versions, Journal images, and what the playtests established. Summarize the adaptations shipped, the welcome gate, implemented gameplay XP sources and representative rewards from all three tiers, including which capstones pay them.
