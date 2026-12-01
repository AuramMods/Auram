# Dune origin progression

[Origin → Dune](../../../minecraft/config/ftbquests/quests/chapters/origin_dune.snbt)
appears for players who selected Dune. It uses the [Atum realm
chapter](../../../minecraft/config/ftbquests/quests/chapters/dimension_arid.snbt)
and the existing [Create](../create.md) and
[Immersive Engineering](../immersiveengineering.md) chapters.

## Installed gameplay and local supply

- **Atum 2.3.5** on Forge 1.20.1. Atum's pyramid structure has a burial chamber
  with a sarcophagus. The native `QuandaryBlock.Helper.canSpawnPharaoh` checks
  four Nebu Torches on its markers. A coal or charcoal and a Nebu Nugget yield
  four torches. The native Pharaoh death opens the sarcophagus. Auram's
  `dimensions/arid/pharaoh` advancement records an Atum player's kill.
- **Create 6.0.8**. The native Andesite Alloy mixing recipe takes one Andesite
  and one Iron Nugget. Papyrus makes Paper for Sand Paper. Six Linen Cloth
  substitute for six Dried Kelp in a Belt Connector. Copper and Zinc Ingots yield two Brass in a heated Basin.
  The quest supplies one occupied Blaze Burner after a successful mixing batch
  so the route can start in Atum. A Brass Hand takes four sheets. The native
  Precision Mechanism recipe loops a Cogwheel, Large Cogwheel and Iron Nugget
  five times on a Gold Sheet. Auram credits the owner of a Deployer on a Belt
  when the successful result commits. Inspect the Mixer, Basin and Sequenced
  Assembly Ponder scenes for setup. Atum already has the required ores.
- **Immersive Engineering 10.2.0-183**. The Engineer's Manual entries for Coke
  Oven, Crude Blast Furnace, Water Wheel and Metal Press show their formation
  and operation. Each furnace is a 27-block cube. The Coke Oven yields Coal
  Coke and Creosote. Iron plus Coal Coke yields Steel and Slag in the Blast
  Furnace. The Metal Press with a Plate Mold and power above it can process
  one Iron Ingot into a plate. Auram records finished batches for the machine
  owner. The Plate Mold uses three Steel Plates and Wirecutters.
- The [local recipes](../../../minecraft/kubejs/data/auram/recipes/origin/dune)
  keep the original IE brick yields of three per craft. Coke Bricks can use
  Atum Limestone in the center. Blast Bricks can use four White Ceramic and
  one Nebu Torch where the native recipe takes Nether Bricks and Magma.
  The Atum Quern turns Marl into Clay Balls, and the Atum Kiln turns Marl into
  White Ceramic. The Metal Press's piston can take Cracked Limestone in
  place of cobblestone. Atum supplies redstone, coal, wood, water and iron for
  the machinery and its power source. Papyrus also supplies the paper for
  the mold blueprint.

## Travel gate

```mermaid
flowchart TD
  Start[From the Lower Deck] --> Mix[Put the Gears to Work]
  Start --> Coke[Fire the Coke Oven]
  Start --> Pyramid[Beneath the Dunes]
  Mix --> Precision[A Line in Brass]
  Coke --> Press[Steel Under Pressure]
  Precision --> Workshop[A Workshop of Your Own]
  Press --> Workshop
  Pyramid --> Pharaoh[Wake the Pharaoh]
  Workshop --> Travel[Beyond the Sand Sea]
  Pharaoh --> Travel
```

Accept either the player's own `work/precision` receipt or the
`work/blast_furnace` and `work/metal_press` receipts. Later receipts can
catch up the tutorial steps on existing saves. The Pharaoh's credit
persists through the existing Atum realm advancement. The credited killer
earns progress, so a party can visit another pyramid for a second victory.

The automatic reward grants dimensional travel to the individual player
whose receipts qualify. Cross-dimension portal and teleport checks use
the same origin flag as Arcane and Hellscape. The normal Atum portal uses a
limestone-brick frame and a Scarab dropped into the water. Existing Mod
and Realm chapters handle Adapt XP, adaptations and reward tables.

## Verification

An isolated Forge server loaded the installed Atum, Create and Immersive
Engineering releases, the new chapter and all six quest links. The fixture
matched all five local recipes through the native recipe manager, summoned
Pharaohs from sarcophagi and earned the actual kill advancement. It exercised
both workshop branches from saved receipts, a boss-first run, denied early
travel, personal party catch-up, real FTB Essentials teleports and reconnect
persistence.

A fresh survival run and a rendered Journal inspection still need an in-game
QA pass.
