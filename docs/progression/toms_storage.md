# Tom’s Simple Storage progression in Auram

## Installed version and references

Auram installs Tom’s Simple Storage 1.20-1.7.1 for Minecraft 1.20.1 Forge.
The exact source revision is `6f2b2cb9709de5bbe64acd9649592c15c4caed4b`,
in the `Toms-Storage-120` module. The installed jar has SHA-256
`08552be86f960111e501227707dc089c91b8a55f6c1be09baee188338576ff9b`.
Its SHA-512 matches the published Forge file. The jar has no standalone
manual or Tips resources. Its English Shift tooltips, terminal controls,
filter and link panels, and recipe entries describe the workflows below.
[Published artifact](https://modrinth.com/mod/toms-storage/version/XELeoPjZ) ·
[Exact source](https://github.com/tom5454/Toms-Storage/tree/6f2b2cb9709de5bbe64acd9649592c15c4caed4b/Toms-Storage-120)

## Research before authoring

Native item IDs use the `toms_storage:ts.` prefix. The jar has 20 recipe
entries under `data/toms_storage/recipes`. The in-game tooltips and screen
labels are in `assets/toms_storage/lang/en_us.json`, and the associated
artwork is in `assets/toms_storage/textures/gui`.

| System | Recipe, behavior, and observable success |
| --- | --- |
| First storage | The Storage Terminal costs two comparators, glowstone, a chest, glass, and four planks. It reads a compatible inventory it faces. Open it, deposit an item using the storage area, search for that item, and pull it back. It supports item amounts, sorting by name or mod, and separate search and control modes. Check the tooltip before using an alternate control to pull a single item. The native storage list counts exact item and NBT variants. Refer to `storage_terminal.json` and `StorageTerminalMenu.onInteract`. |
| Joined inventory | The Inventory Connector costs a diamond, pearl, comparator, two chests, and four planks. Place the terminal where it faces the connector. Place inventories touching its sides, or bridge gaps with Inventory Trim. Right-click the connector to see its free and total slots. A double chest and the connector’s aggregate inventory are handled natively. The default local adjacency search is within a 16-block radius, and a world may require trim only. Check the live world configuration for this setting. Refer to `inventory_connector.json`, `trim.json`, and `InventoryConnectorBlockEntity.updateServer`. |
| Remote room by cable | Six Inventory Cables cost four sticks, a plank, two trapdoors, and a chest. Each Inventory Cable Connector costs a cable, nether quartz, chest, diamond, pearl, and two planks. Lead cable from the central Inventory Connector and aim a cable connector into the face of a remote inventory. A cable touching a chest does not provide the inventory-facing endpoint by itself. The framed variants add four sticks around the ordinary part. The default native scan limit is 2,048 checked blocks. Look for the actual remote item count in the terminal. Refer to `inventory_cable*.json`, `InventoryPipeBlock`, and `AbstractInventoryCableConnectorBlockEntity`. |
| Filter desk | Add alternating paper and nether quartz around an Inventory Cable Connector for its filtered version. The panel represents allow or reject matching, five insertion priorities, and a Keep Last toggle. The Item Filter uses redstone, sticks, and wool. The Polymorphic Item Filter adds a comparator and diamond and accepts types already present in the destination. The Tag Item Filter adds a comparator and name tag. It matches registry tags entered in its editor. A native item filter can match item, damage, and NBT. Prove the rig with a matching and an unrelated stack, and use separate endpoint paths to establish priority. Refer to `inventory_cable_connector_filtered.json`, `item_filter.json`, `poly_item_filter.json`, `tag_item_filter.json`, and the filter menu classes. |
| Crafting desk | Four diamonds, four crafting tables, and a Storage Terminal produce a Crafting Terminal. Its grid can use the connected inventory, refill ingredients, and optionally pull missing items from the player’s inventory. Check the crafting result and watch the connected ingredient count drop after a paid take. A recipe preview and a shift click with no room do not finish a craft. Refer to `crafting_terminal.json`, `CraftingTerminalMenu.Result.onTake`, and `CraftingTerminalBlockEntity.craft`. |
| Stock and routing | The Basic Inventory Hopper costs a hopper, cable, and two planks. At least one side must be a network side. A native filter is required when pulling from the network. Use a held item to set the filter, an empty hand to read it, and a sneaking empty hand to clear it. An enabled hopper moves a single item after both extraction and insertion simulations succeed, with a native cooldown of ten ticks between opportunities. The Level Emitter costs a redstone torch, cable, two planks, and comparator. Set an item and threshold, then verify a redstone lamp changes when the exact item count crosses the threshold. Stock comparisons are strict. Equality produces no signal. The emitter counts every ten ticks and refreshes its handler topology every 20. Refer to `inventory_hopper_basic.json`, `level_emitter.json`, and the native block entities and menu classes. |
| Utility and finishes | A Proxy exposes one inventory face for access elsewhere. An Open Crate exposes the spot in front as an inventory and spawns delivered stacks as item entities. Keep the exit and collection clear. A Paint Kit lets compatible parts borrow a nearby block look. The native trim recipe includes a way to clean trim with a water bucket. Refer to `inventory_proxy.json`, `open_crate.json`, `paint_kit.json`, and `trim_clean.json`. |
| Portable desk | The Wireless Terminal uses a spyglass, comparator, glowstone, glass, pearl, and planks. Aim it directly at a terminal. The default ray reach is 16 blocks. Upgrade it at a Smithing Table with netherite ingot and a Netherite Upgrade template. Sneak-use the Advanced Wireless Terminal on the real terminal to bind it. Use the bound item or its native key to open the actual storage menu. The tooltip gives a default advanced range of 64 blocks. The stock menu authorization uses twice the range parameter as its actual radius, before beacon exceptions. A level-one beacon within eight blocks grants Advanced same-dimension access at the default configuration. Level four enables cross-dimension access. The bound chunk must be loaded. Refer to `wireless_terminal.json`, `adv_wireless_terminal.json`, `AdvWirelessTerminalItem`, and `StorageTerminalBlockEntity.canInteractWith`. |
| Inventory links | This is separate from the player’s wireless handheld. Configure a normal cable connector above a beacon to provide inventories, then create a named channel and select it from another endpoint in access mode. Start with a private channel. Default inventory-link beacon levels are one for same dimension and two for cross-dimension. Both endpoints must be loaded. The configuration menus show mode, selected channel, and beacon tier. Check the receiving terminal can access a known item through the link. A channel selection or a menu open alone does not demonstrate a live connection. Refer to `InventoryLinkMenu`, `InventoryCableConnectorBlockEntity`, and `RemoteConnections`. |
| Moving storage | The pack includes Create Contraption Terminals 1.2.0. It lets Tom’s terminals access the assembled contraption’s inventory. Older contraptions with terminals need reassembly. This is supplementary and uses the same Tom’s storage hardware. [Author’s integration guide](https://github.com/tom5454/Create-Contraption-Terminals) |

Auram’s tracked common config leaves item help enabled and uses empty
multiblock and connection-deny overrides. The chapter uses the installed
Tom’s defaults for examples, with no server config changes. Servers can
change all beacon thresholds, and a value of -1 disables the relevant
beacon feature. The four native advancements under `toms_storage` are
recipe unlocks for vanilla ingredients. They are unsuitable as proof that
a player used Tom’s storage.

### Personally attributable work

A terminal click can succeed visually with zero items moved, for example
when the destination inventory is full. Observe the final cursor quantity
for ordinary stack operations, the actual inserted quantity for native
inventory transfers, and the changed player slot for shift deposits.
The crafting table consumes ingredients only at its native result take.
The basic wireless use performs a ray and native permission check, whereas
advanced activation uses a saved target. An opened storage menu proves
accepted access for either method. A bound stack with no open menu does
not prove it.

The basic hopper’s actual insert returns the native remainder after
simulation, with no player attached to the tick. Credit attributable
automation only after a player configures or places the native hopper,
and require that player online in the same dimension for repeat XP.
Emitters also tick without a player. An actor can be associated with
the real filter or threshold edit and credited when the native output
changes. Preserve native control over redstone, filters, slot capacity,
chunk loading, permissions, and the source and destination item counts.

## The Inventory Office

Accounting is `auram:accounting`, with the Inventory Connector icon and
a teal `#5EC2AC` accent. The chapter starts when the player crafts, places,
or carries a Storage Terminal, Crafting Terminal, or Inventory Connector.
They can also start by taking part in successful Tom’s work. A chest,
glowstone, or comparator on its own leaves the chapter hidden. There is
no native Tom’s manual. The welcome directs the player to the same Shift
tooltips used for the research.

Existing players qualify from exact starter-item crafting statistics or
possession. Hardware tasks also check their crafting stats, installation
receipts, and possession, so a placed component or an upgraded handheld
need not be made again. The 1.7.1 mod has no history for individual
transfers, terminal crafting, private links or stock transitions. Do those
with the installed Auram version for credit. Field receipts are personal
and survive death and reconnect. The Journal’s completion is shared by
FTB teams. Each player unlocks Accounting with their own work before they
can claim their individual skill XP and Knowledge.

The map has four starting clusters. The terminal desk proceeds from
deposit to withdrawal and paid crafting. The local bank proceeds from
audit to trim, frames, proxy access and crate collection. The routing
desk splits into filter policy, hopper dispatch and stock monitoring.
The handheld branch grows from aimed to bound access, with optional
beacon and private channel work. The capstone combines seven actual
work receipts and is separate from the optional relay branches.

### Manual rewards

| Tier and table ID | Earliest quest | One weighted draw |
| --- | --- | --- |
| Desk Drawer, Common (`7AB100000000F001`) | Post the First Deposit | Inventory Trim ×6 (5), Inventory Cable ×6 (4), Comparator ×2 (3), Redstone ×12 (5) |
| Fitting Cabinet, Rare (`7AB100000000F002`) | File a Working Filter | Inventory Cable Connector ×2 (5), Filtered Inventory Cable Connector ×1 (4), Item Filter ×2 (4), Framed Inventory Cable ×12 (5) |
| Expansion Crate, Epic (`7AB100000000F003`) | Sign the Master Ledger | Crafting Terminal ×1 (2), Basic Inventory Hopper ×3 (5), Level Emitter ×3 (5), Filtered Inventory Cable Connector ×4 (6) |

Common provides basic building stock at the first terminal. Rare replenishes
the hardware and control pieces for a player who already operates a
filtered endpoint. Framing uses sticks and the established cable recipe.
The capstone guarantees 24 cables, two filtered endpoints, and one
permanent Power alongside the epic roll. All epic outcomes expand a
system the player has already demonstrated. The crafting and portable
hardware are available before the capstone. No random roll is required
to finish a branch.

## Gameplay XP

| Activity | Native success and credit owner | First XP | Repeat XP per five-minute bucket |
| --- | --- | ---: | --- |
| Enter Accounting | Real starter item, held hardware, saved crafting stat, or personally accepted work | 12 | — |
| Make equipment | Native crafted Tom’s output after discovery | 8 per part type | 1 per result, up to 20 |
| Deposit and withdraw | Actual net change on the player’s cursor, inventory, or shift-deposited slot | 10 in each direction | 1 / 2 / 3 for batches of 1–7 / 8–31 / 32+ items, up to 30 per direction |
| Craft at the terminal | After the paid crafting result processes and refreshes ingredients for the player | 16 | 3 per result, up to 42 |
| Audit storage | Real right-click report with connected slots | 14 | — |
| Configure filtering | Apply a real nonempty hopper filter, or change an endpoint’s native policy | 11 / 14 | — |
| Dispatch an item | Successfully accepted non-simulated hopper insertion | 18 | 2 per success, up to 46 |
| Configure and work a stock emitter | Accepted threshold submission with a real filter, followed by a native powered-state transition | 11 / 18 | 2 per output change, up to 22 |
| Open a wireless terminal | Actual server storage menu opens through the handheld or native hotkey | 14 aimed, 19 bound, 20 beyond local range, 24 cross-dimension | 2 per opened menu, up to 16 |
| Access a linked bank | Selected receiving channel resolves actual remote slots via native loaded endpoints | 24 | — |

These XP buckets are per player and shared across their devices. Survival
players earn the receipt and XP. Fake players, spectators, creative
players, failed transfers, unidentified automation and unaccepted opens
receive none. Automation uses the most recent real operator. The hopper
accepts its placer or the player applying a nonempty filter. The emitter
takes the player who submits a threshold with a configured filter. A
remote receiver takes the player who selects a valid receiving channel.
The owner must be online in the same dimension for the machine XP or
ranked convenience to apply. Distance permissions still apply to the
native interactions. No global inventory or chunk scan was added.

## Ranked adaptations

Earn each unlock yourself. Ranks cost 3, 3 and 4 Knowledge before modifiers. The first rank uses one Power. Use Alt + Adapt to pick an action and Ctrl + Adapt to mute its prompt. Samples, paper and compasses stay in your hands.

Use loaded chests and barrels within 72 blocks in the same dimension. The powers check access, locks and filters. They inspect up to 128 handlers and 2,048 slots. They skip storage without a physical container they can verify. Leaving the dimension, dying or logging out clears your receipts, lists, marks and alerts. A hopper on order stays stopped until you give it another order or reapply its filter.

#### Posting Slip (`accounting/posting_slip`)

Deposit through a terminal. At I, see the item and amount. Only a fully traced deposit gives a receipt with amounts and coordinates for each chest. At II, use that receipt by pressing Adapt with paper at the terminal to take back your last deposit. At III, press Adapt with paper at another chest to reroute that deposit instead. Stay in reach of the original terminal. Each slot must still hold the same item and count. Leave enough room for the full delivery.

#### Network Survey (`accounting/network_survey`)

Read an Inventory Connector with storage attached. Hold a sample and press Adapt at that connector. White sparks mark matching stock. Read the count and open slots in chat. At II, look for flames at cable ends within 16 blocks. Chat distinguishes a blocked filter from a disconnected inventory. At III, press Adapt with a compass at a destination chest on the network. Sneak + Adapt with the sample at the connector to queue up to one stack from the first stranded store. Repair the route within one minute. Marking a new destination cancels the move.

#### Stock Clerk (`accounting/scheduled_dispatch`)

Run your Basic Inventory Hopper until it moves an item. Feed it from a network and set a filter that accepts your list. Hold paper offhand. Aim at the hopper and press Adapt with a stack to set that item's quantity. List up to nine items. Empty your main hand and press Adapt to start packing. The hopper moves one item at a time at normal speed, then stops. At II, sneak when starting to pack only what the crate lacks. At III, face the hopper into a Create Portable Storage Interface and start a list before a contraption docks. Keep it docked until the order finishes.

#### Steady Signal (`accounting/steady_signal`)

Make a configured Level Emitter change its output. Set the low count in the emitter. Hold more of the same item and press Adapt there to set the high count. For example, use Less Than 4 with a stack of 7. The lamp comes on at 3 and stays on until stock reaches 7. At II, a departing minecart gives you three seconds before a shortage trips the signal. At III, press Adapt with a compass at your filtered hopper feeding the monitored crate. Sneak when setting the high count to refill the crate each time stock falls below the low count. Press Adapt empty-handed at the emitter to reset the threshold. Reapply the hopper filter to resume normal transfers.

#### Stock Watch (`accounting/portable_desk`)

Open a terminal with a Wireless Terminal. Keep the device in your main hand and stay in range. Aim the basic model at the terminal, or use an advanced model bound to it. Press Adapt with a sample offhand to pin its live count. The prompt shows LOW below the sample size. Pin up to six items. Sneak + Adapt with the sample offhand to unpin it. At II, empty your offhand and press Adapt to pull up to one stack of the last pin. At III, mark your filtered hopper on this network with a compass and Adapt. Hold the device again and sneak + Adapt with an empty offhand to top up its crate to the pinned counts. Keep the device connected while the hopper works.

Loading tips: `minecraft/kubejs/assets/auram/tips/toms_storage/`.

## Quest ledger

| Order | Depends on | Evidence | XP / Knowledge / Power | Supplies | Reference |
| --- | --- | --- | --- | --- | --- |
| The Inventory Office (`7AB1000000000100`) | — | `discovery` | 10 / 1 / 0 | — | Shift help · Inventory Connector |
| The First Terminal (`7AB1000000000200`) | The Inventory Office | `toms_storage:ts.storage_terminal` | 12 / 2 / 0 | — | storage_terminal.json |
| Post the First Deposit (`7AB1000000000300`) | The First Terminal | `desk/deposit` | 15 / 2 / 0 | Common roll | StorageTerminalMenu.onInteract |
| Balance the First Entry (`7AB1000000000400`) | Post the First Deposit | `desk/withdraw` | 12 / 2 / 0 | — | Terminal controls and accepted withdrawal |
| A Desk with a Grid (`7AB1000000000500`) | Post the First Deposit | `toms_storage:ts.crafting_terminal` | 15 / 2 / 0 | — | crafting_terminal.json |
| Pay the Crafting Bill (`7AB1000000000600`) | A Desk with a Grid | `desk/craft` | 18 / 3 / 0 | Inventory Cable ×6 | CraftingTerminalBlockEntity.craft |
| Join the Chest Bank (`7AB1000000000700`) | The Inventory Office | `toms_storage:ts.inventory_connector` | 12 / 2 / 0 | — | inventory_connector.json |
| Read the Slot Count (`7AB1000000000800`) | Join the Chest Bank | `network/audit` | 17 / 2 / 0 | — | InventoryConnectorBlockEntity.getUsage |
| Bridge the Gap (`7AB1000000000900`) | Read the Slot Count | `toms_storage:ts.trim` | 11 / 2 / 0 | — | trim.json and local connector search |
| Match the Joinery (`7AB1000000000A00`) | Bridge the Gap | `toms_storage:ts.paint_kit` | 11 / 1 / 0 | — | paint_kit.json and trim_clean.json |
| Expose an Awkward Face (`7AB1000000000B00`) | Read the Slot Count | `toms_storage:ts.inventory_proxy` | 13 / 2 / 0 | — | inventory_proxy.json and face handler |
| Make a Collection Chute (`7AB1000000000C00`) | Expose an Awkward Face | `toms_storage:ts.open_crate` | 11 / 1 / 0 | — | open_crate.json and OpenCrateBlockEntity |
| Build the Frame Around It (`7AB1000000000D00`) | Read the Slot Count | `toms_storage:ts.inventory_cable_framed`, `toms_storage:ts.inventory_cable_connector_framed` | 11 / 2 / 0 | — | inventory_cable_framed.json and inventory_cable_connector_framed.json |
| Run Cable to the Next Room (`7AB1000000000E00`) | The Inventory Office | `toms_storage:ts.inventory_cable`, `toms_storage:ts.inventory_cable_connector` | 14 / 2 / 0 | — | inventory_cable.json and inventory_cable_connector.json |
| Give One Bank a Rule (`7AB1000000000F00`) | Run Cable to the Next Room | `toms_storage:ts.inventory_cable_connector_filtered` | 14 / 2 / 0 | — | inventory_cable_connector_filtered.json |
| File a Working Filter (`7AB1000000001000`) | Give One Bank a Rule | `routing/endpoint`, `toms_storage:ts.item_filter` | 16 / 2 / 0 | Rare roll | InventoryConnectorFilterMenu.clickMenuButton |
| File by Tag (`7AB1000000001100`) | File a Working Filter | `toms_storage:ts.tag_item_filter` | 12 / 2 / 0 | — | tag_item_filter.json and TagItemFilter |
| File by Existing Stock (`7AB1000000001200`) | File a Working Filter | `toms_storage:ts.polymorphic_item_filter` | 12 / 2 / 0 | — | poly_item_filter.json and PolymorphicItemFilter |
| Build a Dispatch Line (`7AB1000000001300`) | Run Cable to the Next Room | `toms_storage:ts.inventory_hopper_basic` | 14 / 2 / 0 | — | inventory_hopper_basic.json and native hopper block |
| Send the First Item (`7AB1000000001400`) | Build a Dispatch Line | `routing/filter`, `routing/dispatch` | 18 / 3 / 0 | — | BasicInventoryHopperBlockEntity.update |
| Set a Reorder Point (`7AB1000000001500`) | Run Cable to the Next Room | `toms_storage:ts.level_emitter`, `stock/configure` | 16 / 2 / 0 | — | level_emitter.json and LevelEmitterMenu.receive |
| Count the Change (`7AB1000000001600`) | Set a Reorder Point | `stock/signal` | 18 / 3 / 0 | — | LevelEmitterBlockEntity.updateServer |
| Bring the Desk Along (`7AB1000000001700`) | The Inventory Office | `toms_storage:ts.wireless_terminal` | 13 / 2 / 0 | — | wireless_terminal.json and Shift help |
| Open it from the Door (`7AB1000000001800`) | Bring the Desk Along | `remote/aimed` | 16 / 2 / 0 | — | WirelessTerminalItem.use |
| Bind the Advanced Desk (`7AB1000000001900`) | Open it from the Door | `remote/bound` | 19 / 3 / 0 | — | adv_wireless_terminal.json and AdvWirelessTerminalItem |
| Keep Access Across Town (`7AB1000000001A00`) | Bind the Advanced Desk | `remote/beacon` | 21 / 3 / 0 | — | StorageTerminalBlockEntity.canInteractWith |
| Take the Desk Through a Portal (`7AB1000000001B00`) | Keep Access Across Town | `remote/dimension` | 22 / 3 / 0 | — | wirelessTermBeaconLvlDim and accepted cross-dimension open |
| Name a Private Stock Channel (`7AB1000000001C00`) | Bring the Desk Along | `toms_storage:ts.inventory_cable_connector` | 14 / 2 / 0 | — | InventoryLinkMenu and RemoteConnections |
| Receive Stock at the Other Desk (`7AB1000000001D00`) | Name a Private Stock Channel | `remote/link` | 21 / 3 / 0 | — | InventoryCableConnectorBlockEntity.getPointedAt |
| Sign the Master Ledger (`7AB1000000001E00`) | Balance the First Entry, Pay the Crafting Bill, Read the Slot Count, File a Working Filter, Send the First Item, Count the Change, Bind the Advanced Desk | `desk/withdraw`, `desk/craft`, `network/audit`, `routing/endpoint`, `routing/dispatch`, `stock/signal`, `remote/bound` | 33 / 5 / 1 | Inventory Cable ×24, Inventory Cable Connector (Filtered) ×2, Epic roll | Seven native work receipts |

The Journal awards 461 Accounting XP, 67 Knowledge, and 1 Power across the chapter.

## Journal and tips verification

The muted background Forge client loaded 20 `auram:toms_storage/` tips and
81 existing tips. The additions are in
[minecraft/kubejs/assets/auram/tips/toms_storage](../../minecraft/kubejs/assets/auram/tips/toms_storage).
The test used a fresh local player and editing off. Holding an exact starter
revealed the welcome and four playable routes. The progressed visual fixture
exposed every Journal node for layout review. The central master ledger uses a
larger marker. Its convergence requirements are written in the detail rather
than drawing seven lines through the four clusters.

- [Fresh welcome](toms_storage/welcome.png)
- [Complete chapter overview](toms_storage/overview.png)
- [Dispatch and stock cluster](toms_storage/routing.png)
- [Level Emitter task and rewards](toms_storage/detail.png)

The milestone title directs the reader below and the reward resolves
Accounting with the actual connector icon. The standard Forge/NightConfig
cast exception occurred during integrated-server shutdown, after the
fixture passed and saved the world. The isolated dedicated server
started, registered the chapter, and shut down cleanly.

## Native dedicated-server playtest (before the redesign)

The native fixture used Forge 47.4.10, Adapt 3.0.1, Tom’s Simple Storage
1.20-1.7.1, and production-mapped AuramCore. The fixture supplied hardware
and built the banks, machines, and beacon pyramids so it could exercise the
real menus, inventory handlers, and game ticks repeatably. This was a
transaction and progression playtest.

- Exact held storage hardware, a native crafting signal, and saved starter
  statistics each opened Accounting independently. Starter materials and
  Inventory Trim alone left the Journal hidden.
- Failed deposits, a completely full player inventory, partial shift
  withdrawals, and native crafting previews were tested. Accepted transfers
  conserved item counts. A paid result consumed real network materials.
  Repeated deposits advanced Adapt XP until the per-activity bucket filled.
- All five perks were denied before their personal work and tested at
  ranks I through III. Posting Slip passed its batch sizes and feedback cap.
  Network Survey added one new tier of information at each rank. Hopper
  transfers retained one-item quantities at 10, 8, 6, 4, and then 10 ticks
  after disabling the perk. The emitter passed all three release bands
  across both comparison directions. Each wireless rank extended the
  native reach, which still respected an obstructing block.
- Paired, loaded, private beacon endpoints exposed seven provider-only
  diamonds to the receiver. The Advanced Wireless Terminal opened the
  home desk outside local range and from another dimension with a real
  four-layer beacon.
- Two team members shared the Journal. Each needed their own Accounting
  assignment to claim skill rewards. The fixture submitted real work to
  all seven master ledger tasks and successfully claimed each weighted
  tier and the Power reward. Repeat claims gave no additional payout.
- An isolated combined boot loaded the previous six chapters with
  Accounting, totaling 357 quests and 21 reward tables.
- Restarting the saved dedicated world with AuramCore 1.0.144 preserved
  Accounting assignment, paid receipts, rank III Portable Desk, and
  the Power claim. Explicit unassignment on another profile persisted.
- The reobfuscated 1.0.144 build passed 129 unit tests.
