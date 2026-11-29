# Integrated Dynamics in Auram

## Installed stack

Auram runs Forge 1.20.1. The three playable Cyclops modules below booted together on Forge 47.4.10 with the pack's configuration. CyclopsCore 1.21.3 and CommonCapabilities 2.9.11 supply the shared APIs. Integrated Villages and its Integrated API dependency are a separate structure generation project.

| Module | Installed version | Exact source |
| --- | --- | --- |
| Integrated Dynamics | 1.29.11 | [Forge distribution](https://www.curseforge.com/minecraft/mc-mods/integrated-dynamics/files/7473316) · [Source](https://github.com/CyclopsMC/IntegratedDynamics/tree/5f5aab02d0949aeb09d5d294f114f3a97a2abe0c) |
| Integrated Crafting | 1.4.2 | [Forge distribution](https://www.curseforge.com/minecraft/mc-mods/integrated-crafting/files/7473345) · [Source](https://github.com/CyclopsMC/IntegratedCrafting/tree/e7f4671a14a097133392ebc12f6b89e0e3b3c63a) |
| Integrated Terminals | 1.6.17 | [Forge distribution](https://www.curseforge.com/minecraft/mc-mods/integrated-terminals/files/7473410) · [Source](https://github.com/CyclopsMC/IntegratedTerminals/tree/aef6457ba7dea0ced1594c6f7a6bd53be79da5e7) |

The three distributed jars match the installed SHA-256 hashes, respectively `7462e571a4467edc2cc4bcd9d8490539aca420514a660f9f9aacf4576145de3d`, `d814cb1cf81a2407393406bf4b10f60839d0fbf13b7e0d18377542bd9c36462c`, and `77779714bab754a1dbf23bec1f79a7fe53dfc462319b961ceb183133719d5a7c`. The jars ship 295, 3 and 7 recipe definitions respectively, with 40, 6 and 5 advancement definitions. Cyclops parses its guide pages from the installed book XML and the localized `info_book.*` strings. No installed module supplies Tips resources.

Ordinary network upkeep uses an energy consumption multiplier of zero in Auram. The two Mechanical Machines each use 80 FE per working tick and have 100,000 FE buffers. Their output checks remain active. The Energy Battery starts at 1,000,000 FE. Normal part offsets are capped at 32 blocks, and directional connector offsets at 512. The Logic Network can work without a battery under this preset. The battery and its FE remain useful for Mechanical Machines and for inspecting energy storage. [Dynamics config](../../minecraft/config/integrateddynamics-common.toml) · [Crafting config](../../minecraft/config/integratedcrafting-common.toml) · [Terminals config](../../minecraft/config/integratedterminals-common.toml).

## Entry and material routes

The guide is the actual `integrateddynamics:on_the_dynamics_of_integration` item. It is available from the recipe with a Book and two Crystalized Menril Chunks, or from Auram's Book of Holding. The Akashic Tome stores it under its `integratedtunnels` alias and has the exact guide item whitelisted. Holding the transformed result is equivalent to holding the stand-alone book. The native root advancement accepts any mod item, so an isolated Menril Berry, sapling or decorative block is too permissive for chapter discovery. Meaningful returning-player evidence is a recorded first device craft or a validated logic action. [Tome recipe](../../minecraft/scripts/tome.zs) · [Tome aliases](../../minecraft/config/akashictome-common.toml) · [Guide, recipes, and advancements](https://github.com/CyclopsMC/IntegratedDynamics/tree/5f5aab02d0949aeb09d5d294f114f3a97a2abe0c/src/main/resources/data/integrateddynamics).

| Fieldwork | Native behavior and observable success |
| --- | --- |
| Find Menril | Meneglin is the guide's reliable landmark. The installed biome modifier also adds Menril trees elsewhere in the Overworld. Take the sapling, logs and berries as three separate resources. Whether the initial log has resin-filled texturing does not alter the core wood-processing lesson. |
| Manually press and cast | Insert one log in a raised Squeezer and fall onto the plate until it is fully depressed. A Menril Log makes 1,000 mB of Menril Resin and one plank makes 250 mB. Resin moves toward the two sides of the machine's axis. A Drying Basin takes 1,000 mB and 150 ticks to cast a Crystalized Menril Block, which splits into nine chunks. A redstone pulse resets the press. A player landing on the plate is a discrete indication of participation. The native press ticker commits the input, fluid and result after the plate bottoms out. |
| Power and automate | Make an Energy Battery from six chunks, two crystal blocks and one redstone block. Combine one battery with a furnace to make the Coal Generator. Fuel or an external FE supply can run the machines. A Mechanical Squeezer has a 15-tick Menril Log recipe and starts at native progress −1 when idle and puts 1,000 mB into its tank, alongside guaranteed and chance item outputs. The Mechanical Drying Basin recipe durations are 15 ticks for Menril Resin and 30 for Liquid Chorus. An idle machine spends one extra working tick advancing from −1 to 0. One Menril batch from idle uses 1,280 FE at the stock 80 FE/t. Output room is required before the machines advance or commit a result. The pack's machine costs remain independent of ordinary cable upkeep. |
| Process Chorus | A manually squeezed Popped Chorus Fruit supplies 125 mB of Liquid Chorus. Eight supply a full bucket for the corresponding block, with a 300-tick manual cast. The Mechanical Squeezer accepts Popped Chorus Fruit and Proto Chorus in separate recipes and supplies item chances as well as fluid. It can handle repeats through its input inventory while the press needs a reset. |
| Monitor batteries | Redstone can enable a block battery's auto-export. A held item battery has its own auto-supply toggle. The native item capability actually debits the source and credits a supported held destination. Batteries on the same Logic Network appear in the Storage Terminal's Energy tab. |

## Logic, connectivity and installed extensions

| Fieldwork | Native behavior and observable success |
| --- | --- |
| Network foundations | Logic Cables join compatible sides and support one part per face. A crafting batch uses six Menril Chunks, two sticks and redstone for three cables. Variable Cards carry references or written values. Variable Transformers serve as recipe components for read and write parts. The Wrench configures or detaches in context, the Labeller identifies cards and parts, and Facades conceal cable. |
| Inspect and trigger | A Redstone Reader facing a torch exposes an integer Redstone Value and a boolean Redstone aspect. Writing the matching aspect into a Variable Card binds it to that part ID. Put the card in a network Display Panel and flip the signal to see the value change. The native transmission criterion uses the integer Redstone Value card at level 15. Block, inventory, fluid, machine, entity, world, network, audio and extradimensional readers expose different typed aspects. Inventory and Machine Writers can interact with target behavior. The Display Panel reports a native variable error when a reference cannot resolve. |
| Program values | The Logic Programmer writes constants and operator expressions to supplied cards. For addition, write two Integer cards, use them as inputs to Addition, and put the operand cards in a connected Variable Store. Display the third card to resolve its references. Typed lists, recipe values, Ingredients, NBT, higher-order operators and predicates build on the same mechanism. The native Variable Created event fires during writing. Its caller decides whether an output is committed, and multipart Reader writes do not send a player in that event. |
| Preserve and route values | A Materializer samples the current value and writes a separate static card. A Proxy keeps a stable ID while the source can be replaced. A Delayer resolves the stored prior sample with bounded history. Wrench part offsets select a target beyond the immediately adjacent block. Mono-Directional Connectors link matching endpoints within their range. Omni-Directional Connectors in the same group share a network across dimensions when the endpoints are loaded. |
| Integrated Crafting | A Machine Reader can look up a recipe exposed by a supported target, or the Logic Programmer can author a Recipe with concrete ingredient and output values. Place a Crafting Interface targeting a Crafting Table, provide a working Recipe card, and check that the network registers it. An Attuned Interface can direct items, fluid and energy to separate sides. Crafting Writer schedules work on a channel when its prerequisites are met. The Jobs Terminal can inspect and cancel work. Job modes cover blocking, parallel interfaces, reusable ingredients and dynamic recipes. |
| Integrated Terminals | Attach a Storage Terminal to a battery network to see FE. Link the Portable Storage Terminal to an Omni-Directional Connector group. The storage panel displays the ingredient types actually exposed by the network. Text filtering and predicates apply to the ingredient tab's value type. Menril and Chorus Glass are separate materials for this extension. |

Integrated Dynamics registers the Energy ingredient network handler. Integrated Tunnels and Integrated Scripting are absent from Auram. The Crafting guide's Oak Log extraction and the Terminals guide's item and fluid storage lessons require the corresponding storage providers. The installed Logic Readers can inspect native item and fluid capabilities, and a Recipe card can register on a Crafting Interface. A chest plus an Inventory Reader does not supply the missing crafting ingredient network. Document the missing-provider state and teach the part registration, FE and job diagnostics workflows available in Auram. [Dynamics guide text](https://github.com/CyclopsMC/IntegratedDynamics/blob/5f5aab02d0949aeb09d5d294f114f3a97a2abe0c/src/main/resources/assets/integrateddynamics/lang/en_us.json) · [Crafting guide text](https://github.com/CyclopsMC/IntegratedCrafting/blob/e7f4671a14a097133392ebc12f6b89e0e3b3c63a/src/main/resources/assets/integratedcrafting/lang/en_us.json) · [Terminals guide text](https://github.com/CyclopsMC/IntegratedTerminals/blob/aef6457ba7dea0ced1594c6f7a6bd53be79da5e7/src/main/resources/assets/integratedterminals/lang/en_us.json).

## Integrator design

Register `auram:integrator` with the Logic Programmer item as its icon and a Menril teal accent. Integrator covers resources, machines, logic, connecting networks, and both installed add-ons. Each player can enter by holding the exact guide in either hand, crafting a Squeezer, Drying Basin, Logic Cable or Logic Programmer, or personally completing a supported native action. Returning players can qualify through vanilla craft stats and durable native criteria that confirm a relevant action. Retain Forge-side receipts for later FTB start checks, regardless of when they first open the Journal. Team branches can share completion. The Integrator skill and its Adapt reward eligibility are personal.

### Journal map

| Cluster | Entry and field exercises | What it opens |
| --- | --- | --- |
| Menril workshop | Find wood and the sapling. Prepare, operate and reset the press. Cast the resin and save both chunks and logs. | Logic and powered work can open independently after first contact. |
| Machines and batteries | Craft and fuel the generator, place a battery, make a normal powered batch and cast a mechanical batch. Teach sided tanks, FE, input buffers, output room and the separate Chorus branch. | The powered workshop capstone requires genuine personal contribution to a paid mechanical batch and a native crystallization. |
| Cable, read and write | Install cable and a reader, write a live aspect, display or transmit a measured signal, then use readers for other targets. Teach variable scope, direction, priority and channels. | Independent logic programming and part routing exercises. |
| Card logic and references | Compile native constants and an operator, put references in a Variable Store, then add a Recipe, predicate and list. Cover snapshots, proxy replacement, time delay, and both link types. | Native program and recipe cards for the extensions cluster. |
| Terminals and crafting | Inspect FE in an attached Terminal, link a Portable Terminal, accept an actual Recipe card on a real Crafting Interface, then use channel and job diagnostics. Explain when the missing item provider affects job execution. | The controls capstone requires authored logic, confirmed installed multipart devices, a registered recipe and a real native terminal session. |

Use three reusable reward tiers. Common supplies should be Menril starter stock, sticks, or already introduced cards. Rare rewards can include extra cable and Variable Cards after those materials are already obtainable. Epic quantities can support a workshop or repeat network build after its capstone. Gate rolls by the latest usable entry in their whole table. Two independent capstones each award one manually claimable Power. Knowledge and skill XP remain individually claimable, with gameplay the repeatable XP route.

### Gameplay attribution and adaptations

Use bounded per-action XP through AuramCore. Credit personally inserted raw material, a successful manual press stroke followed by a committed recipe, the actual output from a Basin, a paid Mechanical Machine batch, a program written to a real Variable Card, a committed part placement, meaningful native auxiliary card handling and the first completed session at each kind of working terminal. Repeat XP is limited per activity and shared across equivalent batch variants. A simulated output, empty UI preview, failed part attempt, teammate's idle rig or fake player has no XP. Allow limited one-time discovery credit for the actual native recipe or circuit milestones. Record a newly written Var ID by work category so touching the same card with the same expression is not a source of additional XP.

| Adaptation | Unlock evidence | Rank I / II / III |
| --- | --- | --- |
| Press Momentum | Complete a native manual press batch | Add one / two / three extra pressure steps to a valid landing on a loaded recipe, capped at the original bottom. Native fall threshold, contact geometry, material and reset stay in force. |
| Resin Tempering | Personally cast or extract a completed native Basin result | A personally supplied manual Drying Basin batch targets 90% / 83% / 75% of recipe time, rounded up. Native heat hazards, fluid quantity, output and recipe check remain active. |
| Frugal Drives | Contribute to a paid Mechanical Machine batch | Pay 90% / 82% / 75% of the configured FE rate on paid ticks in an attributed batch, rounded up to at least one FE for a nonzero rate. |
| Timed Strokes | Complete a Mechanical Drying Basin batch as the identified contributor | A personally fed powered batch targets 92% / 84% / 76% of its usual paid ticks, rounded up to a minimum of one positive tick. The native finalization simulation and item and fluid payment remain required. |
| Circuit Survey | Author an expression and successfully add a reading part | Sneak and tap a loaded local cable using the native wrench. Rank I reports attached parts and face, rank II adds channel and update settings, and rank III adds network size and upkeep. Uses the existing block interaction and produces a private report. |

Both machine speed benefits operate only while the registered adaptation is active and the player still qualifies for the marked batch. Mechanical discounts combine through native tick accounting. Keep any contribution proof bound to the exact block entity instance and the inserted input so automation, replaced materials or unrelated stacks cannot inherit a player's claim. A completed recipe clears the one-batch claim. Explain the supported manual input paths and additional test limits in the delivery record.

## Runtime receipts and rank details

| Work | Native signal | First XP | Repeat XP and five-minute limit |
| --- | --- | ---: | --- |
| First Integrator contact | Exact guide held, starter device crafted, or a qualifying native proof | 10 | Once per player |
| Fabrication | Real Forge crafting for installed Cyclops hardware | 4 per output type | 1 successful later craft, at most 16 |
| Manual press | Player's accepted landing and the native pressed input consumed | 11 | 2, at most 28 |
| Manual cast | Attributed native input consumed, or real finished item collected from the Basin | 12 | 2 personally poured casts, at most 26 |
| Powered press and Basin | Native finalization returns success on the personally fed input | 16 per machine family | 3, at most 32 shared |
| Part placement | Native multipart insertion succeeds | 8 for the first Reader, plus 6 per distinct part | 1, at most 18 shared |
| Reader and Programmer | Actual written or consumed card with valid native facade | 8–15 by card category | 2 when the work creates a new facade ID, at most 24 shared |
| Display, Writer, NBT and reference work | Matching native advancement criteria | 15 per criterion | Once per reported criterion |
| Crafting Interface | Changed supplied card has a slot recipe in the live network recipe index | 18 | Once per player |
| Terminal use | Opened a valid fixed, portable or Jobs menu, or first use of a battery-backed Energy tab | 10 per menu type, 13 for Energy | Once per personal session milestone |

The adaptations have IDs `auram:integrator/press_momentum`, `auram:integrator/resin_tempering`, `auram:integrator/frugal_drives`, `auram:integrator/timed_strokes`, and `auram:integrator/circuit_survey`. Their Adapt configuration uses initial cost 1, base cost 2 and three ranks. At stock machine settings, Frugal Drives charges 72, 66, and 60 FE per paid tick. Timed Strokes adjusts a 15-tick recipe duration to 14, 13, or 12 ticks. The machine's initial −1 progress step remains part of the stock accounting. Resin Tempering scales the Menril Basin's native 150-tick threshold to 135, 125, or 113 ticks. One extra native update performs the cast after that threshold is reached.

A manual press tracks the raw material stack present on the successful stroke. Manually pour fluid into an empty Basin with its native bucket interaction to create a contribution. Manual output collection can also prove a native cast that was produced by direct Squeezer transfer in the current loaded Basin. Hand-load an empty input slot in the Mechanical Squeezer or personally pour the Mechanical Drying Basin. Those benefits apply to the attributed loaded batch while its contributor remains eligible and within 16 blocks in the same level. Ordinary automation retains native behavior. In-flight attribution is tied to the loaded block entity and exact input, while completed recipes and rank purchases survive reconnect. Earlier unsupported machine activity can qualify by repeating the appropriate real action.

## Quest ledger

| Order | Dependencies | Personal proof or hardware | XP / Knowledge / Power | Supplies | Reference |
| --- | --- | --- | --- | --- | --- |
| On the Dynamics of Integration (`7AF3000000000100`) | — | `discovery` | 10 / 1 / 0 | — | Exact guide, Tome and personal work |
| Find a Menril Stand (`7AF3000000000200`) | On the Dynamics of Integration | `integrateddynamics:menril_sapling`, `integrateddynamics:menril_log` | 14 / 2 / 0 | — | Menril Basics and native biome modifier |
| Build a Squeezer (`7AF3000000000300`) | Find a Menril Stand | `integrateddynamics:squeezer` | 16 / 3 / 0 | — | Native Squeezer recipe and side output |
| Put Your Weight on It (`7AF3000000000400`) | Build a Squeezer | `batch/manual_press` | 21 / 4 / 0 | — | Committed Squeezer cycle |
| Give the Plate a Reset Pulse (`7AF3000000000500`) | Put Your Weight on It | `minecraft:lever`, `integrateddynamics:wrench` | 20 / 5 / 0 | — | BlockSqueezer reset |
| Cast a Menril Block (`7AF3000000000600`) | Put Your Weight on It | `integrateddynamics:drying_basin`, `batch/manual_basin` | 23 / 5 / 0 | Menril Sapling ×2 | Native Drying Basin completion |
| Split a Crystal Block (`7AF3000000000700`) | Cast a Menril Block | `integrateddynamics:crystalized_menril_block`, `integrateddynamics:crystalized_menril_chunk` | 22 / 5 / 0 | Common roll | Native chunk and block recipes |
| Keep a Menril Seed Stock (`7AF3000000000800`) | Find a Menril Stand | `integrateddynamics:menril_berries`, `integrateddynamics:menril_planks`, `integrateddynamics:menril_log_filled` | 16 / 3 / 0 | — | Menril tree materials |
| Light the Workshop (`7AF3000000000900`) | Split a Crystal Block | `integrateddynamics:menril_torch`, `integrateddynamics:menril_torch_stone`, `integrateddynamics:crystalized_menril_brick` | 24 / 5 / 0 | — | Native lights and crystal masonry |
| Build a Battery Bank (`7AF3000000000A00`) | On the Dynamics of Integration | `integrateddynamics:energy_battery` | 14 / 2 / 0 | — | Native battery and pack upkeep |
| Feed the Coal Generator (`7AF3000000000B00`) | Build a Battery Bank | `integrateddynamics:coal_generator` | 16 / 3 / 0 | Common roll | Native generator |
| Switch on Battery Output (`7AF3000000000C00`) | Feed the Coal Generator | `integrateddynamics:energy_battery`, `minecraft:redstone_torch` | 18 / 4 / 0 | — | Native block and item battery modes |
| Run the Mechanical Squeezer (`7AF3000000000D00`) | Feed the Coal Generator | `integrateddynamics:mechanical_squeezer`, `batch/powered_press` | 21 / 4 / 0 | Rare roll | Paid Mechanical Squeezer cycle |
| Run the Mechanical Drying Basin (`7AF3000000000E00`) | Run the Mechanical Squeezer | `integrateddynamics:mechanical_drying_basin`, `batch/powered_basin` | 23 / 5 / 0 | — | Paid Mechanical Drying Basin cycle |
| Route the Fluid Output (`7AF3000000000F00`) | Run the Mechanical Squeezer | `integrateddynamics:bucket_menril_resin` | 20 / 5 / 0 | — | Native auto-eject mode and cap |
| Squeeze a Chorus Sample (`7AF3000000001000`) | Run the Mechanical Squeezer | `minecraft:popped_chorus_fruit`, `integrateddynamics:bucket_liquid_chorus` | 20 / 5 / 0 | — | Native Chorus processing |
| Make a Proto Chorus Substitute (`7AF3000000001100`) | Squeeze a Chorus Sample | `integrateddynamics:proto_chorus` | 22 / 5 / 0 | — | Installed Proto Chorus recipes |
| Crystallize Liquid Chorus (`7AF3000000001200`) | Squeeze a Chorus Sample | `integrateddynamics:crystalized_chorus_block`, `integrateddynamics:crystalized_chorus_chunk` | 22 / 5 / 0 | Rare roll | Native Chorus drying recipes |
| Commission the Menril Workshop (`7AF3000000001300`) | Run the Mechanical Drying Basin | `batch/manual_basin`, `batch/powered_press`, `batch/powered_basin` | 44 / 8 / 1 | Epic roll | Personal production capstone |
| Lay a Logic Backbone (`7AF3000000001400`) | On the Dynamics of Integration | `integrateddynamics:cable` | 14 / 2 / 0 | — | Native Logic Cable |
| Build the Two Transformers (`7AF3000000001500`) | Lay a Logic Backbone | `integrateddynamics:variable`, `integrateddynamics:variable_transformer_input`, `integrateddynamics:variable_transformer_output` | 16 / 3 / 0 | Common roll | Native Variable Card and Transformer recipes |
| Install a Redstone Reader (`7AF3000000001600`) | Build the Two Transformers | `integrateddynamics:part_redstone_reader`, `part/reader` | 21 / 4 / 0 | Variable Card ×6 | Native multipart placement |
| Capture a Live Signal (`7AF3000000001700`) | Install a Redstone Reader | `card/reader` | 23 / 5 / 0 | — | Native Reader card output |
| Watch the Signal Change (`7AF3000000001800`) | Capture a Live Signal | `integrateddynamics:part_display_panel`, `part/display` | 25 / 5 / 0 | — | Native redstone observation criterion |
| Drive a Redstone Writer (`7AF3000000001900`) | Capture a Live Signal | `integrateddynamics:part_redstone_writer`, `part/transmission` | 25 / 5 / 0 | — | Native redstone transmission criterion |
| Measure the Block in Front (`7AF3000000001A00`) | Install a Redstone Reader | `integrateddynamics:part_block_reader`, `installed/part_block_reader` | 23 / 5 / 0 | — | Native Block Reader |
| Read a Chest Inventory (`7AF3000000001B00`) | Install a Redstone Reader | `integrateddynamics:part_inventory_reader`, `installed/part_inventory_reader` | 23 / 5 / 0 | — | Native Inventory Reader |
| Act on an Inventory Target (`7AF3000000001C00`) | Read a Chest Inventory | `integrateddynamics:part_inventory_writer`, `installed/part_inventory_writer` | 25 / 5 / 0 | — | Native Inventory Writer |
| Read a Fluid Tank (`7AF3000000001D00`) | Read a Chest Inventory | `integrateddynamics:part_fluid_reader`, `installed/part_fluid_reader` | 25 / 5 / 0 | — | Native Fluid Reader |
| Read the World and Its Entities (`7AF3000000001E00`) | Measure the Block in Front | `integrateddynamics:part_entity_reader`, `integrateddynamics:part_world_reader`, `installed/part_entity_reader` | 25 / 5 / 0 | — | Native entity and world readers |
| Test an Effect or Entity Writer (`7AF3000000001F00`) | Read the World and Its Entities | `integrateddynamics:part_effect_writer`, `integrateddynamics:part_entity_writer`, `installed/part_effect_writer` | 27 / 5 / 0 | — | Native effect and entity writers |
| Inspect the Audio Parts (`7AF3000000002000`) | Read the World and Its Entities | `integrateddynamics:part_audio_reader`, `integrateddynamics:part_audio_writer` | 24 / 5 / 0 | — | Native audio parts |
| Turn a Signal into Light (`7AF3000000002100`) | Watch the Signal Change | `integrateddynamics:part_static_light_panel`, `integrateddynamics:part_dynamic_light_panel` | 24 / 5 / 0 | — | Native light panels |
| Open the Logic Programmer (`7AF3000000002200`) | On the Dynamics of Integration | `integrateddynamics:logic_programmer` | 14 / 2 / 0 | — | Native programmer and portable conversion |
| Write Your First Integer (`7AF3000000002300`) | Open the Logic Programmer | `card/constant` | 19 / 3 / 0 | Common roll | Committed Programmer output |
| Make an Addition Expression (`7AF3000000002400`) | Write Your First Integer | `card/operator` | 21 / 4 / 0 | — | Native Operator facade |
| Bring the Operands into Scope (`7AF3000000002500`) | Make an Addition Expression | `integrateddynamics:variablestore` | 20 / 5 / 0 | Rare roll | Native Variable Store and lazy evaluation |
| Write a Typed List (`7AF3000000002600`) | Make an Addition Expression | `card/list` | 23 / 5 / 0 | — | Native list constant |
| Turn an Operator into a Filter (`7AF3000000002700`) | Write a Typed List | `card/list`, `card/operator` | 25 / 5 / 0 | — | Native higher-order operators |
| Read a Lectern's Data (`7AF3000000002800`) | Make an Addition Expression | `logic/nbt` | 23 / 5 / 0 | — | Native Lectern Data criterion |
| Look Up a Machine Recipe (`7AF3000000002900`) | Bring the Operands into Scope | `integrateddynamics:part_machine_reader`, `installed/part_machine_reader` | 25 / 5 / 0 | — | Native recipe handler and reader |
| Write the Oak Planks Recipe (`7AF3000000002A00`) | Look Up a Machine Recipe | `card/recipe` | 27 / 5 / 0 | — | Native Recipe facade |
| Inspect Machine Controls (`7AF3000000002B00`) | Look Up a Machine Recipe | `integrateddynamics:part_machine_writer`, `installed/part_machine_writer` | 27 / 5 / 0 | — | Native Machine Writer |
| Make a Wrench and Labeller (`7AF3000000002C00`) | On the Dynamics of Integration | `integrateddynamics:wrench`, `integrateddynamics:labeller` | 14 / 2 / 0 | — | Native wrench and labeller |
| Hide a Cable Run (`7AF3000000002D00`) | Make a Wrench and Labeller | `integrateddynamics:facade` | 16 / 3 / 0 | Common roll | Native Facades |
| Set a Part Offset (`7AF3000000002E00`) | Make a Wrench and Labeller | `integrateddynamics:enhancement_offset` | 16 / 3 / 0 | — | Native offsets and pack caps |
| Join Two Facing Endpoints (`7AF3000000002F00`) | Set a Part Offset | `integrateddynamics:part_connector_mono_directional`, `installed/part_connector_mono_directional` | 21 / 4 / 0 | — | Native mono connector |
| Repeat an Omni Group ID (`7AF3000000003000`) | Join Two Facing Endpoints | `integrateddynamics:part_connector_omni_directional`, `installed/part_connector_omni_directional` | 23 / 5 / 0 | Rare roll | Native connector groups |
| Read Across Dimensions (`7AF3000000003100`) | Repeat an Omni Group ID | `integrateddynamics:part_extradimensional_reader`, `installed/part_extradimensional_reader` | 25 / 5 / 0 | — | Native Extradimensional Reader |
| Take a Static Snapshot (`7AF3000000003200`) | Make a Wrench and Labeller | `integrateddynamics:materializer`, `logic/materializer` | 19 / 3 / 0 | — | Native materialization criterion |
| Give the Signal a Stable Reference (`7AF3000000003300`) | Take a Static Snapshot | `integrateddynamics:proxy`, `logic/proxy` | 21 / 4 / 0 | — | Native proxy criterion |
| Compare Present and Past (`7AF3000000003400`) | Give the Signal a Stable Reference | `integrateddynamics:delay` | 20 / 5 / 0 | — | Native Delayer history |
| Build a Storage Terminal (`7AF3000000003500`) | On the Dynamics of Integration | `integratedterminals:part_terminal_storage` | 14 / 2 / 0 | Common roll | Integrated Terminals native recipe and storage |
| Read the Energy Tab (`7AF3000000003600`) | Build a Storage Terminal | `terminal/storage`, `terminal/energy` | 19 / 3 / 0 | — | Native Energy network position and menu |
| Cut the Terminal Glass (`7AF3000000003700`) | Build a Storage Terminal | `integratedterminals:menril_glass`, `integratedterminals:chorus_glass` | 16 / 3 / 0 | — | Installed Terminals materials |
| Link a Portable Storage Terminal (`7AF3000000003800`) | Read the Energy Tab | `integratedterminals:terminal_storage_portable`, `terminal/portable` | 21 / 4 / 0 | — | Native portable binding |
| Mount a Crafting Interface (`7AF3000000003900`) | Build a Storage Terminal | `integratedcrafting:part_interface_crafting`, `installed/part_interface_crafting` | 19 / 3 / 0 | — | Native Integrated Crafting part placement |
| Register an Actual Recipe (`7AF3000000003A00`) | Mount a Crafting Interface | `card/recipe`, `craft/interface` | 21 / 4 / 0 | Variable Card ×12, Rare roll | Native committed Crafting Interface registration |
| Check the Jobs Terminal (`7AF3000000003B00`) | Register an Actual Recipe | `integratedterminals:part_terminal_crafting_job`, `terminal/jobs` | 23 / 5 / 0 | Menril Glass ×4 | Native Jobs Terminal menu |
| Configure a Crafting Writer (`7AF3000000003C00`) | Register an Actual Recipe | `integratedcrafting:part_crafting_writer`, `installed/part_crafting_writer` | 23 / 5 / 0 | — | Native crafting request and diagnostics |
| Compare the Attuned Interface (`7AF3000000003D00`) | Register an Actual Recipe | `integratedcrafting:part_interface_crafting_attuned`, `installed/part_interface_crafting_attuned` | 23 / 5 / 0 | — | Native attuned recipe discovery and side controls |
| Expose the Recipe Index (`7AF3000000003E00`) | Check the Jobs Terminal | `integrateddynamics:part_network_reader`, `installed/part_network_reader` | 25 / 5 / 0 | — | Native Crafting aspects |
| Commission the Controls Network (`7AF3000000003F00`) | Check the Jobs Terminal | `card/operator`, `part/display`, `craft/interface`, `terminal/energy`, `terminal/jobs` | 44 / 8 / 1 | Epic roll | Personal logic and add-on capstone |

The Journal awards 1353 Integrator XP, 268 Knowledge, and 2 Power across the chapter.

## Reusable reward tables

The tables each pay one weighted stack. Use Common after a player has starter Menril or circuit supplies. Use Rare after the first powered batch or an equivalent midchapter recipe, reference, or connector route. The two commissioning capstones alone draw Epic. These prizes replenish materials and already attainable parts. The names in the quest ledger show every quest that rolls each table.

| Tier | Item stacks and weights | Earliest linked milestones |
| --- | --- | --- |
| Common Menril Supplies | Menril Log ×12 (7), Crystalized Menril Chunk ×8 (6), Menril Planks ×20 (5), Stick ×16 (4), Paper ×12 (3), Redstone ×8 (3) | Split a Crystal Block, Feed the Coal Generator, Build the Two Transformers, Write Your First Integer, Hide a Cable Run, or Build a Storage Terminal |
| Rare Network Stock | Logic Cable ×12 (6), Variable Card ×16 (6), Crystalized Menril Chunk ×18 (5), Menril Log ×24 (5), Redstone ×14 (4), Menril Planks ×32 (4) | Run the Mechanical Squeezer, Crystallize Liquid Chorus, Bring the Operands into Scope, Repeat an Omni Group ID, or Register an Actual Recipe |
| Epic Commissioning Spares | Crystalized Menril Block ×4 (6), Logic Cable ×32 (6), Variable Card ×48 (5), Menril Log ×48 (5), Redstone Block ×4 (4), Menril Planks ×48 (4) | Commission the Menril Workshop or Commission the Controls Network |

The chapter is under `minecraft/config/ftbquests/quests/chapters/integrateddynamics.snbt`. Its table IDs and live definitions are in `minecraft/config/ftbquests/quests/reward_tables/integrateddynamics_*.snbt`. Twenty-two original Tips cover Menril production, FE, variables, connector groups, job diagnosis and storage. They live under `minecraft/kubejs/assets/auram/tips/integrateddynamics/`.

## Verification and delivery

Verified AuramCore 1.0.169 on Forge 47.4.10 with the three installed Cyclops modules. All 138 Core tests passed. The dedicated lab used separate real ServerPlayer profiles for the held book, native Book of Holding transformation, early crafting, saved craft stats and a player carrying incidental Menril. The first four discovery paths enrolled their players. Loose Menril, the generic possession advancement and the guide stored outside either hand left the chapter hidden.

The native fixture loaded and landed on the Squeezer, collected cast resin, paid for powered processing, checked FE shortfall and a full output at the native output validation check, and tested machine adaptations through all three ranks. With Rank III Frugal Drives, a 60 FE reserve could pay the first tick. Disabling Frugal Drives and Timed Strokes restored stock energy and duration on the same native entry points. The player wrote real integer, addition, Redstone Value and Oak Planks cards, used a Display Panel, performed a Wrench survey, opened working fixed Storage and Jobs Terminals, and registered a Recipe on an actual Crafting Table interface. A blank Recipe card earned no gameplay receipt. The network had no item storage provider. Both commissioning capstones used those genuine work receipts.

The FTB fixture traversed all 63 quests and manually rolled all 13 reward links. Two teammates each claimed their own two Power rewards once. The unassigned teammate could claim Integrator XP only after personal discovery. It verified separate XP and Knowledge claims and reload retention of enrollment, machine and crafting receipts, Rank III and claimed Power. Twenty elective proofs were supplied to the FTB graph fixture for layout and reward progression, including portable linking, the advanced card devices, some Reader and Writer roles, and connector placement. Full paid item autocrafting requires an item storage provider. Separate dedicated servers booted with Dynamics alone and with all Cyclops modules absent.

The final jar rendered the native guide, native Logic Programmer, fresh welcome, full six-branch Journal overview, a branch at playing zoom, and the formatted Register an Actual Recipe dialog with its actual task and reward icons. The client was muted, narrator was disabled, the window stayed in the background, and Journal editing was off. The overview has no crossing dependencies, with a minimum computed separation of 1.962 quest units. The Tips API loaded 22 Integrator tips alongside 81 existing entries.

Release and evidence. [AuramCore 1.0.169](https://github.com/AuramMods/AuramCore/releases/tag/1.0.169) · [Client screenshots](</private/tmp/auram-integrator-qa/client-release169/screenshots>) · [Native Forge log](/private/tmp/auram-integrator-qa/dedicated-native-release169.log:468) · [Restart log](/private/tmp/auram-integrator-qa/dedicated-reload-release169.log:298) · [Client log](/private/tmp/auram-integrator-qa/view/console.log:652).
