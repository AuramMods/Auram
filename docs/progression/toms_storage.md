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
