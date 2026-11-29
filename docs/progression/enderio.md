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
