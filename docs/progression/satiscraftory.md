# Satiscraftory progression in Auram

## Installed release and evidence

Auram installs Satiscraftory 1.1.5 for Minecraft 1.20.1, Forge 47.4.10 and Java 17. The installed JAR matches the official `v1.1.5` asset byte for byte at SHA-256 `137ad04be7e51c8c85afb9390756814f30ed231898c18300ae4ec29c7819d569`. The release source is `fd864d6b7dda65883d4083c5ccd2f4b881046ae6` at AuramMods/Satiscraftory. The immediately preceding implementation change prevents stalls in crafting template lookups. The JAR contains four guide categories, 17 entries, 22 recipes, 16 recipe-discovery advancements and 36 Tips. Auram's installed configuration stores the local preview routing mode, initially straight. No pack recipe or machine-power override for Satiscraftory was found. The generated Thaumaturge aspect index incorporates its installed recipes. [Installed release](https://github.com/AuramMods/Satiscraftory/releases/tag/v1.1.5) · [Pinned source](https://github.com/AuramMods/Satiscraftory/tree/fd864d6b7dda65883d4083c5ccd2f4b881046ae6).

The Satiscraftory Field Guide is the Patchouli item `patchouli:guide_book` with `patchouli:book: "satiscraftory:satiscraftory"`. Craft it from an ordinary book, a Copper Ingot and Yellow Dye. The `satiscraftory:book` path is its model. Patchouli and JEI are optional in Satiscraftory. The installed guide and JEI recipe choices are the primary references for action order and machine alternatives. The native Tips already cover placement, modes, tiers, filters, machine buffers, mixed recipes and troubleshooting. Preserve those resources and provide extra Tips only for behavior introduced by Optimization.

## Native branches

| Branch | Installed behavior and proof |
| --- | --- |
| First conveyor | Both Mk.1 recipe orientations use six Planks and three Copper Ingots. Select the input end, then the output end. Sneak-use the exact horizontal container face when attaching to inventories or routers. One item makes one section with a route-length cap of 16 blocks. The native item records the first click as a preview and spends the belt when the real anchor and endpoint are committed. A canceled or rejected preview gives no proof. See `basics/first_belt`, `basics/placement` and `ConveyorItem.useOn`. |
| Straight and spline | Tab cycles the native preview routing modes. Straight uses straight legs and rounded right-angle turns, while spline uses continuous bends. Both support climbs and descents, vertical stacking at container faces, and native cancellation by right-clicking air. Long corridors require connected sections and usable ports. Transport follows the actual render route. Record the placed live route and its normalized mode. |
| Tier upgrades | Mk.1 through Mk.6 travel times are 60, 30, 15, 8, 4 and 2 ticks per block respectively. The crafting upgrades use the previous belt, then increasingly expensive materials. Tiers 2–6 use Stone/Iron, Nether Bricks/Gold, Polished Blackstone Bricks/Redstone, End Stone Bricks/Diamond, and Purpur/Netherite. On native tier swap, right-click with the replacement tier, pay the new belt and return the previous item or drop it if the inventory is full. The existing route, native buffer and items persist on the anchor. A mismatched tier, denied interaction and preview do not establish a swap. See `belts/` and `BeltInteractions.swapTier`. |
| Transport and maintenance | Cargo backs up against a full destination or downstream section and resumes when there is room. Status must distinguish a nonempty route from a paid insertion. The native transport tries downstream delivery, owns in-flight identities, and removes a creditable head only when the recipient actually accepts the item. Right-click a real item to move it into an inventory with room. Mining the rendered deck breaks the entire section and drops its belt and remaining cargo along the route. Forge permissions and the native targeting ray handle each external action. See `basics/interactions`, `ConveyorTransport.tryTransferToOutput`, `ConveyorBlockEntity.pickUpItem` and `BeltInteractions.tickPlayer`. |
| Standard Splitter | Build one from four Iron Ingots, four Planks and a Chest. Its input faces the placer and the other horizontal faces are outputs. Valid outputs share the input in round-robin order. Full or disconnected outputs are skipped. The device briefly buffers one item. Its receiver must accept the real insertion before the router clears the buffer and advances its pointer. See `routing/splitter` and `SplitterBlockEntity.tickServer`. |
| Merger | Build the corresponding Hopper recipe or convert a Splitter freely in a crafting grid. The output faces away from the placer. Feed three horizontal faces into one direction. A hard jam retains the buffered item. A slower output belt can throttle the combined supply. Stock forwarding first simulates and then commits actual receiver insertion. See `routing/merger` and `MergerBlockEntity.tickServer`. |
| Smart Splitter | Upgrade a Splitter with four Gold Ingots and four Comparators. Per side choose Unassigned, Whitelist, Blacklist or Overflow. Each side has nine ghost filters. Count and NBT are irrelevant to native matching. Edits preserve the held item and the stored filters; modes persist, duplicates move to the new slot, and the Whitelist accepts nothing when empty. Normal outputs are considered before Overflow. Filters also apply to extraction. An accepted Overflow path is stronger evidence than setting the mode alone. See `routing/smart_splitter` and `SmartSplitterBlockEntity.matchesOutput`. |
| Smelter | The furnace face is the input and faces the placer. The blast-furnace side is output and the four copper faces accept Forge Energy. The machine holds 10,000 RF and spends 1,000 RF per input item with an actual smelting result. A non-smeltable item may pass through for free. A blocked output or low energy prevents consuming a recipe input. On commit, the Smelter reserves its result, consumes its cost, and keeps any remainder until accepted. See `machines/smelter` and `SmelterBlockEntity.insert`. |
| Constructor | Uses one ingredient type and a 5,000 RF buffer. Select an output item or use JEI to pass a template, then choose one matching row. The ghost slot never consumes the template. The machine charges 500 RF per actual output item, not per input or per craft. Its real inventory can stage stackable materials and repeated unstackables within native bounds. Native partial energy persists across fills. A funded recipe takes the exact count, queues the result and keeps crafting remainders. See `machines/constructor` and `CraftingMachineBlockEntity.process`. |
| Assembler | Uses one or two ingredient types and costs 1,000 RF per batch from a 10,000 RF buffer. A vanilla Torch recipe uses one Coal and one Stick for four Torches at that same cost. Three horizontal supply faces and other non-output faces accept items or energy. There is one slot per distinct type with stock capacity of two recipes' worth. The output is the dropper face, away from the placer. Changing recipes retains existing stock. See `machines/assembler` and `CraftingMachineSpec.ASSEMBLER`. |
| Manufacturer | Uses one to four ingredient types, taking 4,000 RF per batch from a 40,000 RF buffer. Higher-tier crafters also accept supported lower-tier recipes. A Cake uses all four item types and must buffer three unstackable Milk Buckets. It emits the product and native empty buckets. A Merger can combine the fourth supply onto three horizontal incoming lines. A jam retains unpaid ingredients, paid work, results and remainders. See `machines/manufacturer`, `CraftingMachineRecipes.plan` and `CraftingMachineBlockEntity.flushFinished`. |
| Returning players | Stock advancements unlock or advertise recipes. They do not prove belts carried items or machines actually worked. Recognize the exact held guide and native craft statistics for durable starter gear. New work is credited from accepted placement, transfer, dismantling, routing or machine commit points. Place the equipment with the current integration to attach an owner for future automated work. |

The official local source has no CodeGraph index or manual change protocol. The chapter can use native interfaces and narrow AuramCore mixins while preserving the external Satiscraftory JAR.

## Optimization design

Register `auram:optimization` as **Optimization**, with a Mk.1 Conveyor icon and a warm machine-gold accent. Holding the exact Field Guide or its Akashic Tome form opens the chapter. Players can also begin by crafting a Mk.1, completing a real belt section, or using native routing or machine work. The book is optional. Reconcile saved profiles from durable starter craft statistics and core work receipts. Copper, Yellow Dye, other Patchouli books, preview clicks and generic recipe-unlock advancements do not open the chapter.

The Journal fans out into belt placement and maintenance, the six belt tiers, ordinary split and merge layouts, Smart Splitter filters and Overflow, the RF Smelter, and the three selectable crafters. Start with a real item accepted in a chest at the end of a belt. Introduce a blocked endpoint and a successful recovery before larger departments. Include separate straight and spline builds, tier swapping with in-flight cargo, a valid filtered path and a genuine overflow path. Use actual paid output for Smelter, Constructor, Assembler and Manufacturer. Include a real four-type Manufacturer recipe with unstackable remainders. Two late Power orders combine reliable routing and production. The earlier paths remain useful independently.

For Adapt actions, hold a redstone torch offhand. Aim at the device with the main-hand item listed here and press Adapt. Alt+Adapt picks an action. Ctrl+Adapt mutes it. Use your own hardware for production and routing. Keep the line within 32 blocks. Ranks cost 3, 3 and 4 Knowledge before modifiers, with one Power for the first rank. RF costs and break speed stay unchanged.

#### Smoke Signals

Smelt an item. When your Smelter refuses an item, two puffs mean a jam and a hiss means low power. Alerts need no torch and repeat at most once every two seconds per Smelter. At II press Adapt with a compass at the Smelter to trace the line. At III hold a Redstone Lamp and press Adapt at a placed Redstone Lamp to link it. Two short flashes mean a jam. One long flash means low power.

#### Line Change

Finish a crafting job. Use a book to save the current recipes on a connected line of up to 24 devices. At II use paper on the same line to return old inputs to your inventory and restore those recipes. Finish partly paid batches first. At III sneak with paper to set the output count by stack size. The selected machine finishes the last whole batch before the line switches back. Leave room for the leftover inputs.

#### Production Staging

Run an Assembler or Manufacturer. Use a hopper to toggle staging on each crafter. Feed a barrel above it instead of filling the machine directly. It draws the exact ingredients for one complete batch. II lets you sneak with a sample output to queue a different recipe. Its ingredients wait in the barrel. At III up to 12 staged machines share barrels. The oldest ready order draws first.

#### Belt Rider and Pit Stop

Pick up moving cargo. Stand beside the belt and press Adapt with a feather to ride. Sneak to stop. At II face an outgoing belt to cross a splitter. Leave headroom. At III while riding, aim a lead at passing cargo and press Adapt to take one item into your inventory. Keep the torch offhand. Repeat at another belt to send the item on.

Dismantle a belt for Pit Stop. Use shears at the start of a loaded span to lift it. Keep the dropped belt and rebuild normally. Use shears again at the empty span to restore its cargo in order. II allows a different route at least as long as the first in the same dimension. At III use a repeater on a matching parallel belt one block away to connect it to the old ports for one minute. Repeat to stop. Lifted cargo survives logout, unlike temporary line settings.

#### Traffic Control

Route an item through a Smart Splitter. Use a compass to trace a queued item. At II use a lever to divert traffic through an existing Overflow lane for a minute. At III press Adapt with redstone dust at two or more output faces. Each stack size sets that face's share for connected splitters for one minute. Two dust on the center face and one on the right give a 2:1 mix. Filters still apply. Press Adapt with a lever to reset the mix.

Loading tips: `minecraft/kubejs/assets/auram/tips/satiscraftory/`.

Attribute native machine and router operations to the recorded player who placed the loaded device. Keep existing Forge inventory insertion and energy calculations. A simulated insertion, preview, rejected configuration and blocked output never receives real-work credit. Track manual maintenance by the actor. Commit through the actual result branch and record the tier or selected model from live data. Preserve native paid-work credit across changes and reloads. Use meaningful first receipts plus small five-minute repeat budgets to prevent constant belts or a stocked furnace from taking over the progression.

Early Common material fits the first belt and ordinary routers. Rare supplies are for electrical and midline fabrication. Epic tables reward operators who already demonstrated a routed department, Mk.6 or Manufacturer work. Preserve the installed 36 Tips. If new behavior needs a hint, add short Optimization-only tips rather than duplicating the original manual.

Test in a muted background Forge client with the exact book and its Tome form and then the read-only Journal. The dedicated fixture should create actual anchors and endpoint shapes, cancel an invalid preview, exercise accepted and blocked transport, change a real live tier, check filtered and overflow results, test staging and verify native RF costs, and retain native cargo and machine outputs through save. Verify perk toggles, owner attribution, installed base Tips, manual rewards, optional absence and the matching production artifact.


## Gameplay XP and payout rules

| Work | Attributed native success | Raw Optimization XP |
| --- | --- | --- |
| Discovery and crafting | Held exact guide or deliberate native starter work, and a recipe result actually taken | 10 for first enrollment, 6 for the crafted Field Guide, 7 per native gear ID and 1 per repeat up to 12 |
| Placement | The accepted live belt anchor has a real endpoint | 8 at first placement, 1 per repeat up to 12, 7 per route mode, and 8 for an eight-block or longer section |
| Delivery | Native recipient capability consumes the actual item | 10 for the first destination delivery, 1 per repeat up to 15, and 7 per native delivered belt tier |
| Handoffs and recovery | Native downstream belt accepts the handoff or a prior blocked receiver accepts a subsequent delivery | 9 for handoff, 1 per repeat up to 12, and 8 once for recovery |
| Manual maintenance | The player performs a real pickup, tier swap, or completed belt dismantle | 8, 9, and 9 for the first operations respectively. Repeat payments share the maintenance budget of 10. |
| Routing | A genuine output accepts an item from its owner's Splitter, Smart Splitter or Merger | 10, 11, and 10 for the three devices respectively. Repeats pay 1 up to 16. Filtered and Overflow paths pay 10 each once. |
| Smelting | The placed Smelter consumes RF and reserves the result or accepts a distinct pass-through | 11 for the first smelt and 1 per repeat up to 16. A true pass-through pays 6 once. |
| Fabrication | The native recipe consumes inputs, pays the work and records an output in the saved result queue | 9 for first work, 10 per crafter tier, 7 for an advanced crafter, and 12 for a Manufacturer Cake batch with at least three native returned Buckets. Repeats pay 1 up to 16. |

The repeat limits are per activity over five minutes. Player placement ownership, route criteria, and paid-work receipts are saved. A native route changing tier retains the owner and cargo. The tier swap and dismantle award their own acting player. Replace a legacy machine to establish an attributed owner. Disabled or unavailable ranks use native operation rates. Actual skill enrollment remains personal, while quest completion follows FTB team rules. The two Power rewards are manually and individually claimed.

The six adaptation IDs are `auram:optimization/thermal_tuning`, `auram:optimization/efficient_assembly`, `auram:optimization/production_staging`, `auram:optimization/cargo_salvager`, `auram:optimization/quick_release`, and `auram:optimization/routing_readout`.

| Tier | Earliest route | Entries as stack count × relative weight |
| --- | --- | --- |
| Common Line Supplies | First live conveyor, ordinary router or simple production | Mk.1 Belt 1 × 4, Copper Ingots 6 × 5, Oak Planks 12 × 5, Iron Ingots 3 × 4, Cobblestone 16 × 4, Chest 1 × 3 |
| Rare Workshop Stock | Follow up with earned factory setup or maintenance | Mk.2 Belts 2 × 5, Iron Bars 8 × 4, Gold Ingots 4 × 4, Comparators 2 × 3, Redstone 12 × 4, Hopper 1 × 3 |
| Epic Factory Stock | The Receiving Department or A Reliable Works | Mk.4 Belts 3 × 5, Mk.5 Belt 1 × 3, Smart Splitter 1 × 4, Assembler 1 × 4, Diamonds 4 × 3, Blocks of Redstone 3 × 4 |

The Receiving Department also gives two guaranteed Mk.4 belts. A Reliable Works gives a guaranteed Assembler. Both give one personal Power and one Epic roll. The chapter retains 28 stable IDs under `7B02000000000000`. The 36 shipped Tips remain available. Six Optimization hints are in `minecraft/kubejs/assets/auram/tips/satiscraftory/`.

## Quest ledger

| Order | Dependencies | Personal proof or hardware | XP / Knowledge / Power | Supplies | Reference |
| --- | --- | --- | --- | --- | --- |
| Open the Satiscraftory Field Guide (`7B02000000000100`) | — | `discovery` | 10 / 1 / 0 | — | basics/first_belt |
| Send a First Delivery (`7B02000000000200`) | Open the Satiscraftory Field Guide | `satiscraftory:conveyor_1`, `belt/placed`, `belt/delivery` | 17 / 2 / 0 | minecraft:copper_ingot ×4, Common roll | basics/first_belt |
| Build a Straight Section (`7B02000000000300`) | Send a First Delivery | `belt/straight` | 19 / 3 / 0 | Common roll | basics/placement |
| Follow a Spline (`7B02000000000400`) | Send a First Delivery | `belt/spline` | 19 / 3 / 0 | Common roll | basics/placement |
| Cross the Workshop Floor (`7B02000000000500`) | Follow a Spline | `belt/long_section` | 21 / 4 / 0 | Rare roll | basics/placement |
| Hand Off to the Next Section (`7B02000000000600`) | Cross the Workshop Floor | `belt/link` | 23 / 5 / 0 | Rare roll | basics/placement |
| Clear a Backed-Up Line (`7B02000000000700`) | Send a First Delivery | `belt/recovered` | 19 / 3 / 0 | minecraft:chest ×1, Rare roll | basics/interactions |
| Pick Up a Live Item (`7B02000000000800`) | Send a First Delivery | `belt/pickup` | 19 / 3 / 0 | Common roll | basics/interactions |
| Dismantle a Section (`7B02000000000900`) | Pick Up a Live Item | `belt/dismantle` | 21 / 4 / 0 | Rare roll | basics/interactions |
| Build the Mk.2 Belt (`7B02000000000A00`) | Open the Satiscraftory Field Guide | `satiscraftory:conveyor_2` | 14 / 2 / 0 | Common roll | belts/tier_2 |
| Upgrade to Mk.3 (`7B02000000000B00`) | Build the Mk.2 Belt | `satiscraftory:conveyor_3` | 16 / 3 / 0 | Rare roll | belts/tier_3 |
| Upgrade to Mk.4 (`7B02000000000C00`) | Upgrade to Mk.3 | `satiscraftory:conveyor_4` | 18 / 4 / 0 | Rare roll | belts/tier_4 |
| Upgrade to Mk.5 (`7B02000000000D00`) | Upgrade to Mk.4 | `satiscraftory:conveyor_5` | 20 / 5 / 0 | Rare roll | belts/tier_5 |
| Run a Mk.6 Delivery (`7B02000000000E00`) | Upgrade to Mk.5 | `satiscraftory:conveyor_6`, `belt/delivered/conveyor_6` | 25 / 5 / 0 | Rare roll | belts/tier_6 |
| Swap a Live Belt Tier (`7B02000000000F00`) | Build the Mk.2 Belt | `belt/swap` | 19 / 3 / 0 | Rare roll | belts/upgrading |
| Distribute a Single Feed (`7B02000000001000`) | Open the Satiscraftory Field Guide | `satiscraftory:splitter`, `route/splitter` | 17 / 2 / 0 | minecraft:iron_ingot ×4, Common roll | routing/splitter |
| Bring Supplies Back Together (`7B02000000001100`) | Distribute a Single Feed | `satiscraftory:merger`, `route/merger` | 19 / 3 / 0 | Rare roll | routing/merger |
| Route Through a Smart Splitter (`7B02000000001200`) | Distribute a Single Feed | `satiscraftory:smart_splitter`, `route/smart` | 19 / 3 / 0 | Rare roll | routing/smart_splitter |
| Write a Real Filter Rule (`7B02000000001300`) | Route Through a Smart Splitter | `route/filtered` | 21 / 4 / 0 | Rare roll | routing/smart_splitter |
| Give the Overflow a Way Out (`7B02000000001400`) | Write a Real Filter Rule | `route/overflow` | 23 / 5 / 0 | Rare roll | routing/smart_splitter |
| The Receiving Department (`7B02000000001500`) | Give the Overflow a Way Out | `route/merger`, `belt/link`, `belt/delivered/conveyor_6` | 44 / 8 / 1 | Conveyor Belt Mk.4 ×2, Epic roll | Routing capstone |
| Smelt on the Conveyor Line (`7B02000000001600`) | Open the Satiscraftory Field Guide | `satiscraftory:smelter`, `machine/smelter` | 17 / 2 / 0 | Common roll | machines/smelter |
| Pass a Non-Smelting Item (`7B02000000001700`) | Smelt on the Conveyor Line | `machine/pass_through` | 19 / 3 / 0 | Rare roll | machines/smelter |
| Configure a Constructor (`7B02000000001800`) | Open the Satiscraftory Field Guide | `satiscraftory:constructor`, `machine/constructor` | 17 / 2 / 0 | minecraft:stone ×8, Common roll | machines/constructor |
| Feed Two Ingredient Types (`7B02000000001900`) | Configure a Constructor | `satiscraftory:assembler`, `machine/assembler` | 19 / 3 / 0 | minecraft:coal ×5, Rare roll | machines/assembler |
| Four Types in One Manufacturer (`7B02000000001A00`) | Feed Two Ingredient Types | `satiscraftory:manufacturer`, `machine/manufacturer` | 21 / 4 / 0 | Rare roll | machines/manufacturer |
| Recover the Cake Buckets (`7B02000000001B00`) | Four Types in One Manufacturer | `machine/bucket_remainder` | 23 / 5 / 0 | Rare roll | machines/manufacturer |
| A Reliable Works (`7B02000000001C00`) | Recover the Cake Buckets | `machine/smelter`, `machine/assembler`, `route/merger`, `belt/delivery` | 44 / 8 / 1 | Assembler ×1, Epic roll | Production capstone |

The Journal awards 583 Optimization XP, 102 Knowledge, and 2 Power across the chapter.

## Verification and delivery (before the redesign)

AuramCore 1.0.184 passed all 139 Gradle tests with the reobfuscated release jar. The dedicated Forge 47.4.10 run used Satiscraftory 1.1.5 and real survival placement, recipe results, conveyor cargo, item handlers, RF and menu actions. It verified all 28 quests, 27 weighted draws, both personal Power rewards, and manual XP and Knowledge claims. An unassigned teammate could claim the skill reward only after independent discovery. The scenario exercised all six adaptations at all three ranks with native controls for disabled perks. It checked a jam and recovery, pickup, a tier swap with cargo, handoffs, filtered and overflow delivery, real machine costs, and Cake with three returned Buckets. The restart retained the tuned belt, owner, inventory results and progression. The dedicated server also started with Satiscraftory absent.

The muted background client checked the standalone guide, exact Akashic Tome form, undiscovered chapter visibility, Journal layout and detailed copy, plus six authored and 36 native Satiscraftory Tips. Forge's existing NightConfig shutdown exception appeared after the client had saved the world and screenshots.
