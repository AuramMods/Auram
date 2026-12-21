# qCraft Reimagined progression in Auram

## Installed release and evidence

Auram ships qCraft Reimagined 1.2.3, the AuramMods Forge 1.20.1 build at tag `v1.2.3` and commit `5725bafa21ad9fd6c7941c203c275adf15128ad6`. The installed JAR has SHA-256 `5b8659945179a17e5ca11a577d83f8ac07bc452f40772d7f190e9496ff617dfa`, matching the GitHub asset digest. It reached world-ready on Forge 47.4.10 and Java 17 with AuramCore 1.0.178. The native archive has 13 recipe definitions, 10 player progression advancements, 7 block loot resources, 4 ore feature resources, 20 Field Guide entries across six sections, and 20 original Tips. The supported pack integrations include Patchouli and Curios. Use the shipped Forge book and source when reading about containers, observations and region moves. [Exact release](https://github.com/AuramMods/qcraft/releases/tag/v1.2.3) · [Forge source](https://github.com/AuramMods/qcraft/tree/5725bafa21ad9fd6c7941c203c275adf15128ad6).

## Research before authoring

| Region | Behavior in the installed version |
| --- | --- |
| Ore and dust | Both types require an iron-tier pick or better. The ordinary feature attempts eight placements per chunk in its stone replacement target, across the configured uniform range to Y 15. The deep feature attempts eight in its deepslate target with a distribution centered near the bottom of the Overworld. Silk Touch recovers the ore; an ordinary drop is one Quantum Dust before Fortune. Nine dust compact into a block and unpack into nine. The base entry advancement detects possession of dust. Auram's Journal can use a deliberate mine, starter craft or exact Guide to avoid triggering from incidental dust. See `basics/ore`, `basics/dust` and the two `ore_quantum` placed features. |
| Guide and materials | Craft a normal Book and Quantum Dust to get `patchouli:guide_book` tagged `{"patchouli:book":"qcraft:guide"}`. Patchouli must be installed on both sides to enable the recipe and book. Four dust make Observation Essence in a cross around an empty center, four dust form the Superposition square, and five dust form the Entanglement pattern. The latter links matched blocks or computers. See `basics/field_guide` and `basics/essences`. |
| Programmed faces | A 3×3 grid has six world-direction slots, the essence in the center and the top-right and bottom-right empty. Each face holds a block item or Air. Two distinct block types, counting Air, are required. Observer-Dependent uses the selected face. Quantum chooses between that face and its opposite. Resets happen after all observations end. Stand back about four blocks and change view direction for a clean first trial. Native close-range presence within two blocks can hold the observation after turning away. Inert models are also registered as separate items. The native inventory challenge expects those exact items, which are available in the creative inventory and have no ordinary survival acquisition recipe. A normal qBlock going inert does not give you a plain inert item. See `qblocks/faces`, `qblocks/observer_dependent`, `qblocks/quantum` and `reference/advancements`. |
| Goggles and machines | Craft the Anti-Observation pair and put it in the Curios Goggles slot. Its wearer does not trigger the native gaze or close-presence scan. Another player or a powered observer can still hold the block. The plain Quantum Goggles are a cosmetic creative variant. A programmed face can include a standalone chest or machine. Same-type faces each keep separate component data. Work in the visible face, switch away, return to the face and verify its contents. Properly mining a qBlock returns its programmed stack with saved face data. Multiblock machines can still need their other parts. See `qblocks/goggles`, `qblocks/machines`, `QBlockRecipe` and `ServerPlayerGameModeMixin`. |
| Entanglement | Use one Entanglement Essence between two unlinked items on the same row with every other slot empty. qBlocks must match in type, six faces and stored data. The recipe returns two stacks sharing a frequency. A personal observation at one site also displays the selected face at its linked site. Both observations must release before a new trial. Pending display state applies on chunk load. Links do not force-load chunks. Computers use the same recipe with two unlinked computers. See `entanglement/pairing`, `entanglement/observing`, `EntangledPairRecipe` and `QBlockData`. |
| Redstone automation | Place the Automated Observer directly beside the target and power the opposite side. Turn it off and allow all observations to release before the next trial. Build the manual's East/West Redstone Block and Stone circuit and read the lamp after it settles. Legitimate outcomes may repeat. The scanner records the nearest player within ten blocks for the stock automated-observation advancement. That proximity is not reliable evidence that the player operated the machine. Actual paid personal credit should use known placement or a validated player action. See `automation/observer`, `automation/randomness` and `QBlockTickListener`. |
| Paired stations | One computer and a charged Coolant Cell per initiating side suffice when the two computers are already paired. Match a pylon base on each compass arm, one to eight blocks from its center. Use an Observer-Dependent base with Gold on the face toward the computer and Obsidian on the other five faces. The farthest valid base is used. Match all offsets between the stations and put equal continuous Obsidian columns above the bases to increase height. The first guide build uses four bases per side, two blocks out, height one, computers 12 blocks apart and a 3×3 cargo interior. Registration and status inspection precede any movement. See `computers/computer`, `computers/pylons`, `computers/first_swap` and `QuantumComputer.findConnection`. |
| Operation and coolant | A fresh Coolant Cell has 100 charges and occupies the initiating computer slot. The top sided inventory accepts a cell. A used cell plus Blue Ice refills it, preserving the normal single-cell result. Computers and pylons stay in place. Movable ordinary block states inside the clear, equal, loaded and distinct regions exchange. Players and mobs stay where they are. qBlocks and any block entities in cargo are rejected. The native operation batches changes, rolls back writes it cannot complete, then charges the successful source and triggers its player advancement. It can also accept an empty or identical pair of cargo regions, so require actual changed cargo for a new work receipt. Use the Guide's error pages for mismatched offsets, heights, world bounds or missing coolant. See `computers/coolant`, `computers/status` and `QuantumComputer.energize`. |
| Native operations and maintenance | The stock Guide includes administrative status, pylon kits and record management. Those commands are operator utilities outside the survival path. Keep map travel recommendations within the paired stations' same-dimension, loaded-region rules. Native Tips already explain the standard dust, face, goggles, observer, coolant and swap mechanics. |

The installed progression permits real committed receipts from programmed crafting, pair creation, visibility transitions in `QBlockData`, actual survival qBlock recovery and a nonempty completed region move. The main advancement branch has genuine paired-observation and computer-swap criteria suitable for existing-save recovery. Current automated thresholds can be recovered for Journal tasks from the original native advancements where appropriate. A placed plain inert block, ordinary dust pickup, or successful recipe preview should not be accepted as personal work.

## Quantum design

Register `auram:quantum` as **Quantum**, using the Quantum Computer icon and qCraft's green `0x1EC76A`. Discover the line when holding the exact qCraft Field Guide, including a Tome exposing the tagged Patchouli book, or completing genuine ore, starter recipe or qBlock work. Reconcile saved ore mining, exact starter crafts and genuine paired-observation or computer advancements once per player session. A later historic swap can reopen the Journal and complete the old swap milestone. New swap XP, the coolant perk and the advanced cargo tests require evidence from a changed native region. Personal skill XP is separate from shared FTB quest progress.

Branch the chapter into Dust and Programming, Hidden Machines, Entangled Observation, Redstone Trials, and Quantum Stations. Program the three native directions/behavior examples, handle a real preserved container, pair and personally observe two blocks, run the native Redstone experiment, refill used coolant, then operate paired, correctly aligned stations. Teach the first 3×3 swap and an expanded or taller working cargo frame separately. For the advanced condition inspect actual changed cargo and the transferred dimensions. Reserve permanent Adapt Power for the working laboratory and advanced cargo capstones. Recognize the creative-only cosmetics and inert models in the guide text.

Keep Observation Essence in your offhand and sneak-use the listed item on a block. Each row takes one Power and costs 3, 3 and 4 Knowledge before modifiers. Earn the unlock yourself. Your marks and orders clear when you leave the dimension or disconnect.

| Power | Unlock | I | II adds | III adds |
| --- | --- | --- | --- | --- |
| Blind Spot | Mine Quantum Ore with the right tool. | Use a compass to list up to eight free faces within six blocks. Quantum faces show both possibilities. | Use paper on a qBlock to save the angle from your feet. Repeat to remove it. | Use an empty map to light a path through your marks. Face each indicated block as you walk. The path stops at obstacles or a change of face. |
| Schrödinger's Workshop | Program a block. | Touch a side with a book to read its program without observing it. | Use a clock while watching a face to keep it for ten seconds after you turn away. | Hold up to 16 faces. Sneak-use string on a block to release them together. Other viewers still count. The next observation can change the faces. |
| Twin Witness | Make an entangled pair. | Touch either end with a glass pane to check both observers. | Use a bell to ring once when both ends clear. | Use a repeater to queue your angle instead. Keep both ends loaded within 32 blocks for up to a minute. |
| Cold Chain | Refill a worn Coolant Cell. | Use Blue Ice on a paired computer to supply exhausted cells from your inventory. Each refill takes one Blue Ice. | Use a gold nugget to reserve the last charge for incoming freight. | Use a redstone torch to stop departures and warn players at the far end if it has no return charge. Repeat each control to switch it off. |
| Freight Shadow | Swap different loads at paired computers. | Use a chest on the computer to compare loads. | Use a tripwire hook to seal both loads. A change to either side stops your swap. Repeat to unseal. | Use a hopper to request one incoming shipment when your platform clears. Stay nearby for up to a minute. Repeat to cancel. |

Stay within eight blocks of your computer and keep both stations loaded. Controls follow one station pair at a time. Each successful exchange costs one charge. The platforms move blocks, not people. Leave machines and programmed blocks out of cargo. The preview checks up to 4,096 spaces per side. Automatic returns wait for a clear destination and do not earn swap XP.

Loading tips: `minecraft/kubejs/assets/auram/tips/qcraft/`.

Keep the native 20 Tips and include the new skill mechanics in the relevant Journal field notes. Use Common crafting supplies at entry, Rare laboratory materials, and late Epic coolant and dust stock. Invalid or already configured pairs are unsuitable random rewards. Provide diagrams for the native face grid, lamp experiment, and pylon layout, with stock guide entries linked in the research record.

Verify native Forge ore, actual recipe takes and refunds, exact tagged book, physical qBlock and Curios behavior, real paired machine data, genuine automated trials, refused station operations and successful ordinary-block cargo. Use the shipped Guide and Tips on a muted background client and exercise the authored FTB chapter on dedicated Forge. Confirm that claimed payouts, ownership and purchased ranks reload and that AuramCore starts when qCraft is absent.

## Personal work and skill rewards

Quantum tasks use registered qCraft equipment and the Quantum Computer skill icon. The welcome is initially hidden. Work and rank receipts belong to the acting player. Teams can share chapter progress and claim their own eligible rewards. The first slot and tooltip for a configured qBlock keep the native item distinction.

| Work | Native success and attribution | First XP | Repeat XP / five-minute cap |
| --- | --- | ---: | ---: |
| Discover the lab | Exact held guide, recorded ore or craft, or attributable qCraft work | 10 | — |
| Basic supplies | Actual Guide or installed starter recipe taken from its result | 7 per item | 1 / 14 for eligible starter supplies |
| Harvest or recover | Correct-tool mining of each ore or recovery of a tracked qBlock | 8 per ore / 10 for recovery | 2 / 20 for mining and 1 / 10 for recovery |
| Program faces | Successful observed or superposed imprint from the crafting result, plus the first true Gold/Obsidian base recipe | 10 per imprint class | 2 / 16 for ordinary imprints |
| Pair systems | Native craft pays a matching block or computer pair with a shared frequency | 14 per family | 2 / 14 |
| Observe or release | Native collapse from the player, shared pair display and subsequent collapse of that same pair after release | 9, 13 and 8 respectively | 1 / 14 for observation, 1 / 10 for linked observation |
| Observe a machine face | Live observed block entity, and later two populated saved Chest faces of the same block | 11 and 14 | — |
| Work a powered observer | Native automatic display and Redstone Block outcome credited to the placed observer's owner | 12 and 13 | 1 / 12 for automatic observations |
| Refill a cell | Paid worn-cell and Blue Ice recipe | 10 | 1 / 10 |
| Inspect a ready station | Open an actual computer menu with a valid paired layout | 8 | — |
| Swap working cargo | Committed nonempty block exchange and first expanded-volume exchange | 17 and 20 | 2 / 16 for working swaps |

Mining pays ordinary ore XP. Crafting and swapping use the full native cost. Observation XP goes to the observer or the owner of the active Automated Observer.

## Manual supply tables

| Tier | Weighted stacks, quantity / weight | Entry point |
| --- | --- | --- |
| Common | Quantum Dust 3 / 6 or 5 / 2, Observation Essence 1 / 4, Glass Pane 12 / 4, Redstone 8 / 4, Copper Ingot 6 / 3 | Available from sample collection or early supply experiments. Materials help the player build the next experiment. |
| Rare | Quantum Dust 8 / 5, Superposition Essence 2 / 4, Observation Essence 2 / 5, Entanglement Essence 1 / 3, Automated Observer 1 / 3, Obsidian 8 / 4 | Granted by first real observations, a shared pair, or station workshop proof. The observer is stock circuit equipment. |
| Epic | Quantum Dust Block 2 / 5, Coolant Cell 1 / 5, Entanglement Essence 3 / 4, Observation Essence 5 / 4, Superposition Essence 4 / 3, Blue Ice 8 / 4 | **Commission the Observation Lab** and **Quantum Freight in Service** each offer one stack and one personal Power point. |

The mod supplies its own 20 native Tips, including ore, programming, goggles, experiments, pylons and station operation. The Journal field notes explain where the new Quantum perks apply.

## Quest ledger

| Order | Dependencies | Personal proof or hardware | XP / Knowledge / Power | Supplies | Reference |
| --- | --- | --- | --- | --- | --- |
| The Quantum Field Guide (`7AFD000000000100`) | — | `discovery` | 10 / 1 / 0 | — | basics/field_guide |
| A Sample From Below (`7AFD000000000200`) | The Quantum Field Guide | `qcraft:quantum_dust` | 14 / 2 / 0 | Quantum Dust ×2, Common roll | basics/ore |
| Shallow Green Veins (`7AFD000000000300`) | A Sample From Below | `mine/stone` | 19 / 3 / 0 | Common roll | basics/ore |
| A Deeper Sample (`7AFD000000000400`) | A Sample From Below | `mine/deepslate` | 19 / 3 / 0 | Common roll | basics/ore |
| Nine Specimens in One Block (`7AFD000000000500`) | A Sample From Below | `qcraft:quantum_dust_block` | 16 / 3 / 0 | Common roll | basics/dust |
| Essence of Observation (`7AFD000000000600`) | A Sample From Below | `qcraft:observation_essence` | 16 / 3 / 0 | Common roll | basics/essences |
| Six Faces, One Block (`7AFD000000000700`) | Essence of Observation | `imprint/observer_dependent_block` | 21 / 4 / 0 | minecraft:stone ×12 | qblocks/faces |
| Look From Both Sides (`7AFD000000000800`) | Six Faces, One Block | `observe/dependent` | 23 / 5 / 0 | Rare roll | qblocks/observer_dependent |
| A Mere Bystander (`7AFD000000000900`) | Essence of Observation | `qcraft:anti_observation_goggles` | 18 / 4 / 0 | — | qblocks/goggles |
| Essence of Superposition (`7AFD000000000A00`) | Essence of Observation | `qcraft:superposition_essence` | 18 / 4 / 0 | Common roll | basics/essences |
| An Opposite Choice (`7AFD000000000B00`) | Essence of Superposition | `imprint/quantum_block`, `observe/quantum` | 23 / 5 / 0 | Rare roll | qblocks/quantum |
| Unseen Storage (`7AFD000000000C00`) | Six Faces, One Block | `observe/storage` | 23 / 5 / 0 | — | qblocks/machines |
| Two Inventories in One Space (`7AFD000000000D00`) | Unseen Storage | `storage/isolated` | 25 / 5 / 0 | Rare roll | qblocks/machines |
| Pick Up the Whole Experiment (`7AFD000000000E00`) | Unseen Storage | `observe/recovered` | 25 / 5 / 0 | Rare roll | qblocks/machines |
| Essence of Entanglement (`7AFD000000000F00`) | The Quantum Field Guide | `qcraft:entanglement_essence` | 14 / 2 / 0 | Common roll | basics/essences |
| Two Blocks, One Frequency (`7AFD000000001000`) | Essence of Entanglement | `pair/qblock_known` | 19 / 3 / 0 | Essence of Observation ×1 | entanglement/pairing |
| A Shared Observation (`7AFD000000001100`) | Two Blocks, One Frequency | `observe/entangled` | 21 / 4 / 0 | Rare roll | entanglement/observing |
| Let Both Ends Go (`7AFD000000001200`) | A Shared Observation | `observe/released` | 23 / 5 / 0 | — | entanglement/observing |
| The Redstone Lab (`7AFD000000001300`) | The Quantum Field Guide | `qcraft:automated_observer` | 14 / 2 / 0 | Common roll | automation/observer |
| A Machine Makes the Observation (`7AFD000000001400`) | The Redstone Lab | `observe/automation_known` | 19 / 3 / 0 | minecraft:redstone ×5 | automation/observer |
| A Lamp With Two Answers (`7AFD000000001500`) | A Machine Makes the Observation | `observe/redstone_known` | 21 / 4 / 0 | Rare roll | automation/randomness |
| Commission the Observation Lab (`7AFD000000001600`) | A Lamp With Two Answers, A Shared Observation | `observe/redstone`, `observe/entangled` | 44 / 8 / 1 | Essence of Superposition ×2, Epic roll | Laboratory capstone |
| Build the Station Computers (`7AFD000000001700`) | The Quantum Field Guide | `qcraft:quantum_computer` | 14 / 2 / 0 | Common roll | computers/computer |
| Send to a Paired Station (`7AFD000000001800`) | Build the Station Computers | `pair/computer_known` | 19 / 3 / 0 | — | computers/first_swap |
| A Cold Start (`7AFD000000001900`) | Build the Station Computers | `qcraft:coolant_cell` | 16 / 3 / 0 | — | computers/coolant |
| Eight Gold Faces (`7AFD000000001A00`) | Send to a Paired Station | `imprint/pylon` | 21 / 4 / 0 | Rare roll | computers/pylons |
| Trade Marked Cargo (`7AFD000000001B00`) | Eight Gold Faces | `swap/basics` | 23 / 5 / 0 | Coolant Cell ×1, Rare roll | computers/first_swap |
| Recharge the Cell (`7AFD000000001C00`) | Trade Marked Cargo | `coolant/refill` | 25 / 5 / 0 | Rare roll | computers/coolant |
| Diagnose Before Energizing (`7AFD000000001D00`) | Trade Marked Cargo | `station/aligned` | 25 / 5 / 0 | — | computers/status |
| Increase the Working Envelope (`7AFD000000001E00`) | Trade Marked Cargo | `swap/expanded` | 25 / 5 / 0 | — | computers/pylons |
| Quantum Freight in Service (`7AFD000000001F00`) | Increase the Working Envelope, Recharge the Cell | `swap/expanded`, `coolant/refill` | 44 / 8 / 1 | Quantum Dust Block ×1, Epic roll | Freight capstone |

The Journal awards 657 Quantum XP, 123 Knowledge, and 2 Power across the chapter.

## Release verification (before the redesign)

AuramCore 1.0.179 passed 139 build tests. The dedicated Forge 47.4.10 fixture ran native ore drops, paid crafting results, Curios goggles, two independently populated Chest faces, retrieval of the programmed stack, a shared pair and release, both lamp outcomes, and the native station menu and Energize button. The observer's owner earned the real work while a closer player received no personal proof. A station with missing pylons or unsupported cargo spent no coolant. An accepted exchange with identical regions paid the stock charge and did not award cargo credit. Marked cargo moved in both the initial and taller frames. With a tagged book belonging to another mod and loose dust, the fresh collector remained unassigned.

| Native measurement | Rank I | Rank II | Rank III | Disabled |
| --- | ---: | ---: | ---: | ---: |
| Additional ordinary XP from an eligible ore | 1 | 2 | 3 | 0 |
| Essence recovered per twenty paid imprints | 3 | 6 | 9 | 0 |
| Entanglement Essence recovered per twenty paid pairs | 2 | 4 | 6 | 0 |
| Blue Ice recovered per twenty genuine refills | 2 | 4 | 6 | 0 |
| Charges preserved per twenty real cargo moves | 2 | 4 | 6 | 0 |

The server completed all 31 authored quests with 20 manually claimed one-stack rolls and both Power rewards. The test provided gear and blocks for experiments and earned each work receipt through the native path. A restart verified persisted observer ownership, the real coolant wear count, rank III, both capstone claims, and saved task proof. The release also reached world-ready in a fixture without qCraft.

The muted background client transformed the exact Field Guide through the installed Akashic Tome and opened it with a native book interaction. It checked the initially hidden chapter, readable next steps, the chapter and its laboratory at two zoom levels, the task icon and “below” text, localized Quantum and its computer icon, and 20 qCraft Tips alongside 81 existing Tips. The isolated client emitted the existing Forge NightConfig unload exception after saving its world and screenshots.

- Journal views and the native Field Guide are in `/private/tmp/auram-quantum-qa/client179-layout/screenshots`.
- Dedicated evidence is in `/private/tmp/auram-quantum-qa/dedicated-native-release179-delivery.log` and `/private/tmp/auram-quantum-qa/dedicated-reload-release179-delivery.log`.
- The production JAR SHA-256 is `5acf0b0d62dad44a431972b307257bc1ac09be4be39c2ab31f36932257cca0d6`. [AuramCore 1.0.179 release](https://github.com/AuramMods/AuramCore/releases/tag/1.0.179).
