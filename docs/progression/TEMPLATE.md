# <Mod display name> progression in Auram

Copy to `docs/progression/<modid>.md`. Replace the prompts with evidence
and decisions for the installed version. Keep this record current as the
chapter ships and later proposals are selected.

## What this version contains

Give the installed mod ID and version, matching source revision or jar,
guidebook and relevant pack overrides. Note any upstream features disabled
or absent here. Identify the chapter file and the Adapt line's ID, name,
description, item icon and RGB color.

## Playable progression

Draw the mod's directed graph in Mermaid or an indented adjacency list.
Label forks, alternate prerequisites, optional systems and endpoints. Explain
when a player gains a new capability. Cite a specific book entry, recipe,
advancement or source revision beside each conclusion.

| Milestone / quest ID | Prerequisites or alternatives | What the player does and unlocks | Signal, owner and catch-up evidence | Map region | Fixed payout and table tier | Source |
| --- | --- | --- | --- | --- | --- | --- |

## Reward tables

For each of Common, Rare and Epic, link the SNBT file, record its object ID,
and list all quests that award it. Fill in one row per possible item.

| Tier | Item ID and count | Relative weight | Earliest awarding quest on each route | Why this is safe at that point |
| --- | --- | --- | --- | --- |

Give chapter totals for skill XP, knowledge and permanent Power. Call out each
capstone's guaranteed reward and any additional roll.

## Ideas for a later pass

List at least three unchecked adaptations, usually five to eight. For each,
describe an observable effect, when it would unlock, and a limit or trade-off.
Use a separate bullet per idea in this form.

- [ ] **Ability name** — effect, unlock point, balance.

Offer several possible triggers for the currently open welcome quest.
Consider a relevant item, visit, earned skill level, or future main-chapter
milestone. Describe whether combined requirements are alternatives or all
required, and how players with prior progress would qualify.

For each proposed ongoing XP hook, record the server event or mod state, who
did the work, and when it deserves another payout. Include the likely owning
repo and any automation or repeat-action concerns.

## Playtest and delivery

Link the rendered Journal overview and cluster detail. Record what changed
after visual inspection. Summarize fresh, out-of-order and returning-player
results, team behavior, and actual manual claims across all three tiers.
Reference the tested versions and any mod releases used by the chapter.
