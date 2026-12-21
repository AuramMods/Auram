# Ender IO progression in Auram

Auram runs **Ender IO 8.2.23-beta** on Minecraft 1.20.1 and Forge 47.4.10.
This is AuramMods’ Forge backport. Its archived 1.20.1 tag contains the
mod's localized guide, compatibility data, and working recipes.
[Installed release](https://github.com/AuramMods/EnderIO/releases/tag/v8.2.23-beta) · [Matching source](https://github.com/AuramMods/EnderIO/tree/e4bca5d6aee034b6a0e027a20d0f02973fc71e75)

## Research before authoring

The installed Patchouli guide contains 67 English entries across getting
started, power, conduits, machines, souls, tools, integrations, and help.
The pack's Akashic Tome recipe includes `enderio:guide` as a genuine
`patchouli:guide_book` variant. The standalone guide is crafted with a
regular book and redstone. JEI reflects loaded recipes after supported pack
changes. Pack scripts also offer some Ender IO alloy results from Evolved
Mekanism. Owning that alloy is valid inventory evidence, and only a finished
Ender IO recipe proves operation of an Ender IO machine.

| System | Installed evidence and implications for the Journal |
| --- | --- |
| Infinity parts | `getting_started/grains_of_infinity` and the fire crafting data start the route. An Overworld fire must survive about 13 seconds. Bedrock has an 80% drop chance for 1–3 grains. Deepslate has a 40% drop chance for one, and a successful roll leaves cobblestone. Grains can also come from another player, so simply having a stack does not establish workshop discovery. A chassis, capacitor or working machine does. |
| First power | `getting_started/first_machines` and `power/stirling` teach direct power first. Put Basic Capacitors in a Stirling Generator and an Alloy Smelter. Set opposing faces to Push and Pull. Feed solid furnace fuel. The initial powered Alloy Smelter batch combines copper and iron for two Conductive Alloy Ingots at 3,200 FE. The Primitive Alloy Smelter appears in the legacy guide and registry. The installed standard recipe set does not give it a survival craft. |
| Machine progression | `getting_started/advanced_parts`, `machines/alloying` and `recipes/alloy_smelting/` establish the material ladder. Conductive, Energetic, Vibrant, Pulsating, Redstone Alloy, Dark Steel, End Steel and Soularium have different branches and recipes. Dark Steel uses powdered coal from milling and obsidian. End Steel adds End Stone. Soularium starts from gold and soul sand or soul soil. |
| SAG Mill | `machines/sag_mill` and the installed `sag_milling` recipes distinguish raw ores from blocks, primary outputs from bonus outputs, and grinding ball power and yield stats. The native job only consumes inputs after the products fit. Grind a first batch of coal and leave all output slots open before using worn or legacy balls. |
| Buffered and renewable power | `power/banks`, `power/photovoltaics` and checked pack config give 500,000 / 2,000,000 / 4,000,000 FE per bank and 4 / 16 / 64 FE/t at clear-sky midday. Face-touching banks combine, even across tiers. A blank face accepts external requests. The actively pushing face is set explicitly. Phantom-bound solar switches to night generation and benefits from Liquid Darkness. |
| Conduits | `conduits/bundles`, `items`, `fluids`, `redstone`, and runtime conduit data establish separate networks in one block. All three mixed tiers are enabled in the pack. Slowest eligible segments can limit the route. Stock FE tiers cap at 8,000 / 48,000 / 192,000 FE/t. Match insertion and extraction colors on item and fluid routes. Those settings are independent of the redstone control channel. Include filters, priority, overflow, round robin, strong signal, and facade access in the practice routes. |
| Wet processing | `machines/vat`, `advanced_fluids` and nine `recipes/fermenting/` entries supply actual reagent pairs and stock output. The VAT runs without FE. Its two solid reagents determine yield. Tanks fill and empty items as well as storing 16 / 32 buckets. Hootch feeds Rocket Fuel and Fire Water. Liquid Sunshine, Liquid Darkness, Cloud Seed and Concentrated Cloud Seed power separate late branches. |
| Automation | `machines/automation`, `crafting`, and `farming` cover capacitor, power, real versus ghost slots, whole batches, and usable outputs. A configured machine can remain idle at full output even after paying FE. Crafter sample begins with sticks. The Impulse Hopper moves every configured lane together. Farming Station is available in a standard world. |
| Precision, paint and enchanting | `machines/slicer` requires a non-wood axe, shears, and the six-slot pattern. Z-Logic is 20,000 FE and uses a Zombie Head. `machines/painting` preserves function and uses the paint tile as the appearance. An Enchanter result costs player XP on collection. Its Mending recipe uses an empty Void Vial and 15 Lapis with the Book and Quill. |
| Souls and XP | `souls/vials`, `binder`, `crystals`, and `xp` describe real capture, deposition, and binding. Common mobs can be captured, and native capture policy still applies. An enderman in a Soul Vial plus a Vibrant Crystal costs 76,800 FE and 1,440 mB of XP Juice for an Ender Crystal. The Binder returns a vial and can require sustained FE beyond one buffer. The XP Obelisk makes the liquid from XP. |
| Spawning and controls | `souls/spawners`, `mob_control` and `inhibitor` distinguish capture and spawn mode, natural spawn filters, and teleport suppression. The Powered Spawner inherits a Broken Spawner's mob. Capture can be tested without spawning a crowd. A Mind Killer placed above the spawner suppresses mob AI. Some experiments and filter effects require a real target and space. |
| Travel and field equipment | `tools/travel`, `flight`, `utility`, `vapor`, and `arms` cover matching Travel Anchors, staff charge/blink, the chest-slot Hang Glider, magnets, steel gear and printed coordinates. Keep a tank of the flight fuel. Its chain is Nutrient Distillation → Dew of the Void → Vapor of Levity. The final step needs Prescient powder from a Shulker-bound crystal. |
| Scope for optional packs | Pack server properties initially enable `vanilla`, so Enderface and Niard are annotated opt-in experiments. They do not gate the ordinary chapter. AE2, Mekanism, Refined Storage, CC:Tweaked, LaserIO and Jade integrations have their own guide pages. Integrations can have separate exercise suggestions without requiring their recipes for the base Ender IO capstone. |

The native `MachineBlock` records whoever placed a modern
`MachineBlockEntity`. Some machines persist that identity for native stage
rules. The crafting task keeps paid progress while outputs are blocked,
and completes only after outputs are placed and all inputs consumed.
Automation credit can safely follow the real placing player's machine
without crediting a nearby bystander. Existing jobs without ownership,
and already-finished transactions without a stored history, cannot be
assigned to someone retroactively. Native Soul Vial success, verified
travel and successful fuel consumption provide independent player signals.
The native adventure advancements cover a capacitor bank and two richer
bank milestones. The full pack also has a custom Ender IO recipe bridge
for selected compatibility alloys.
[MachineBlock source](https://github.com/AuramMods/EnderIO/blob/e4bca5d6aee034b6a0e027a20d0f02973fc71e75/enderio/src/main/java/com/enderio/enderio/foundation/block/MachineBlock.java) · [Crafting task source](https://github.com/AuramMods/EnderIO/blob/e4bca5d6aee034b6a0e027a20d0f02973fc71e75/enderio/src/main/java/com/enderio/enderio/foundation/task/CraftingMachineTask.java)

## Progression map

```mermaid
flowchart LR
    Manual["Guide or Ender IO starter hardware"] --> Intake["Enderneering intake"]
    Intake --> Fire["Infinity grains, bimetal gears, Void Chassis"]
    Fire --> Power["Stirling and capacitors"]
    Power --> Alloy["Direct power and conductive alloy"]
    Alloy --> Milling["SAG Mill, powders and Dark Steel"]
    Alloy --> Buses["Energy, item, fluid and redstone buses"]
    Alloy --> Storage["Solar and multiblock energy banks"]
    Buses --> Automation["Filters, priority, batch automation and facade work"]
    Storage --> Tools["Charging, anchors and field equipment"]
    Milling --> Slicing["Slicing, precision components and wireless charging"]
    Milling --> Wet["VAT, tanks and weather fluids"]
    Alloy --> Souls["Vials, XP Juice and Soul Binder"]
    Souls --> Spawners["Powered Spawner and mob controls"]
    Souls --> Flight["Shulker binding and Staff of Levity"]
    Wet --> Flight
    Wet --> Engine["Matching fuel and Soul Engine"]
    Souls --> Engine
    Buses --> Commission["Workshop commissioning"]
    Slicing --> Commission
    Engine --> Commission
    Spawners --> Commission
```

The skill line is **Enderneering** (`auram:enderneering`). Its icon is a
Conduit Probe and its color is signal green (`#69B867`). The Journal uses
bench checklists, connector colors, and machine readouts as its vocabulary.


## Discovery and personal credit

A player can hold or open the exact `enderio:guide` in either hand,
including a transformed Akashic Tome with that entry. Crafting or acquiring
a Void Chassis, Basic Capacitor, starter machine, known Ender IO Conduit, or
Conduit Probe is another route. Placing or interacting with a starter machine
can also open the Journal. Reconnect checks starter hardware and the native
bank advancements. The persisted discovery and Adapt assignment receipt
respect deliberate skill withdrawal. The Journal shares completion progress
with FTB team members. Each player needs their own assigned Enderneering line
for personal XP and Knowledge claims.

Native Ender IO machine ownership supplies the recipient for a completed
job, fuel ignition, or accepted conduit delivery. A hired or automated
workcell can process stock while the owner is offline. Those jobs accrue
no personal XP. Older unowned machines can be placed anew to adopt the
current native owner. A full output, a simulated transfer, a denied travel
target or an ineligible Soul Vial target earns no credit.

## Gameplay XP

| Activity | Personal evidence | Raw XP policy |
| --- | --- | --- |
| Workshop discovery | First guide or starter hardware route after Adapt profile enrollment | 18 once |
| Fabrication | The player's finished multi-input Ender IO craft | 6 per distinct item, then 3 up to 48 XP in five minutes |
| Layout and storage | Player places a mod block or earns a native bank advancement | 5 per placed block type, 12 per native bank advancement |
| Fuel and routing | Owned Stirling consumes fuel or owned endpoint participates in actual Ender IO conduit FE delivery | 16 first burn, 4 per burn up to 40 XP per five minutes, 22 first accepted route |
| Processing | Native task placed its outputs and consumed its inputs | First job bonus of 14–26 XP depending on machine, first named native recipe worth 5 XP, subsequent jobs 8–20 XP up to 120 per machine type per five minutes |
| Soul Vials | Player's accepted native capture | 18 first capture, 7 per species |
| Travel and flight | Accepted Ender IO teleport, native glider deployment or paid levity tick | 18 first teleport then 3 up to 36 XP per five minutes, 18 first glide, 26 first powered lift |

## Ranked adaptations

Earn each unlock yourself. Each power takes one Power slot. Ranks cost 3, 3 and 4 Knowledge before discounts. To tap, sneak and left-click once.
 Existing saves keep the same IDs. Prior unlocks can carry over through the save upgrade. A party quest alone does not unlock a power.

#### Black Start (`auram:enderneering/furnace_draft`)

Burn fuel in a Stirling Generator. Tap your generator with redstone. Add a redstone torch in your other hand to keep a reserve. Tap again to cancel. Send up to 2,000 FE to a dead branch.

At II, save 2,000 FE for the next outage. At III, restart another branch each second as charge returns.

Uses stored charge. Stay within 64 blocks.

#### Alloy Lock (`auram:enderneering/crucible_control`)

Smelt an alloy. Tap your smelter with the finished alloy. Hold a Conduit Probe in your other hand to return strays or a hopper to toggle sorting. Spot the metal that spoils your mix.

At II, send stray inputs back to the chest that supplied them. At III, route mixed deliveries by marking each smelter with its alloy.

Only recent deliveries can go back. Keep the source connected.

#### Conduit Lens (`auram:enderneering/balanced_rotor`)

Mill ore in a SAG Mill. Tap your mill with a Conduit Probe to light the route to storage. Hold an output sample offhand to trace that output instead.

At II, find the first blocked filter, color or full chest. At III, tap with a Yeta Wrench offhand to fix the first nonempty output's route through the facade.

Repairs return blocking filters or turn off insertion into a full chest.

#### Field Distillery (`auram:enderneering/culture_clock`)

Ferment a batch in a VAT. Tap your VAT or a fuel inlet with a fluid container. Hold a hopper in your other hand to leave a reserve. Fill a portable can with the VAT’s output.

At II, pour fuel into a stalled engine or generator. At III, keep the can ready until the tank runs dry.

Stay within 64 blocks. Pick up the can to cancel. An unused reserve returns after four minutes. If you leave or disable it, collect the dropped can.

#### Long Shot (`auram:enderneering/soul_impedance`)

Finish a Soul Binder recipe. Use the vial in the air with a bow in your other hand. Throw a Soul Vial to catch a wild creature.

At II, recall the vial to your hand after a catch. At III, throw a filled vial to release the creature where it lands.

Range: 24 blocks. Misses drop the vial.

#### Obelisk Front (`auram:enderneering/storm_timing`)

Change the weather with an Obelisk. Tap your Obelisk with a firework. Tap again to cancel. Limit the next Overworld weather change to your base.

At II, first tap a spot with a clock and a firework offhand to center rain or clear sky there. At III, mark with a feather instead of a clock to steer wind toward that spot.

Uses the usual rocket and fluid. Lasts five minutes. Stay within 64 blocks until launch.

## Tips

The installed Ender IO release has 42 Tips resources. Auram adds 18
[workshop field notes](../../minecraft/kubejs/assets/auram/tips/enderio)
on Journal entry, owned machine proofs, live FE, binding, and the levity
fuel chain.

## Tiered workshop stock

The 70 quests grant 923 Enderneering XP, 207 Enderneering Knowledge, and
one permanent Adapt Power as separate manual claims. The Commission the
Ender Workshop capstone also awards eight Vibrant Alloy and eight End
Steel. Each table gives one weighted draw.

| Tier and first drawer | Stock, count and relative weight | Why it is available here |
| --- | --- | --- |
| Common · Two Metals, One Bench | Grains of Infinity ×6 (6), Conductive Alloy ×4 (5), Silicon ×4 (4), Infinity Bimetal Gear ×2 (3) | Consumables and parts from the first powered workshop. The draw requires the player to actually finish the conductive batch. |
| Rare · Parts for an Antenna | Ender Resonator ×1 (2), Soularium ×5 (6), Vibrant Alloy ×4 (5), Z-Logic Controller ×2 (3) | Each input or product was used before the first successful Resonator job. The roll can help build more chargers. |
| Epic · Commission the Ender Workshop | Vibrant Capacitor Bank ×1 (2), Ender Resonator ×2 (4), Octadic Capacitor ×2 (3), Vapor of Levity Bucket ×2 (5) | The capstone verifies advanced storage, precision slicing, powered automation, and paid levitation. These are replacement parts and fuel. |

The tables live under `minecraft/config/ftbquests/quests/reward_tables/`.
Their IDs are `7AAB00000000F001`, `7AAB00000000F002`, and `7AAB00000000F003`.
Conduit items share `enderio:conduit` and store their actual tier and type
in `enderio:data` under `enderio:conduit`. The Journal uses matching tags
for the icons and inventory checks.

## Earlier release: rendered Journal

The background client ran the installed Ender IO JAR with Forge 47.4.10,
muted audio, and the narrator prompt disabled. A fresh character used the
actual Ender IO Guide in a transformed Akashic Tome. The Journal showed
its welcome and left the late commissioning quest hidden. The renderer
loaded all 42 built-in Ender IO tips, all 12 new field notes, and 81 tips
from other sources. Forge logged a config exception during the isolated
integrated-server shutdown after saving.

The first full-map review found the solar node close to the slicing branch.
Solar was moved, and the commissioning links were exposed so the capstone
stands out. AuramCore retains the authored layout for this chapter so its
workshop regions fit together in the full overview.

- [Welcome and first work order](enderio/welcome.jpg)
- [Full workshop and commissioning overview](enderio/overview.jpg)
- [Starter workbench at playing zoom](enderio/workbench.jpg)
- [Wiring checklist, machine task, and Enderneering rewards](enderio/detail.jpg)

## Earlier release: dedicated server verification

The release passed 127 AuramCore tests. An isolated Forge 47.4.10 server
exercised fresh and returning discovery, all three ranks of six adaptations,
blocked and completed machine jobs, soul capture, real conduit energy
delivery, and charged travel and flight. The Journal accepted the tagged
Energy Conduit and rejected the Item Conduit for the same task. With the
preceding quests staged, the four real commissioning receipts completed
the capstone. The fixture also verified personal reward claims in an FTB
team, duplicate-claim rejection, unassignment, and persistence across a
restart.

## Quest and reward ledger

| Quest | Journal prerequisites | Evidence | XP / Knowledge / Power | Other rewards | Ender IO Guide entry |
| --- | --- | --- | --- | --- | --- |
| Open the Workshop (`7AAB000000000100`) |  | `discovery` | 0 / 0 / 0 | — | `getting_started/guidebook` |
| Wait for the Grains (`7AAB000000000200`) | Open the Workshop | `item:grains_of_infinity` | 7 / 1 / 0 | minecraft:flint ×2 | `getting_started/grains_of_infinity` |
| Chassis and Capacitors (`7AAB000000000300`) | Wait for the Grains | `item:iron_gear`, `item:void_chassis`, `item:basic_capacitor` | 8 / 2 / 0 | Grains of Infinity ×4 | `getting_started/machine_parts` |
| Bring the Generator Up (`7AAB000000000400`) | Chassis and Capacitors | `item:stirling_generator`, `generation` | 10 / 3 / 0 | minecraft:charcoal ×8 | `power/stirling` |
| Two Metals, One Bench (`7AAB000000000500`) | Chassis and Capacitors, Bring the Generator Up | `item:alloy_smelter`, `recipe/alloy_smelting/conductive_alloy_ingot` | 13 / 3 / 0 | Common roll | `getting_started/first_machines` |
| Binder by the Batch (`7AAB000000000600`) | Two Metals, One Bench | `item:conduit_binder` | 7 / 1 / 0 | Conduit Binder ×6 | `getting_started/conductive_alloy` |
| Current Through the Wall (`7AAB000000000700`) | Binder by the Batch | `item:energy_conduit`, `routed_energy` | 14 / 4 / 0 | Conduit Binder ×8 | `getting_started/first_energy_line` |
| A Brighter Alloy (`7AAB000000000800`) | Two Metals, One Bench | `item:energetic_alloy_ingot` | 9 / 2 / 0 | Conductive Alloy Ingot ×4 | `machines/alloying` |
| Green on the Gauge (`7AAB000000000900`) | A Brighter Alloy | `item:vibrant_alloy_ingot`, `item:vibrant_crystal` | 12 / 2 / 0 | Vibrant Alloy Nugget ×6 | `machines/alloying` |
| The Red and the Pulsating (`7AAB000000000A00`) | Two Metals, One Bench | `item:pulsating_alloy_ingot`, `item:redstone_alloy_ingot` | 10 / 2 / 0 | minecraft:redstone ×8 | `machines/alloying` |
| Read All Four Trays (`7AAB000000000B00`) | Two Metals, One Bench | `item:sag_mill`, `operation/sag_mill`, `item:powdered_coal` | 12 / 3 / 0 | minecraft:coal ×5 | `machines/sag_mill` |
| Tune the Grinding Media (`7AAB000000000C00`) | Read All Four Trays | `item:conductive_alloy_grinding_ball`, `item:dark_steel_grinding_ball` | 11 / 2 / 0 | minecraft:flint ×8 | `machines/sag_mill` |
| The Dark Steel Bench (`7AAB000000000D00`) | Read All Four Trays | `item:dark_steel_ingot`, `item:dark_bimetal_gear` | 13 / 3 / 0 | Powdered Coal ×5 | `machines/alloying` |
| Gold That Holds a Soul (`7AAB000000000E00`) | The Dark Steel Bench | `item:soularium_ingot` | 9 / 2 / 0 | minecraft:soul_sand ×5 | `machines/alloying` |
| Plate from the End (`7AAB000000000F00`) | The Dark Steel Bench | `item:end_steel_ingot` | 12 / 3 / 0 | minecraft:end_stone ×6 | `machines/alloying` |
| The Ender on the Job (`7AAB000000001000`) | The Dark Steel Bench | `item:dark_steel_sword` | 10 / 2 / 0 | — | `tools/arms` |
| Workshop Architecture (`7AAB000000001100`) | The Dark Steel Bench | `item:dark_steel_ladder`, `item:dark_steel_trapdoor`, `item:reinforced_obsidian_block` | 10 / 2 / 0 | Dark Steel Nugget ×9 | `tools/construction` |
| Stock the Slicer (`7AAB000000001200`) | Gold That Holds a Soul | `item:slice_and_splice` | 12 / 2 / 0 | minecraft:shears ×1 | `machines/slicer` |
| The Controller Comes Off the Line (`7AAB000000001300`) | Stock the Slicer | `recipe/slicing/z_logic_controller` | 17 / 4 / 0 | Silicon ×4 | `machines/slicer` |
| Parts for an Antenna (`7AAB000000001400`) | The Controller Comes Off the Line, Green on the Gauge | `recipe/slicing/ender_resonator` | 17 / 4 / 0 | Soularium Nugget ×9, Rare roll | `machines/slicer` |
| Charge Beyond the Bench (`7AAB000000001500`) | Parts for an Antenna, A Full Test Charge | `item:wireless_charger`, `item:wireless_charger_antenna`, `item:wireless_charger_antenna_advanced` | 18 / 3 / 0 | — | `power/chargers` |
| Capacitor Step Test (`7AAB000000001600`) | Green on the Gauge | `item:double_layer_capacitor`, `item:octadic_capacitor` | 14 / 3 / 0 | Vibrant Alloy Nugget ×6 | `power/capacitors` |
| A Place for Surplus (`7AAB000000001700`) | A Brighter Alloy | `item:basic_capacitor_bank` | 11 / 2 / 0 | Conductive Alloy Ingot ×3 | `power/banks` |
| Build a Real Buffer (`7AAB000000001800`) | A Place for Surplus, Capacitor Step Test | `item:advanced_capacitor_bank`, `item:vibrant_capacitor_bank` | 18 / 4 / 0 | minecraft:redstone ×12 | `power/banks` |
| Clock the Daylight (`7AAB000000001900`) | A Place for Surplus | `item:energetic_photovoltaic_module`, `item:pulsating_photovoltaic_module` | 12 / 3 / 0 | Photovoltaic Composite ×3 | `power/photovoltaics` |
| A Full Test Charge (`7AAB000000001A00`) | Capacitor Step Test | `item:wired_charger`, `item:electromagnet` | 12 / 3 / 0 | — | `power/chargers` |
| Send a Boxful (`7AAB000000001B00`) | Current Through the Wall | `item:item_conduit` | 9 / 2 / 0 | Conduit Binder ×6 | `conduits/items` |
| Prime the Wet Line (`7AAB000000001C00`) | Current Through the Wall | `item:fluid_tank`, `item:fluid_conduit` | 10 / 2 / 0 | Conduit Binder ×6 | `conduits/fluids` |
| A Lever at the Far End (`7AAB000000001D00`) | Current Through the Wall, The Red and the Pulsating | `item:redstone_conduit` | 10 / 2 / 0 | minecraft:redstone ×6 | `conduits/redstone` |
| Primary and Overflow (`7AAB000000001E00`) | Send a Boxful | `item:basic_item_filter`, `item:limited_item_filter` | 13 / 3 / 0 | — | `conduits/routing` |
| Catch the Exact Item (`7AAB000000001F00`) | Primary and Overflow | `item:advanced_item_filter`, `item:big_advanced_item_filter` | 10 / 2 / 0 | Basic Item Filter ×1 | `conduits/item_filters` |
| Mix Tiers on Purpose (`7AAB000000002000`) | Prime the Wet Line, Green on the Gauge | `item:pressurized_fluid_conduit`, `item:ender_fluid_conduit`, `item:basic_fluid_filter` | 12 / 3 / 0 | — | `conduits/fluids` |
| Find the Bottleneck (`7AAB000000002100`) | Current Through the Wall, Green on the Gauge | `item:enhanced_energy_conduit`, `item:ender_energy_conduit` | 13 / 3 / 0 | Conduit Binder ×8 | `power/energy_transfer` |
| Clear the Backlog (`7AAB000000002200`) | Catch the Exact Item, Green on the Gauge | `item:energetic_item_conduit`, `item:vibrant_item_conduit` | 12 / 3 / 0 | — | `conduits/items` |
| Two Conditions, One Lamp (`7AAB000000002300`) | A Lever at the Far End | `item:redstone_not_filter`, `item:redstone_and_filter`, `item:redstone_sensor_filter` | 14 / 3 / 0 | Redstone Filter Base ×2 | `conduits/redstone_filters` |
| Count the Pulses (`7AAB000000002400`) | Two Conditions, One Lamp | `item:redstone_counting_filter`, `item:redstone_timer_filter` | 11 / 2 / 0 | — | `conduits/redstone_filters` |
| Copy the Endpoint (`7AAB000000002500`) | Send a Boxful | `item:yeta_wrench`, `item:conduit_probe` | 11 / 2 / 0 | Conduit Binder ×5 | `conduits/tools` |
| Paint at the Bench (`7AAB000000002600`) | Copy the Endpoint, The Dark Steel Bench | `item:painting_machine`, `operation/painting_machine`, `item:conduit_facade` | 15 / 4 / 0 | Conduit Facade ×4 | `conduits/facades` |
| Make Every Lane Count (`7AAB000000002700`) | Primary and Overflow, The Controller Comes Off the Line | `item:crafter`, `item:impulse_hopper` | 14 / 3 / 0 | — | `machines/crafting` |
| Catch What Hits the Floor (`7AAB000000002800`) | Make Every Lane Count, Prime the Wet Line | `item:vacuum_chest`, `item:xp_vacuum`, `item:drain` | 13 / 3 / 0 | — | `machines/collection` |
| Put the Field on the Schedule (`7AAB000000002900`) | Make Every Lane Count, The Dark Steel Bench | `item:farming_station` | 15 / 3 / 0 | minecraft:wheat_seeds ×8 | `machines/farming` |
| One Bucket, Two Jobs (`7AAB000000002A00`) | Prime the Wet Line, A Bench That Runs Without FE | `item:pressurized_fluid_tank`, `item:nutritious_stick` | 11 / 2 / 0 | — | `machines/tanks` |
| A Bench That Runs Without FE (`7AAB000000002B00`) | The Dark Steel Bench, The Red and the Pulsating | `item:vat`, `operation/vat` | 14 / 3 / 0 | minecraft:glowstone_dust ×6 | `machines/vat` |
| Brew Fuel in Batches (`7AAB000000002C00`) | A Bench That Runs Without FE | `recipe/fermenting/fluid_hootch_still`, `recipe/fermenting/fluid_rocket_fuel_still`, `recipe/fermenting/fluid_fire_water_still` | 15 / 4 / 0 | minecraft:redstone ×8 | `machines/advanced_fluids` |
| Save a Bucket of Sky (`7AAB000000002D00`) | A Bench That Runs Without FE | `recipe/fermenting/fluid_cloud_seed_still`, `recipe/fermenting/fluid_cloud_seed_concentrated_still` | 14 / 4 / 0 | minecraft:snowball ×8 | `machines/advanced_fluids` |
| Set the Workshop Forecast (`7AAB000000002E00`) | Save a Bucket of Sky, An Enderman on the Meter | `item:weather_obelisk`, `operation/weather_obelisk` | 19 / 4 / 0 | minecraft:firework_rocket ×3 | `machines/world_controls` |
| An Eye on the Workcell (`7AAB000000002F00`) | Set the Workshop Forecast, A Lever at the Far End | `item:block_detector` | 10 / 2 / 0 | — | `machines/world_controls` |
| Bring a Living Sample (`7AAB000000003000`) | The Dark Steel Bench | `item:soul_vial`, `capture` | 12 / 3 / 0 | minecraft:glass ×6 | `souls/vials` |
| Put Experience in a Tank (`7AAB000000003100`) | Bring a Living Sample | `item:xp_obelisk`, `item:void_vial`, `item:experience_rod` | 10 / 3 / 0 | — | `souls/xp` |
| Make a Binding and Get Your Vial Back (`7AAB000000003200`) | Bring a Living Sample, Put Experience in a Tank, Gold That Holds a Soul | `item:soul_binder`, `operation/soul_binder` | 17 / 4 / 0 | Soularium Nugget ×9 | `souls/binder` |
| An Enderman on the Meter (`7AAB000000003300`) | Make a Binding and Get Your Vial Back, Green on the Gauge | `recipe/soulbinding/ender_crystal`, `item:ender_crystal` | 17 / 4 / 0 | Pulsating Alloy Nugget ×8 | `souls/crystals` |
| Write the Collision Rule (`7AAB000000003400`) | Make a Binding and Get Your Vial Back | `item:animal_token`, `item:monster_token`, `item:player_token` | 13 / 3 / 0 | — | `souls/soul_filters` |
| A See-Through Rule (`7AAB000000003500`) | Write the Collision Rule | `item:fused_quartz`, `item:fused_quartz_e`, `item:fused_quartz_d` | 13 / 3 / 0 | Fused Quartz ×3 | `tools/glass` |
| Your Own Spawner Cycle (`7AAB000000003600`) | Make a Binding and Get Your Vial Back, The Controller Comes Off the Line | `item:broken_spawner`, `item:powered_spawner`, `item:mind_killer` | 19 / 4 / 0 | minecraft:iron_bars ×8 | `souls/spawners` |
| Direct the Local Traffic (`7AAB000000003700`) | Write the Collision Rule, Your Own Spawner Cycle | `item:attractor_obelisk`, `item:aversion_obelisk`, `item:basic_soul_filter` | 15 / 4 / 0 | — | `souls/mob_control` |
| Leave a Safe Arrival (`7AAB000000003800`) | Direct the Local Traffic, An Enderman on the Meter | `item:relocator_obelisk`, `item:inhibitor_obelisk` | 15 / 4 / 0 | — | `souls/inhibitor` |
| Build for One Fuel (`7AAB000000003900`) | Make a Binding and Get Your Vial Back, Brew Fuel in Batches | `recipe/soulbinding/soul_engine`, `item:soul_engine` | 18 / 4 / 0 | Soularium Ingot ×3 | `souls/engine` |
| Put Night on the Grid (`7AAB000000003A00`) | Clock the Daylight, An Enderman on the Meter, A Bench That Runs Without FE | `recipe/soulbinding/vibrant_photovoltaic_module`, `recipe/fermenting/fluid_liquid_darkness_still` | 17 / 4 / 0 | — | `power/photovoltaics` |
| Price a Mending Book (`7AAB000000003B00`) | Put Experience in a Tank, An Enderman on the Meter | `item:enchanter` | 11 / 3 / 0 | minecraft:lapis_lazuli ×6 | `machines/enchanter` |
| Point One Anchor at Another (`7AAB000000003C00`) | A Full Test Charge | `item:travel_anchor`, `travel` | 16 / 4 / 0 | — | `tools/travel` |
| Travel After a Full Charge (`7AAB000000003D00`) | Point One Anchor at Another | `item:staff_of_travelling` | 14 / 3 / 0 | — | `tools/travel` |
| Print the Job Location (`7AAB000000003E00`) | A Full Test Charge | `item:coordinate_selector`, `item:location_printout` | 10 / 2 / 0 | minecraft:paper ×8 | `tools/utility` |
| A Low First Flight (`7AAB000000003F00`) | Travel After a Full Charge | `item:glider`, `glide` | 13 / 3 / 0 | — | `tools/flight` |
| A Shulker’s Signature (`7AAB000000004000`) | An Enderman on the Meter | `recipe/soulbinding/prescient_crystal`, `item:prescient_crystal` | 19 / 4 / 0 | Silicon ×5 | `souls/crystals` |
| Distill the Flight Line (`7AAB000000004100`) | A Shulker’s Signature, A Bench That Runs Without FE | `recipe/fermenting/fluid_nutrient_distillation_still`, `recipe/fermenting/fluid_dew_of_the_void_still`, `recipe/fermenting/fluid_vapor_of_levity_still` | 23 / 5 / 0 | Grains of Piezallity ×4 | `tools/vapor` |
| Burn No Fuel on the Ground (`7AAB000000004200`) | Distill the Flight Line, A Low First Flight | `item:staff_of_levity`, `levity` | 24 / 5 / 0 | Vapor of Levity Bucket ×1 | `tools/flight` |
| Light a Cold Flame (`7AAB000000004300`) | Distill the Flight Line | `item:cold_fire_igniter` | 15 / 3 / 0 | — | `tools/utility` |
| Keep the Workshop Quiet (`7AAB000000004400`) | Paint at the Bench, A Lever at the Far End | `item:silent_light_weighted_pressure_plate` | 10 / 2 / 0 | — | `tools/construction` |
| Emergency Rations (`7AAB000000004500`) | Travel After a Full Charge, Read All Four Trays | `item:enderios` | 9 / 2 / 0 | — | `tools/goods` |
| Commission the Ender Workshop (`7AAB000000004600`) | Make Every Lane Count, Current Through the Wall, Parts for an Antenna, Build a Real Buffer, Build for One Fuel, Your Own Spawner Cycle, Burn No Fuel on the Ground | `routed_energy`, `recipe/slicing/ender_resonator`, `recipe/soulbinding/soul_engine`, `levity` | 30 / 7 / 1 | Vibrant Alloy Ingot ×8, End Steel Ingot ×8, Epic roll | `help/jobs` |
