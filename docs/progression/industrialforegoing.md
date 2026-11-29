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
enchantments. A factory uses enough Essence for a native level-30
operation. The Applicator uses Essence for anvil-like operations and the
Extractor can direct enchantments to a book or convert to Essence.
The Infinity Charger accepts compatible equipment and accelerates
parallel charging for native Infinity items. Infinity tiers are Poor at
0 FE, Common at 4 million, Uncommon at 16 million, Rare at 80 million,
Epic at 480 million, Legendary at 3.36 billion, and Artifact at the long
integer limit. The selected tier can be set lower. The stock Drill and
Saw pay per successful block. Biofuel takes precedence over FE and
Unbreaking affects native consumption. The Hammer and Trident have
different area attacks. The Launcher can use hand-capture equipment at
a distance through its mode. The Backpack stores and optionally routes
items, plus Biofuel, Essence and Liquid Meat. The Meat Feeder serves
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
after changing the held item, and a deliberate unassignment is
institutional administration rather than a new discovery.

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

Each adaptation has three ranks, initial cost 1, and base rank cost 2.
The matching receipt is personal and must precede a purchase.

| Adaptation | Native unlock | Rank I / II / III |
| --- | --- | --- |
| Rubber Recovery | Produce actual Tiny Dry Rubber | Saves 25 / 50 / 75 mB Latex per completed batch. The native readiness check and water cost still apply. |
| Chamber Timing | Finish a real Dissolution batch | Shortens the native recipe interval by 5 / 10 / 15%, with compatible speed and efficiency augments. The batch still needs its ingredients, fluid and result space. |
| Waterwise Beds | Complete productive work in a Hydroponic Bed | Saves 1 / 2 / 3 mB of the 10 mB water or lava charge on applicable paid growth or harvest. |
| Laser Economy | Produce ore from a functioning Laser Base | Saves 5 / 10 / 15% of the charge actually spent by an owned Drill after an accepted pulse. |
| Diverse Brew | Produce Biofuel from at least three distinct native inputs | Gives 5 / 10 / 15% extra Biofuel on qualifying diverse runs, bounded by its real tank space. |
| Freight Batching | Deliver items through a real Item Transporter | Increases the source batch by 1 / 2 / 3 items. Delivery still checks filters, regulator limits and the destination's ability to receive. |
| Charge Recovery | Break at least one block in a paid Infinity Drill or Saw operation | Returns 5 / 10 / 15% of FE or 1 / 2 / 3 mB Biofuel spent per paid block, leaving at least one unit spent and honoring Unbreaking. |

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
