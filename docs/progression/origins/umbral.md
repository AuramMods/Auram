# Umbral origin progression

[Origin → Umbral](../../../minecraft/config/ftbquests/quests/chapters/origin_umbral.snbt)
appears for the Umbral origin. The chapter links to the installed
[Applied Energistics 2](../appliedenergistics2.md) and [Ender IO](../enderio.md)
progression chapters and [The Midnight Realm](../../../minecraft/config/ftbquests/quests/chapters/dimension_umbral.snbt).

## Native milestones

- **AE2 15.4.10.** The AE2 Guide covers the Charger, Meteorite Compass,
  Mysterious Cube, Inscriber, and cells. The pack already places AE2
  meteorites in the Midnight. Native Inscriber recipes make Silicon dust
  precursors and finished processors. The 4k component uses three 1k
  components, a Calculation Processor, Quartz Glass, and Redstone.
- **Working storage.** A powered Crafting Terminal in the Midnight must
  complete a real insertion and extraction while its grid includes an
  active ME Drive with a mounted item cell of at least 4,096 bytes.
  The transfer belongs to the person operating the terminal. Simulations,
  standalone inventories, 1k-only grids, and fluid storage alone do not
  satisfy the gate. This lets players operate a shared grid and record
  their own work.
- **Ender IO 8.2.25-beta.** The installed `conductive_alloy_ingot` recipe
  takes Iron and Copper and returns two ingots for 3,200 FE.
  `energetic_alloy_ingot` takes Conductive Alloy, Gold and Redstone and
  returns two ingots for 4,800 FE. The SAG Mill accepts both kinds of
  coal, including Charcoal, for Powdered Coal. The Energetic Alloy and
  Powdered Coal feed the Double-Layer Capacitor.
- **Working machinery.** The gate uses the existing records for successful
  SAG Mill output, a completed Energetic Alloy recipe and accepted FE
  conduit delivery. They belong to the eligible machine owner and remain
  available after the output is consumed.
- **The Midnight 0.6.7.** The installed realm has a Hunter, with no registered
  Rift Guardian encounter. Existing Auram realm advancements track reaching
  a Midnight cavern and killing a Hunter in the Midnight. Umbral requires
  both. The Forgotten Library remains an optional Realm excursion linked
  from the Hunter quest.

## Local supply

Newly generated Midnight chunks have iron, copper, gold, redstone, diamond,
gravel and quartz deposits. The pack's existing Midnight drops still offer
quartz, Certus Quartz and Grains of Infinity. Nightstone supplies Cobblestone.
Ender IO fire crafting on Nightstone yields Grains of Infinity and leaves
Cobbled Deepslate. The local binder recipe uses Midnight sand and dirt
with gravel. Native Midnight tables work in a Crafting Terminal recipe.
The cavern quest gives five Obsidian, two Slime Balls and two Flint for the
first machines.

## Travel gate

```mermaid
flowchart TD
  Start[A Light in the Vigilant Forest] --> Inscriber[Circuitry from the Sky]
  Start --> Smelter[A Furnace in the Dark]
  Start --> Cavern[Below the Forest]
  Inscriber --> Storage[A Working ME Archive]
  Smelter --> Workshop[A Workshop Under Power]
  Cavern --> Hunter[Stand Against the Hunter]
  Hunter --> Travel[Beyond the Gloom]
  Storage --> Travel
  Workshop --> Travel
```

The automatic reward verifies all milestones for the claimant. Party
completion can reveal the final quest, and party members receive travel
individually as they complete their own work. The reward opens portals and
cross-dimension teleports and uses the same durable travel flag as the
other completed origins. The Materia and Realm chapters supply their
usual Adapt XP, adaptations and reward tables.

## Verification

An isolated Forge server loaded all three installed mods, the four new
recipes and the ore features for the starting biome. A native powered ME
grid with a Crafting Terminal rejected both a 1k cell and simulated moves
for origin credit. Successful 4k insertion and extraction qualified each
operator separately. The test used native Hunter deaths, a cavern
advancement fixture, and Ender IO's completed-job and accepted-route
callbacks. It verified missing branches, party catch-up, blocked portal
events, actual FTB Essentials teleports after qualification, and
persistence through reconnect.

The Journal layout and the length of a fresh survival playthrough still
need an in-game pass.
