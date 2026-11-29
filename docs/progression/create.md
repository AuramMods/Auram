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

All seven rank lines have three levels. Each level uses the normal
Adapt purchase path, with initial cost 1 and base rank cost 2. The
native proofs remain personal and can be earned before opening the
Journal.

| Adaptation | Personal prerequisite | Rank I / II / III |
| --- | --- | --- |
| Millstone Clock | Produce an actual Millstone output | 8 / 16 / 24% less recipe timer on owned Millstones. Speed, input consumption, and output space remain native. |
| Mixer Dwell | Complete a paid Basin mix | 10 / 20 / 30% less recipe dwell on owned Mixers after the head lowers. Rotation, heat and output checks stand. |
| Spout Metering | Fill a valid item with a supplied Spout | Return 5 / 10 / 15% of the liquid actually charged for a filled item. The full amount must be present to start and at least 1 mB is spent. |
| Dispatch Clock | Make a paid, nonempty package | A standalone owned Packager can make its next redstone-triggered packet 4 / 8 / 12 ticks sooner after packing stock. |
| Air Metering | Spend air during real diving or gear use | 10 / 20 / 30% less backtank air per native charge. Air remains required, and the native reserve/depletion warnings use the reduced bill. |
| Rail Stoker | Complete an owned railway fuel transaction | 8 / 16 / 24% more powered ticks from actually consumed train fuel. Speed, station limits and returned fuel containers remain native. |
| Printer Cadence | Launch a material-paid Schematicannon build | Reduce delay between owned, paid shots by 10 / 20 / 30%, with a one-tick delay floor. Native target and material checks remain active. |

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
| Rare | Sturdy Sheet ×2 | 2 | Build-tested sheet line using native obsidian powder, Lava and Press |
| Epic | Precision Mechanism ×4 | 5 | Proven precision loop and actual factory dispatch |
| Epic | Brass Casing ×16 | 4 | Native brass production and casing work |
| Epic | Mechanical Crafter ×4 | 3 | First actual network-fueled production cycle |
| Epic | Packager ×2 | 3 | First physical package delivery and stock loop |
