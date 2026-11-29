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
