# Arcane Archives progression in Auram

Auram ships Arcane Archives 0.2.6 for Forge 1.20.1. The installed jar
matches the published jar byte for byte at SHA-256
`2b6cc71de166a98ec3cb7d1e0a9b1e16cdd1ad822d84d09514157d1dc0c0cce5`.
[Source at the v0.2.6 release](https://github.com/AuramMods/ArcaneArchives/tree/258953943350a0905e8f8198289aa29b8f64b9f5)

## Research before authoring

The native reader opens the Tome of Arcana from `assets/arcanearchives/xml/tome.xml`.
Its 78 sections span Home, Contents, Blocks, Items, Gems, Concepts, and Index.
It includes the Gem Cutter illustration, the Manifest search diagrams,
the network diagram, and the original Arsenal art. Recipe elements use
the active recipe manager. The jar includes 24 advancements and 40 Tips.
The pack's `scripts/tome.zs` already supplies the Arcane Archives form of
the Book of Holding. The pack tracks a client config and ships GameStages,
Quark, and JEI. The pack scripts contain no Arcane Archives stage or
recipe override. The standard Arcane Archives server config disables the
Arsenal. A server can enable it in `arcanearchives-server.toml`.

| System | Installed proof and course correction |
| --- | --- |
| First contact | `tome_arcana` is a book and a gold nugget. A bookshelf break or first Resonator craft offers a Tome once. The stock `guidebook` advancement also detects passive inventory receipt, so use holding for the guide path and Resonator or deliberately made equipment for the independent path. |
| Resonance and harvest | `radiant_resonator` uses four logs, two gold ingots, an iron bar and a water bucket. Place it with air above; default is three per owner, 6,000 active ticks, with the owner online and the chunk loaded. Growth commits when a real output block is set. The stock loot table yields one Raw Radiant Quartz, or the cluster with Silk Touch. The cluster can be unpacked later. A comparator and the Revelation Scepter report progress. See `Blocks:RadiantResonator`, `Blocks:RawQuartzCluster`, `ResonatorGrowth`, and `RadiantResonatorBlockEntity`. |
| Foundation crafting | Two raw quartz, logs, paper, glass and the recipe's stone tag build a two-block Gem Cutter. Its drawer and carried items supply the same cut. One raw gives two dust; two raw give one shaped quartz. The cut fires Forge's crafting event after committed inputs and delivery. Sliver bashing rolls 40% for one and 20% for a shatter yielding 8–24 by default. Two raw quartz and one gold nugget yield four Lanterns. See `Blocks:GemCuttersTable`, `Items:SliverOfLight`, `RawQuartzItem`, and the installed recipes. |
| Chests and workbench | Crouch-use Raw Radiant Quartz on a vanilla chest to preserve its contents, including the matching double-chest inventory. The native chest owns 54 slots and ordinary 64-stack items can stack to 256 at the default multiplier. Craft the Radiant Crafting Table with raw quartz plus a vanilla table; the installed conversion data targets chests. The table keeps the grid and three recipe bookmarks. See `Blocks:RadiantChest`, `Blocks:RadiantCraftingTable`, `quartz/chest_conversion`, and `radiant_crafting_table`. |
| Catalogue and inspection | Manifest search lists loaded inventories, including tanks and attached vanilla storage. The tracking line needs a same-dimension target and expires after ten seconds. Opening or breaking the destination clears its track, as does putting away a held Manifest. The Lectern brings the same interface to a fixed point. Place a Monitoring Crystal against a non-Archive inventory to bring it into the list. Revelation inspects devices; Manipulation names and labels Chests and configures routing or upgrades. See `Items:Manifest`, `Blocks:LecternManifest`, `Blocks:MonitoringCrystal`, and `ManifestClient`. |
| Brazier and fluid routing | The Brazier attempts matching inventories at a loaded same-dimension location within its horizontal radius, 150 blocks by default and configurable up to 300. A strict chest with a matching item takes priority over a matching Trove. Ordinary chests with matching items can take overflow. The Gem Cutter drawer can top up stacks it already holds. Held buckets can feed compatible Tanks; automation and dropped inputs have separate attribution. The native routing return count shows what was accepted. See `Blocks:BrazierHoarding` and `BrazierBlockEntity`. |
| Portable storage | A stock Trove holds 32,768 of one ordinary item, and a Tank holds 16,000 mB of one fluid. The Trove figure in the old Tome is higher than this release's `64 * 512`. Tank and Trove retain their contents and upgrades when moved. A Radiant Key locks the Trove reference; a Devouring Charm can destroy overflow, so teach the capacity and lock check first. A linked Amphora can add or draw fluid while the Tank's chunk is loaded and the actor has access. Crouch-use on the Tank to link. The shipped control also accepts a crouched left click on a block. See `Blocks:RadiantTrove`, `Blocks:RadiantTank`, `Items:RadiantAmphora`, and `RadiantAmphoraItem`. |
| Upgrades | Install Matrix Brace, Material Interface for Troves or Containment Field for Tanks, then a Shaped Radiant Quartz Block, in order. Multipliers are 3, 6, and 10. Stored contents block an unsafe downgrade. The optional Charm works on both; the Key works in a Trove. See `StorageUpgrades` and `StorageUpgradesMenu`. |
| Network and multiplayer | Every device persists its creator UUID and belongs to their network. The Gem Cutter signs Letters of Invitation and Resignation and Writs of Expulsion. An eligible owner can cut a signed invitation without an existing hive, a member can resign, and an owner can name a Writ in an anvil. A normal solo workshop needs no second player. See `Concepts:Networks`, `HiveLetterItem`, and the three installed letter recipes. |
| Arsenal | Optional gem cuts are normal data recipes under the native server switch. Gem Socket also supports Curios. Asscher gems cover combat and entity effects; Oval gems handle hunger and transformations; Pampel gems handle experience and potions; Pendeloque gems handle lava, water and removal; Trillion gems handle fire and lightning. Each native gem has its own charges and recharge rule. Matching powder precedes full-spectrum powder after the gem's specific charge ingredient. See `Gems:ArcaneGems`, `Gems:RechargingGems`, and `arsenal/` recipes. |
| Integrations | The 1.20.1 source implements Rivertear's Botania Apothecary action when the Arsenal is enabled. It retains Quark inventory search, controls and favorite handling, and optional JEI and Jade integration. The Tome still mentions legacy Astral Lightwell, Thaumcraft Crucible or infusion, and Potion Core bridges. The installed port contains no equivalents for those older integrations. See `Concepts` and the matching release's [port notes](https://github.com/AuramMods/ArcaneArchives/blob/258953943350a0905e8f8198289aa29b8f64b9f5/docs/forge-port.md). |

The 24 stock advancement criteria mostly check inventory, which makes them
useful returning-player evidence for receiving devices. They establish
neither personal routing, remote fluid transfer, recipe input consumption,
nor an installed upgrade. The Journal uses actual action receipts for
those demonstrations and leaves inventory tasks for possession.

## Playable progression

The chapter is `minecraft/config/ftbquests/quests/chapters/arcane_archives.snbt`.
Archival is `auram:archival`. Its icon is the Manifest and its skill color is
`#CFA2F0`. The Journal uses lavender work orders, gilded annotations, and
the Eternal University's tone.

The central stem follows the Tome, Resonator, first cluster, and two useful
cuts. The left side covers raw quartz, Slivers, conversion, the workbench,
and catalogue tools. The lower left joins the Manifest, monitoring, and
manual Brazier routing. The center and right lead through fixtures, portable
item and fluid storage, a remote Amphora transfer, and both tenfold audits.
The Otherwhere Charter sits at the bottom, receiving the completed shelf,
routing, and tank branches. Shared-hive exercises and the five gem families
are electives. The stock charter is entirely solo and Arsenal-independent.
The Arsenal course only appears on a server that enables the feature once
the first Gem Socket is acquired. The powder IDs in 0.2.6 have native
recharge rules but no installed survival crafting recipes, so its recharge
proof uses a native gem-specific consumable.

Holding the actual Tome of Arcana, including the selected Akashic Tome form,
or directly crafting it records personal discovery. A Resonator, Gem Cutter,
Radiant Chest, Radiant Crafting Table, Manifest, Trove, or Tank provides an
independent entry route. Already earned hardware advancements and held books
reconcile after Adapt loads. Loose unread guidebooks in ordinary inventory
and raw pieces or Slivers do not trigger discovery. An FTB team can share the
chapter but each player enrolls in Archival before claiming their personal
Adapt rewards.

## Gameplay XP and ranked adaptations

Native work receipts use the actual actor or the online Resonator owner.
A Guide or starter device pays 15 XP on first enrollment. Directly crafting
a starter device pays 10 once per type. A real Gem Cutter completion
pays 8 on the first output of a type and 5 per cut, capped at 90 per
five-minute window. The native event follows input consumption and
delivery; the preview pays nothing. Successful Resonator growth pays
12 first and 5 repeatable, capped at 40 per five minutes. A retained
chest conversion pays 12. A spawned bashing result pays 8 on the first
successful bash, and a nonempty Manifest snapshot pays 12 once. An
accepted player-routed item pays 14 once. A committed handheld Amphora transfer
pays 16 first and 4 repeatable, capped at 40 per five minutes.
Each tenfold device audit pays 18 once. A successful shared-hive admission
pays 16 once to the joiner and the online host. Paid real gem effects pay 15
once per gem, and a successful inventory recharge pays 12 once.
Offline or anonymous automation, simulated insertion, creative mode,
spectators, and fake players receive no credit.

Earn the unlock yourself. Ranks I, II and III cost 3, 3 and 4 Knowledge
before modifiers. One power uses one Power slot, even at rank III.
Each rank keeps the earlier effects. Use Alt+Adapt to choose an action
and Ctrl+Adapt to mute prompts. Sneak+Adapt can change the action.

Returning players can open Skills, select a power marked **Review** and
choose **Keep rank** or **Full refund**. The effect waits for your choice.
The refund uses the recorded payment, not the price of a new purchase.

| Power and saved ID | Personal unlock | Control | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| Crystal Chime `auram:archival/resonant_meter` | Grow a cluster on your Resonator. | Press Adapt at each crystal less than 64 blocks apart. Aim at either and use Alt+Adapt to choose an action. | Tune two crystals and ring one from the other. | Aim a Sliver at your Radiant Chest with a sample offhand. Watch up to eight bins, each with its own empty note. | Choose Replay at a crystal to refill empty bins from your bag, up to each sample count. |
| Splinter Key `auram:archival/splinter_tray` | Shatter quartz into Slivers. | Aim a Sliver at your Radiant Chest and press Adapt to link for free. Use Alt+Adapt to choose. Each withdrawal or key costs one Sliver. | Take up to one stack from the linked chest. Hold a sample offhand or take the first item type. | With an empty off hand, aim at a crouching visitor facing you to grant deposit access. They crouch and press Adapt within 12 blocks of you. | Hold a sample offhand instead to let the visitor take one matching item once. |
| Dust Print `auram:archival/dust_sieve` | Grind Radiant Dust. | Move items by hand after learning this. Close the chest, aim Radiant Dust at it and press Adapt. Each check or reversal costs one dust. | See what you last put in or took out of a chest. | Move the same stack to another chest in under a minute. Dust the first chest to see the trail. | Use Alt+Adapt at the first chest to reverse the delivery if the goods are still there. |
| Requisition Slip `auram:archival/stacks_runner` | Deposit at a Brazier. | Sneak and press Adapt with a Manifest to save your hotbar. Keep holding it and press Adapt at your Radiant Chest, then at your Brazier in range. | Pull a saved kit from your linked chest at a Brazier. | Use Alt+Adapt to fill just the gaps in a half-packed kit. | Aim at a crouching visitor facing you and sign with Adapt. They crouch and press Adapt within 12 blocks of you to borrow or return the kit. |
| Bucket Brigade `auram:archival/amphora_current` | Move fluid with an Amphora. | Aim a linked Amphora at a solid block and press Adapt. Choose actions with Alt+Adapt. Stay within 48 blocks of your tanks. | Spend one bucket of water from your linked tank to put out nearby fires. | Collect one nearby liquid source if the tank has room for a full bucket. | Spend one water bucket to carry boats uphill for up to 30 seconds. Keep the lower tank's Amphora in hand and the upper one offhand, with a clear path under 24 blocks. |

**Watch a bin.** Aim at your Radiant Chest with a Sliver in your main hand and
a sample in your offhand. Choose **Watch bin**. The sample count sets the
refill size. Replay takes up to that many matching items from your bag for
each empty bin. You can watch eight bins. Adding a ninth replaces the set.

**Unlock Splinter Key.** Hit a solid block with Raw Radiant Quartz until
the quartz breaks. A single loose Sliver counts for the shard quest and
first bash XP, but it doesn't unlock the key.

**Lend supplies.** Stay within 64 blocks of your linked chest. Ask the visitor
to crouch and face you. Aim at them with a Sliver for a deposit key, or at
rank III add an offhand sample for a one-item loan. To lend a whole kit, aim
at them with your saved Manifest and choose **Sign**. The visitor crouches
within 12 blocks of you and presses Adapt to deposit, borrow or return goods.
They can return a kit in parts. Each new pass replaces your previous one.

**Trace a delivery.** Take a stack, close the chest, then deposit the same
item and count in another chest in under a minute. Close that chest too. Aim
at the first chest with Radiant Dust to follow or reverse the transfer.

**Catch a spill or ride uphill.** Aim at a solid block near the source. Choose
**Collect** with room for a full bucket in your linked Tank. For a stream,
keep both Amphorae in hand, with the lower Tank's link in your main hand.
Leave a clear path above the Tanks, less than 24 blocks apart. Board a boat
at the lower end. You or an ally can steer it.

## Requisitions

| Table and first issuing order | Possible results with relative weights |
| --- | --- |
| Apprentice Materials (`7AAC00000000F001`) after Log the First Cluster | Raw Quartz ×3 (7), Sliver of Light ×6 (5), Gold Nugget ×6 (4). The player already demonstrated a complete quartz cycle. |
| Otherwhere Fixtures (`7AAC00000000F002`) after Requisition More Fixtures | Matrix Brace ×2 (4), Containment Field ×2 (4), Material Interface ×2 (4), Scintillating Inlay ×2 (3). The player already built and used both upgraded devices. |
| Chartered Vault Stock (`7AAC00000000F003`) after Seal the Otherwhere Charter | Radiant Trove ×4 (5), Radiant Tank ×4 (5), Radiant Amphora ×2 (3), Shaped Radiant Quartz Block ×4 (4). Every result is a tool or part already demonstrated in the charter. |

All rewards require manual claims. The charter guarantees one Adapt Power,
eight Radiant Lanterns, and two Shaped Radiant Quartz Blocks alongside the
Epic roll. The stock 40 loading tips remain installed. The chapter adds
twelve University notices in `minecraft/kubejs/assets/auram/tips/arcanearchives/`.

## Rendered Journal

A muted background client on Forge 47.4.10 loaded the actual Tome of
Arcana from a transformed Book of Holding. The first work orders became
visible and the charter remained hidden. The Journal resolved the native
Manifest icon, the localized Archival reward name, and the description
below the task row. The Tips pool contained all twelve notices, all forty
native Archive tips, and 81 other tips. The fixture logged Forge's config
exception after its integrated world had saved and shut down.

The first map had 27 strict dependency-line crossings between different
pairs of work orders. The revised stock map has none. The catalogue branches
left, the storage audits branch right, and the charter is visible at the bottom.

- [University admission](arcanearchives/welcome.jpg)
- [Stock Archive at fit-to-view](arcanearchives/overview.jpg)
- [Cutting room at playing zoom](arcanearchives/cutter.jpg)
- [Styled work order and native icons](arcanearchives/detail.jpg)

## Dedicated server verification before the redesign

The release passed 126 AuramCore tests. An isolated Forge 47.4.10 server
checked fresh admission, a returning player's hardware advancement, and
the hidden state for ordinary books and incidental quartz. Actual quartz
growth, shattering, cutting, deposits and fluid transfers exercised all
three ranks of each adaptation and their inactive behavior. The same server
converted a stocked chest, loaded its contents into a Manifest, installed
both sets of capacity upgrades, and tested a signed hive invitation. It
also enabled the optional Arsenal and verified a paid Orderstone cast and
a native gem recharge.

With the preceding orders staged, the live Journal accepted all six
native charter receipts. The fixture claimed each supply tier, checked
its item and count, exercised personal skill rewards within a shared FTB
party, and rejected a repeated Knowledge claim. A restart preserved the
charter reward, purchased rank, and deliberate unassignment.

## Quest ledger

| Work order | Prerequisites | Evidence | XP / Knowledge / Power | Parts and roll | Tome entry |
| --- | --- | --- | --- | --- | --- |
| Enter Your Name in the Register (`7AAC000000000100`) | — | `discovery` | 0 / 0 / 0 | — | `Tome of Arcana` |
| Strike the First Resonance (`7AAC000000000200`) | Enter Your Name in the Register | `arcanearchives:radiant_resonator` | 8 / 2 / 0 | minecraft:iron_bars ×2 | `Blocks:RadiantResonator` |
| Log the First Cluster (`7AAC000000000300`) | Strike the First Resonance | `resonance`, `arcanearchives:raw_quartz` | 12 / 4 / 0 | Common roll | `Blocks:RawQuartzCluster` |
| Sweep the Shard Tray (`7AAC000000000400`) | Log the First Cluster | `bashing`, `arcanearchives:quartz_sliver` | 9 / 2 / 0 | — | `Items:SliverOfLight` |
| Preserve the Specimen (`7AAC000000000500`) | Log the First Cluster | `arcanearchives:raw_quartz_cluster`, `arcanearchives:storage_raw_quartz` | 10 / 2 / 0 | — | `Blocks:RawQuartzCluster` |
| An Instrument for Inspection (`7AAC000000000600`) | Log the First Cluster | `arcanearchives:scepter_revelation` | 9 / 2 / 0 | — | `Items:ScepterRevelation` |
| Open the Cutting Room (`7AAC000000000700`) | Log the First Cluster | `arcanearchives:gemcutters_table` | 10 / 3 / 0 | — | `Blocks:GemCuttersTable` |
| Dust from a Single Cut (`7AAC000000000800`) | Open the Cutting Room | `cut/radiant_dust` | 12 / 4 / 0 | minecraft:paper ×4 | `Items:RadiantDust` |
| Polish a Piece of the Otherwhere (`7AAC000000000900`) | Open the Cutting Room | `cut/shaped_quartz` | 12 / 4 / 0 | — | `Items:ShapedQuartz` |
| Light the Reading Room (`7AAC000000000A00`) | Open the Cutting Room | `cut/radiant_lantern` | 8 / 2 / 0 | — | `Blocks:RadiantLantern` |
| Give an Old Chest a New Interior (`7AAC000000000B00`) | Log the First Cluster | `conversion`, `arcanearchives:radiant_chest` | 12 / 3 / 0 | — | `Blocks:RadiantChest` |
| Leave a Recipe on the Table (`7AAC000000000C00`) | Give an Old Chest a New Interior | `arcanearchives:radiant_crafting_table` | 10 / 3 / 0 | — | `Blocks:RadiantCraftingTable` |
| Catalogue a Loaded Shelf (`7AAC000000000D00`) | Dust from a Single Cut, Give an Old Chest a New Interior | `cut/manifest`, `manifest` | 15 / 4 / 0 | — | `Items:Manifest` |
| Set the Catalogue on a Stand (`7AAC000000000E00`) | Catalogue a Loaded Shelf | `arcanearchives:lectern_manifest` | 10 / 3 / 0 | — | `Blocks:LecternManifest` |
| Bring an Ordinary Barrel into the Index (`7AAC000000000F00`) | Catalogue a Loaded Shelf | `cut/monitoring_crystal` | 11 / 3 / 0 | — | `Blocks:MonitoringCrystal` |
| Instruments with Editorial Authority (`7AAC000000001000`) | Polish a Piece of the Otherwhere, An Instrument for Inspection | `cut/scepter_manipulation` | 11 / 3 / 0 | — | `Items:ScepterManipulation` |
| Wire a Signal into the Crystal (`7AAC000000001100`) | Dust from a Single Cut | `cut/scintillating_inlay` | 11 / 3 / 0 | — | `Items:ScintillatingInlay` |
| Three Fixtures for the Vault (`7AAC000000001200`) | Wire a Signal into the Crystal, Instruments with Editorial Authority | `cut/matrix_brace`, `cut/material_interface`, `cut/containment_field` | 16 / 4 / 0 | — | `Items:MatrixBrace` |
| Feed the Brazier (`7AAC000000001300`) | Catalogue a Loaded Shelf | `cut/brazier_of_hoarding`, `routed` | 16 / 5 / 0 | — | `Blocks:BrazierHoarding` |
| When the Shelves Disagree (`7AAC000000001400`) | Feed the Brazier, Bring an Ordinary Barrel into the Index, Set the Catalogue on a Stand | `arcanearchives:scepter_manipulation`, `routed` | 12 / 3 / 0 | — | `Blocks:BrazierHoarding` |
| The Letter with a Real Signature (`7AAC000000001500`) | Catalogue a Loaded Shelf | `cut/letter_invitation` | 10 / 3 / 0 | — | `Concepts:Networks` |
| The Terms of a Shared Archive (`7AAC000000001600`) | The Letter with a Real Signature | `hive` | 9 / 2 / 0 | — | `Concepts:Networks` |
| Bulk Stock in One Place (`7AAC000000001700`) | Three Fixtures for the Vault | `cut/radiant_trove` | 13 / 4 / 0 | — | `Blocks:RadiantTrove` |
| One Fluid, One Vessel (`7AAC000000001800`) | Three Fixtures for the Vault | `cut/radiant_tank` | 13 / 4 / 0 | — | `Blocks:RadiantTank` |
| Reserve a Bin for Its Specimen (`7AAC000000001900`) | Bulk Stock in One Place | `cut/radiant_key` | 9 / 3 / 0 | — | `Blocks:RadiantTrove` |
| Discard with Permission (`7AAC000000001A00`) | Bulk Stock in One Place | `cut/devouring_charm` | 11 / 3 / 0 | — | `Items:DevouringCharm` |
| A Remote Fluid Ledger (`7AAC000000001B00`) | One Fluid, One Vessel | `cut/radiant_amphora`, `amphora` | 16 / 5 / 0 | — | `Items:RadiantAmphora` |
| Pack a Shelf without Emptying It (`7AAC000000001C00`) | One Fluid, One Vessel | `arcanearchives:radiant_trove`, `arcanearchives:radiant_tank` | 10 / 2 / 0 | — | `Blocks:RadiantTank` |
| A Block for the Final Tier (`7AAC000000001D00`) | Three Fixtures for the Vault | `arcanearchives:storage_shaped_quartz` | 11 / 3 / 0 | — | `Items:ShapedQuartz` |
| Audit a Tenfold Trove (`7AAC000000001E00`) | A Block for the Final Tier, Bulk Stock in One Place | `full_trove` | 18 / 5 / 0 | — | `Blocks:RadiantTrove` |
| Audit a Tenfold Tank (`7AAC000000001F00`) | A Block for the Final Tier, A Remote Fluid Ledger | `full_tank` | 18 / 5 / 0 | — | `Blocks:RadiantTank` |
| Requisition More Fixtures (`7AAC000000002000`) | Audit a Tenfold Trove, Audit a Tenfold Tank | `arcanearchives:scepter_manipulation` | 13 / 4 / 0 | Rare roll | `Items:ScintillatingInlay` |
| Seal the Otherwhere Charter (`7AAC000000002100`) | Requisition More Fixtures, When the Shelves Disagree | `resonance`, `manifest`, `routed`, `amphora`, `full_trove`, `full_tank` | 24 / 7 / 1 | Radiant Lantern ×8, Shaped Radiant Quartz Block ×2, Epic roll | `Concepts:Networks` |
| An Elective in Chromatic Light (`7AAC000000002200`) | Polish a Piece of the Otherwhere | `arsenal_enabled`, `arcanearchives:gemsocket` | 10 / 3 / 0 | — | `Items:GemSocket` |
| The Asscher Practicum (`7AAC000000002300`) | An Elective in Chromatic Light | `arcanearchives:slaughtergleam`, `arcanearchives:murdergleam`, `arcanearchives:agegleam`, `arcanearchives:cleansegleam`, `arcanearchives:switchgleam`, `arcanearchives:salvegleam`, `gem/agegleam` | 18 / 4 / 0 | — | `Gems:Agegleam` |
| An Orderly Oval (`7AAC000000002400`) | An Elective in Chromatic Light | `arcanearchives:munchstone`, `arcanearchives:orderstone`, `gem/orderstone` | 15 / 4 / 0 | — | `Gems:Orderstone` |
| Two Pampel Experiments (`7AAC000000002500`) | An Elective in Chromatic Light | `arcanearchives:mindspindle`, `arcanearchives:elixirspindle`, `gem/mindspindle` | 15 / 4 / 0 | — | `Gems:Mindspindle` |
| Three Stones for Water and Fire (`7AAC000000002600`) | An Elective in Chromatic Light | `arcanearchives:rivertear`, `arcanearchives:mountaintear`, `arcanearchives:parchtear`, `gem/rivertear` | 16 / 4 / 0 | — | `Gems:Rivertear` |
| A Place to Test a Storm (`7AAC000000002700`) | An Elective in Chromatic Light | `arcanearchives:phoenixway`, `arcanearchives:stormway`, `gem/phoenixway` | 16 / 4 / 0 | — | `Gems:Phoenixway` |
| The Colours of Spare Light (`7AAC000000002800`) | The Asscher Practicum, An Orderly Oval | `recharged` | 12 / 3 / 0 | — | `Gems:RechargingGems` |
| Close the Chromatic Practicum (`7AAC000000002900`) | The Colours of Spare Light, Two Pampel Experiments, Three Stones for Water and Fire, A Place to Test a Storm | `gem/agegleam`, `gem/orderstone`, `gem/mindspindle`, `gem/rivertear`, `gem/phoenixway` | 22 / 6 / 0 | minecraft:gunpowder ×8, Sliver of Light ×12 | `Gems:ArcaneGems` |

- Charter and standard fieldwork awards 350 Archival XP, 98 Knowledge and 1 permanent Power.
- Electives awards 163 Archival XP, 43 Knowledge and 0 permanent Power.
