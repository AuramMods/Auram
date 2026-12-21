# Create progression in Auram

## Installed version and references

Auram ships Create 6.0.8 on Minecraft 1.20.1 and Forge 47.4.10.
The installed `create-1.20.1-6.0.8.jar` has SHA-256
`6fbb910c367dbce8e4fc7e5bf64b6edd4de980906ed00af8e47e4af843c0d9b0`.
Its SHA-512 matches the publisher's copy. The manifest's Git hash,
`1a1a9a2819b4f89f78caec41b55ed8cb222fa24b`, matches the official
Minecraft 1.20.1 tag. Jar-in-jar provides Registrate MC1.20-1.3.3,
Ponder 1.0.91, and Flywheel 1.0.5.
[Publisher artifact](https://modrinth.com/mod/create/version/8amzvn9x)
· [Tagged Forge release](https://github.com/Creators-of-Create/Create/releases/tag/mc1.20.1-6.0.8)

The in-game manual is Ponder, the animated guide opened from supported
items. The installed English resources contain 167 scene titles and
1,052 Ponder strings, supported by the block layouts and scenes under
`assets/create/ponder`. There is no Create guidebook in the jar or
Create entry in Auram's Akashic Tome. Create has its own advancement
tree, item tooltips and JEI recipes. It ships no Tips resources.
[Create Ponder registration and scenes](https://github.com/Creators-of-Create/Create/tree/1a1a9a2819b4f89f78caec41b55ed8cb222fa24b/src/main/java/com/simibubi/create/infrastructure/ponder)

Auram includes Create-connected add-ons for decorations, structures,
energy, ore excavation, enchanting, spawning, cannon contraptions,
and storage terminals. This chapter's progression target is base
Create. The standard factory can supply those add-ons through native
Create or Forge interfaces. All critical routes and payouts use the
base Create registry, which keeps the guide usable with those add-ons
absent. Auram's tracked `create-common.toml` enables world generation.
The pack does not ship a tracked `defaultconfigs/create-server.toml`.
Numbers below describe the installed code defaults, which a world
operator can change in its own server configuration.

## Research before authoring

### Materials, rotation and power

- Find Andesite and either Iron or Zinc Nuggets for the crafting-table
  Andesite Alloy recipe. The unheated Basin version has its own
  quantities and takes rotary power. Use Alloy on stripped logs for
  Andesite Casing, or Copper and Brass on stripped logs for their
  casing families. Brass uses Copper and Zinc in a heated basin, then a
  Press makes Brass Sheets. A deployed wrench reorients the machine
  without forcing a rebuild.
- A Hand Crank provides early intermittent motion. One current against
  a small Water Wheel produces 8 RPM and has 256 SU of stress capacity
  at default values. A Large Water Wheel turns at 4 RPM and supplies
  512 SU. Additional water faces do not add capacity. Adjacent
  same-sized gears reverse rotation and the large-to-small ratio
  doubles RPM. Another ratio stage or a Rotation Speed Controller’s
  large gear can drive a Mixer at a practical 32 RPM. Its native
  minimum is the configurable medium tier, 30 RPM at default.
  Create multiplies base impact by speed, so raising RPM increases
  stress. Use Goggles and a Stressometer to distinguish no rotation
  from a stalled network and a Speedometer to see shaft RPM.
- Windmill Bearing structures require eight sail-like blocks by
  default and add a speed step every eight. Sails attach directly,
  while other structural pieces need eligible attachment. Use the
  bearing to start or disassemble. A steam setup requires four
  fluid-tank blocks per level, a valid heat input, and a sustained
  average of 10 mB/t water per active level. Add a Steam Engine and
  attach a Shaft at its output. Boilers are limited by water, heat
  and size, and each fully supported level can power one engine.
  A basic passive boiler can run without a fueled Blaze Burner when
  its heat, water and size qualify.
- Clutches interrupt a drive. Gearshifts reverse it. The Sequenced
  Gearshift executes programmed rotations, waits or timed
  instructions. Chain Drives relay rotary motion through adjacent
  blocks. A powered Chain Conveyor moves linked parcels and can be
  ridden with a Wrench. These systems have separate uses.
- Sources include Ponder `hand_crank`, `water_wheel`,
  `large_water_wheel`, `windmill_source`, `windmill_structure`,
  `cogwheel`, `large_cogwheel`, `stressometer`, `speedometer`,
  `steam_engine` and `sequenced_gearshift`, `CKinetics`,
  `KineticNetwork`, `WaterWheelBlockEntity`, `BoilerData`,
  and their installed recipes.

### Production, fluids and item control

- Press a loose item, a Depot item, or a transported belt stack for
  sheets. A Basin and Press compact valid recipes. A Basin and Mixer
  run mixing or supported shapeless recipes, with a filter useful
  for disambiguation. Native recipe heat requirements determine
  when to capture and feed a Blaze Burner. Keep collection outputs
  clear so native processing can commit the result.
- The Millstone performs rotary milling. The opposing Crushing
  Wheels have their own crushing recipes and an intake between the
  pair. The Mechanical Saw can cut recipes with a filter, or fell
  trees on a correctly oriented rig. An Encased Fan through water
  washes, through lava bulk blasts, through fire smokes, and its
  other supported catalyst handles haunting. Rotation changes its
  airflow reach. Actual stack processing is paced by the native
  processing timer. Check JEI before feeding valuable material.
- Use a Belt to move items, Andesite Funnels for straightforward
  lanes and Brass Funnels for configured stacks and filters.
  Brass Tunnels distribute on belts, Chutes move items vertically,
  a Depot presents stacks for processing, and a Mechanical Arm
  follows marked input and output points. Item Vaults combine
  compatible adjacent blocks and still require an extraction or
  insertion interface. Threshold Switches, Redstone Links, and
  Display Links can report, signal or act on setup state.
- Pumps drive connected fluid paths. Make the destination's accepted
  fill observable, since direction, flow propagation, air and
  incompatible fluids look different. Item Drains collect fluids
  from supported items. Spouts need a pipe supply, and can fill
  supported items over a belt or Depot. Portable Fluid Interfaces
  engage across one or two empty blocks, exposing a moving tank
  until exchange stops. The Hose Pulley can fill or drain a suitable
  reservoir according to its configured infinite-body behavior.
- A Gold Sheet becomes a transitional Precision Mechanism. Apply a
  Cogwheel, Large Cogwheel and Iron Nugget in that order five times.
  The installed recipe has a 120/150 success weight, or 80% per
  finished loop sequence, and produces one of the listed scrap items
  otherwise. Actual Precision Mechanism output earns credit.
  Mechanical Crafters form a directed grid with an output arrow.
  Train Track uses a sleeper, two deploys of Iron or Zinc Nuggets,
  then a Press in a single guaranteed sequence. Machinery that
  accepts late recipes still consumes the underlying inputs.
- Sources include Ponder `mechanical_press`, `mechanical_mixer`,
  `fan_processing`, `crushing_wheels`, `mechanical_saw_processing`,
  `mechanical_arm`, `mechanical_pump_flow`, `spout_filling`, `item_drain`,
  `portable_fluid_interface`, `mechanical_crafter`,
  `deployer_processing`, and the installed mixing, pressing, washing,
  deploying, assembly, milling and filling recipes.

### Contraptions, construction and equipment

- Glue areas connect adjacent blocks. Chassis connect only eligible
  faces and their displayed range. A Windmill, Mechanical Bearing,
  Mechanical Piston, Rope Pulley, Cart Assembler, Gantry and Elevator
  all have distinct assembly and anchoring rules. Start with a small
  machine and return it to blocks near the assembly point for safe
  adjustment. The native structure rules and limits still apply.
- A moving Harvester actually cuts and replants mature crops. Moving
  Drills break blocks, and Rollers can clear, pave or fill depending
  on configuration and carried stock. A crossed pair of opposed
  portable storage interfaces bridges item storage while docked.
  A chest or barrel on the moving side must hold the harvested
  output. Confirm receiving storage changes while docked.
- A Schematic and Quill saves a selected region. A Schematic Table
  writes the local saved file to an Empty Schematic. Place the
  blueprint, supply its materials beside the Schematicannon, and
  load Gunpowder. The checklist and missing-items view reveal why
  building pauses. Maintain the protective replacement options while
  testing. The native delay is 10 ticks per shot and a Gunpowder
  supplies 400 shots under the installed defaults. A preview or
  skipped block does not prove construction.
- A Copper Backtank charges when supplied with rotation. Diving
  Gear and supported tools spend stored air through the native helper.
  NBT stores floating-point air units. Wrenches, Goggles, Toolboxes,
  Clipboard, Extendo Grip and Cardboard Armor each have their own
  practical use and native conditions. Cardboard equipment is
  crafted and used independently from packaging hardware.
- Sources include `super_glue`, `linear_chassis_attachment`,
  `mechanical_piston`, `mechanical_bearing`,
  `mechanical_harvester`, `portable_storage_interface`,
  `mechanical_roller_pave`, `mechanical_roller_fill`, and the
  Create Schematicannon and Schematic Table tooltips, menus and code.

### Railways, logistics networks and controls

- Attach a Track Station by selecting rail then placing the station.
  Switch to assembly mode, put a Railway Casing on a rail as a bogey,
  glue bodies to it and include working Train Controls. Complete
  assembly in the station UI. Attach signals to track edges and
  check one-way settings. Ordinary and chain signals represent
  different reservation rules. Set distinct station names and
  test manual driving before handing a conductor a valid schedule.
  A fueled train runs faster while its furnace fuel lasts, and
  installed code gets fuel from mounted eligible storage such as
  chests and barrels, not Vaults. Track through a valid Nether
  portal can connect a cross-dimensional graph.
- A Packager wraps real items from the attached inventory and will
  unwrap only if the recipient can accept the contents. Address a
  package with the sender's sign or an order destination. Bind
  Stock Links to the same frequency and attach them to Packagers.
  The frequency exposes inventory and lets a valid Stock Ticker order
  create boxes. It does not move physical stock by itself.
- Bind Frogports to a Chain Conveyor and set distinct addresses.
  Create a valid route, then observe a matching parcel arrive.
  Selected Train Stations anchor Postboxes. Postboxes can
  deliver across chunks through native trains; physical routes and
  matching names still apply. Check actual packaged or accepted
  items, since submitting a Stock Ticker order can grant its native
  advancement before checking available stock.
- A Factory Gauge acting as a stock monitor can request ingredients
  for its target from linked gauges. Use configured addresses and
  return output to linked storage. The native 3×3 connected Crafter
  grid can unpack a suitable recipe request, with a Re-Packager
  needed when inputs arrive fragmented. The Redstone Requester
  stores an order template and sends it under its own trigger.
- Sources include `train_assembly`, `train_controls`,
  `train_schedule`, `train_signal_placement`,
  `train_signal_signaling`, `track_portal`, `packager`,
  `package_frogport`, `postbox`, `stock_link`, `stock_ticker`,
  `factory_gauge_recipe`, `factory_gauge_crafting` and
  `redstone_requester`, plus the native train, Packager, Stock
  Ticker, Logistics Manager and Factory Gauge implementations.

### Native proof boundaries

Create already emits personal achievements for successful assembly,
processing, and other actions. Look up the criteria in the installed
`data/create/advancements` tree and the call site in the source before
using one as an objective. The introductory root is granted for free,
recipe-unlock advancements often reflect inventory, and some native
advancements record a request or setup instead of successful output.
Use a committed result for an objective that promises output. The
native machine advancement owner is temporary and is cleared after its
last advancement. Recurring XP and owned adaptations need a separate
durable placement record when the source has no appropriate native
owner. Train instances carry their native owner UUID.
[Native advancement definitions](https://github.com/Creators-of-Create/Create/blob/1a1a9a2819b4f89f78caec41b55ed8cb222fa24b/src/main/java/com/simibubi/create/foundation/advancement/AllAdvancements.java)

## Creationist design

Creationist is `auram:creationist`, with the Create Wrench as its
icon and warm brass `#DEAC63`. The welcome teaches Ponder on an actual
piece of equipment. Personal discovery comes from crafting or holding a
selected starter tool or operating an early native machine. Existing
players qualify through a recorded starter craft, relevant native
advancement, or the same discovery items and actions. The special
introductory advancement, generic Zinc, and random world materials
leave the chapter hidden.

The chapter will use IDs in the reserved `7AB4` range and the following
regions. The root is a short central workshop. Each main region has
separate late objectives and keeps the next available work legible.

```text
First working drive, Wrench, and dependable starter stock
├── Brass and factory production
│   ├── Press, Millstone, Saw, fan and Crushing Wheels
│   ├── Hot Basin, Brass, Precision Mechanism and Crafter grid
│   └── Track assembly
├── Rotation and instruments
│   ├── Small and large wheels, gearing and stress measurement
│   ├── Clutch, Gearshift and Sequenced Gearshift
│   └── Windmill or Steam Engine
├── Fluids and equipment
│   ├── Pipes, pump, tank, drains, spout and Hose Pulley
│   └── Backtank, Diving Gear and Extendo Grip
├── Contraptions and construction
│   ├── Glue, bearing, piston, Gantry, Pulley and Elevator
│   ├── Cart, harvester, saw, drill, roller and portable exchange
│   └── Schematic Table and a material-paid Schematicannon build
├── Sorting and visual controls
│   ├── Belt, funnels, smart chutes, tunnels, arms and vaults
│   └── Links, display boards, thresholds and requests
└── Advanced dispatch
    ├── Assembled railway, signals, schedule, freight and portal
    └── Packagers, Stock Links, ports, Stock Ticker and Factory Gauges
```

Rail and logistics can each pay a distinct late Adapt Power reward.
Scheduled train service earns one when an actual owner reports a
scheduled arrival. A packaged production loop earns one after output
has been produced, addressed to a real destination and received, and
the owner has completed an actual Factory Gauge ingredient dispatch.
Both require the player's relevant factory work. The Epic table
belongs to the finished dispatch route. Availability may depend on
a different branch's physical result, but an appropriate personal
receipt or material objective keeps later nodes in their own route.

### Gameplay XP and owner attribution

Use selected durable native advancements as evidence of their
specific operations, accepting ones earned before the patch. Add
work receipts for actual owned output where the native signal is
only a preview, inventory grant, request submission or temporary
owner. Credit successful personal starter crafts and uses first.
Processing XP then comes from committed rotary, fluid, item, mobile,
rail, logistics and construction results. Most work buckets pay
2–3 repeat XP per accepted result, with 30–42 XP per five minutes
for each player's activity. First milestones pay 12–28 XP depending
on the route. The exact table will follow the implemented hooks.

Existing Create machines that lack a persistent operator can be
commissioned by sneak-using with a Wrench in the offhand and an empty
main hand. Only eligible, unowned machines where normal block
interaction is allowed accept the action. Native persistent train
ownership takes precedence for trains. A block preview, recipe
simulation, unproductive timer, failed package, spectator or fake
player does not pay XP. An offline operator's stock machine keeps
working at native rates. The Journal awards separate manually
claimed Knowledge and XP for the recorded work.

### Ranked adaptations

Each unlock is personal. Place your own machines. To claim an unowned machine, sneak and use an empty hand with a Create Wrench in your offhand. Each power takes one Power slot. Its three ranks cost 3, 3 and 4 Knowledge before discounts.

Sneak-use means sneak and right-click. All block actions require sneaking. Keep a Create Wrench offhand except for Return Address. No cooldown unless noted.

#### Kickstart (`millstone_clock`)

Mill an item. Sneak-use a clock on your idle Hand Crank four times, half a second apart. Each turn adds 1 exhaustion. Sneak-use the clock on a stopped shaft with a crank attached for two seconds of rotation. At II, sneak-use a lever on the shaft instead to reverse. At III, sneak-use a compass on a running shaft, then on a shaft with a crank within 16 blocks and 30 seconds. One charge drives the second shaft for up to five seconds while the first runs.

#### Test Kitchen (`mixer_dwell`)

Finish a Mixer batch. Sneak-use a book on a supplied Basin under the Mixer to preview the next recipe. At II, sneak-use paper to lock the recipe and reject wrong inputs. Repeat to unlock. At III, sneak-use a redstone torch on two to eight locked Basins in order. Stay within 16 blocks of the first Basin and mark each within 30 seconds of the last. Repeat on the first to finish. Supply each for one batch per round. Unlock all steps before rebuilding a line.

#### Spray Bar (`spout_metering`)

Fill an item at a Spout. Put one item on each of up to eight Depots starting two blocks below the Spout. Face down the row and sneak-use a stick on the Spout. Each fill uses the usual fluid. At II, sneak-use a blaze rod on the Spout to douse a moving contraption within six blocks for 250 mB of water. Wait one second between sweeps or sprays. At III, fit a Spout and water tank to your train. Sneak-use a stick at its station while parked to toggle watering. Ride along to water dry crop beds within four blocks for 25 mB each.

#### Return Address (`dispatch_clock`)

Pack a parcel. At a port with one exact address, sneak-use an empty Package with paper offhand or paper with string offhand. Stamping spends both items. Anyone can sneak-use the stamped box on a Packager with return goods offhand. At II, put the repair shop's address on a sign beside the Packager. Sneak-use your stamp with a damaged tool offhand to request a replacement. At III, the repairer can sneak-use the fully repaired original on a Packager with paper offhand. Stay online with your train headed to a loaded, addressed Postbox. The new box bears that destination. Ship all boxes normally.

#### Backtank Brake (`air_metering`)

Spend Backtank air. Right-click a feather with a Wrench offhand in midair to brake a fall or glide. Each jet costs 10 air. Wait one second between jets. At II, aim at an empty seat on a moving contraption within eight blocks to board. At III, use the feather while seated to jump off with its momentum.

#### Flag Stop (`rail_stoker`)

Burn train fuel. Sneak-use red dye at a clear station along your approaching train's route for a ten-second stop. Use a conductor and stay within a 256-block route. At II, sneak-use green dye at a station to call your idle, unoccupied train with no running schedule. At III, sneak-use a compass at a station beyond a short track break. A fueled rescue train heads for the last stop on its side of the break. Keep the path from that stop to the break free of switches.

#### Railhead (`printer_cadence`)

Land a Schematicannon shot using real materials and gunpowder. Use paper at your docked train's station and then on your loaded cannon within 32 blocks and 30 seconds. Start the cannon and stay within 32 blocks. It uses train cargo instead of nearby inventories. Supply gunpowder as usual. Repeat on the cannon to unlink. At II, a shortage calls back your idle train if it carries the supplies and has a conductor and a route within 256 blocks. It retries every ten seconds. At III, drive forward from the lead car with Track offhand to extend a straight, level run. Stock the lead car with matching Track. Each new block costs one. The train stops if it cannot lay the next section safely.

Loading tips: `minecraft/kubejs/assets/auram/tips/create/`.

### Reward tiers

The Common roll follows proven Press work. It supports the first
workshop with Andesite Alloy, Shafts, belts or Iron Sheets. The Rare
roll follows productive brass and Precision Mechanism work. It gives
stock for expansion, with no late infrastructure needed to make the
prize useful. The Epic roll follows the actual packaging production
loop and paid advanced machining. It supports an existing factory or
further routes.

| Table | Item and count | Weight | Earliest legitimate use |
| --- | --- | ---: | --- |
| Common | Andesite Alloy ×8 | 4 | First hand or basin alloy |
| Common | Shaft ×16 | 4 | First rotary drive |
| Common | Belt Connector ×3 | 3 | First workshop materials and basic item transport |
| Common | Iron Sheet ×5 | 4 | Paid Press run |
| Rare | Brass Sheet ×6 | 5 | Active hot Basin and Press |
| Rare | Polished Rose Quartz ×3 | 4 | Quartz preparation and brass-era factory components |
| Rare | Brass Funnel ×2 | 3 | Paid brass-era processing and filterable freight |
| Rare | Brass Tunnel ×2 | 2 | Working Brass supply and a transport line to split |
| Epic | Precision Mechanism ×4 | 5 | Proven precision loop and actual factory dispatch |
| Epic | Brass Casing ×16 | 4 | Native brass production and casing work |
| Epic | Mechanical Crafter ×4 | 3 | First actual network-fueled production cycle |
| Epic | Packager ×2 | 3 | First physical package delivery and stock loop |

The 26 original Create Workshop tips live in
`minecraft/kubejs/assets/auram/tips/create`. They cover Ponder,
rotation, recipes, field equipment, rail, logistics, and troubleshooting.

## Quest ledger

| Order | Dependencies | Personal proof or hardware | XP / Knowledge / Power | Supplies | Reference |
| --- | --- | --- | --- | --- | --- |
| Ponder Your First Workshop (`7AB4000000000100`) | — | `discovery` | 12 / 1 / 0 | — | Installed Ponder item pages and native discovery |
| Turn the First Shaft (`7AB4000000000200`) | Ponder Your First Workshop | `create:shaft`, `create:hand_crank` | 13 / 2 / 0 | — | Andesite Alloy, Shaft and Hand Crank recipes · Ponder hand_crank |
| Put Water to Work (`7AB4000000000300`) | Turn the First Shaft | `native/water_wheel` | 14 / 2 / 0 | — | Ponder water_wheel · WaterWheelBlockEntity |
| Trade Speed for Torque (`7AB4000000000400`) | Put Water to Work | `power/large_wheel` | 15 / 2 / 0 | — | Ponder large_water_wheel · AllBlocks |
| Step Up the Gear Ratio (`7AB4000000000500`) | Put Water to Work | `native/shifting_gears` | 15 / 2 / 0 | — | Ponder cogwheel and large_cogwheel · IRotate |
| Read the Working Drive (`7AB4000000000600`) | Step Up the Gear Ratio | `native/stressometer`, `create:speedometer` | 15 / 2 / 0 | — | Ponder stressometer and speedometer |
| Give the Workshop a Stop Lever (`7AB4000000000700`) | Step Up the Gear Ratio | `power/clutch` | 14 / 2 / 0 | — | Ponder clutch |
| Reverse a Line Safely (`7AB4000000000800`) | Give the Workshop a Stop Lever | `power/gearshift` | 14 / 2 / 0 | — | Ponder gearshift |
| Program a Repeatable Move (`7AB4000000000900`) | Reverse a Line Safely | `create:sequenced_gearshift` | 15 / 2 / 0 | — | Ponder sequenced_gearshift |
| Dial In a Recipe Speed (`7AB4000000000A00`) | Step Up the Gear Ratio | `native/speed_controller` | 17 / 2 / 0 | — | Ponder rotation_speed_controller |
| Raise a Working Windmill (`7AB4000000000B00`) | Trade Speed for Torque | `native/windmill` | 18 / 3 / 0 | — | Ponder windmill_source and windmill_structure |
| Relay Rotation by Chain (`7AB4000000000C00`) | Dial In a Recipe Speed | `power/chain_drive`, `create:adjustable_chain_gearshift` | 14 / 2 / 0 | — | Ponder chain_drive and chain_gearshift |
| Make the First Sheet (`7AB4000000000D00`) | Ponder Your First Workshop | `work/press` | 16 / 2 / 0 | Common roll | Ponder mechanical_press · onItemPressed result |
| Clad the Workshop (`7AB4000000000E00`) | Make the First Sheet | `native/andesite_casing` | 13 / 2 / 0 | — | Ponder casing material methods · item application data |
| Mill a Useful Ingredient (`7AB4000000000F00`) | Clad the Workshop | `work/mill` | 15 / 2 / 0 | — | MillstoneBlockEntity · milling/wheat |
| Wash Materials in a Fan Current (`7AB4000000001000`) | Mill a Useful Ingredient | `work/fan` | 17 / 2 / 0 | — | Ponder fan_direction and fan_processing |
| Set a Saw’s Recipe (`7AB4000000001100`) | Mill a Useful Ingredient | `native/saw_processing` | 15 / 2 / 0 | — | Ponder mechanical_saw_processing |
| Compact a Batch in a Basin (`7AB4000000001200`) | Make the First Sheet | `work/compact` | 15 / 2 / 0 | — | Ponder mechanical_press_compacting |
| Stir a Working Basin (`7AB4000000001300`) | Clad the Workshop | `work/mix` | 16 / 2 / 0 | — | Ponder mechanical_mixer · CKinetics mediumSpeed |
| Capture a Useful Heat Source (`7AB4000000001400`) | Stir a Working Basin | `create:blaze_burner` | 15 / 2 / 0 | — | Ponder empty_blaze_burner and blaze_burner |
| Run the First Brass Heat (`7AB4000000001500`) | Capture a Useful Heat Source | `work/brass`, `native/brass_casing` | 21 / 3 / 0 | — | mixing/brass_ingot · brass casing item application |
| Teach the Deployer a Part (`7AB4000000001600`) | Run the First Brass Heat | `work/deploy` | 17 / 2 / 0 | — | Ponder deployer_processing · BeltDeployerCallbacks |
| Close the Precision Loop (`7AB4000000001700`) | Teach the Deployer a Part | `work/precision` | 23 / 3 / 0 | Rare roll | sequenced_assembly/precision_mechanism |
| Make a Mechanical Crafting Grid (`7AB4000000001800`) | Run the First Brass Heat | `work/craft` | 21 / 3 / 0 | — | Ponder mechanical_crafter and mechanical_crafter_covers |
| Crush Through a Real Pair (`7AB4000000001900`) | Make a Mechanical Crafting Grid | `work/crush` | 19 / 3 / 0 | — | Ponder crushing_wheels · CrushingWheelControllerBlockEntity |
| Make a Sturdy Sheet (`7AB4000000001A00`) | Crush Through a Real Pair | `create:sturdy_sheet` | 20 / 3 / 0 | — | sequenced assembly sturdy_sheet and track recipes |
| Polish the Control Material (`7AB4000000001B00`) | Run the First Brass Heat | `create:polished_rose_quartz` | 15 / 2 / 0 | — | sandpaper_polishing/rose_quartz |
| Build a Working Fluid Line (`7AB4000000001C00`) | Ponder Your First Workshop | `fluid/pump`, `native/water_supply` | 16 / 2 / 0 | — | Ponder mechanical_pump_flow · OpenEndedPipe |
| Build a Shared Tank (`7AB4000000001D00`) | Build a Working Fluid Line | `create:fluid_tank`, `create:fluid_valve` | 14 / 2 / 0 | — | Ponder fluid_tank_sizes and valve_pipe |
| Empty a Container in Motion (`7AB4000000001E00`) | Build a Working Fluid Line | `native/drain` | 15 / 2 / 0 | — | Ponder item_drain · ItemDrainBlockEntity |
| Fill an Item from the Line (`7AB4000000001F00`) | Build a Shared Tank | `fluid/fill` | 17 / 2 / 0 | — | Ponder spout_filling · SpoutBlockEntity |
| Stock the Workshop Snack Shelf (`7AB4000000002000`) | Fill an Item from the Line | `native/foods` | 18 / 3 / 0 | — | Filling recipes and Create Foods advancement |
| Pump from a Reservoir (`7AB4000000002100`) | Build a Shared Tank | `native/hose_pulley` | 17 / 2 / 0 | — | Ponder hose_pulley_infinite |
| Bring a Boiler Online (`7AB4000000002200`) | Build a Shared Tank | `native/steam_engine` | 22 / 3 / 0 | — | Ponder steam_engine · BoilerData |
| Sound the Working Boiler (`7AB4000000002300`) | Bring a Boiler Online | `native/steam_whistle` | 15 / 2 / 0 | — | Ponder steam_whistle |
| Give Items a Continuous Path (`7AB4000000002400`) | Ponder Your First Workshop | `native/belt` | 14 / 2 / 0 | — | Ponder belt_connector and belt_transport |
| Load and Unload the Lane (`7AB4000000002500`) | Give Items a Continuous Path | `native/funnel` | 15 / 2 / 0 | — | Ponder funnel_intro · native Funnel transaction |
| Filter and Split Stock (`7AB4000000002600`) | Load and Unload the Lane | `create:brass_funnel`, `create:brass_tunnel` | 17 / 2 / 0 | — | Ponder Brass Funnel and Tunnel modes |
| Move Stock between Floors (`7AB4000000002700`) | Load and Unload the Lane | `native/chute`, `create:smart_chute` | 15 / 2 / 0 | — | Ponder chute and chute_upward |
| Give an Arm Its Rounds (`7AB4000000002800`) | Filter and Split Stock | `native/mechanical_arm` | 18 / 3 / 0 | — | Ponder mechanical_arm and mechanical_arm_modes |
| Automate the Burner Feed (`7AB4000000002900`) | Give an Arm Its Rounds | `native/arm_blaze_burner` | 16 / 2 / 0 | — | Create arm_blaze_burner advancement |
| Buffer a Production Lane (`7AB4000000002A00`) | Filter and Split Stock | `create:item_vault` | 15 / 2 / 0 | — | Ponder item_vault_storage |
| Signal When Stock Is Ready (`7AB4000000002B00`) | Buffer a Production Lane | `create:stockpile_switch` | 15 / 2 / 0 | — | Ponder threshold_switch |
| Send an Alert Across the Workshop (`7AB4000000002C00`) | Signal When Stock Is Ready | `native/linked_controller` | 16 / 2 / 0 | — | Ponder redstone_link · Linked Controller |
| Put Stock on the Wall (`7AB4000000002D00`) | Signal When Stock Is Ready | `native/display_link`, `create:display_board` | 16 / 2 / 0 | — | Ponder display_link and display_board |
| Throw a Stack to a Receiver (`7AB4000000002E00`) | Move Stock between Floors | `create:weighted_ejector` | 14 / 2 / 0 | — | Ponder weighted_ejector |
| Join a Moving Frame (`7AB4000000002F00`) | Ponder Your First Workshop | `native/super_glue` | 15 / 2 / 0 | — | Ponder super_glue and linear_chassis_attachment |
| Turn a Glued Assembly (`7AB4000000003000`) | Join a Moving Frame | `create:mechanical_bearing` | 15 / 2 / 0 | — | Ponder mechanical_bearing and bearing_modes |
| Push and Retract a Moving Load (`7AB4000000003100`) | Turn a Glued Assembly | `create:sticky_mechanical_piston`, `create:piston_extension_pole` | 16 / 2 / 0 | — | Ponder mechanical_piston and mechanical_piston_modes |
| Turn a Shaft into a Gantry (`7AB4000000003200`) | Push and Retract a Moving Load | `create:gantry_shaft`, `create:gantry_carriage` | 16 / 2 / 0 | — | Ponder gantry and gantry_redstone |
| Raise a Load into Position (`7AB4000000003300`) | Turn a Glued Assembly | `create:rope_pulley` | 17 / 2 / 0 | — | Ponder rope_pulley_attachment |
| Build Stops for an Elevator (`7AB4000000003400`) | Raise a Load into Position | `create:elevator_pulley`, `create:redstone_contact` | 18 / 3 / 0 | — | Ponder elevator_pulley and elevator contact setup |
| Put a Harvester on the Move (`7AB4000000003500`) | Turn a Glued Assembly | `native/contraption_actors`, `create:mechanical_harvester` | 18 / 2 / 0 | — | Ponder mechanical_harvester |
| Unload a Passing Harvester (`7AB4000000003600`) | Put a Harvester on the Move | `native/portable_storage_interface` | 19 / 3 / 0 | — | Ponder portable_storage_interface and redstone control |
| Dock a Traveling Tank (`7AB4000000003700`) | Unload a Passing Harvester | `create:portable_fluid_interface` | 18 / 2 / 0 | — | Ponder portable_fluid_interface |
| Put an Assembly on Rails (`7AB4000000003800`) | Put a Harvester on the Move | `create:cart_assembler` | 17 / 2 / 0 | — | Ponder cart_assembler and cart_assembler_modes |
| Clear and Pave a Test Strip (`7AB4000000003900`) | Put an Assembly on Rails | `create:mechanical_roller` | 17 / 2 / 0 | — | Ponder mechanical_roller_pave and mechanical_roller_fill |
| Time a Moving Structure (`7AB4000000003A00`) | Turn a Glued Assembly | `native/clockwork_bearing` | 16 / 2 / 0 | — | ClockworkBearingBlockEntity and native advancement |
| Save a Small Blueprint (`7AB4000000003B00`) | Ponder Your First Workshop | `create:schematic_and_quill`, `create:schematic_table` | 15 / 2 / 0 | — | Installed Schematic Table and Schematicannon UI |
| Build from the Deployed Plan (`7AB4000000003C00`) | Save a Small Blueprint | `build/paid_shot` | 22 / 3 / 0 | — | SchematicannonBlockEntity tickPrinter |
| Request the Missing Materials (`7AB4000000003D00`) | Build from the Deployed Plan | `create:clipboard`, `create:stock_ticker` | 16 / 2 / 0 | — | Ponder stock_ticker and Schematicannon checklist |
| Set Up a Field Kit (`7AB4000000003E00`) | Ponder Your First Workshop | `create:goggles`, `create:wrench` | 14 / 2 / 0 | — | Ponder gauges and Create item tooltips |
| Restock from a Toolbox (`7AB4000000003F00`) | Set Up a Field Kit | `create:orange_toolbox` | 15 / 2 / 0 | — | Create toolbox item and client use |
| Charge a Copper Backtank (`7AB4000000004000`) | Set Up a Field Kit | `native/backtank` | 16 / 2 / 0 | — | BacktankBlockEntity and Create item tooltip |
| Use the Stored Air (`7AB4000000004100`) | Charge a Copper Backtank | `gear/air`, `native/diving_suit` | 18 / 3 / 0 | — | DivingHelmetItem and BacktankUtil |
| Work at a Safer Reach (`7AB4000000004200`) | Charge a Copper Backtank | `native/extendo_grip` | 17 / 2 / 0 | — | ExtendoGripItem and native advancement |
| Test a Recycled Suit (`7AB4000000004300`) | Set Up a Field Kit | `native/cardboard_armor` | 15 / 2 / 0 | — | CardboardArmorHandler and native advancement |
| Build the First Rail Line (`7AB4000000004400`) | Ponder Your First Workshop | `rail/track` | 19 / 3 / 0 | — | sequenced_assembly/track · Ponder track_placement |
| Assemble a Train at the Station (`7AB4000000004500`) | Build the First Rail Line | `native/train`, `native/train_casing_00` | 23 / 3 / 0 | — | Ponder train_assembly · StationBlockEntity |
| Divide the Route into Blocks (`7AB4000000004600`) | Assemble a Train at the Station | `native/track_signal` | 16 / 2 / 0 | — | Ponder train_signal_placement and train_signal_signaling |
| Detect Passing Freight (`7AB4000000004700`) | Divide the Route into Blocks | `create:track_observer` | 16 / 2 / 0 | — | Ponder track_observer |
| Give a Conductor a Route (`7AB4000000004800`) | Assemble a Train at the Station | `native/conductor` | 18 / 2 / 0 | — | Ponder train_schedule · ScheduleItem |
| Fuel a Working Train (`7AB4000000004900`) | Assemble a Train at the Station | `rail/fuel` | 18 / 3 / 0 | — | Train.burnFuel and Ponder train_assembly |
| Put the Line into Scheduled Service (`7AB4000000004A00`) | Give a Conductor a Route | `rail/arrival`, `rail/fuel` | 30 / 5 / 1 | Train Track ×16, Train Signal ×2 | Native Train.arriveAt and ScheduleRuntime |
| Publish the Next Departure (`7AB4000000004B00`) | Put the Line into Scheduled Service | `native/display_board_0` | 18 / 2 / 0 | — | StationSummaryDisplaySource and Ponder display_link |
| Link a Line across Dimensions (`7AB4000000004C00`) | Put the Line into Scheduled Service | `native/train_portal` | 22 / 3 / 0 | — | Ponder track_portal · native Train portal advancement |
| Put Mail on the Timetable (`7AB4000000004D00`) | Put the Line into Scheduled Service | `create:white_postbox`, `freight/receive` | 21 / 3 / 0 | — | Ponder postbox · GlobalStation mail transfer |
| Make the First Dispatch Supplies (`7AB4000000004E00`) | Ponder Your First Workshop | `create:cardboard` | 14 / 2 / 0 | — | Installed Cardboard recipes and Create Part and Parcel |
| Wrap Stock for Dispatch (`7AB4000000004F00`) | Make the First Dispatch Supplies | `freight/pack` | 17 / 2 / 0 | — | Ponder packager · native Packager attemptToSend |
| Give a Package Its Address (`7AB4000000005000`) | Wrap Stock for Dispatch | `freight/address` | 16 / 2 / 0 | — | Ponder packager_address |
| Receive a Real Delivery (`7AB4000000005100`) | Give a Package Its Address | `freight/receive` | 19 / 3 / 0 | — | Packager unwrap; Frogport insertion |
| Link Two Stock Sources (`7AB4000000005200`) | Wrap Stock for Dispatch | `create:stock_link` | 16 / 2 / 0 | — | Ponder stock_link |
| Place a Stock Order That Ships (`7AB4000000005300`) | Link Two Stock Sources | `freight/order` | 19 / 3 / 0 | — | Ponder stock_ticker · Packager native stock extraction |
| Repeat an Order with a Pulse (`7AB4000000005400`) | Place a Stock Order That Ships | `create:redstone_requester` | 16 / 2 / 0 | — | Ponder redstone_requester |
| Drive a Chain Conveyor (`7AB4000000005500`) | Wrap Stock for Dispatch | `freight/conveyor` | 16 / 2 / 0 | — | Ponder chain_conveyor |
| Catch a Parcel at the Frogport (`7AB4000000005600`) | Drive a Chain Conveyor | `freight/frogport` | 19 / 3 / 0 | — | Ponder package_frogport · successful insertion |
| Bring Split Shipments Together (`7AB4000000005700`) | Place a Stock Order That Ships | `create:repackager` | 16 / 2 / 0 | — | Ponder repackager |
| Set up a Cloth Shop (`7AB4000000005800`) | Wrap Stock for Dispatch | `native/table_cloth_shop` | 16 / 2 / 0 | — | Create TableClothBlock and shop advancement |
| Make the Factory Request Its Inputs (`7AB4000000005900`) | Place a Stock Order That Ships | `freight/factory` | 23 / 4 / 0 | — | Ponder factory_gauge_recipe and factory_gauge_crafting |
| Close the Factory Dispatch Loop (`7AB4000000005A00`) | Make the Factory Request Its Inputs | `freight/receive`, `freight/factory`, `work/craft`, `work/precision` | 33 / 5 / 1 | Factory Gauge ×3, Stock Link ×3, Epic roll | Packager, Factory Gauge, Deployer sequence and Mechanical Crafter commit |

The Journal awards 1530 Creationist XP, 208 Knowledge, and 2 Power across the chapter.

## Journal review

The muted background client rendered the installed
[Mixer Ponder scene](create/creationist-ponder.png) and loaded 26 new
Create tips alongside 81 existing tips. With the Journal editor off,
the chapter started hidden. Holding a Wrench opened the
[welcome and first branches](create/creationist-welcome.png) while
late routes stayed gated. The second layout rotates the long factory
routes into the screen and lets the
[full overview](create/creationist-overview.png) use more of its width.
The [dispatch cluster](create/creationist-workshop.png) keeps the
parcel routes and capstone legible at ordinary zoom. The
[detail view](create/creationist-detail.png) shows the task and Wrench
reward icons, colored headings, and wrapped step bullets.

## Native verification (before the redesign)

The production build passed 133 AuramCore unit tests. A combined Forge
47.4.10 server loaded ten chapters, 599 quests, and 30 reward tables
with Create 6.0.8 and its bundled Ponder 1.0.91. The client ran muted in
the background with the narrator and onboarding prompt disabled. It
rendered the final Journal and the native Mixer Ponder scene and
verified all 26 Create tips.

Fresh, held-tool, starter crafting, and historical-craft discovery
routes were exercised with separate players. Held Zinc and a Wrench
left in inventory did not reveal the chapter. Existing machines could
be commissioned through the native use event, and a second player
could not take over an attributed machine.

Native results included pressed sheets, all Millstone, Mixer and
Spout ranks, a heated Brass batch, Basin compacting, fan washing,
crushing Obsidian, a completed Mechanical Crafter output, a five-loop
Precision Mechanism and rail made from two deploys and a Press.
The fixture kept milling after reaching the XP cap. It checked all
three Backtank and rail-fuel rates, the scheduled arrival transition,
and all three Schematicannon delays against actual fuel and placed
blocks. Railway arrival was exercised through the native station
transition using an active fixture schedule.

The server tested redstone packaging, addressed delivery, the
Frogport's accepted inventory insert, an unavailable Stock Ticker
request, a paid order, and a Factory Gauge bound through the real
Stock Link interaction and dispatching actual ingredients. That
confirmed the pre-placement binding step described in the Journal.

The player followed all 90 Journal objectives in the actual FTB
task engine using the work just performed, registered hardware, and
installed advancement records for elective activities. All three
manual table claims paid one of their configured stacks. Both
Power capstones paid separately to eligible teammates once, and
XP and Knowledge remained personal. An undiscovered teammate
could claim personal XP after acquiring their own Wrench.
Forge's NightConfig shutdown threw an exception after the disposable
integrated client had saved and passed its rendering checks.

A dedicated-server restart retained discovery, native mill and press
receipts, the saved Millstone owner, Millstone Clock rank III, both
capstone claims and a different player's deliberate unassignment.
