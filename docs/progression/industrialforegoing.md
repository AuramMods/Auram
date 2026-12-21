# Industrial Foregoing progression in Auram

## Installed version and references

Auram installs Industrial Foregoing 1.20.1-3.5.21, Titanium 3.8.32,
Patchouli 84.1, and Forge 47.4.10. The installed Industrial Foregoing
binary has SHA-256
`112bcff765c9f2210e9ee95bac6a21908d9f0198aa62cae9fa26b63ac4a45cf8`
and matches the publisher's SHA-512. The installed Titanium binary
has SHA-256
`75461182a955b149104d760db908af832da5e1ae1fbabf09d23cd40701d15f02`.
Read the exact 3.5.21 Source Archive and confirmed key Java files match
the 5 October 2025 upstream revision
`4ac4b9ac732628ff9d5f8e108124054733afb108`.
[Published Forge binary](https://modrinth.com/mod/industrial-foregoing/version/4dYJmLsJ) ·
[Exact source archive](https://www.curseforge.com/minecraft/mc-mods/industrial-foregoing/files/7068938) ·
[Upstream source revision](https://github.com/InnovativeOnlineIndustries/Industrial-Foregoing/tree/4ac4b9ac732628ff9d5f8e108124054733afb108)

*Industrial Foregoing's Manual* is `patchouli:guide_book` with
`"patchouli:book": "industrialforegoing:industrial_foregoing"`.
Its model is `industrialforegoing:book_manual`. The standalone
recipe is a Book, Redstone Dust and Dirt in any order. Auram's
`minecraft/scripts/tome.zs` includes the same book as an Akashic Tome
morph. The optional GameStages gate is commented out. The installed jar
has no Tips resources. The separate Industrial Foregoing Souls extension
is absent from the pack. AuramCore already caches failed StoneWork
crafting lookups within a JEI recipe registration pass. The server's
native StoneWork recipe processing runs through the mod as usual.

| Manual section | Entries | Main references |
| --- | ---: | --- |
| Basics | 6 | Latex, Fluid Extractor, Latex Processing Unit, Plastic, Dissolution Chamber and Addons |
| Agriculture and husbandry | 19 | Sower, Gatherer, Fertilizer, Hydroponic Bed, ranch and breeder machines, slurry and mob fluids, Wither Builder |
| Generators | 5 | Pitiful Generator, Biofuel, Bioreactor, Biofuel Generator and the Mycelial network |
| Miscellaneous | 7 | Essence enchanting machines, Mob Detector, Stasis Chamber and Infinity Charger |
| Resource production | 20 | Ore and Fluid Laser Bases, Ether Gas, StoneWork, fishing, furnace, four world actuators, brewing, dyes, fungi and ore meat refining |
| Tools | 10 | The seven Infinity tools, their energy settings, Mob Imprisonment Tool and Meat Feeder |
| Transport | 5 | Conveyors, seven upgrades, Item and Fluid Transporters, and World Transporters |

The manual uses text, recipe and item spotlight pages. JEI exposes
recipe weights and exact quantities. The English book is under
`assets/industrialforegoing/patchouli_books/industrial_foregoing/en_us`
and the machine recipes are under `data/industrialforegoing/recipes`.
The server config directory is `minecraft/config/industrialforegoing`.
Use the installed source and settings when guide values differ.

## Research before authoring

### Latex, frames and automation

Pity Machine Frames use four logs, four iron ingots and a Block of
Redstone. The Fluid Extractor accepts logs on the face indicated in its
working-area view and can run unpowered. Stock recipes produce 4 mB on
Acacia, 3 mB on Dark Oak, 2 mB on Oak, Birch, Spruce and Jungle, and
1 mB on the default log route. Ordinary matched wood can lose its bark
and later be consumed. Supplying 500 FE per paid work cycle triples the
regular yield for a normal log under pack config. Set up replacement logs
or feed multiple extractors.

`LatexProcessingUnitTile` consumes **750 mB Latex and 500 mB Water**
per Tiny Dry Rubber with a free output slot and power at 20 FE/t in
Auram. The manual's 100 mB Latex value is stale for this build. Nine
Tiny Dry Rubber make one Dry Rubber, which smelts to Plastic. Water
Condensators work beside at least two water sources and can be powered.
The Pitiful Generator produces 30 FE/t and keeps burning while full, so
use its redstone control or upgrade to a demand-sensitive supply.

The Dissolution Chamber matches up to eight one-item slots in any
order plus a fluid. Its preview locks matching input, verifies output
space, and only then runs the paid batch. The installed config uses
90 FE/t. Recipe time is independent of the generic progress default.
A Settings Copier records redstone mode, sides, accepted augments,
and filters where supported. Applying it pulls compatible augment
items from the operator's inventory.

| Frame or material | Installed native progression |
| --- | --- |
| Pity Frame | Ordinary crafting from logs, iron, and the redstone block |
| Simple Frame | 250 mB Latex with Pity Frame, Plastic, Nether Bricks, Iron and Gold Gear, 300 ticks |
| Advanced Frame | 500 mB Liquid Pink Slime with Simple Frame, Plastic, Netherite Scrap, Gold and Diamond Gear, 300 ticks |
| Supreme Frame | 135 mB Ether Gas with Advanced Frame, Plastic, Netherite Ingots, Diamonds and Diamond Gear, 300 ticks |
| Pink Slime item | 300 mB Pink Slime with Glass Pane. Pink Slime Ingot instead uses 1,000 mB with Iron and Gold. |
| Addons | Range tiers 0–11 extend supported areas. Speed, Efficiency, and Processing tiers 1 and 2 use different augment keys. A machine ordinarily accepts one per compatible type. Speed changes progress per tick, Efficiency shortens progress, and Processing tries up to two or three individually validated operations. |
| Side routing | Titanium configures separate inputs and outputs by relative face. Confirm rotation, the face mode and redstone state at the machine before changing unrelated machinery. |

### Farming and mob materials

The Plant Sower divides its working region into nine seed slots. The
Fertilizer forwards Bone Meal or Fertilizer to compatible plants.
The Gatherer collects crops and trees, produces Sludge, and can replant
with an Ether Gas buffer. Hydroponic Beds consume water or lava for
eligible crops and use small Ether Gas charges for accelerated growth,
harvest, and replant. Sludge Refiner uses 40 FE/t in Auram and has recipe
outputs defined in code. The power value printed in the manual is stale.

The Animal Feeder breeds compatible fed animals. The Baby Separator
transfers selected animals through its working area, and the Rancher
can milk adult cows and shear sheep. Sewers produce Sewage from animals
and can draw in loose experience. Composters turn Sewage into Fertilizer.
The Mob Crusher's normal mode supplies drops and Essence, and its
alternate mode trades away Essence for random looting. The Slaughter
Factory trades away normal drops and XP for Liquid Meat and Pink
Slime. Passive mobs yield more Pink Slime. Mechanical Dirt uses both
Liquid Meat and power with eligible mob spawn conditions. Connected
blocks can share inputs.

The handheld Mob Imprisonment Tool stores an eligible entity with its
data, and can release it. Locks and creature eligibility are native
checks. The Duplicator validates its captive, available Essence and
power, nearby population, and spawn conditions. The Wither Builder
uses four Soul Sand or native compatible soil and three skulls, but
requires a Supreme Frame and Nether Star to craft. An initial Wither
for the Ether Gas loop can therefore be assembled manually. A powered
Stasis Chamber holds and heals eligible entities in its working area.

### Industrial refinement and lasers

The Material StoneWork Factory starts with water and lava, power and a
configured generator mode. Successive processing slots can crush,
smelt or apply grid crafting, with recipes and output capacity validated.
The Resourceful Furnace has parallel smelting slots and produces Essence.
Dye Mixer, Potion Brewer, water and fluid handling machines, Block
Placer and Breaker, Spores Recreator, and Marine Fisher each have
separate inputs. The Fisher needs at least a 3×3 water surface under
it and charges 5,000 FE per operation. Normal block interactions
remain subject to the mod's own block checks.

The washing line combines supported raw ore and Liquid Meat to make
Raw Ore Meat, then ferments that fluid and sifts it with sand to produce
the ore's dust. The configured fermentation modes 2×, 3×, 4× and 5×
take 100, 900, 2,400 and 6,000 ticks respectively. The two late modes
add Pink Slime and Ether Gas respectively. Keep ore types separated
through the line and allow the selected batch to seal.

A Laser Drill needs an Ore or Fluid Laser Base in its target area and
pays 1,000 FE per configured pulse. A drill points toward the base.
Each pulse adds one unit of base progress. Multiple drills contribute
to that base and a base Efficiency Addon reduces the needed progress.
The base budget can be distinguished from drill cooldown, lenses from
fuel, and output slot sides from input. Ore recipes match biome and
selected depth. A matching dye lens adds weight, while other valid
ores can still roll. The base picks an output using Titanium's installed
item namespace preference before falling back to its first match.

The purple lens item `industrialforegoing:laser_lens10` is the
Fluid Laser Base catalyst for Ether Gas. Match the Wither to the base's
native entity box and keep its health above 5. A matched operation
deals 5 damage and yields 10 mB Ether Gas when accepted into the output
tank. The recipe's depth is −64 through 256, with the control limited
to −64 through 255. Stasis supplies a sustainable source when powered and
correctly placed. The installed Lava recipe uses the orange lens with
depth 5–20 in the listed Nether biomes. Use the configured recipe
view for other fluids.

### Logistics, power and equipment

Conveyors move items, entities and fluids. Items and entities can
follow slopes and fluids travel horizontally. Conveyor dye sets a
visual color, Glowstone speeds movement, and Plastic stops manual
pickup while on the belt. Upgrades provide Extraction, Insertion,
Detection, Bouncing, Dropping, Blinking and weighted Splitting.
Installation and filter editing have native container screens.
Transporters span one block of separation, match extraction and
insertion modes, and can layer item, fluid, and world logic. The
sending and receiving filters can limit flow and regulator mode
sets a retained amount. Speed and Efficiency Addons affect cadence and
batch size respectively. Black Hole Units and Tanks have tiered single
type capacity. The controller can aggregate compatible units whose
stored items and quantities remain on their component stacks.

The Bioreactor rewards multiple distinct compatible ingredients. The
installed formula is `((distinct - 1) × 18 + 93) × distinct + 2`
mB, giving 95 mB from one ingredient and 590 mB from four. It
consumes the same amount of water. The guide has older examples.
The Biofuel Generator supplies 160 FE/t and pauses fuel use while its
buffer is full. Biofuel also fuels Infinity
tools. The Mycelial network needs one active instance of each of the
16 native types. Five-tick activity and reservation are associated with
the generator and reactor's native placer UUID. The reactor can show
missing kinds with sneak-use, has 100 million FE capacity, and produces
25 million FE per tick when it has a valid operating set. Furnace,
Slimey, Culinary, Potion, Disenchantment, Ender, Explosive, Frosty,
Halitosis, Magma, Pink, Netherstar, Death, Rocket, Crimed and Meatallurgic
are separately registered and consume different fuel.

The four Essence enchanting machines apply, extract, sort or create
enchantments. The factory spends the Essence equivalent of 30 levels
and uses level 50 for its native enchant selection in this build. The Applicator uses Essence for anvil-like operations and the
Extractor can direct enchantments to a book or convert to Essence.
The Infinity Charger accepts compatible equipment and accelerates
parallel charging for native Infinity items. Infinity tiers are Poor at
0 FE, Common at 4 million, Uncommon at 16 million, Rare at 80 million,
Epic at 480 million, Legendary at 3.36 billion, and Artifact at the long
integer limit. The selected tier can be set lower. The stock Drill and
Saw pay per successful block. Biofuel takes precedence over FE and
Unbreaking affects native consumption. The Hammer and Trident have
different area attacks. The Launcher can use hand-capture equipment at
a distance through its mode. The Meat Feeder serves
stored meat to its bearer. The Infinity Nuke is an optional in-game
world interaction with a distinct arming sequence and native claim checks.

### Native evidence and integration boundaries

The installed native advancements are principally recipe unlocks.
A reliable progression integration needs evidence from actual paid
products and hand actions. `IndustrialProcessingTile` runs a checked
completion callback after power, capacity and recipe validation. A
Dissolution batch exposes the actual recipe, final item, and fluid.
`IndustrialWorkingTile` calls `work()` and uses the returned energy
and work amount to reset its progress. A work result can also represent
idle polling. For example, the Sower can spend 1/50 of its usual charge
while finding nothing to plant, and the Crusher can return a paid scan
without a killed mob. Use each eligible output or world mutation when
the generic result does not distinguish success from idle work.

A fueled Laser Drill and a successful base output are separate effects.
The ore base checks its output inventory. The fluid path can damage its
mob even when the output tank accepts nothing, so any production receipt
needs the accepted fill. Titanium's ordinary machine base lacks a
generic placer UUID. The Mycelial generators and reactor have their
own native UUID field. New attribution for general machinery must come
from an actual player placement or operator action. Existing-saves
catch-up can use exact held equipment and reliable craft stats. Any
machine work paid to a player needs attributable provenance and a repeat
budget. Keep the native input, capacity, redstone and protections at all
delivery points.

## Industrialist design

The Adapt line is `auram:industrialist` and uses the Dissolution
Chamber icon. Open the Journal route after holding the exact manual
in either hand, including its Akashic form, or beginning Industrial
Foregoing work. Pity Frame crafting, a placed starter machine and
reliable earlier crafting statistics provide independent discovery.
An ordinary manual elsewhere in the inventory and generic Titanium
activity do not enroll a player. Personal discovery stays available
after changing the held item. An administrator’s explicit unassignment
persists.

The chapter has a short central progression route from powered latex
to the four native frame tiers. Branches radiate from it for crop and
animal work, industrial refinement, processing and storage, generators,
Essence and enchanting, and Infinity equipment. Branch visibility
advances by the immediately completed prerequisites. The first
Advanced Frame uses Pink Slime from the Slaughter Factory. The first
Ether Gas uses a manually assembled Wither with the Fluid Laser Base
and Stasis Chamber, leaving Wither Builder as a later reward route.
Each branch labels exact inputs and describes how to check the result.
Independent electives cover machine choices such as dye, fluids, fishing,
storage and transport without requiring full completion for earlier
frame progression.

The two permanent Power capstones require actual Ether Gas and
Supreme Frame work, then actual output from the Mycelial Reactor.
The Advanced Frame and basic transport phases support equipment
options before either capstone. The Mycelial reactor route makes the
16 fuels readable as four groups and uses the native availability view
to find inactive generators. The Infinity route reaches an actual
charged tool job. Late capacity and prestige tools have their own
optional quests.

### Work attribution and XP

New machines use the placer UUID after a successful server-side
placement. An existing machine can be claimed for progression by an
eligible operator sneak-using it with the exact manual in the offhand
where normal block interaction is allowed. This is available only when
a machine has no recorded owner. Mycelial generators and reactors use
their native owner when it exists. Changing machine settings, visiting
the area, looking at a GUI, receiving a material by transport, and
standing near an unclaimed machine provide no processing XP.

Each qualifying result has a one-time durable receipt. Repeated
results use the shared per-player activity window across all of the
player's machines. The machine state persists through ordinary
Minecraft saves. The quest line can issue collection and hardware
receipts separately from paid native work. Owner lookup is limited to
committed operations or a perk's own processing step. Existing setups
do not need to be torn down to participate.

| Result family | Paid gameplay checks | First XP | Repeat XP and five-minute limit |
| --- | --- | ---: | --- |
| Starter work | Accepted Latex flow, actual rubber and Dissolution batches, individual Simple, Advanced and Supreme Frame outputs | 12–28 | 2–3 per successful batch, up to 34–42 |
| Crop and animal lines | Successful planting, harvesting, fertilizing, husbandry, Hydroponic work, usable Slaughter outputs and successful Mob Duplicator spawn | 12–20 | 2 per accepted operation, up to 32 per family |
| Refinery and utility | Material StoneWork, finished smelt, ore washing, fermentation, sieving, paid enchantments and other resolved recipe outputs | 13–18 | 2 per result, up to 30 per family |
| Extraction and logistics | Actual ore result or accepted Fluid Laser tank fill, item or fluid accepted by a Transporter, supported machine settings or upgrades | 14–24 | 2–3 per result, up to 30–42 |
| Power | Actual Bioreactor output, three distinct inputs as a separate receipt, real fuel use and accepted Mycelial generation | 15–30 | 2–3 per generation batch, up to 30–36 |
| Field equipment | Paid Infinity Drill or Saw block work, accepted Mob Imprisonment Tool capture and release | 14–18 | 2 per use, up to 32 per action family |

Apply the specific native hook where its base class reports an idle
result, a preview, or an unaccepted output as a successful visit.
Crafting ordinary hardware pays minor first-time XP after discovery.
Quest XP and Knowledge remain independent manual rewards.

### Ranked adaptations

Earn each unlock yourself. Each power takes one Power slot. Ranks cost 3, 3 and 4 Knowledge before discounts. To tap, sneak and left-click once.
 Existing saves keep the same IDs. Prior unlocks can carry over through the save upgrade. A party quest alone does not unlock a power.

#### Rubber Patch (`auram:industrialist/rubber_recovery`)

Produce Tiny Dry Rubber. Tap the wall beside a leak with a latex bucket. Tap the lower patch with shears to open or close it. Spray latex into a water leak to plug it.

At II, seal a leaking face up to three blocks square. At III, open a two-block passage that keeps water out.

One bucket per sheet. No cooldown.

#### Rescue Capsule (`auram:industrialist/chamber_timing`)

Capture an animal in a Mob Imprisonment Tool. Sneak and use the tool on an injured animal to put out fire, restore air and heal up to 2 health.

At II, tap a barrel with the empty tool to link or unlink it. Leave slot one free for the next rescue. At III, put wheat in slot two. Leave room in your pack for the tool to return at full health.

Stay within 64 blocks. At rank III, one wheat heals up to 4 health each second.

#### Floating Farm (`auram:industrialist/waterwise_beds`)

Grow a crop in a Hydroponic Bed. Tap the bed with one bowl to pack the crop, water and power. Use the tray on a block to replant. At III, tap a water tank with a bowl, then plant beside a dock. Leave room to your right for the rest of the row.

At II, grow the crop in a moving boat or cart. At III, unfold up to five trays from your pack over water and feed them from one tank.

Stay within 8 blocks of the moving chest boat or chest cart. Each growth step costs 1,000 FE and 10 mB water every five seconds. Stay within 64 blocks of the tank and row to keep watering. Keep the packed bowl out of crafting recipes.

#### Laser Prospectus (`auram:industrialist/laser_economy`)

Produce ore in an Ore Laser Base. Tap the base with a lens. Hold another offhand to compare. To set a switch, hold a stack of the target ore offhand instead. Read which ores a lens favors here at the current depth.

At II, compare two lenses at once. At III, swap the first lens with one in your pack when the base holds the target count.

No charge. Keep the spare lens in your pack and stay within 64 blocks of the base.

#### Field Refinery (`auram:industrialist/diverse_brew`)

Make Biofuel with three different ingredients. Tap a Bioreactor with an empty bucket. Tap any block with the canister and a tool offhand, or tap a machine with the canister alone. Tap a crafting table with an empty bucket for a field batch. Pack Biofuel into a portable tool charger.

At II, clip the charge to a machine for an emergency run. At III, brew a charge at a crafting table with three different crops and water from your pack.

A bucket holds 40,000 FE. A field batch uses one water bucket and yields 15,560 FE. Empty the canister before using the bucket in recipes.

#### House Call (`auram:industrialist/freight_batching`)

Deliver items with an Item Transporter. Tap the Transporter with a feather to link the barrel on its output. Tap elsewhere with the feather to call a packed shulker box. Tap with a packed box to return it.

At II, return a shulker box with your haul. At III, place an empty box with a feather offhand to move the contents into it. The original box stays in the barrel.

Use the first barrel slot. Stay within 64 blocks.

#### Tunnel Stride (`auram:industrialist/charge_recovery`)

Mine a block with an Infinity Drill or Saw. Tap with the drill and a torch offhand to stop one block before a fluid pocket. Tap again to switch it off.

At II, carry cobblestone offhand to lay a floor and bridge gaps. At III, face the slope and tap with the armed drill and cobblestone offhand to cut up to three steps uphill and seal exposed fluid.

Normal drill cost plus one cobblestone per block placed.

### Reward gates

The Common roll follows early paid rubber work. Plastic ×4, Tiny
Dry Rubber ×9, Iron Gear ×2 and Conveyor ×8 match the first automated
materials and can be used immediately. The Rare roll follows an
Advanced Frame, native Pink Slime, and actual Dissolution work.
Pink Slime Ingots ×2, a Range Addon III, an Efficiency Addon I and
Item Transporters ×4 extend the established production line. Preserve
the two addon's actual Titanium augment tags. The Epic roll follows
the active Mycelial Reactor capstone and Supreme Frame work. A Range
Addon IX, a Processing Addon II, a Supreme Black Hole Tank and
Netherite Ingots ×2 support the late factory. Preserve native
augment tags there as well. Fixed Ether Gas and Mycelial rewards will
be specified by the authored quest ledger.

| Table | Entry and quantity | Weight | Earliest safe equipment or output |
| --- | --- | ---: | --- |
| Common | Plastic ×4 | 5 | Nine paid Tiny Dry Rubber per Dry Rubber, then smelt |
| Common | Tiny Dry Rubber ×9 | 3 | Already produced by the Latex Processing Unit |
| Common | Iron Gear ×2 | 4 | Ordinary crafting with iron |
| Common | Conveyors ×8 | 3 | First plastic and ordinary metals |
| Rare | Pink Slime Ingot ×2 | 5 | Slaughter Factory fluid and a productive Chamber |
| Rare | Range Addon III ×1 | 4 | Latex and routine Chamber supplies |
| Rare | Efficiency Addon I ×1 | 3 | Latex, Gold Gears and Blaze Rods in the Chamber |
| Rare | Item Transporters ×4 | 4 | Pity Frame, Ender Pearl and Gold |
| Epic | Range Addon IX ×1 | 3 | Diamonds and Latex in the Chamber |
| Epic | Processing Addon II ×1 | 4 | Diamond Gears and ordinary machine components in the Chamber |
| Epic | Supreme Black Hole Tank ×1 | 2 | Supreme Frame, Eyes, Ender Pearls, Buckets and Plastic |
| Epic | Netherite Ingots ×2 | 3 | Required for the Supreme Frame and Reactor recipes |

The 32 Industrial Foregoing Tips are under
`minecraft/kubejs/assets/auram/tips/industrialforegoing`. They
cover early setup, settings and troubleshooting, freight, late fuel,
and Infinity controls.

## Quest ledger

| Order | Dependencies | Personal proof or hardware | XP / Knowledge / Power | Supplies | Reference |
| --- | --- | --- | --- | --- | --- |
| Open the Factory Manual (`7AB3000000000100`) | — | `discovery` | 12 / 1 / 0 | — | Native Manual recipe and Auram Tome morph |
| Make a Pity Frame (`7AB3000000000200`) | Open the Factory Manual | `industrialforegoing:machine_frame_pity` | 13 / 2 / 0 | — | machine_frame_pity recipe |
| Tap the First Log (`7AB3000000000300`) | Make a Pity Frame | `work/latex` | 15 / 2 / 0 | — | Fluid Extractor manual and native log recipes |
| Keep a Water Reserve (`7AB3000000000400`) | Tap the First Log | `industrialforegoing:water_condensator` | 13 / 2 / 0 | — | Water Condensator manual |
| Press Tiny Dry Rubber (`7AB3000000000500`) | Tap the First Log | `work/rubber` | 17 / 2 / 0 | Common roll | LatexProcessingUnitTile and pack machine-core config |
| Make the First Plastic (`7AB3000000000600`) | Press Tiny Dry Rubber | `industrialforegoing:plastic` | 14 / 2 / 0 | — | dryrubber and plastic recipes |
| Build a Batch Station (`7AB3000000000700`) | Make the First Plastic | `industrialforegoing:dissolution_chamber` | 15 / 2 / 0 | — | Dissolution Chamber manual and machine-core config |
| Pay for a Simple Frame (`7AB3000000000800`) | Build a Batch Station | `frame/simple` | 20 / 3 / 0 | — | simple_machine_frame recipe |
| Fit the Right Addon (`7AB3000000000900`) | Pay for a Simple Frame | `industrialforegoing:range_addon3`, `industrialforegoing:speed_addon_1`, `industrialforegoing:efficiency_addon_1` | 16 / 2 / 0 | — | Addons manual and Dissolution addon recipes |
| Press an Advanced Frame (`7AB3000000000A00`) | Pay for a Simple Frame | `frame/advanced` | 24 / 3 / 0 | Rare roll | advanced_machine_frame recipe |
| Press a Supreme Frame (`7AB3000000000B00`) | Press an Advanced Frame | `frame/supreme` | 28 / 4 / 0 | — | supreme_machine_frame recipe |
| Commission the Deep Well (`7AB3000000000C00`) | Press a Supreme Frame | `laser/ether`, `frame/supreme`, `farm/hydroponic` | 33 / 5 / 1 | Laser Drill ×1, industrialforegoing:plastic ×12 | Native Fluid Laser, Supreme Frame and Hydroponic operation |
| Lay Out the Crop Grid (`7AB3000000000D00`) | Open the Factory Manual | `farm/sow` | 16 / 2 / 0 | — | Plant Sower manual and native successful plant |
| Gather a Crop and Its Sludge (`7AB3000000000E00`) | Lay Out the Crop Grid | `farm/gather` | 17 / 2 / 0 | — | Plant Gatherer and Sludge manual |
| Supply a Fertile Row (`7AB3000000000F00`) | Lay Out the Crop Grid | `farm/fertilize` | 14 / 2 / 0 | — | Plant Fertilizer manual |
| Find a Use for Sludge (`7AB3000000001000`) | Gather a Crop and Its Sludge | `work/sludge` | 16 / 2 / 0 | — | Sludge Refiner manual and machine-resource-production config |
| Run a Hydroponic Bed (`7AB3000000001100`) | Gather a Crop and Its Sludge | `farm/hydroponic` | 19 / 3 / 0 | — | Hydroponic Bed manual and work logic |
| Start a Managed Pen (`7AB3000000001200`) | Lay Out the Crop Grid | `farm/breed` | 16 / 2 / 0 | — | Animal Feeder manual |
| Sort the New Arrivals (`7AB3000000001300`) | Start a Managed Pen | `farm/separate` | 14 / 2 / 0 | — | Animal Baby Separator manual |
| Keep the Animals Working (`7AB3000000001400`) | Start a Managed Pen | `farm/ranch` | 14 / 2 / 0 | — | Animal Rancher manual |
| Collect the Pen’s Runoff (`7AB3000000001500`) | Start a Managed Pen | `farm/sewage` | 14 / 2 / 0 | — | SewerTile and Sewage manual |
| Return Fertilizer to the Crops (`7AB3000000001600`) | Collect the Pen’s Runoff | `work/compost` | 16 / 2 / 0 | — | Sewage Composter and Fertilizer manual |
| Make Meat and Pink Slime (`7AB3000000001700`) | Lay Out the Crop Grid | `farm/slaughter` | 18 / 3 / 0 | — | Slaughter Factory and Pink Slime manual |
| Draw the Pink Slime (`7AB3000000001800`) | Make Meat and Pink Slime | `farm/pink` | 18 / 2 / 0 | — | ModuleCore Pink Slime fluid and Dissolution recipes |
| Feed a Mechanical Mob Floor (`7AB3000000001900`) | Make Meat and Pink Slime | `industrialforegoing:mechanical_dirt` | 14 / 2 / 0 | — | Mechanical Dirt manual and Dissolution recipe |
| Turn a Mob Fall into Essence (`7AB3000000001A00`) | Make Meat and Pink Slime | `farm/crush` | 18 / 3 / 0 | — | Mob Crusher manual and native kill paths |
| Start a New Mob Population (`7AB3000000001B00`) | Turn a Mob Fall into Essence | `farm/duplicate` | 20 / 3 / 0 | — | Mob Duplicator manual and accepted spawn |
| Let the Builder Place the Pattern (`7AB3000000001C00`) | Commission the Deep Well | `industrialforegoing:wither_builder` | 18 / 2 / 0 | — | Wither Builder recipe and manual |
| Set up Material StoneWork (`7AB3000000001D00`) | Open the Factory Manual | `work/stonework` | 17 / 2 / 0 | — | Material StoneWork Factory manual and stonework_generate recipes |
| Operate a Parallel Furnace (`7AB3000000001E00`) | Set up Material StoneWork | `work/smelt` | 14 / 2 / 0 | — | Resourceful Furnace manual |
| Close a Block Handling Loop (`7AB3000000001F00`) | Set up Material StoneWork | `work/break`, `work/place` | 18 / 2 / 0 | — | Block Placer and Block Breaker manual |
| Move Source Blocks (`7AB3000000002000`) | Set up Material StoneWork | `work/collect_fluid`, `work/place_fluid` | 17 / 2 / 0 | — | Fluid Collector and Placer native work |
| Stock a Marine Fisher (`7AB3000000002100`) | Set up Material StoneWork | `work/fish` | 16 / 2 / 0 | — | Marine Fisher manual and native loot insertion |
| Blend the Dye Inputs (`7AB3000000002200`) | Set up Material StoneWork | `work/dye` | 14 / 2 / 0 | — | Dye Mixer manual |
| Copy a Fungal Crop (`7AB3000000002300`) | Set up Material StoneWork | `work/spores` | 14 / 2 / 0 | — | Spores Recreator manual |
| Wash Raw Ore in Liquid Meat (`7AB3000000002400`) | Set up Material StoneWork | `work/wash` | 17 / 2 / 0 | — | Washing Factory manual and native process |
| Ferment the Ore Meat (`7AB3000000002500`) | Wash Raw Ore in Liquid Meat | `work/ferment` | 18 / 3 / 0 | — | FermentationStationTile and pack processing times |
| Sieve Out the Ore Dust (`7AB3000000002600`) | Ferment the Ore Meat | `work/sieve` | 19 / 3 / 0 | — | Fluid Sieving Machine manual and native process |
| Link a Laser Drill to a Base (`7AB3000000002700`) | Set up Material StoneWork | `laser/pulse` | 19 / 3 / 0 | — | LaserDrillTile.work and pack config |
| Recover a Real Laser Ore (`7AB3000000002800`) | Link a Laser Drill to a Base | `laser/ore` | 21 / 3 / 0 | — | Ore Laser Base manual and native result |
| Tune a Fluid Laser Base (`7AB3000000002900`) | Link a Laser Drill to a Base | `industrialforegoing:fluid_laser_base` | 16 / 2 / 0 | — | Fluid Laser Base manual and lava recipe |
| Hold a Working Target (`7AB3000000002A00`) | Tune a Fluid Laser Base | `work/stasis` | 18 / 3 / 0 | — | Stasis Chamber manual and native entity work |
| Draw Ether Gas from a Wither (`7AB3000000002B00`) | Hold a Working Target | `laser/ether` | 25 / 4 / 0 | — | ether_gas recipe, FluidLaserBaseTile and Stasis Chamber |
| Lay a Conveyor Line (`7AB3000000002C00`) | Open the Factory Manual | `industrialforegoing:conveyor` | 13 / 2 / 0 | — | Conveyors manual |
| Give the Belt Sources and Sinks (`7AB3000000002D00`) | Lay a Conveyor Line | `industrialforegoing:conveyor_extraction_upgrade`, `industrialforegoing:conveyor_insertion_upgrade` | 15 / 2 / 0 | — | Conveyor Upgrades manual |
| Sense and Split a Delivery (`7AB3000000002E00`) | Give the Belt Sources and Sinks | `industrialforegoing:conveyor_detection_upgrade`, `industrialforegoing:conveyor_splitting_upgrade` | 15 / 2 / 0 | — | Conveyor Detection and Splitting manual |
| Route Up, Down, or Across (`7AB3000000002F00`) | Give the Belt Sources and Sinks | `industrialforegoing:conveyor_bouncing_upgrade`, `industrialforegoing:conveyor_dropping_upgrade`, `industrialforegoing:conveyor_blinking_upgrade` | 16 / 2 / 0 | — | Conveyor Bouncing, Dropping and Blinking manual |
| Transfer a Stack Between Inventories (`7AB3000000003000`) | Lay a Conveyor Line | `transport/items` | 17 / 3 / 0 | — | Item Transporter manual and executed insertion |
| Transfer a Fluid Between Tanks (`7AB3000000003100`) | Transfer a Stack Between Inventories | `transport/fluid` | 16 / 2 / 0 | — | Fluid Transporter manual and accepted tank fill |
| Move an Item into or out of the World (`7AB3000000003200`) | Transfer a Stack Between Inventories | `industrialforegoing:world_transporter_type` | 14 / 2 / 0 | — | World Transporter manual |
| Copy a Working Machine Layout (`7AB3000000003300`) | Transfer a Stack Between Inventories | `transport/settings` | 17 / 2 / 0 | — | MachineSettingCopier.useOn |
| Bring Bulk Fluids Under Control (`7AB3000000003400`) | Lay a Conveyor Line | `industrialforegoing:pity_black_hole_tank`, `industrialforegoing:pity_black_hole_unit` | 15 / 2 / 0 | — | BlackHoleUnitTile, BlackHoleTankTile and native recipes |
| Grow the Buffers with the Factory (`7AB3000000003500`) | Bring Bulk Fluids Under Control | `industrialforegoing:simple_black_hole_tank`, `industrialforegoing:advanced_black_hole_unit` | 17 / 2 / 0 | — | Black Hole tier recipes |
| Consolidate Black Hole Storage (`7AB3000000003600`) | Grow the Buffers with the Factory | `frame/supreme`, `industrialforegoing:black_hole_controller` | 20 / 3 / 0 | — | Black Hole Controller and Supreme recipe |
| Start the Factory Power (`7AB3000000003700`) | Open the Factory Manual | `power/pitiful` | 14 / 2 / 0 | — | Pitiful Generator manual and config |
| Brew the First Biofuel (`7AB3000000003800`) | Start the Factory Power | `power/biofuel` | 16 / 2 / 0 | — | Bioreactor manual and actual formula |
| Brew from Three Different Inputs (`7AB3000000003900`) | Brew the First Biofuel | `power/diverse` | 18 / 3 / 0 | — | BioReactorTile and actual output |
| Use Biofuel for a Real Load (`7AB3000000003A00`) | Brew the First Biofuel | `power/burn_biofuel` | 17 / 2 / 0 | — | Biofuel Generator manual and native production |
| Fuel the First Four Mycelial Generators (`7AB3000000003B00`) | Use Biofuel for a Real Load | `industrialforegoing:mycelial_furnace`, `industrialforegoing:mycelial_culinary`, `industrialforegoing:mycelial_frosty`, `industrialforegoing:mycelial_crimed` | 18 / 2 / 0 | — | Four native Mycelial fuel classes |
| Fuel the Arcane Mycelial Group (`7AB3000000003C00`) | Use Biofuel for a Real Load | `industrialforegoing:mycelial_potion`, `industrialforegoing:mycelial_disenchantment`, `industrialforegoing:mycelial_ender`, `industrialforegoing:mycelial_halitosis` | 18 / 2 / 0 | — | Four native Mycelial fuel classes |
| Fuel the Demanding Mycelial Group (`7AB3000000003D00`) | Use Biofuel for a Real Load | `industrialforegoing:mycelial_explosive`, `industrialforegoing:mycelial_rocket`, `industrialforegoing:mycelial_magma`, `industrialforegoing:mycelial_netherstar` | 18 / 2 / 0 | — | Four native Mycelial fuel classes |
| Fuel the Livestock Mycelial Group (`7AB3000000003E00`) | Use Biofuel for a Real Load | `industrialforegoing:mycelial_slimey`, `industrialforegoing:mycelial_pink`, `industrialforegoing:mycelial_death`, `industrialforegoing:mycelial_meatallurgic` | 18 / 2 / 0 | — | Four native Mycelial fuel classes |
| Bring the Mycelial Grid Online (`7AB3000000003F00`) | Fuel the Livestock Mycelial Group | `frame/supreme`, `power/reactor` | 37 / 5 / 1 | Pink Mycelial Generator ×1, industrialforegoing:plastic ×24, Epic roll | MycelialDataManager and MycelialReactorTile |
| Set up an Essence Bench (`7AB3000000004000`) | Open the Factory Manual | `work/enchant` | 18 / 2 / 0 | — | Enchantment Factory manual |
| Use Essence to Apply a Book (`7AB3000000004100`) | Set up an Essence Bench | `work/apply` | 16 / 2 / 0 | — | Enchantment Applicator manual |
| Extract an Enchantment into a Book (`7AB3000000004200`) | Set up an Essence Bench | `work/extract` | 15 / 2 / 0 | — | Enchantment Extractor manual |
| Sort Gear by Enchantment (`7AB3000000004300`) | Extract an Enchantment into a Book | `work/sort` | 15 / 2 / 0 | — | Enchantment Sorter manual |
| Steady a Potion Batch (`7AB3000000004400`) | Set up an Essence Bench | `work/potion` | 16 / 2 / 0 | — | Potion Brewer manual and native process |
| Count What Is in the Pen (`7AB3000000004500`) | Set up an Essence Bench | `industrialforegoing:mob_detector` | 13 / 2 / 0 | — | Mob Detector manual |
| Move a Creature in a Tool (`7AB3000000004600`) | Open the Factory Manual | `tools/capture` | 15 / 2 / 0 | — | Mob Imprisonment Tool manual and native capture |
| Release the Captured Creature (`7AB3000000004700`) | Move a Creature in a Tool | `tools/release` | 15 / 2 / 0 | — | MobImprisonmentToolItem.release |
| Build an Infinity Charger (`7AB3000000004800`) | Move a Creature in a Tool | `industrialforegoing:infinity_charger` | 17 / 2 / 0 | — | Infinity Charger manual and InfinityTier |
| Pay for an Infinity Mining Job (`7AB3000000004900`) | Build an Infinity Charger | `tools/mining` | 22 / 3 / 0 | — | Infinity Drill and Saw native paid mining |
| Clear a Tree with the Infinity Saw (`7AB3000000004A00`) | Pay for an Infinity Mining Job | `tools/saw` | 17 / 2 / 0 | — | Infinity Saw and TreeCache |
| Tune the Infinity Combat Tools (`7AB3000000004B00`) | Pay for an Infinity Mining Job | `industrialforegoing:infinity_hammer`, `industrialforegoing:infinity_trident` | 19 / 2 / 0 | — | Infinity Hammer and Infinity Trident manual |
| Operate the Infinity Launcher (`7AB3000000004C00`) | Move a Creature in a Tool | `industrialforegoing:infinity_launcher` | 17 / 2 / 0 | — | Infinity Launcher manual |
| Make the Factory Portable (`7AB3000000004D00`) | Build an Infinity Charger | `industrialforegoing:meat_feeder` | 18 / 2 / 0 | — | Infinity Backpack and Meat Feeder manual |
| Study the High-End Infinity Catalog (`7AB3000000004E00`) | Tune the Infinity Combat Tools | `frame/supreme`, `industrialforegoing:infinity_nuke` | 19 / 2 / 0 | — | Infinity Nuke guide and Dissolution recipe |

The Journal awards 1346 Industrialist XP, 180 Knowledge, and 2 Power across the chapter.

## Journal review

The background client verified that an undiscovered chapter is hidden.
A held Akashic version of the manual reveals the [entry](industrialforegoing/industrialist-welcome.png)
and the immediate routes. The [fit overview](industrialforegoing/industrialist-overview.png)
shows all 78 nodes after the fixture reveals the branches.
The [workshop zoom](industrialforegoing/industrialist-workshop.png) shows the
resource and logistics routes. The [laser detail](industrialforegoing/industrialist-detail.png)
shows the bullets, two heading colors, task icon and Industrialist
reward icon. The final layout keeps the main route visible through
its actual paid milestones, with no visible line crossings.
The client loaded all 25 new Tips entries alongside 81 existing tips.

## Native verification before the redesign

AuramCore 1.0.149 passed 132 unit tests. An isolated Forge 47.4.10
server loaded nine chapters, 509 quests, and 27 reward tables with
Industrial Foregoing 3.5.21 and Titanium 3.8.32. The fixture used
ordinary server player profiles, real machines and recipes, and
registered stock for collection requirements.

The server verified first-time and returning-player discovery, the
held and Akashic versions of the exact manual, all 78 quest objectives,
the three manual reward rolls, and both Adapt Power capstones. Shared
party completion paid rewards independently and stopped repeated
claims. A teammate could claim XP after discovering Industrialist
personally. The server checked all three ranks of all seven adaptations
against the native operation and capped recurring freight XP while
ordinary transfers continued.

Native outputs included all three machine frames, accepted rubber and
Hydroponic charges, placed and broken blocks, crop and animal products,
Essence enchanting, ore washing and sieving, Dye Mixer and Spores
Recreator batches, and cooked Biofuel. The tests also ran a linked Ore
Laser, extracted 10 mB of Ether Gas from a captive Wither, ran every
Mycelial generator with its own fuel, measured the reactor output, and
checked actual charged Infinity Drill and Saw work. Existing machines
could be commissioned with the manual, and an already owned machine
kept its owner.

The muted background client rendered the Journal and loaded all 25
tips with the production jar. The disposable integrated client hit a
Forge NightConfig cast during shutdown after the visual checks.
Dedicated server persistence was verified separately.
A clean restart retained discovery, personal receipts, machine
ownership, Rubber Recovery rank III, both Power claims, and a
different player's deliberate skill unassignment.
