# Extreme Reactors progression in Auram

## Installed version and sources

Auram carries Extreme Reactors 2.0.97 and ZeroCore 2.1.48 on Forge 1.20.1. The mod IDs are `bigreactors` and `zerocore`. The installed files match the published files byte for byte. The SHA-256 values are `c4845fa43e25a2b91995ab57bd0e45c90e20592e2dc5a15f0c7b2a5ee6e350d1` and `ea131b92aadbe093d163d16b75c82ffd63952e6ed96736c4afe1dc8bb86ed766` respectively. Their Curse Maven coordinates are `extreme-reactors-250277:7344727` and `zerocore-247921:7344725` under `curse.maven`. The release updated ZeroCore and avoided unnecessary chunk loads during multiblock validation. [Extreme Reactors 2.0.97](https://www.curseforge.com/minecraft/mc-mods/extreme-reactors/files/7344727) · [ZeroCore 2.1.48](https://www.curseforge.com/minecraft/mc-mods/zerocore/files/7344725)

The closest public source revision on the author's 1.20 branch is the 2.0.96 release commit. This chapter uses its names and code comments as context. The installed 2.0.97 bytecode, recipes, tags and handbook determine behavior where they differ. [Extreme Reactors 1.20 reference source](https://github.com/ZeroNoRyouki/ExtremeReactors2/tree/001510e497a13dd01ee141996bf9548ed5f3d3c0)

**The Extreme Book** is the installed Patchouli `patchouli:guide_book` with string tag `"patchouli:book":"bigreactors:erguide"`. It has 71 English entries in 15 categories, including machine diagrams and separate instructions for each port. The mod ships 175 recipe files and no Tips. Recipe-unlock advancements mean discovery of crafting recipes and are weak evidence of having operated a machine. The guide recipe places a Yellorium Ingot above a Book. Patchouli and Akashic Tome are available in Auram.

## Native progression research

| System | Progression and native evidence |
| --- | --- |
| Ores and supply | Mine Yellorite or Deepslate Yellorite in the Overworld and smelt the ore or Raw Yellorium. For Graphite smelt coal or charcoal. Benitoite is from the Nether and Anglesite is from the End. Keep a fuel reserve before committing Yellorium to the frame and control hardware. Thermal can pulverize the supported ores and ingots through installed conditional recipes. |
| Basic reactor | The handbook shows a 3 × 3 × 3 starter with a center Fuel Rod, Control Rod directly above it, Controller, Solid Access Port, and active FE tap. Fill edges and corners with Casing and use Glass only on eligible faces. Basic stops at 5 × 5 × 5. The assembled Controller shows fuel, waste, heat and output. Input takes Yellorium through the Solid Access Port. A compatible adjacent FE recipient receives power from an active tap. A passive tap needs an external extractor. The native reactor update pays fuel in the FuelContainer, puts generated FE into a bounded buffer, and subsequently distributes power. |
| Controls and moderation | Control Rod insertion reduces irradiation. Graphite and other valid moderators fill interior space around Fuel Rods and change heat transfer. Water and the three Fluidizer moderator liquids have distinct registered stats. The Redstone Port provides direct on/off, insertion and waste ejection inputs or a machine-state threshold output. Use separate ports for independent signals. The Extreme Wrench toggles compatible input/output port directions. The pack uses a 20-tick redstone update period. |
| Reinforced and active cooling | Reinforced bounds in Auram are 32 × 48 × 32. Immersive Engineering supplies Steel to the active recipe tag. Reinforced reactors support the Fuel Injection Port as well as Solid Access Ports. Two coolant ports allow water in and steam out. Native water → steam is the coolant transition. Cryomisi, Tangerium and Redfrigium are internal moderators. The optional Mekanism reactor port supports the installed gas API and needs compatible piping at the external end. Forge fluid ports are the path shared directly with the Turbine. Generated steam and managed waste are separate outputs. |
| Turbine | Basic is up to 5 × 10 × 5 (X × Y × Z), intake up to 1,000 mB/t and base 15 mB/t per blade. Reinforced is up to 32 × 32 × 32 in Auram, intake up to 2,000 mB/t and base 25 mB/t per blade. Place a shaft line through the single bearing and lay symmetrical blades with space around them. Put induction coil blocks around the shaft in a separate plane from the blades. Apply steam, engage the inductor and throttle against actual blade capacity. Efficiency favors approximately 900 and 1,800 RPM, subject to the variant speed envelope. Iron is a valid first coil, Gold is a different tradeoff, and the four native endgame coil blocks have separate stats. |
| Condensate and output | A working Turbine consumes steam and can condense it to water. The vent controls decide whether excess water or all water can be discarded. Keep the outlet clear and return water to an actively cooled Reactor to reuse it. The steam debit and coolant increase occur together in the native condensation call. FE generation additionally requires an engaged induction load and rotor motion. Neither empty Casing nor a powered-looking renderer proves any of these actions. |
| Fuel and byproducts | Yellorium gives Cyanite, Blutonium gives Magentite, and Verderium gives Rossinite. Solid Access Port outlets provide eligible solid waste forms. The Reinforced Fuel Injection Port handles recognized liquid fuel and waste. It is separate from the coolant ports. Accepted ejection uses the chosen port and returns any remainder to the reactor unless the native option is set to void leftovers. Avoid earning proof from the void option alone. |
| Reprocessor | Exactly 3 × 7 × 3. Build the Collector at the bottom center, Waste Injector at the top center, with the Fluid Injector, Controller, Power Port and Output Port on suitable faces. Solid waste and the correct fluid are both required. The native holder performs 40 processing ticks using 25 FE/t and emits the recipe item through its reserved output. Two Cyanite and 1,000 mB water yield one Blutonium. Later, two Blutonium and liquid Cyanite yield Ludicrite, two Ludicrite and Magentite yield Ridiculite, and two Ridiculite and Rossinite yield Inanite. The separate Insanite recipe needs 16 Benitoite and 2,000 mB Rossinite. The ingots and actual coil block recipes require different supplies. |
| Fluidizer | Minimum 3 × 3 × 3, up to 16 on each axis in Auram. It uses Casing edges, air interior, a Controller, output and power, plus a valid injector arrangement. One solid injector liquefies Yellorium, Blutonium, Cyanite or Magentite at 1,000 mB per ingot or 9,000 mB per block. Two solid injectors mix 2 Yellorium and 1 Blutonium into 2,000 mB Verderium. Their other routes are Redstone plus Snow Block → 500 mB Cryomisi and Anglesite plus four Ender Pearls → 500 mB Tangerium. Two fluid injectors can mix 1,000 mB each of those moderators into 2,000 mB Redfrigium. They can also mix 2,000 mB liquid Yellorium and 1,000 mB liquid Blutonium into 2,000 mB Verderium. The output's real fluid identity and measured volume distinguish the modes. The output tank holds 4,000 mB per interior block. A 9,000 mB batch therefore needs at least three interior blocks. The pack's base cost is 25 FE/t and the native holder scales the debit for bulk recipes. |
| Energizer | Minimum 3 × 3 × 3, up to 32 on each axis in Auram. Place Energy Cells in every interior position. The Energizer stores incoming FE and supplies ports while enabled. Its passive port lets an adjacent device initiate transfer. An active output pushes to adjacent storage that can accept FE. The charging port takes a real Forge Energy item and moves it to output when full. The eject control can retrieve an unfinished item. |
| Automation and integrations | Reactor, Turbine and Energizer have native computer peripherals for a compatible ComputerCraft environment. Stock Auram has no CC:Tweaked jar, so computer hardware remains a field note in the relevant branch. Reactor and Turbine charging ports are alternatives to an Energizer charger. Keep the survival path independent of creative water and steam generators. |

## Journal and skill design

Unlock **Extremism** by reading The Extreme Book in either hand, including the converted Akashic Tome, by making selected Extreme Reactors equipment, or by completing an attributable native transaction. Exact prior controller and wrench crafting stats qualify returning players. Incidental mining, a borrowed ingot, and the wrong Patchouli guide do not reveal the chapter. Store personal discovery and work after logout and death so the Journal can recognize them later. Use a Basic Reactor Controller as the skill icon. Accept historical crafting or inventory for named equipment only. The Journal hides each route behind its immediate visible prerequisites.

Organize the map around five separate stations for starter power and controls, steam generation and Turbines, waste and Reprocessor coils, Fluidizer chemistry, and Energizer storage and item charging. Document the pack's variants, safe starting designs, active/passive routing, control modes, output capacity and troubleshooting. Keep first-contact guidance in the welcome node. Use clear section headings and brief instructions with the installed English part names. Completion marks machine work only at a verified native output, fuel debit or controlled transfer. Give manual Knowledge and Extremism XP with support items where they are directly useful. Award one personal Power for a steam-to-electricity loop, and another for fuel recycling, late coil production and item charging. Use stable IDs under `7B06`.

Attach workshop operation to the UUID of the actual survival placer on the controller part. Persist this identity on the part. Resolve consistent ownership during native assembly validation and invalidate it on structure changes. Mixed owners or unclaimed controllers cannot choose somebody arbitrarily. Credit and perks require the owner online in the same dimension. Previously placed controls can earn operational credit when replaced by the player's own controller. Preserve ordinary operation independently of ownership. Cap repeat XP by distinct activity over five minutes, including continuous native transactions. Distinguish Reactor variants, steam production, condensate return, fuel and waste identities, each Reprocessor product, each Fluidizer mode and result, and the Energizer's actual power delivery and charging. Register compatibility only when Extreme Reactors and ZeroCore are available.

Earn each unlock yourself. Each power takes one Power slot. Ranks cost 3, 3 and 4 Knowledge before discounts. To tap, sneak and left-click once.
 Existing saves keep the same IDs. Prior unlocks can carry over through the save upgrade. A party quest alone does not unlock a power.

#### Control Room (`auram:extremism/metered_fission`)

Burn fuel and produce passive reactor power. Tap the reactor with a clock. Read fuel and waste levels through the casing. Check again to see the heat trend.

At II, add a bell offhand to set or cancel an alarm at the next 100 °C mark. At III, while the alarm rings, sneak and use the bell in the air with your main hand to stop the reactor and check the rods.

Stay within 64 blocks. No cost.

#### Island Grid (`auram:extremism/generator_winding`)

Generate passive power in a Reinforced Reactor. Tap the active power tap you want to supply first with a redstone torch. Repeat to clear it.

At II, tap with a lever to cut other active taps below 20% charge. They reconnect at 40% or more. At III, mark other taps with redstone dust to restore them in order, one per second at 40% charge or more.

Uses reactor power. Stay within 64 blocks.

#### Freewheel (`auram:extremism/induction_trim`)

Use steam to generate turbine power. Tap with a clock to toggle coasting. Tap with redstone for a burst. Tap two turbines with a bucket to balance their steam. Coast through steam outages and see the spin time left.

At II, trade spin for an emergency burst of up to 10,000 FE. At III, send spare steam to the slower turbine.

Uses stored spin and steam. Stay within 64 blocks.

#### Closed Fuel Cycle (`auram:extremism/recovery_circuit`)

Reprocess Cyanite into Blutonium. Tap both with Cyanite. Tap a chest with the same ingot to catch overflow. Mark fuel ports with Blutonium. Tap with a stick and Cyanite offhand to cancel. Track Cyanite from an output port to a Reprocessor.

At II, send excess Cyanite to your marked chest. At III, send reclaimed fuel to the marked reactor with the least fuel.

Moves your stock once per second within 64 blocks.

#### Coolant Reserve (`auram:extremism/mixer_calibration`)

Mix two ingredients in a Fluidizer. Tap with a bucket and ice in your other hand. Tap a tank the same way to link it. Tap the Fluidizer again to release the reserve. Keep a finished batch out of the output pipes.

At II, open the reserve when a linked tank falls below a quarter full. At III, link a second tank. Isolate a fast leak and supply the intact line first.

Uses real output. Stay within 64 blocks.

Ensure the first XP source is native, independent of the Journal. Use limited repeating XP for personally fabricated assemblies, accepted solid or liquid fuel, conversion outputs, generated FE, steam and return flow. Record actual accepted item FE in the native charger instead of counting a full-item eject. Inspect and exercise the installed ZeroCore path's accepted transfer total, the final steam batch condensation when the chamber empties, and the Fluidizer's bulk-power eligibility. If reproduced, patch the affected transaction narrowly and keep deliberate vent and eject controls.

Common reward rolls carry small amounts of starter casing, Graphite, Yellorium and component materials. Rare rolls supply ongoing reactor and steam-system construction. Epic rolls replenish scarce workshop supplies after cross-machine capstones. Put the advanced coil and fluid outputs behind their real recipes. Include a stock of original Tips for all five stations. Rate-limit repeated activity proof separately from personal firsts.

## Gameplay XP and rewards

The first discovery gives 10 raw Extremism XP before Adapt multipliers. The first accepted action of each type gives the amounts below. Continuous machine receipts can repeat at most once each second per activity, with a five-minute XP cap. Personal crafting and output collection check the actual item. Fake players, creative players, creative generators with no owned survival controller, client previews and simulated FE do not earn work credit.

| Work | First raw XP | Repeat raw XP and five-minute cap |
| --- | --- | --- |
| Guide and fabrication | 6 for the exact guide, 7 per recognized craft, 6 per Extreme Reactors smelting output after discovery | Fabrication 1 / 16, refining 1 / 12 |
| Reactor feed and irradiation | 10 solid feed, 16 liquid feed, 14 paid fuel burn, 9 per burned reactant | Refueling 1 / 18, irradiation 1 / 22 |
| Reactor output | 18 basic passive power plus 12 per variant, 19 generated steam, 14 per accepted waste type, 14 for a liquid waste port | Passive power and steam 1 / 22 each, waste 1 / 18 |
| Turbine | 14 accepted steam consumption, 16 retained condensate, 19 actual induction output plus 12 per variant | Rotor 1 / 20, condensate 1 / 18, induction 1 / 22 |
| Reprocessor | 20 per actual produced item | 2 / 20 |
| Fluidizer | 18 single solid mode, 20 two solids, 22 two liquids, 12 first mix, 12 per native resulting fluid, and 9 per distinct Verderium mode | 2 / 22 |
| Energizer | 14 first committed FE deposit, 16 actual output, 22 energy accepted by a charging item | 1 / 16 per activity |

Use one controller owner per machine. Links clear when you leave or go out of range. A drop of a quarter tank in one second isolates a reserve branch. Tap the tank again to disconnect it. The old fuel discounts and generation bonuses no longer apply.

| Tier | First award and intended use | Stock as count × weight |
| --- | --- | --- |
| Common Starter Stock | Gather Fuel and Graphite, then early block assembly and wiring | Graphite 4 × 5, Yellorium 3 × 5, Iron Ingot 6 × 5, Basic Reactor Casing 4 × 4, Glass 6 × 3, Redstone 6 × 4 |
| Rare Workshop Parts | Reinforced work, steam, recycling, Fluidizer and Energizer routes | Basic Turbine Housing 4 × 4, Reinforced Reactor Casing 4 × 4, Cyanite 2 × 4, Graphite Block 1 × 3, Copper Ingot 8 × 5, Fluidizer Casing 4 × 4 |
| Epic Plant Stores | Steam Power Loop or Closed Materials Workshop | Reinforced Turbine Housing 12 × 5, Energizer Cell 2 × 3, Reprocessor Casing 10 × 4, Magentite 4 × 3, Benitoite Crystal 4 × 3, Anglesite Crystal 3 × 4 |

The steam capstone also pays twelve Reinforced Turbine Housings and two Reinforced Rotor Blades. The workshop capstone carries two Energizer Cells and eight Reprocessor Casing. Each has one manually claimable Power. The new Tips live under `minecraft/kubejs/assets/auram/tips/bigreactors/`.

## Quest ledger

| Order | Dependencies | Personal proof or hardware | XP / Knowledge / Power | Supplies | Reference |
| --- | --- | --- | --- | --- | --- |
| Open The Extreme Book (`7B06000000000100`) | — | `discovery` | 10 / 1 / 0 | — | erguide/intro/first and installed controller recipes |
| Gather Fuel and Graphite (`7B06000000000200`) | Open The Extreme Book | `bigreactors:yellorium_ingot`, `bigreactors:graphite_ingot` | 14 / 2 / 0 | Graphite Bar ×4, Common roll | intro/ores and smelting |
| Make the First Reactor Parts (`7B06000000000300`) | Gather Fuel and Graphite | `bigreactors:basic_reactorcasing`, `bigreactors:basic_reactorcontroller`, `bigreactors:basic_reactorfuelrod`, `bigreactors:basic_reactorcontrolrod` | 16 / 3 / 0 | Common roll | intro/first and reactor/basic recipes |
| Feed an Assembled Reactor (`7B06000000000400`) | Make the First Reactor Parts | `reactor/solid_feed` | 21 / 4 / 0 | Yellorium Ingot ×4, Common roll | MultiblockReactor.refuelSolid |
| Make Your First Forge Energy (`7B06000000000500`) | Feed an Assembled Reactor | `reactor/burn`, `reactor/basic_passive` | 23 / 5 / 0 | Reactor Casing (Basic) ×4, Common roll | ReactorLogic and FuelContainer |
| Keep the Casing Sealed (`7B06000000000600`) | Make the First Reactor Parts | `bigreactors:basic_reactorglass`, `bigreactors:wrench` | 18 / 4 / 0 | Common roll | reactor/part-glass and misc/wrench |
| Control Rods and Signal Lines (`7B06000000000700`) | Make Your First Forge Energy | `bigreactors:basic_reactorredstoneport`, `minecraft:lever`, `minecraft:comparator` | 22 / 5 / 0 | Common roll | reactor/part-controlrod and part-redstoneport |
| Move Heat Toward the Casing (`7B06000000000800`) | Control Rods and Signal Lines | `bigreactors:graphite_block`, `minecraft:iron_block` | 24 / 5 / 0 | Common roll | reactor/innerworking and ReactorGameData |
| Build a Reinforced Generator (`7B06000000000900`) | Make Your First Forge Energy | `reactor/reinforced_passive` | 25 / 5 / 0 | Rare roll | ReactorVariant and installed reinforced recipes |
| Choose a Generator Charger (`7B06000000000A00`) | Build a Reinforced Generator | `bigreactors:reinforced_reactorchargingportfe` | 24 / 5 / 0 | Rare roll | reactor/part-forgechargingport |
| Plan a Steam Plant (`7B06000000000B00`) | Open The Extreme Book | `bigreactors:reinforced_reactorfluidport_forge_passive`, `bigreactors:reinforced_reactorfluidport_forge_active` | 14 / 2 / 0 | Common roll | reactor/active and misc/passiveactiveparts |
| Boil Water into Steam (`7B06000000000C00`) | Plan a Steam Plant | `reactor/steam` | 19 / 3 / 0 | Rare roll | FluidContainer.onAbsorbHeat and reactor/active |
| Compare the Mekanism Port (`7B06000000000D00`) | Plan a Steam Plant | `bigreactors:reinforced_reactorfluidport_mekanism_passive` | 16 / 3 / 0 | Rare roll | reactor/part-mekanismfluidport |
| Build a Basic Turbine Rotor (`7B06000000000E00`) | Boil Water into Steam | `bigreactors:basic_turbinecontroller`, `bigreactors:basic_turbinerotorbearing`, `bigreactors:basic_turbinerotorshaft`, `bigreactors:basic_turbinerotorblade`, `bigreactors:basic_turbinecasing` | 18 / 4 / 0 | Rare roll | turbine/rotor and turbine/basic-variant |
| Spin the Rotor with Steam (`7B06000000000F00`) | Build a Basic Turbine Rotor | `turbine/steam` | 23 / 5 / 0 | Rare roll | TurbineLogic.update and TurbineVariant |
| Put Induction Under Load (`7B06000000001000`) | Spin the Rotor with Steam | `turbine/basic`, `turbine/power` | 25 / 5 / 0 | Rare roll | TurbineLogic.generateEnergy and turbine/coils |
| Recover the Condensate (`7B06000000001100`) | Spin the Rotor with Steam | `turbine/condensate` | 25 / 5 / 0 | minecraft:copper_ingot ×6, Rare roll | FluidContainer.onCondensation and turbine/part-forgefluidport |
| Scale Up a Reinforced Turbine (`7B06000000001200`) | Put Induction Under Load | `turbine/reinforced` | 27 / 5 / 0 | Rare roll | TurbineVariant and turbine/reinforced-variant |
| Measure Shaft Speed with Redstone (`7B06000000001300`) | Put Induction Under Load | `bigreactors:basic_turbineredstoneport` | 24 / 5 / 0 | Rare roll | turbine/part-redstoneport and TurbineLogic |
| Commission a Steam Power Loop (`7B06000000001400`) | Recover the Condensate | `reactor/steam`, `turbine/basic`, `turbine/condensate`, `turbine/reinforced` | 44 / 8 / 1 | Turbine Housing (Reinforced) ×12, Turbine Rotor Blade (Reinforced) ×2, Epic roll | TurbineLogic, ReactorLogic and native fluid outputs |
| Recover Cyanite from Spent Fuel (`7B06000000001500`) | Open The Extreme Book | `reactor/waste_cyanite` | 17 / 2 / 0 | Rare roll | ReactantHelper.ejectReactant and reactor/reactants |
| Lay Out the Reprocessor (`7B06000000001600`) | Recover Cyanite from Spent Fuel | `bigreactors:reprocessorcontroller`, `bigreactors:reprocessorcollector`, `bigreactors:reprocessorfluidinjector`, `bigreactors:reprocessorwasteinjector`, `bigreactors:reprocessoroutputport`, `bigreactors:reprocessorpowerport` | 16 / 3 / 0 | Rare roll | reprocessor/howtobuild and MultiblockReprocessor |
| Recycle Cyanite into Blutonium (`7B06000000001700`) | Lay Out the Reprocessor | `reprocessor/blutonium_ingot` | 21 / 4 / 0 | Reprocessor Casing ×6, Rare roll | reprocessor/cyanite_to_blutonium |
| Burn the Recovered Fuel (`7B06000000001800`) | Recycle Cyanite into Blutonium | `reactor/fuel_blutonium`, `reactor/waste_magentite` | 23 / 5 / 0 | Rare roll | Reactants and ReactorGameData |
| Produce Ludicrite (`7B06000000001900`) | Recycle Cyanite into Blutonium | `reprocessor/ludicrite_ingot` | 23 / 5 / 0 | Rare roll | reprocessor/blutonium_to_ludicrite and turbine/ludicrite_block |
| Produce Ridiculite (`7B06000000001A00`) | Produce Ludicrite | `reprocessor/ridiculite_ingot` | 25 / 5 / 0 | Rare roll | reprocessor/ludicrite_to_ridiculite and turbine/ridiculite_block |
| Produce Inanite (`7B06000000001B00`) | Produce Ridiculite | `reprocessor/inanite_ingot` | 27 / 5 / 0 | Rare roll | reprocessor/ridiculite_to_inanite and turbine/inanite_block |
| Use the Nether Crystal Stock (`7B06000000001C00`) | Produce Ridiculite | `reprocessor/insanite_ingot` | 27 / 5 / 0 | Rare roll | reprocessor/rossinite_to_insanite and turbine/insanite_block |
| Build an Advanced Inductor Coil (`7B06000000001D00`) | Produce Inanite | `bigreactors:inanite_block` | 26 / 5 / 0 | Rare roll | TurbineGameData and turbine/inanite_block |
| Set Up a Fluidizer (`7B06000000001E00`) | Open The Extreme Book | `bigreactors:fluidizercontroller`, `bigreactors:fluidizersolidinjector`, `bigreactors:fluidizeroutputport`, `bigreactors:fluidizerpowerport` | 14 / 2 / 0 | Rare roll | fluidizer/howtobuild and operational_mode |
| Liquefy Reactor Materials (`7B06000000001F00`) | Set Up a Fluidizer | `fluidizer/solid`, `fluidizer/yellorium` | 19 / 3 / 0 | Fluidizer Casing ×4, Rare roll | fluidizer/solid/yellorium and yellorium9 |
| Build a Recycling Fluid Supply (`7B06000000002000`) | Liquefy Reactor Materials | `fluidizer/blutonium`, `fluidizer/cyanite`, `fluidizer/magentite` | 21 / 4 / 0 | Rare roll | fluidizer/solid recipes |
| Make Verderium from Solid Feed (`7B06000000002100`) | Liquefy Reactor Materials | `fluidizer/solid_mix_verderium` | 21 / 4 / 0 | Rare roll | fluidizer/solidmixing/verderium recipes |
| Make Cryomisi (`7B06000000002200`) | Make Verderium from Solid Feed | `fluidizer/cryomisi` | 23 / 5 / 0 | Rare roll | fluidizer/solidmixing/cryomisi |
| Make Tangerium (`7B06000000002300`) | Make Verderium from Solid Feed | `fluidizer/tangerium` | 23 / 5 / 0 | Rare roll | fluidizer/solidmixing/tangerium |
| Mix Two Liquid Moderators (`7B06000000002400`) | Make Cryomisi | `fluidizer/tangerium`, `fluidizer/fluid_mix`, `fluidizer/redfrigium` | 25 / 5 / 0 | Rare roll | fluidizer/fluidmixing/redfrigium |
| Feed the Reactor with Verderium (`7B06000000002500`) | Make Verderium from Solid Feed | `reactor/liquid_feed`, `reactor/fuel_verderium` | 23 / 5 / 0 | Rare roll | reactor/part-fluidaccessport and MultiblockReactor.refuelFluid |
| Recover Rossinite (`7B06000000002600`) | Feed the Reactor with Verderium | `reactor/waste_rossinite`, `reactor/liquid_waste` | 25 / 5 / 0 | Rare roll | ReactorGameData and reprocessor resources |
| Use the Other Liquid Mix (`7B06000000002700`) | Mix Two Liquid Moderators | `fluidizer/fluid_mix_verderium` | 27 / 5 / 0 | Rare roll | fluidizer/fluidmixing/verderium |
| Build a Powered Energizer (`7B06000000002800`) | Open The Extreme Book | `bigreactors:energizercontroller`, `bigreactors:energizercasing`, `bigreactors:energizercell`, `bigreactors:energizerpowerport_fe` | 14 / 2 / 0 | Rare roll | energizer/howtobuild and MultiBlockEnergizer |
| Bank Forge Energy (`7B06000000002900`) | Build a Powered Energizer | `energizer/stored` | 19 / 3 / 0 | Rare roll | MultiBlockEnergizer.insertEnergy |
| Supply a Real Energy Load (`7B06000000002A00`) | Bank Forge Energy | `energizer/delivered` | 21 / 4 / 0 | Rare roll | MultiBlockEnergizer.extractEnergy and distributeEnergyEqually |
| Charge a Portable FE Item (`7B06000000002B00`) | Bank Forge Energy | `energizer/charged` | 21 / 4 / 0 | Rare roll | energizer/part-fechargingport and ZeroCore charger |
| Expand the Energy Bank (`7B06000000002C00`) | Supply a Real Energy Load | `bigreactors:energizercell`, `bigreactors:energizerpowerport_fe_active` | 20 / 5 / 0 | Rare roll | energizer/part-cell and variant/EnergizerVariant |
| Run a Closed Materials Workshop (`7B06000000002D00`) | Charge a Portable FE Item | `reprocessor/blutonium_ingot`, `reprocessor/insanite_ingot`, `fluidizer/redfrigium`, `reactor/waste_rossinite`, `energizer/charged` | 44 / 8 / 1 | Energy Cell ×2, Reprocessor Casing ×8, Epic roll | native reprocessing, fluid transfer and item charge results |

The Journal awards 997 Extremism XP, 192 Knowledge, and 2 Power across the chapter.

## Previous release verification (before the redesign)

The isolated Forge 47.4.10 server used actual block placement by a survival player for the Controller parts. A blank profile, a player with only Raw Yellorium and another Patchouli book, a reader with the exact book, a returning wrench crafter, and a two-owner Reactor exercised independent discovery and attribution. The owner earned gameplay XP from the first working Reactor. A shared Journal member needed Extremism before claiming Knowledge. Shared XP rewards follow AuramCore's general rule that earned XP can discover a skill. Perks still require the member's personal machine receipts.

Both native Reactor and Turbine variants assembled and ran. The fixture routed their actual steam and condensate and compared the final 7 mB batch with venting enabled and disabled. It accepted real solid Cyanite and Magentite waste and recovered liquid Rossinite from Verderium. The Fluidizer produced all four melted reactants, both Verderium recipes and the three moderator fluids. A bulk melt with sufficient output capacity remained idle at 25 FE, then produced 9,000 mB once powered. The Reprocessor ran all five recipes with real material, fluid and FE inputs.

The Energizer accepted a committed deposit after rejecting the simulated deposit as evidence. An item with 1,000 FE of room accepted exactly that charge out of 8,000 available. It retained the charge through native ejection and left the source with 7,000 FE. The same Energizer then delivered power through its passive output and an active output into an adjacent receiver. The dedicated test measured each of the five Adapt adaptations at ranks I, II and III and again disabled against native fuel, power or FE debits. It manually finished all 45 quests, paid 44 one-stack reward draws and claimed both one-time Power rewards.

The quiet 1440 × 1000 client transformed an Akashic Tome, revealed the chapter, opened the shipped Patchouli handbook, and loaded 26 authored Tips with 81 existing ones. Captures cover the welcome, the full read-only overview, the steam cluster, the rotor milestone and the handbook. All five branches fit and their 44 edges have no crossings. The rotor task uses the native port icon and a tooltip that leads to the instructions below, and its XP reward shows Extremism with the Basic Reactor Controller icon. Static validation found 282 unique IDs across the chapter, tasks, rewards and tables.

All 141 clean-build tests passed with AuramCore 1.0.193. The release jar repeated the dedicated and background client checks, booted without Extreme Reactors and ZeroCore, and loaded the saved workshop after server restart with the controller's owner, real Rossinite and charging receipts, Journal progress, and rank III still present. [AuramCore 1.0.193 release](https://github.com/AuramMods/AuramCore/releases/tag/1.0.193)
