# Refined Storage in Auram

## Installed version

Auram uses Refined Storage 1.12.4 for Forge 1.20.1. The shipped jar matches CurseForge file 4844585 byte for byte, SHA-256 `d8ae3926c2121336efcd6956c43d91f21ce405b77ac7c7201c559d4c19f380d2`. Source tag `v1.12.4` points to commit `8ed764669911a5e40c15075bb430d10e4eec483d`. Use the version-one source for this chapter. The public site now gives a great deal of space to later major versions. [Exact release](https://www.curseforge.com/minecraft/mc-mods/refined-storage/files/4844585) · [Version-one source](https://github.com/refinedmods/refinedstorage/tree/v1.12.4).

The pack adds ExtraStorage 4.0.7, EdivadLib 2.0.1 and Refined Storage Addons 0.10.0. ExtraStorage matches Modrinth version `LSn2z31g` and source commit `44f67bb1053555d575747c3314a10bfe632862b1`. The Refined Storage Addons jar matches CurseForge file 4626171 and source `d1cb8c29dd5e2fb20395a388dd0ddff1c4602a30`. All three storage releases booted together with their pack dependencies on Forge 47.4.10. [ExtraStorage release](https://modrinth.com/mod/extrastorage/version/LSn2z31g) · [ExtraStorage source](https://github.com/Edivad99/ExtraStorage/tree/4.0.7) · [Wireless crafting addon](https://github.com/refinedmods/refinedstorageaddons/tree/v0.10.0).

The base jar provides 378 recipe definitions and 32 main advancements. Hardware colors make up many recipe variants. The root advancement checks Controller possession and the other main advancements also mostly check inventory. These record hardware milestones. For play receipts, observe the functioning network and the action that committed a result. The installed base and add-on jars contain no guide book or Tips. There is no matching Book of Holding entry.

### The storage network

| Area | Behavior in the shipped build |
| --- | --- |
| Materials and first boot | Smelt Quartz into Silicon. Make Quartz Enriched Iron, then make and smelt the three processor grades with the indicated binding and ingredients. The Controller uses Forge Energy in the default configuration. It has a 32,000 FE buffer. Cable joins devices, and adjacent devices can connect directly. Check that the Controller and its devices actually come online. |
| Item storage | Disk Drives accept configured Storage Disks. The 1k, 4k, 16k and 64k sizes count physical items. A Storage Block provides fixed capacity and avoids a separate drive bay. An ordinary Grid exchanges items. A Crafting Grid also has a crafting matrix. The Portable Grid holds one disk and uses its own energy with independent storage. |
| Fluid storage | The Fluid Grid and Fluid Interface use the network’s Fluid Storage Disks or blocks. Start with 64,000 mB of native storage and a measured container operation. A tank can join through External Storage. Filters, exact NBT matching, priority and access modes apply at storage boundaries. |
| Data and external access | A Detector checks the amount of the configured item or fluid and can drive redstone signals. A Storage Monitor shows its configured count. The Interface presents network stock to external devices. A Disk Manipulator can move items or fluids between a disk and the network while preserving the disk’s identity. Dismantling populated disks and removing active storage deserve a separate read of the native indicators. |
| Movement and redstone | Importers and Exporters work against adjoining capabilities. Speed upgrades affect their interval and a Stack Upgrade affects how much they attempt. Regulator Upgrades maintain stock levels on the Exporter. A Constructor and Destructor act on a block face. Relay and redstone settings let the operator isolate parts of the network. |
| Autocrafting | Encode Crafting or Processing Patterns at the Pattern Grid. The Crafter connects to the correct inventory or machine face and advertises its patterns. For processing, supply the expected output back to the network. The Crafting Monitor shows requests and possible missing steps. A Crafter Manager offers access to connected patterns. A Crafter has a timing interval and a separate successful-updates limit. Upgrades affect both stock settings. |
| Wireless | Bind a handheld grid to its Controller and use a powered Wireless Transmitter in its own dimension. The default transmitter radius is 16 blocks, plus eight per Range Upgrade. Distinct handheld item, fluid and crafting-monitor tools each have battery costs and security checks. Refined Storage Addons supplies the Wireless Crafting Grid. Network Transmitter and Receiver form a Network Card link and serve a different use from the handheld antenna. |
| Security and utility | A Security Manager and player-bound Security Cards control native permissions. Covers hide cable faces. Hollow Covers leave the needed cable access, and the Wrench helps orient or remove devices. Preserve each of these native controls when adding progression. |
| ExtraStorage | The installed add-on provides its own Neural Processor, four upgraded Crafters, Advanced Importer and Exporter, and larger tiers of item disks, item blocks, fluid disks and fluid blocks. The optional branch requires installed hardware and completes independently of the base capstones. |

The base server exposes item and fluid handler interfaces around native Grid operations and tracks per-network permissions. Server-side Grid requests run through those handlers. The wireless manager resolves the linked network, finds an active same-dimension transmitter, and delegates the open operation to the held item’s battery and permission checks. Owned nodes persist the placer’s UUID. Bus scheduling and autocrafting cadence are distinct from the transaction and recipe logic. [Wireless manager](https://github.com/refinedmods/refinedstorage/blob/v1.12.4/src/main/java/com/refinedmods/refinedstorage/apiimpl/network/item/NetworkItemManager.java) · [Node ownership](https://github.com/refinedmods/refinedstorage/blob/v1.12.4/src/main/java/com/refinedmods/refinedstorage/apiimpl/network/node/NetworkNode.java) · [Crafter](https://github.com/refinedmods/refinedstorage/blob/v1.12.4/src/main/java/com/refinedmods/refinedstorage/apiimpl/network/node/CrafterNetworkNode.java).

## Storagous design

Register `auram:storagous` with the Controller icon. Open the Journal after a real Refined Storage device craft or committed network operation. Reconcile older players from exact crafted device statistics. Use the installed possession advancements only for hardware guidance after discovery. A loose Controller or Recipe Book notification has no personal gameplay receipt.

Build clusters for materials and bootstrapping, item storage, fluid networks, transfer and redstone, crafting and processing, wireless and security, physical utility, and optional installed add-ons. Reach native hardware through exact shaped recipes and advance decisive tests through functioning devices. Provide manual personal Knowledge and XP rewards, three tiered supply tables, and two separate Power projects for a network operator and an automation workshop. Keep creative-only equipment outside the ordinary chapter.

Each power costs 3, 3 and 4 Knowledge before modifiers. Only the first rank uses Power. Use a working, accessible Grid. These powers do not change bus or crafting speed, wireless range or battery costs.

#### Sorting Pouch

Move stock through your own Importer or Exporter. Hold an Improved Processor offhand and sneak-use a sample on an Importer. Repeat to forget it. Open a Grid on the same network to send matching new pickups to the inventory facing the Importer. The items stay in your inventory until they fit and pass its filter. Rank II allows eight routes. At III open a charged Wireless Grid in range to dock, paying the usual insertion cost per stack.

#### Loadout Disk

Move stock through your Disk Manipulator. With an Improved Processor offhand, sneak-use the top of a Grid to save your hotbar. Use a side to exchange it. Leave space for outgoing items. Rank II saves armor, food and energy tools too. Wear and charge must match. At III use the bottom face to request missing supplies from the Crafter. Swap when ready.

#### Rain Check

Complete an autocraft in your Crafter. Hold a Pattern offhand and sneak-use a sample output on the Grid. Your stack size sets the requested count. Stay within eight blocks for up to a minute. Repeat to check or start, or use an empty main hand to cancel. II lists missing parts. III reserves incoming stock and starts automatically. One reservation per network, up to 128 parts.

#### Signal Trail and Network Magnet

Open a Wireless Grid for Signal Trail. Keep it linked and offhand. Sneak-use a compass on a block to read your coverage margin for a minute. At II use a feather for the nearest transmitter’s offset. At III use a Wireless Transmitter to sample its base radius at your feet. White points mark new coverage. The survey checks up to 8,192 nodes and 256 loaded transmitters.

Spend wireless charge to unlock Network Magnet. With that Wireless Grid offhand and in range, sneak-use a sample on its Grid. New matching pickups go to storage unless tagged for an Importer. Repeat to stop or choose a different sample to replace it. At II select a stack of at least two identical items to keep one full stack and send only the excess. At III this mode also tops up the selected food, arrows or blocks from storage. Each transfer spends wireless charge. Only saved loadouts survive logout or dimension changes.

Loading tips: `minecraft/kubejs/assets/auram/tips/refinedstorage/`.

Use personal server-side receipts for wire and grid interactions, actual item and fluid storage changes, committed bus transfers, completed crafting steps, disk migration, and successful wireless work. For native scheduled devices, the persisted owner must be online, eligible, and active on that skill. Absent owners leave their devices at the built-in rate. Use separate bounded repeating budgets. Use the normal job scheduler and transaction paths, which decide capacity, ingredients, redstone gating, and permissions.

Validate in an isolated Forge instance with a real powered network and real player inventories. Use a deliberate native failure to test each critical positive receipt. Cover item and fluid movement, disk identity, actual autocrafting output, a wireless open inside and outside the rated radius, normal wireless transfer costs, and the preservation of stock settings when the owner toggles an adaptation off. Boot with add-ons, without add-ons, and without the base mod wherever applicable. Test the Journal and reward claims, saved work, and muted background rendering using the final production jar.

## Shipped chapter and gameplay XP

The chapter has 56 quests across nine branches. The closest node pair is 2.208 grid units apart, and dependency lines do not cross. Chapter IDs are scoped to `7AF8000000000000`. The two expansions open only when the corresponding add-on is installed. Base completion needs neither expansion.

| Gameplay action | Native receipt and attribution | First XP | Repeat per five minutes |
| --- | --- | --- | --- |
| Discovery | First qualifying Refined Storage work assigns the line | 10 | Once |
| Hardware | Real player craft of starter hardware or first known craft statistic | 10 per starter and 6 per other qualified item | 1, up to 20 |
| Powered Grid | Player opens a live network Grid through its normal menu | 9 | Once |
| Item and fluid stock | Player’s native Grid performs a nonempty insertion or extraction | 10 per medium plus 7 per first direction | 1, up to 22 |
| Buses | The native owned Importer or Exporter returns a positive committed item or fluid transfer | 10 for the first bus operation and 9 per direction and medium | 1, up to 22 |
| Disk service | Actual native disk migration changed a destination, credited to its online placed owner | 12 for the first service and 8 per medium | 1, up to 20 |
| Autocrafting | An owned Crafting Pattern step completed on the actual native device | 16 | 1, up to 24 |
| Processing | An owned processing step accepted resolved inputs and dispatched them to the target | 14 | 1, up to 20 |
| Wireless open | The bound tool accepted the live player's connection | 14 | Once |
| Battery | One of the four native or add-on handheld tools paid actual FE for an allowed action | 12 | 1, up to 16 |

All five adaptations have initial cost 1, base cost 2, and three ranks. Ratings apply after assignment and ownership checks. The Network Desk and Automation Workshop pay one personal Power each. Manual rewards preserve each team member’s individual XP and Knowledge claims. Base adaptations preserve native idle or powered behavior, filters, results, charged fees when disabled, and device ownership. The optional branch uses the exact addon hardware while the base bus and Crafter duration perks use the standard devices.

### Random supplies

| Tier | Earliest roll | Configured stacks and weights |
| --- | --- | --- |
| Common · Component Bins | First materials or starting hardware order | `refinedstorage:quartz_enriched_iron` ×8 (weight 5), `refinedstorage:silicon` ×8 (weight 5), `refinedstorage:processor_binding` ×4 (weight 4), `minecraft:quartz` ×8 (weight 5), `minecraft:glass` ×8 (weight 4), `minecraft:redstone` ×8 (weight 4) |
| Rare · Network Spares | Powered Grid, actual transfer, first craft or first successful wireless session | `refinedstorage:basic_processor` ×4 (weight 5), `refinedstorage:improved_processor` ×3 (weight 4), `refinedstorage:construction_core` ×3 (weight 4), `refinedstorage:destruction_core` ×3 (weight 4), `refinedstorage:cable` ×24 (weight 5), `refinedstorage:storage_housing` ×2 (weight 4) |
| Epic · Commissioning Stock | Automation Workshop or Network Desk commission | `refinedstorage:advanced_processor` ×6 (weight 5), `refinedstorage:machine_casing` ×4 (weight 5), `refinedstorage:range_upgrade` ×2 (weight 4), `refinedstorage:64k_fluid_storage_part` ×2 (weight 4), `refinedstorage:4k_storage_part` ×2 (weight 5), `refinedstorage:pattern` ×12 (weight 4) |

## Quest ledger

| Order | Dependencies | Personal proof or hardware | XP / Knowledge / Power | Supplies | Reference |
| --- | --- | --- | --- | --- | --- |
| Open the Storagous Field Guide (`7AF8000000000100`) | — | `discovery` | 10 / 1 / 0 | — | Personal device craft or verified powered network work |
| Prepare the Component Bench (`7AF8000000000200`) | Open the Storagous Field Guide | `refinedstorage:quartz_enriched_iron`, `refinedstorage:silicon`, `refinedstorage:processor_binding` | 14 / 2 / 0 | Common roll | Native Quartz Enriched Iron, Silicon and processor recipes |
| Fabricate the Three Processor Grades (`7AF8000000000300`) | Prepare the Component Bench | `refinedstorage:basic_processor`, `refinedstorage:improved_processor`, `refinedstorage:advanced_processor` | 16 / 3 / 0 | Common roll | Installed raw and smelted processor chain |
| Make the Opposing Cores (`7AF8000000000400`) | Fabricate the Three Processor Grades | `refinedstorage:construction_core`, `refinedstorage:destruction_core` | 18 / 4 / 0 | — | Native construction and destruction cores |
| Build the Controller (`7AF8000000000500`) | Prepare the Component Bench | `refinedstorage:controller`, `refinedstorage:machine_casing`, `refinedstorage:cable` | 16 / 3 / 0 | Cable ×12, Common roll | Installed Controller, Casing and Cable recipes |
| Bring the Network Online (`7AF8000000000600`) | Build the Controller | `network/view` | 21 / 4 / 0 | Rare roll | Real powered network Grid view |
| Set Up the Cable Tools (`7AF8000000000700`) | Build the Controller | `refinedstorage:wrench`, `refinedstorage:cover`, `refinedstorage:hollow_cover` | 18 / 4 / 0 | — | Native cover recipes and tool |
| Seat the First Item Disk (`7AF8000000000800`) | Open the Storagous Field Guide | `refinedstorage:disk_drive`, `refinedstorage:1k_storage_disk`, `refinedstorage:grid` | 14 / 2 / 0 | Storage Housing ×1, Common roll | Native Drive, Grid and 1k disk recipes |
| Move Items Through the Grid (`7AF8000000000900`) | Seat the First Item Disk | `grid/item/in`, `grid/item/out` | 19 / 3 / 0 | Rare roll | Native grid transaction results |
| Connect the Crafting Grid (`7AF8000000000A00`) | Seat the First Item Disk | `refinedstorage:crafting_grid` | 16 / 3 / 0 | — | Native Crafting Grid |
| Grow the Disk Bank (`7AF8000000000B00`) | Move Items Through the Grid | `refinedstorage:4k_storage_part`, `refinedstorage:16k_storage_part`, `refinedstorage:64k_storage_part` | 18 / 4 / 0 | — | Native 4k, 16k and 64k capacities |
| Add Storage Without a Drive Bay (`7AF8000000000C00`) | Seat the First Item Disk | `refinedstorage:1k_storage_block`, `refinedstorage:4k_storage_block` | 16 / 3 / 0 | — | Native item storage block recipes |
| Connect External Item Storage (`7AF8000000000D00`) | Move Items Through the Grid | `refinedstorage:external_storage` | 18 / 4 / 0 | — | Native External Storage and options |
| Build a Portable Grid (`7AF8000000000E00`) | Seat the First Item Disk | `refinedstorage:portable_grid` | 16 / 3 / 0 | — | Native self-contained Portable Grid |
| Show a Stock Count (`7AF8000000000F00`) | Move Items Through the Grid | `refinedstorage:storage_monitor` | 18 / 4 / 0 | — | Native Storage Monitor |
| Set Up Fluid Storage (`7AF8000000001000`) | Open the Storagous Field Guide | `refinedstorage:fluid_grid`, `refinedstorage:64k_fluid_storage_disk` | 14 / 2 / 0 | Common roll | Native fluid grid and storage recipes |
| Exchange a Measured Bucket (`7AF8000000001100`) | Set Up Fluid Storage | `grid/fluid/in`, `grid/fluid/out` | 19 / 3 / 0 | minecraft:bucket ×2, Rare roll | Real Fluid Grid operations |
| Fit a Fluid Interface (`7AF8000000001200`) | Exchange a Measured Bucket | `refinedstorage:fluid_interface`, `refinedstorage:external_storage` | 18 / 4 / 0 | — | Native Fluid Interface and fluid External Storage |
| Increase the Tank Capacity (`7AF8000000001300`) | Exchange a Measured Bucket | `refinedstorage:256k_fluid_storage_part`, `refinedstorage:1024k_fluid_storage_part`, `refinedstorage:4096k_fluid_storage_part` | 18 / 4 / 0 | — | Native 256k, 1024k and 4096k fluid parts |
| Make Direct Fluid Storage (`7AF8000000001400`) | Set Up Fluid Storage | `refinedstorage:64k_fluid_storage_block`, `refinedstorage:256k_fluid_storage_block` | 16 / 3 / 0 | — | Native fluid storage blocks |
| Filter an External Fluid Route (`7AF8000000001500`) | Fit a Fluid Interface | `refinedstorage:filter` | 20 / 5 / 0 | — | Native filter and fluid channel behavior |
| Build the Two Transfer Buses (`7AF8000000001600`) | Open the Storagous Field Guide | `refinedstorage:importer`, `refinedstorage:exporter` | 14 / 2 / 0 | Common roll | Native Importer and Exporter |
| Import Real Stock (`7AF8000000001700`) | Build the Two Transfer Buses | `bus/import/item` | 19 / 3 / 0 | Filter ×1, Rare roll | Observed committed owned import |
| Export Real Stock (`7AF8000000001800`) | Build the Two Transfer Buses | `bus/export/item` | 19 / 3 / 0 | Rare roll | Observed committed owned export |
| Calibrate Transfer Speed (`7AF8000000001900`) | Import Real Stock | `refinedstorage:upgrade`, `refinedstorage:speed_upgrade`, `refinedstorage:stack_upgrade` | 18 / 4 / 0 | — | Native upgrade types plus personal bus prerequisite |
| Route Fluids Through Buses (`7AF8000000001A00`) | Export Real Stock | `bus/import/fluid`, `bus/export/fluid` | 21 / 4 / 0 | — | Observed owned fluid import and export |
| Hold a Destination Stock Level (`7AF8000000001B00`) | Export Real Stock | `refinedstorage:regulator_upgrade`, `refinedstorage:crafting_upgrade` | 18 / 4 / 0 | — | Native regulator and on-demand crafting upgrades |
| Make a Stock Alarm (`7AF8000000001C00`) | Build the Two Transfer Buses | `refinedstorage:detector` | 16 / 3 / 0 | — | Native Detector comparator rules |
| Switch a Cable Branch (`7AF8000000001D00`) | Make a Stock Alarm | `refinedstorage:relay` | 18 / 4 / 0 | — | Native Relay and connection controls |
| Expose a Workshop Interface (`7AF8000000001E00`) | Export Real Stock | `refinedstorage:interface` | 18 / 4 / 0 | — | Native Interface toward a capability |
| Install the Disk Manipulator (`7AF8000000001F00`) | Open the Storagous Field Guide | `refinedstorage:disk_manipulator`, `refinedstorage:storage_housing` | 14 / 2 / 0 | Common roll | Native Disk Manipulator block and controls |
| Migrate Item Stock (`7AF8000000002000`) | Install the Disk Manipulator | `disk/item` | 19 / 3 / 0 | — | Actual owned Disk Manipulator item transaction |
| Migrate Fluid Stock (`7AF8000000002100`) | Migrate Item Stock | `disk/fluid` | 21 / 4 / 0 | — | Actual owned Disk Manipulator fluid transaction |
| Connect World-Facing Tools (`7AF8000000002200`) | Open the Storagous Field Guide | `refinedstorage:constructor`, `refinedstorage:destructor` | 14 / 2 / 0 | Common roll | Native world-facing device recipes |
| Fit Special Harvest Upgrades (`7AF8000000002300`) | Connect World-Facing Tools | `refinedstorage:silk_touch_upgrade`, `refinedstorage:fortune_1_upgrade`, `refinedstorage:fortune_2_upgrade`, `refinedstorage:fortune_3_upgrade` | 16 / 3 / 0 | — | Native enchantment-driven upgrade recipes |
| Branch Across a Wired Link (`7AF8000000002400`) | Connect World-Facing Tools | `refinedstorage:network_receiver`, `refinedstorage:network_transmitter`, `refinedstorage:network_card` | 16 / 3 / 0 | — | Native network bridge and card linking |
| Set Up the Pattern Grid (`7AF8000000002500`) | Open the Storagous Field Guide | `refinedstorage:pattern_grid`, `refinedstorage:pattern`, `refinedstorage:crafter` | 14 / 2 / 0 | Pattern ×3, Common roll | Native pattern and Crafter hardware |
| Finish a Real Autocraft (`7AF8000000002600`) | Set Up the Pattern Grid | `craft/execute` | 19 / 3 / 0 | Rare roll | Actual owned native crafting step |
| Hand Off a Processing Job (`7AF8000000002700`) | Finish a Real Autocraft | `craft/dispatch`, `refinedstorage:crafting_monitor` | 21 / 4 / 0 | — | Owned native processing dispatch |
| Inspect Available Work (`7AF8000000002800`) | Set Up the Pattern Grid | `refinedstorage:crafting_monitor`, `refinedstorage:crafter_manager` | 16 / 3 / 0 | — | Native Monitor and Manager |
| Choose a Pattern’s Matching Rules (`7AF8000000002900`) | Finish a Real Autocraft | `refinedstorage:pattern`, `refinedstorage:crafting_upgrade` | 18 / 4 / 0 | — | Native pattern matching and upgrade |
| Commission the Automation Workshop (`7AF8000000002A00`) | Hand Off a Processing Job | `craft/execute`, `craft/dispatch`, `bus/import/item`, `bus/export/item` | 44 / 8 / 1 | Epic roll | Independent automation Power capstone |
| Install a Wireless Transmitter (`7AF8000000002B00`) | Open the Storagous Field Guide | `refinedstorage:wireless_transmitter`, `refinedstorage:wireless_grid` | 14 / 2 / 0 | — | Native wireless hardware and binding |
| Open a Working Wireless Session (`7AF8000000002C00`) | Install a Wireless Transmitter | `wireless/open`, `wireless/paid` | 19 / 3 / 0 | Rare roll | Native settled open and FE charge |
| Extend the Antenna (`7AF8000000002D00`) | Open a Working Wireless Session | `refinedstorage:range_upgrade` | 18 / 4 / 0 | — | Native Range Upgrade and same-dimension check |
| Carry a Wireless Fluid Grid (`7AF8000000002E00`) | Open a Working Wireless Session | `refinedstorage:wireless_fluid_grid` | 18 / 4 / 0 | — | Native wireless fluid item |
| Monitor Jobs Wirelessly (`7AF8000000002F00`) | Open a Working Wireless Session | `refinedstorage:wireless_crafting_monitor` | 18 / 4 / 0 | — | Native wireless crafting monitor and permissions |
| Set Network Permissions (`7AF8000000003000`) | Install a Wireless Transmitter | `refinedstorage:security_manager`, `refinedstorage:security_card` | 16 / 3 / 0 | — | Native security manager and bound player cards |
| Commission the Network Desk (`7AF8000000003100`) | Extend the Antenna | `network/view`, `grid/item/in`, `grid/item/out`, `grid/fluid/in`, `disk/item`, `wireless/open` | 44 / 8 / 1 | Epic roll | Independent network Power capstone |
| Survey the Installed Expansions (`7AF8000000003200`) | Open the Storagous Field Guide | `refinedstorage:advanced_processor` | 14 / 2 / 0 | — | Optional installed integration paths |
| Fit the Wireless Crafting Grid (`7AF8000000003300`) | Survey the Installed Expansions | `addon/refinedstorageaddons`, `refinedstorageaddons:wireless_crafting_grid` | 19 / 3 / 0 | — | Exact 0.10.0 Wireless Crafting Grid recipe |
| Make the Neural Processor (`7AF8000000003400`) | Survey the Installed Expansions | `addon/extrastorage`, `extrastorage:raw_neural_processor`, `extrastorage:neural_processor` | 19 / 3 / 0 | — | ExtraStorage 4.0.7 processor recipes |
| Set Up Advanced Transfer Buses (`7AF8000000003500`) | Make the Neural Processor | `extrastorage:advanced_importer`, `extrastorage:advanced_exporter` | 18 / 4 / 0 | — | ExtraStorage 4.0.7 advanced buses |
| Upgrade the Crafter Stack (`7AF8000000003600`) | Make the Neural Processor | `extrastorage:iron_crafter`, `extrastorage:gold_crafter`, `extrastorage:diamond_crafter`, `extrastorage:netherite_crafter` | 18 / 4 / 0 | — | ExtraStorage four Crafter grades |
| Expand the Item Bank (`7AF8000000003700`) | Make the Neural Processor | `extrastorage:storagepart_256k`, `extrastorage:disk_256k`, `extrastorage:block_256k` | 18 / 4 / 0 | — | Exact ExtraStorage item disk and block recipes |
| Expand the Fluid Bank (`7AF8000000003800`) | Make the Neural Processor | `extrastorage:storagepart_65536k_fluid`, `extrastorage:disk_65536k_fluid`, `extrastorage:block_65536k_fluid` | 18 / 4 / 0 | — | Exact ExtraStorage fluid disk and block recipes |

The Journal awards 1017 Storagous XP, 192 Knowledge, and 2 Power across the chapter.

## Verification (before the redesign)

The dedicated Forge 47.4.10 fixture used the exact AuramCore 1.0.174 production jar and the installed storage releases. Five real server-player profiles verified discovery by crafting, by opening a working Grid, and from a returning player’s recorded craft. A loose Controller, a loose processor, and the stock possession advancement left the Journal hidden. A normal powered Controller found 11 real nodes. The Grid round trips measured actual item balances and one bucket of fluid. Both owned buses moved native items and fluids between distinct inventories or tanks. An empty input earned no receipt. At stock, ranks I through III, and disabled, each measured item bus moved at 9, 8, 7, 6, and 9 ticks.

Disk Manipulator tests measured the same ranked tick intervals, checked the same disk UUID on return, and moved actual items and fluid. The fixture prepared native patterns and scheduled them through the real crafting manager. Simple crafts produced four Birch Planks at intervals of 10, 9, 8, 6, and 10 ticks. A missing ingredient yielded no runnable task. The Processing Pattern sent actual Cobblestone to its target inventory. A prepared Stone result returned through the native insertion path and completed the job. The fixture checked the network handoff and return, with the downstream Stone production provisioned for that test.

Native wireless checks exercised uncharged and out-of-range denials, 16, 20, 22, and 24 block radii, and actual opening fees of 30, 27, 25, and 23 FE. Disabling the ranks restored the stock radius and fee. The real Wireless Grid, Wireless Fluid Grid, Wireless Crafting Monitor, and installed Wireless Crafting Grid all entered sessions and consumed the expected charge. A native Security Card denied Modify permission at rank III, and the resulting open attempt spent no FE.

All 56 Journal quests submitted with real work receipts and prepared quest hardware. All 18 weighted supply links paid one configured stack each. Two real player profiles independently claimed both Power awards. The test also verified one-time XP and Knowledge payments, the personal assignment gate, and persistence of progress, Rank III, both Power claims, and a deliberate unassignment. The exact jar reached world-ready with the base mod and full chapter but without the add-ons, and another server reached world-ready without Refined Storage. The production build passed all 138 Java tests.

The muted background client used the release jar with narrator onboarding disabled. It checked the hidden chapter, immediate choices after discovery, the entire chart, the item cluster at playing zoom, a representative task and reward panel, and the actual powered Grid screen. It also confirmed 19 Tips through the Tips API. The expanded chart captured a prepared progress view. Screenshots are in `/private/tmp/auram-storagous-qa/client174/screenshots`.
