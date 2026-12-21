# Applied Energistics 2 progression in Auram

## Installed Applied Energistics 2

Auram installs Applied Energistics 2 15.4.10 for Minecraft 1.20.1 and Forge 47.4.10. The Forge release is `7KVs6HMQ` on Modrinth and file `7148487` on CurseForge. The installed JAR has SHA-1 `ac255a120499f79f8deade474da09e3c00ff9bad`. The Forge source tag resolves to `b4b08d9941e3faecb520d76be617629bb56661e1`. GuideME 20.1.14 meets its declared dependency and loads the 119 bundled Markdown guide pages, interactive block diagrams and recipes from `assets/ae2/ae2guide`. The exact base releases reached world-ready with AuramCore 1.0.175 in the isolated Forge fixture. [Installed AE2 release](https://modrinth.com/mod/ae2/version/7KVs6HMQ) · [Forge source tag](https://github.com/AppliedEnergistics/Applied-Energistics-2/releases/tag/forge%2Fv15.4.10) · [1.20.1 guide](https://guide.appliedenergistics.org/1.20.1/index).

The Guide item is `ae2:guide`. Charge an ordinary Book to obtain it. A Crank can power the early Charger when a player has no FE supply. GuideME also offers context guides through its configured key and terminal help. The native Guide item opens its contents client-side. Holding the exact item is observable by the server, including when a compatible Akashic Tome exposes it. Reading a context guide without a held item is a normal optional workflow. On the server, an attributable successful early machine job or network operation can offer the same Journal entry.

The installed base data has 487 recipes including 15 Inscriber operations, 8 world transformations, 3 Charger recipes, and the core cell and peripheral catalog. It has 408 advancement definitions including generated recipe unlocks. The curated `ae2:main` advancements distinguish item possession from actual network or spatial criteria. The native `ae2:items_inserted` and `ae2:items_extracted` statistics count completed powered item transfers. This release removes the old ME Security Terminal from progression. Native linking is through a Wireless Access Point.

### Pack-specific behavior

- `minecraft/config/ae2/common.json` sets channels to `infinite`. The stock eight-device budget and cable channel count are guide reference material for standard worlds. Auram can use powered terminals, devices and formed networks without meeting those numerical budgets. Cable colors, multipart placement, isolation, power routes, memory cards, P2P facilities and quantum bridges remain functional reasons to design a topology.
- Auram leaves meteorite presses enabled and permits all budding quality grades. The existing Core terrain mixin batches part of the meteorite generation path, while the installed Mysterious Cube loot still provides all four presses without Silk Touch. A Silk Touch result preserves the Cube.
- The Vibration Chamber has default configured fuel and buffering parameters. The config stores 16 as the starting wireless radius, 1,600,000 AE for a standard terminal battery, 25 AE grid buffer per node, 0.5 as the FE conversion, and a 20 AE/t Crystal Resonance Generator rate. Spatial power depends on the measured volume and pylon configuration. Teach the displayed power requirement.
- The pack adds a 100,000-mana Mana Pool infusion from AE2 Fluid Cell Housing to Applied Botanics Mana Cell Housing. The shipped AppBot shaped Manasteel, Life Essence and Quartz Glass recipe remains an alternative. MEGA Cells leaves spent waste storage disabled by default. AppliedE's Transmutation Terminal can draw from connected shared EMC modules under the pack setting. Disclose this in its chapter note before players connect different owners.

## Research before authoring

| Branch | Installed progression and observable native result |
| --- | --- |
| Finding Certus and presses | Charge an ordinary Compass in a Charger and follow the Meteorite Compass toward a Mysterious Cube. Bring home the four presses and mature Quartz Clusters. Flawless budding quartz stays in place until a later Spatial IO project. Flawed, chipped and damaged kinds degrade as buds grow, with a Charged Certus Quartz Crystal and water upgrading the lower types. The Growth Accelerator speeds adjacent buds using AE or a Crank. See `guide/getting-started`, `ae2:blocks/mysterious_cube` and the `ae2:transform/*_budding_quartz` recipes. |
| Fluix and processor work | Charge Certus in the Charger. Combine Charged Certus Quartz Crystal, Redstone and Nether Quartz in water for two Fluix, or Charged Certus and Fluix Dust for one. The installed Inscriber block uses iron, copper and sticky pistons. A press and its material make a printed circuit, then combine that with Printed Silicon and Redstone. The native separate print and final press modes preserve reusable presses on the print route. Confirm an actual result in the output slot and check the native capacity. See all `ae2:charger`, `ae2:transform/fluix_crystals` and `ae2:inscriber/*_processor` recipes. |
| Power, storage and terminals | Start with an Energy Acceptor, ME Chest or ME Drive, a cell, Fluix Cable and a Terminal, or provide early power with a Vibration Chamber. Energy Cells hold reserve and Dense Energy Cells handle larger pulses. Matter Energy storage tracks a byte budget and a type budget per cell. Teach 1k, 4k, 16k, 64k and 256k standard cells, fluid and portable variants, independent search and sorting, and the drive status lights. The Cell Workbench partitions cells and installs cell upgrades. View Cells filter terminal presentation. The IO Port actually moves stock between the inserted cell and the network. See `ae2-mechanics/energy`, `bytes-and-types`, `items-blocks-machines/storage_cells` and `io_port`. |
| Transfer and automation | The Storage Bus exposes an external inventory to ME stock. A powered Import or Export Bus transfers in the named direction. Use real stock and a destination to demonstrate queueing, priority, filters, Acceleration and Capacity Cards, Crafting Cards and redstone control. Interface maintains requested stock and can expose adjacent inventories for native automation. Level Emitters let stock and power thresholds control devices. Annihilation and Formation Planes can harvest or deploy in-world items according to their supported actions. See `ae2-mechanics/import-export-storage`, `example-setups/furnace-automation` and `interface-autostocking`. |
| Networks, subnets and P2P | Craft Fluix Glass Cable, cover or color it as needed and fit a multipart Terminal with a Cable Anchor or valid exposed face. Quartz Fiber carries AE power between isolated networks. A Controller and colored network branches make a useful topology demonstration within Auram's unlimited channel mode. P2P can link supported item, fluid, redstone, light, energy and ME media. Use the Memory Card to bind the input and transfer settings to each intended output. Test a small real flow. See `ae2-mechanics/cable-subparts`, `channels`, `subnetworks` and `p2p-tunnels`. |
| Autocrafting and processing | Encode a crafting pattern and put it in a Pattern Provider facing a Molecular Assembler. Form a Crafting CPU using Crafting Storage and optional Co-Processing units. A real requested job consumes actual inputs and returns its output within the network. Use a Processing Pattern for an external machine and return the exact measured result to AE2. The Pattern Access Terminal and Crafting Monitor expose provider and job state. Crafting substitutions are optional and matching rules matter for machine inputs. See `ae2-mechanics/autocrafting`, `example-setups/processor-automation` and `items-blocks-machines/crafting_cpu_multiblock`. |
| Wireless and quantum | Charge and bind a Wireless Terminal or Wireless Crafting Terminal in the upper-right slot of a powered Wireless Access Point. Check near-range use, boosters and out-of-range denial. Two loaded Quantum Network Bridges extend one grid across distance or dimensions. Each structure takes eight arranged Quantum Rings and one Link Chamber. A separate paired set of Quantum Entangled Singularities supplies both endpoints. The Condenser can make Matter Balls and full Singularities, with `ae2:transform/entangled_singularity*` defining two native explosion transformations involving Ender ingredients. See `items-blocks-machines/wireless_terminals` and `quantum_bridge`. |
| Spatial storage | Place adjacent edge pylons on a powered grid around a valid measured volume and add a Spatial IO Port. A 2³ Spatial Storage Cell can store a small demonstration such as one marked block, while larger cells and battery reserve serve later projects. The cell permanently remembers the captured XYZ dimensions, and another redstone activation swaps the volume back. The native action validates output space, region, energy and its cancellable grid event before swapping and moving the paid cell. The Spatial Anchor can keep a native network's chunks loaded. The chunk-loading block and cargo port serve different purposes. See `ae2-mechanics/spatial-io` and `SpatialIOPortBlockEntity.transition`. |
| Tools, trim and network service | Network Tool observes grid state and stores upgrades. Quartz tools, quartz/fluix decoration and glass, Sky Stone Tank, illuminated panels, dyeable cables, facades, Color Applicator, charged tools, Entropy Manipulator, Matter Cannon and Tiny TNT broaden normal work. Native crafting, entropy and tank recipes drive these optional branches. Native placement respects the user's configured matter-cannon and tiny-TNT damage behavior. |

AE2's native block and part placement records an owning player ID on manageable grid nodes and resolves it through `IGridNode.getOwningPlayerProfileId`. The user performing a powered Terminal transfer is available separately as `IActionSource.player()`. `StorageHelper` has distinct simulate and modulate branches. Import and Export services use transfer strategies on approved network objects. IO Port performs simulated capacity checks and pays real insertions before reporting moved volume. Wireless checks use active, same-level access points in the linked grid, then account for battery use. There are distinct commit paths for Inscriber output, Assembler output, completed CPU jobs and spatial moves. These are preferable to possession as proof of operating a machine. [Core source](https://github.com/AppliedEnergistics/Applied-Energistics-2/tree/forge/v15.4.10/src/main/java/appeng).

## Installed integration branches

These are extensions of the ME network in this pack. GuideME is the native reader. The installed AE2 Crafting Tree adds a view to crafting status and supplies no item or recipe. Related mods with an occasional interoperability recipe use their own field guides.

| Integration | Exact installed line and supported topics |
| --- | --- |
| AE2 Things | Forge 1.2.1, CurseForge file `4616683`. The exact 1.20.1 JAR has DISK Housing and 1k through 256k Deep Item Storage disKs. They avoid the normal type limit. Its installed recipe catalog contains the six housing/cell recipes and five separate assembly forms. Older Advanced Inscriber and crystal chamber descriptions do not match the installed Forge registry. [Release](https://www.curseforge.com/minecraft/mc-mods/ae2-things-forge/files/4616683). |
| MEGA Cells | Forge 2.4.6, Modrinth `SH2D1n3s`. Accumulation Press and Processor, 1M through 256M cells and Crafting Storage, portable cells, MEGA Interface and Pattern Provider, Bulk Storage and compression/decompression. Conditional branches publish matching chemical, mana, Source and EMC capabilities when their counterpart is present. See the installed `cells/`, `crafting/`, `network/`, `inscriber/` recipe families and `AllowSpentWaste`. [Release](https://modrinth.com/mod/mega/version/SH2D1n3s). |
| AE2 Wireless Terminals | Forge 15.3.3, `z8QXeyI0`. Pattern Encoding and Access terminals, the combined Universal Terminal, Magnet and Quantum Bridge cards. The combined modes use the installed native combine/upgrade recipes. Preserve base terminals and their range rules when the library is absent. [Release](https://modrinth.com/mod/applied-energistics-2-wireless-terminals/version/z8QXeyI0). |
| Applied Mekanistics and Applied Flux | Applied Mekanistics 1.4.3 `9n9p68Qq` adds ME Chemical Cells, portable cells and a Chemical P2P variant. Applied Flux 1.3.4 Forge, CurseForge `7072853`, adds FE Cells and energy-related upgrades and utilities. The installed recipes use its own charger/inscriber materials, FE components and conditional MEGA tiers. Implement separate branches for chemical stock and electrical bridging based on actual installed recipe IDs. [Applied Mekanistics release](https://modrinth.com/mod/applied-mekanistics/version/9n9p68Qq) · [Applied Flux release](https://www.curseforge.com/minecraft/mc-mods/applied-flux/files/7072853). |
| Applied Botanics and Ars Énergistique | Applied Botanics 1.5.2 `ByiqRpj3` adds digital mana storage, Fluix Mana Pool, Mana P2P, and spark or Corporea interoperability. Ars Énergistique 1.2.0 adds actual Source Cells, the ME Source Jar, ME Source Acceptor and Source/Spell P2P. Its installed enchanting apparatus recipes, native budding conversion and source integrations define the magic recipes. [Applied Botanics release](https://modrinth.com/mod/applied-botanics/version/ByiqRpj3) · [Ars Énergistique project](https://modrinth.com/mod/ars-energistique). |
| AppliedE | Forge 0.14.3, `aDzdbexR`. Transmutation Module links a player's ProjectE EMC knowledge and reserves. The Terminal, Interface and Import/Export pair route actual learned items. A Crafting Card assists selected automation. The Alchemical Mastery Card changes learned-item behavior where supported. The module and Terminal guides live in `assets/appliede/ae2guide`. [Release](https://modrinth.com/mod/appliede/version/aDzdbexR). |
| Applied Pneumatics | Forge 1.0.6 `j3swJKFc`. Charged Air Cells, the native Pressure and Temperature Interfaces, Air and Heat P2P, Amadron Wireless Terminal and Processing Station. The 20 shipped English/Chinese guide pages describe pressure protection, temperature capacity, the installable Security, Vacuum, Volume and Charging cards, and how Amadron orders fit autocrafting. The native Air Storage and Pressure Interface have relevant pressure and overfill behavior. [Release](https://modrinth.com/mod/applied-pneumatics/version/j3swJKFc). |
| Schematic Energistics | Forge 1.3.2 `xLcDGGsw`. The Cannon Interface block or part exposes ME inventories to Create's Schematicannon, and the Cannon Interface Terminal controls the attached supplies. It ships two GuideME pages. The installed craft uses a native AE2 Interface, brass casings, cogwheels and andesite alloy. [Release](https://modrinth.com/mod/schematic-energistics/version/xLcDGGsw). |
| AE2 Crafting Tree | Forge 1.1.1. Use its optional tree view while inspecting a real crafting plan and its missing inputs. No standalone materials or reward table are needed for this UI. [Release listing](https://www.curseforge.com/minecraft/mc-mods/ae2-crafting-tree/files/all). |

The natural base routes go from meteorite and Charger work into Fluix, processors and a starter powered network. Useful forks are renewable Certus, cells and partitions, buses and routing, autocrafting, wireless, and tools. Spatial IO and quantum expansion use higher energy and materials, and the other content mods add independent specialized ways to use a working network.

## Networking design

Register `auram:networking` as **Networking**, use the AE2 Guide icon and `0x90ADEB`. Reveal the chapter when a player holds the exact Guide, personally crafts starter hardware, or completes a real job on a network. Reconcile old characters from stable native craft or transfer statistics. A loose crystal, unpowered terminal or simulated action leaves the chapter hidden. A person in an FTB team must qualify on their own for Networking rewards and perks.

| Map region | Opening and endpoint |
| --- | --- |
| Prospecting and materials | Charged guide and compass, meteorite and native presses, budding quartz and Fluix, Crank and Growth Accelerator, Silicon and all three processors. |
| Storage and power | Energy Acceptor or Vibration Chamber, stored power, actual item and fluid exchanges, bare network, terminal variants, partitions, View Cells, portable access and IO Port migration. |
| Network routing and peripherals | Colored cables, Smart Cable indicators, Controller topology under the pack's infinite channel setting, Quartz Fiber and isolated subnets, actual buses, level control, the Interface and P2P routes. |
| Autocrafting | Blank Pattern and Encoder, Pattern Provider, Assembler, Crafting CPU, Monitor and Access Terminal, real output and an external processing return. The optional Crafting Tree is a visual aide. |
| Wireless, quantum and spatial | Bound and charged terminals, Booster effects, Quantum Bridge pair, paid Spatial IO round trip, safe measured volume and Anchor. |
| Utility and add-ons | Certus tooling and decoration, energy and charged tools, independent extensions for DISKs, higher cells, wireless modules, chemicals, FE, mana, Source, EMC, compressed air and the Schematicannon. |

Use exact in-game tools on the chapter cards, short next steps, visible confirmation cues and separate late milestones. Offer the **Network Service Bench** Power for a built-and-operated storage, transfer and autocrafting setup. Offer a second Power at **Spatial Logistics** for an actual first native spatial transition and advanced network preparation. Neither capstone requires an external mod's technology. Give raw materials and ordinary Fluix components in Common, medium-stage circuitry and utility spares in Rare, and larger construction reserves in Epic. Keep finished high-storage cells, linked quantum pairs and specialized add-on breakers out of early rewards.

Earn each unlock yourself. Each power takes one Power slot. Ranks cost 3, 3 and 4 Knowledge before discounts. To tap, sneak and left-click once.
 Existing saves keep the same IDs. Prior unlocks can carry over through the save upgrade. A party quest alone does not unlock a power.

#### Impact Survey (`auram:networking/charge_control`)

Put a compass in the Charger by hand and let it charge. Tap with a Meteorite Compass and a filled map offhand to mark a meteorite bearing.

At II, take a second bearing from the side to mark the target chunk. At III, tap sky stone with an empty off hand to skip that crater.

Free. No cooldown.

#### Print Run (`auram:networking/inscriber_efficiency`)

Finish a recipe in your Inscriber. Tap the Inscriber with a Network Tool and a processor or its circuit press offhand to check which prints you need.

At II, feed the matching presses from ME storage. At III, wait up to two minutes to send both prints and redstone to a free Inscriber.

Uses grid stock and power for one set. Tap with a stick in your off hand to cancel.

#### Priority Freight (`auram:networking/bus_scheduling`)

Move stock through your ME Bus. Tap your configured bus with the Network Tool. Tap again to release it. Reserve a stack for one export bus.

At II, hold a redstone torch in your off hand to borrow stock for urgent jobs and queue replacements. At III, reserve mana or Source for a ritual with the matching cell and filter.

Reserves the first filter within 64 blocks. Replacements use normal crafting costs.

#### Cold Storage (`auram:networking/cell_migration`)

Transfer stock in your IO Port. Tap the port with the source cell in hand and a plain spare offhand. You see what will not fit. Nothing moves.

At II, use a partitioned spare offhand at the port to move only the selected types. At III, tap your powered drive with the Network Tool and a spare offhand to move stock immediately. Empty hotbar cells take overflow.

Free. No cooldown.

#### Craft Rescue (`auram:networking/assembler_tuning`)

Finish an ME autocraft. Tap the crafting CPU with the Network Tool. Find the missing part or blocked pattern in your craft.

At II, hold a missing part in your off hand to supply it. At III, tap another Pattern Provider with a stick offhand. Matching jobs reroute until 30 seconds after the CPU tap.

Uses your parts and normal grid power. No cooldown.

#### Work Order (`auram:networking/signal_reach`)

Open a linked Wireless Terminal. Tap a build with the terminal to order missing blocks. Hold a sample stack in your off hand to set the quantity. For a whole plan, hold paper instead and tap a ready Schematicannon before it starts. It orders up to 27 material types from the checklist once, counting what you already have.

At II, tap a chest with your off hand empty to deliver there. For a bridge, mark a station chest and order the plan with paper. Load the train from that chest. Railhead spends the cargo at the other end. Moving the blocks out of the chest won't order them again.

At III, mark a chest beside the cannon. Tap the cannon with your off hand empty to supply each missing item as it works. A stalled shot won't ask twice for the same load.

Uses terminal power and grid stock. Keep holding the terminal in wireless range and stay within 64 blocks of both ends for up to five minutes. Tap with a stick in your off hand to stop and clear the chest mark. Crafts already on the grid keep running.

Machine control requires owned, online operators whose perk is active. An old AE2 node still exposes its native owner when it has one. A true terminal user gets their own benefit and receipt. Use committed output for Charger, Inscriber, ME Storage item/fluid transfers and ME bus and IO Port work. Use the native player-linked crafting job completion, actual Assembler production, successful wireless opening, and paid spatial transition. Set a bounded repeat credit per activity. Item possession is appropriate for crafted hardware, optional add-ons and demonstrations for which no durable action is recorded. Pick up non-leading hints for incidental device ownership after the chapter starts.

Verify fresh and historical discovery, a real powered grid, actual processor outputs, directions and capacity, processing and crafting, successful and denied wireless access, real spatial output, every rank and disabled state, all three manual reward tiers, FTB party and persistence. Test the base pack installation with optional parts removed and the installed integration stack where practical. Use the muted background client to inspect the expanded chapter, working zoom, text and icons, terminal UI and native guide.

## Gameplay credit and rewards

| Completed work | First-time skill XP | Repeat skill XP and cap per five-minute window |
| --- | --- | --- |
| Discover Networking and hold the Guide | 10 on discovery, 6 for holding the Guide | — |
| Craft AE2 or supported add-on equipment | 9 per kind of starter, 5 per kind after discovery | 1 per craft, 20 XP |
| Convert equipment or materials in a Charger | 10 for operating the first Charger, 7 per converted item kind | 1 per known kind, 20 XP |
| Charge a powered item in a Charger | 8 for the first device charge | 1 per further positive charge, 14 XP |
| Use an Inscriber | 11 for the first finished job, 7 per output kind | 1 per known kind, 20 XP |
| Insert or extract through native powered storage | 9 per medium and direction | 1 per known movement, 20 XP |
| Move items using an owned bus | 12 for operating the first bus, 8 per direction | 1 per known direction, 22 XP |
| Migrate stock through an IO Port | 13 for the first move | 1 per later transfer, 22 XP |
| Finish a CPU job or run an owned Assembler | 16 for the first CPU job, 13 for the first assembled output | 2 per later CPU job, 26 XP. 1 per later Assembler output, 20 XP. |
| Dispatch a real external processing pattern | 14 for the first native provider handoff | 1 per later dispatch, 20 XP |
| Open a bound wireless terminal | 13 for the first successful session | — |
| Move a measured region through a Spatial IO Port | 20 for the first successful transition | 2 per later transition, 12 XP |

A result is credited to the acting player or to the online, same-level owner of the machine that performed the work. Core uses AE2's native ownership and leaves ordinary machine operation available without a perk. The Inscriber keeps its original output-capacity checks, the Assembler still pays for powered progress, and simulated storage transfers leave the ledger untouched.

Each weighted table pays one stack. Bench Materials offers Certus, Silicon, Sky Stone, Quartz Glass, Fluix or Quartz Fiber. ME Service Spares advances to mid-tier processors, formation and annihilation cores, cable and patterns. Commissioning Stock offers engineering processors, dense energy and cable, 1k Crafting Storage, patterns or Fluix Pearls. There are 10 Common, 10 Rare and 2 Epic manual rolls. Network Service Bench and Spatial Logistics award one Power each. The Guide icon identifies the separately claimable Networking XP and Knowledge rewards. The chapter also adds 28 in-game Tips.

## Quest ledger

| Order | Dependencies | Personal proof or hardware | XP / Knowledge / Power | Supplies | Reference |
| --- | --- | --- | --- | --- | --- |
| Open the Applied Energistics Field Guide (`7AFA000000000100`) | — | `discovery` | 10 / 1 / 0 | — | ae2:charger/guide |
| Power a Charger (`7AFA000000000200`) | Open the Applied Energistics Field Guide | `ae2:charger`, `ae2:crank` | 14 / 2 / 0 | Common roll | Charger and Crank guide |
| Follow the Meteorite Compass (`7AFA000000000300`) | Power a Charger | `charge/ae2:meteorite_compass` | 19 / 3 / 0 | — | ae2:charger/meteorite_compass and Meteorites |
| Recover the Four Inscriber Presses (`7AFA000000000400`) | Follow the Meteorite Compass | `ae2:silicon_press`, `ae2:logic_processor_press`, `ae2:calculation_processor_press`, `ae2:engineering_processor_press` | 18 / 4 / 0 | — | Mysterious Cube loot and Inscriber Presses |
| Charge Certus Quartz (`7AFA000000000500`) | Power a Charger | `charge/ae2:charged_certus_quartz_crystal` | 19 / 3 / 0 | Certus Quartz Crystal ×4, Common roll | ae2:charger/charged_certus_quartz_crystal |
| Mix Fluix in Water (`7AFA000000000600`) | Charge Certus Quartz | `ae2:fluix_crystal` | 18 / 4 / 0 | — | ae2:transform/fluix_crystals |
| Repair the Budding Quartz (`7AFA000000000700`) | Charge Certus Quartz | `ae2:chipped_budding_quartz`, `ae2:flawed_budding_quartz` | 18 / 4 / 0 | — | Certus Growth and natural block loot |
| Accelerate Certus Growth (`7AFA000000000800`) | Repair the Budding Quartz | `ae2:growth_accelerator`, `ae2:quartz_cluster` | 20 / 5 / 0 | — | Growth Accelerator and Certus Growth |
| Print Circuits and Silicon (`7AFA000000000900`) | Recover the Four Inscriber Presses | `press/ae2:printed_silicon`, `press/ae2:printed_logic_processor`, `press/ae2:printed_calculation_processor`, `press/ae2:printed_engineering_processor` | 23 / 5 / 0 | — | Inscriber print recipes |
| Finish All Three Processors (`7AFA000000000A00`) | Print Circuits and Silicon | `press/ae2:logic_processor`, `press/ae2:calculation_processor`, `press/ae2:engineering_processor` | 25 / 5 / 0 | Rare roll | Inscriber processor recipes |
| Tune an Inscriber’s Supply (`7AFA000000000B00`) | Finish All Three Processors | `ae2:speed_card`, `ae2:charged_certus_quartz_crystal` | 24 / 5 / 0 | — | Inscriber upgrade and energy paths |
| Build a First ME Line (`7AFA000000000C00`) | Open the Applied Energistics Field Guide | `ae2:energy_acceptor`, `ae2:fluix_glass_cable`, `ae2:terminal` | 14 / 2 / 0 | Fluix ME Glass Cable ×8, Common roll | Getting Started and Auram common config |
| Buffer a Dedicated Power Line (`7AFA000000000D00`) | Build a First ME Line | `ae2:vibration_chamber`, `ae2:energy_cell`, `ae2:dense_energy_cell` | 16 / 3 / 0 | — | AE2 Energy guide and config |
| Start with an ME Chest (`7AFA000000000E00`) | Build a First ME Line | `ae2:chest`, `ae2:item_storage_cell_1k` | 16 / 3 / 0 | — | ME Chest and storage cells |
| Install a Drive and Cells (`7AFA000000000F00`) | Build a First ME Line | `ae2:drive`, `ae2:item_storage_cell_4k` | 16 / 3 / 0 | Common roll | Drive and cell guide |
| Exchange Actual Item Stock (`7AFA000000001000`) | Install a Drive and Cells | `storage/item/in`, `storage/item/out` | 21 / 4 / 0 | Quartz Glass ×6, Rare roll | StorageHelper paid item transfer |
| Bring a Crafting Terminal Online (`7AFA000000001100`) | Exchange Actual Item Stock | `ae2:crafting_terminal` | 20 / 5 / 0 | — | Crafting Terminal guide |
| Scale Item Capacity and Type Mix (`7AFA000000001200`) | Exchange Actual Item Stock | `ae2:item_storage_cell_16k`, `ae2:item_storage_cell_64k`, `ae2:item_storage_cell_256k` | 20 / 5 / 0 | — | Bytes and Types guide |
| Fit Fluid Storage (`7AFA000000001300`) | Build a First ME Line | `ae2:fluid_storage_cell_1k`, `ae2:fluid_cell_housing` | 16 / 3 / 0 | Common roll | Fluid storage cells |
| Move a Bucket Through the Grid (`7AFA000000001400`) | Fit Fluid Storage | `storage/fluid/in`, `storage/fluid/out` | 21 / 4 / 0 | Rare roll | StorageHelper paid fluid transfer |
| Partition a Cell in the Workbench (`7AFA000000001500`) | Exchange Actual Item Stock | `ae2:cell_workbench`, `ae2:view_cell`, `ae2:inverter_card` | 20 / 5 / 0 | — | Cell Workbench, View Cell and Upgrade Cards |
| Carry a Portable Item Cell (`7AFA000000001600`) | Install a Drive and Cells | `ae2:portable_item_cell_1k`, `ae2:portable_fluid_cell_1k` | 18 / 4 / 0 | — | Portable Cells guide |
| Move Cell Stock Through an IO Port (`7AFA000000001700`) | Exchange Actual Item Stock | `cell/migrate` | 23 / 5 / 0 | Rare roll | Native IO Port transferContents |
| Use the Network Tool and Illuminated Panels (`7AFA000000001800`) | Build a First ME Line | `ae2:network_tool`, `ae2:monitor`, `ae2:storage_monitor`, `ae2:conversion_monitor` | 16 / 3 / 0 | — | Network Tool and monitors |
| Make a Colored Cable Workshop (`7AFA000000001900`) | Open the Applied Energistics Field Guide | `ae2:fluix_smart_cable`, `ae2:fluix_covered_cable`, `ae2:fluix_smart_dense_cable`, `ae2:network_tool` | 14 / 2 / 0 | Common roll | AE2 Channels and Cable guide |
| Lay Out an ME Controller Grid (`7AFA000000001A00`) | Make a Colored Cable Workshop | `ae2:controller`, `ae2:fluix_covered_dense_cable` | 16 / 3 / 0 | — | Controller and Channels guide |
| Separate Two Grids with Quartz Fiber (`7AFA000000001B00`) | Make a Colored Cable Workshop | `ae2:quartz_fiber`, `ae2:toggle_bus`, `ae2:cable_energy_acceptor` | 16 / 3 / 0 | — | Quartz Fiber and Subnetworks guide |
| Route a P2P Link with a Memory Card (`7AFA000000001C00`) | Separate Two Grids with Quartz Fiber | `ae2:me_p2p_tunnel`, `ae2:memory_card` | 18 / 4 / 0 | — | Native P2P and Memory Card guide |
| Tune Redstone, Item and Energy Tunnels (`7AFA000000001D00`) | Route a P2P Link with a Memory Card | `ae2:fe_p2p_tunnel`, `ae2:item_p2p_tunnel`, `ae2:redstone_p2p_tunnel`, `ae2:fluid_p2p_tunnel` | 20 / 5 / 0 | — | Installed native P2P variants and guide |
| Fit Native Transfer Buses (`7AFA000000001E00`) | Open the Applied Energistics Field Guide | `ae2:import_bus`, `ae2:export_bus`, `ae2:storage_bus` | 14 / 2 / 0 | Common roll | AE2 import/export/storage mechanics |
| Import Actual Stock (`7AFA000000001F00`) | Fit Native Transfer Buses | `bus/import` | 19 / 3 / 0 | Rare roll | Native committed Import Bus work |
| Export Actual Stock (`7AFA000000002000`) | Fit Native Transfer Buses | `bus/export` | 19 / 3 / 0 | Rare roll | Native committed Export Bus work |
| Expose External Storage to ME (`7AFA000000002100`) | Import Actual Stock | `ae2:storage_bus`, `ae2:capacity_card`, `ae2:fuzzy_card` | 18 / 4 / 0 | — | Storage Bus and options |
| Control Stock with Level Emitters (`7AFA000000002200`) | Export Actual Stock | `ae2:level_emitter`, `ae2:energy_level_emitter`, `ae2:redstone_card` | 18 / 4 / 0 | — | ME Level Emitter types |
| Keep a Machine Fed with an Interface (`7AFA000000002300`) | Export Actual Stock | `ae2:interface`, `ae2:crafting_card`, `ae2:cable_interface` | 18 / 4 / 0 | — | Interface and autostocking guide |
| Harvest and Place from a Plane (`7AFA000000002400`) | Expose External Storage to ME | `ae2:annihilation_plane`, `ae2:formation_plane` | 20 / 5 / 0 | — | Native world-facing planes and guide |
| Encode a Test Pattern (`7AFA000000002500`) | Open the Applied Energistics Field Guide | `ae2:pattern_encoding_terminal`, `ae2:blank_pattern`, `ae2:pattern_provider` | 14 / 2 / 0 | Blank Pattern ×2, Common roll | Native Pattern Encoding and Provider |
| Build a Working Crafting CPU (`7AFA000000002600`) | Encode a Test Pattern | `ae2:1k_crafting_storage`, `ae2:crafting_unit`, `ae2:crafting_accelerator`, `ae2:molecular_assembler` | 16 / 3 / 0 | — | AE2 Autocrafting and CPU assembly |
| Request a Real Autocraft (`7AFA000000002700`) | Build a Working Crafting CPU | `assembler/work`, `crafting/complete` | 21 / 4 / 0 | Rare roll | Native Molecular Assembler and committed CPU job |
| Dispatch an External Processing Recipe (`7AFA000000002800`) | Request a Real Autocraft | `processing/dispatch` | 23 / 5 / 0 | Blank Pattern ×4, Rare roll | Native Processing Pattern dispatch |
| Inspect Jobs and Pattern Providers (`7AFA000000002900`) | Build a Working Crafting CPU | `ae2:crafting_monitor`, `ae2:pattern_access_terminal`, `ae2:4k_crafting_storage` | 18 / 4 / 0 | — | Crafting Status and installed optional Crafting Tree |
| Commission the Network Service Bench (`7AFA000000002A00`) | Request a Real Autocraft | `storage/item/in`, `storage/item/out`, `storage/fluid/in`, `bus/import`, `bus/export`, `cell/migrate`, `crafting/complete`, `processing/dispatch` | 44 / 8 / 1 | Engineering Processor ×8, Epic roll | Network Service Bench Power capstone |
| Bind and Charge a Wireless Terminal (`7AFA000000002B00`) | Open the Applied Energistics Field Guide | `ae2:wireless_access_point`, `ae2:wireless_terminal` | 14 / 2 / 0 | — | Wireless Terminals and pack range |
| Open a Working Wireless Session (`7AFA000000002C00`) | Bind and Charge a Wireless Terminal | `wireless/open` | 19 / 3 / 0 | Rare roll | Native WirelessTerminalMenuHost |
| Test Boosters and Portable Crafting (`7AFA000000002D00`) | Open a Working Wireless Session | `ae2:wireless_booster`, `ae2:wireless_crafting_terminal`, `ae2:energy_card` | 18 / 4 / 0 | — | Wireless boosters and energy cards |
| Produce Matching Entangled Singularities (`7AFA000000002E00`) | Bind and Charge a Wireless Terminal | `ae2:condenser`, `ae2:singularity`, `ae2:tiny_tnt` | 16 / 3 / 0 | — | Condenser and native entanglement recipes |
| Prepare the Quantum Bridge Pair (`7AFA000000002F00`) | Produce Matching Entangled Singularities | `ae2:quantum_ring`, `ae2:quantum_link`, `ae2:quantum_entangled_singularity`, `ae2:spatial_anchor` | 18 / 4 / 0 | — | Native Quantum Network Bridge |
| Assemble the First Spatial IO Cell (`7AFA000000003000`) | Open the Applied Energistics Field Guide | `ae2:spatial_pylon`, `ae2:spatial_io_port`, `ae2:spatial_storage_cell_2` | 14 / 2 / 0 | Common roll | Spatial IO multiblock guide |
| Swap a Marked Volume (`7AFA000000003100`) | Assemble the First Spatial IO Cell | `spatial/transition` | 19 / 3 / 0 | Sky Stone ×8, Rare roll | Native paid spatial transition |
| Commission Spatial Logistics (`7AFA000000003200`) | Swap a Marked Volume | `spatial/transition`, `ae2:spatial_anchor`, `ae2:spatial_storage_cell_16`, `ae2:dense_energy_cell` | 44 / 8 / 1 | Dense Energy Cell ×1, Epic roll | Spatial Logistics Power capstone |
| Collect Quartz Tools and Network Trim (`7AFA000000003300`) | Open the Applied Energistics Field Guide | `ae2:certus_quartz_wrench`, `ae2:certus_quartz_cutting_knife`, `ae2:quartz_fixture`, `ae2:quartz_glass` | 14 / 2 / 0 | Common roll | Quartz tools, fixture and glass |
| Cover Cable Faces Without Blocking the Route (`7AFA000000003400`) | Collect Quartz Tools and Network Trim | `ae2:cable_anchor`, `ae2:color_applicator`, `ae2:fluix_glass_cable` | 16 / 3 / 0 | — | Facades, color and multipart guide |
| Fit a Sky Stone Tank (`7AFA000000003500`) | Collect Quartz Tools and Network Trim | `ae2:sky_stone_tank`, `ae2:sky_stone_block` | 16 / 3 / 0 | — | Sky Stone Tank guide |
| Try the Powered AE Tools (`7AFA000000003600`) | Collect Quartz Tools and Network Trim | `ae2:entropy_manipulator`, `ae2:charged_staff`, `ae2:matter_cannon` | 16 / 3 / 0 | — | Entropy recipes and charged tools |
| Use a Deep Item Storage disK (`7AFA000000003700`) | Partition a Cell in the Workbench | `addon/ae2things`, `ae2things:disk_housing`, `ae2things:disk_drive_1k` | 25 / 5 / 0 | — | AE2 Things 1.2.1 DISK housing and cells |
| Fit Larger DISK Grades (`7AFA000000003800`) | Use a Deep Item Storage disK | `ae2things:disk_drive_4k`, `ae2things:disk_drive_16k`, `ae2things:disk_drive_64k`, `ae2things:disk_drive_256k` | 24 / 5 / 0 | — | AE2 Things 1.2.1 storage tiers |
| Make a MEGA Accumulation Processor (`7AFA000000003900`) | Scale Item Capacity and Type Mix | `addon/megacells`, `megacells:accumulation_processor_press`, `megacells:accumulation_processor`, `megacells:cell_component_1m` | 25 / 5 / 0 | — | MEGA Cells native press and component recipes |
| Make Larger MEGA Storage Cells (`7AFA000000003A00`) | Make a MEGA Accumulation Processor | `megacells:item_storage_cell_1m`, `megacells:fluid_storage_cell_1m`, `megacells:cell_component_16m` | 24 / 5 / 0 | — | MEGA Cells item, fluid and conditional storage recipes |
| Prototype Single-Item Bulk Storage (`7AFA000000003B00`) | Make a MEGA Accumulation Processor | `megacells:bulk_item_cell`, `megacells:compression_card`, `megacells:decompression_module` | 24 / 5 / 0 | — | MEGA Cells bulk storage and compression |
| Expand Pattern and Crafting Throughput (`7AFA000000003C00`) | Make a MEGA Accumulation Processor | `megacells:mega_pattern_provider`, `megacells:mega_interface`, `megacells:1m_crafting_storage` | 24 / 5 / 0 | — | MEGA Cells providers, power and Crafting Storage |
| Add Wireless Pattern Access (`7AFA000000003D00`) | Test Boosters and Portable Crafting | `addon/ae2wtlib`, `ae2wtlib:wireless_pattern_access_terminal`, `ae2wtlib:wireless_pattern_encoding_terminal` | 23 / 5 / 0 | — | AE2WTLib native wireless terminal recipes |
| Configure a Universal Terminal (`7AFA000000003E00`) | Add Wireless Pattern Access | `ae2wtlib:wireless_universal_terminal`, `ae2wtlib:magnet_card`, `ae2wtlib:quantum_bridge_card` | 22 / 5 / 0 | — | AE2WTLib native combine and upgrade recipes |
| Store a Mekanism Chemical (`7AFA000000003F00`) | Fit Fluid Storage | `addon/appmek`, `appmek:chemical_cell_housing`, `appmek:chemical_storage_cell_1k`, `appmek:portable_chemical_storage_cell_1k` | 21 / 4 / 0 | — | Applied Mekanistics chemical cells |
| Build an ME Chemical Route (`7AFA000000004000`) | Store a Mekanism Chemical | `appmek:chemical_p2p_tunnel`, `appmek:chemical_storage_cell_4k` | 20 / 5 / 0 | — | Applied Mekanistics Chemical P2P |
| Make an Active FE Storage Cell (`7AFA000000004100`) | Buffer a Dedicated Power Line | `addon/appflux`, `appflux:charged_redstone`, `appflux:energy_processor`, `appflux:fe_1k_cell` | 21 / 4 / 0 | — | Applied Flux charger, Inscriber and FE recipes |
| Use a Flux Accessor and Portable Cell (`7AFA000000004200`) | Make an Active FE Storage Cell | `appflux:flux_accessor`, `appflux:part_flux_accessor`, `appflux:fe_1k_portable_cell`, `appflux:induction_card` | 20 / 5 / 0 | — | Applied Flux block and portable cells |
| Store Mana in an ME Cell (`7AFA000000004300`) | Fit Fluid Storage | `addon/appbot`, `appbot:mana_cell_housing`, `appbot:mana_storage_cell_1k`, `appbot:fluix_mana_pool` | 21 / 4 / 0 | — | Applied Botanics and Auram Mana Pool recipe |
| Send Mana Through P2P (`7AFA000000004400`) | Store Mana in an ME Cell | `appbot:mana_p2p_tunnel`, `appbot:portable_mana_storage_cell_1k` | 20 / 5 / 0 | — | Applied Botanics Mana P2P, Spark and Corporea |
| Store Ars Source in ME (`7AFA000000004500`) | Fit Fluid Storage | `addon/arseng`, `arseng:source_storage_cell_1k`, `arseng:me_source_jar`, `arseng:source_cell_housing` | 21 / 4 / 0 | — | Ars Énergistique source cell and apparatus recipes |
| Connect Source and Spell P2P (`7AFA000000004600`) | Store Ars Source in ME | `arseng:source_acceptor`, `arseng:source_p2p_tunnel`, `arseng:spell_p2p_tunnel` | 20 / 5 / 0 | — | Ars Énergistique power and P2P keys |
| Install an EMC Transmutation Module (`7AFA000000004700`) | Keep a Machine Fed with an Interface | `addon/appliede`, `appliede:emc_module`, `appliede:transmutation_terminal` | 23 / 5 / 0 | — | AppliedE native module and terminal guide |
| Route Known EMC Through a Device (`7AFA000000004800`) | Install an EMC Transmutation Module | `appliede:emc_interface`, `appliede:emc_import_bus`, `appliede:emc_export_bus`, `appliede:learning_card` | 22 / 5 / 0 | — | AppliedE native device guide |
| Store Pneumatic Air in ME (`7AFA000000004900`) | Fit Fluid Storage | `addon/appliedpneumatics`, `appliedpneumatics:air_cell_1k`, `appliedpneumatics:portable_air_cell_1k` | 21 / 4 / 0 | — | Applied Pneumatics air storage guide |
| Regulate Pressure and Temperature (`7AFA000000004A00`) | Store Pneumatic Air in ME | `appliedpneumatics:me_pressure_interface_block`, `appliedpneumatics:me_temperature_interface`, `appliedpneumatics:security_card`, `appliedpneumatics:volume_card` | 20 / 5 / 0 | — | Applied Pneumatics pressure and temperature guide |
| Route Air and Heat Through P2P (`7AFA000000004B00`) | Regulate Pressure and Temperature | `appliedpneumatics:air_p2p_tunel`, `appliedpneumatics:heat_p2p_tunel`, `appliedpneumatics:vacuum_card` | 22 / 5 / 0 | — | Installed Applied Pneumatics P2P and upgrade guides |
| Dispatch an Amadron Processing Order (`7AFA000000004C00`) | Store Pneumatic Air in ME | `appliedpneumatics:me_amadron_process_station`, `appliedpneumatics:amadron_wireless_terminal`, `appliedpneumatics:amadron_process_upgrade` | 20 / 5 / 0 | — | Applied Pneumatics Amadron order guide |
| Supply a Schematicannon from ME (`7AFA000000004D00`) | Keep a Machine Fed with an Interface | `addon/schematicenergistics`, `schematicenergistics:cannon_interface`, `schematicenergistics:cannon_interface_terminal` | 23 / 5 / 0 | — | Schematic Energistics 1.3.2 guide and recipe |

The Journal awards 1521 Networking XP, 308 Knowledge, and 2 Power across the chapter.

## Earlier release verification

The reobfuscated AuramCore 1.0.176 release passed 139 build tests. The Forge 47.4.10 dedicated fixtures used the exact pack JARs and AE2 config on Java 17. The base configuration completed 54 quests, and the expanded configuration completed all 77. Fixtures supplied required hardware and used native machine actions for every work receipt. The full run checked that all ten installed integration branches could progress. The base run left those 23 quests unavailable.

- Verified fresh discovery through the Guide and its native Akashic Tome morph, old starter craft statistics and actual network work. Stored books, loose quartz and simulated transactions did not qualify. Real item and water transfers paid the acting player.
- Verified three Charger conversions, four printed circuit and silicon results, all three processors, actual Import and Export destinations and measured IO Port movement.
- Verified a bound, charged wireless session and each acceptance radius. The uncharged terminal was denied. Real CPU jobs consumed ingredients and returned the assembled and external processing results. A redstone-driven native Spatial IO activation moved a marked block and returned it on the next activation.
- Claimed all 22 weighted rolls and both Power capstones manually. Party members claimed Power separately and completed their own Networking enrollment before receiving skill XP. Both Power claims, native receipts, the Inscriber's third rank, and deliberate unassignment persisted across a restart.
- The background client opened the native GuideME book and rendered the Journal at overview and gameplay zoom with 22 registered Tips. The base view kept unavailable add-on branches hidden. The isolated client saved before it hit the preexisting Forge NightConfig unload exception during shutdown. AuramCore also reached world-ready in a separate optional-mod fixture without AE2 or its chapter.
