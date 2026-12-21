# Mekanism progression in Auram

Auram ships Mekanism, Generators, Tools, and Additions
10.4.16.80 for Forge 1.20.1. The base jar has SHA-256
`3b0d191fa4a45e662f9725991d76a30192f30186abb2ba694b873b5f7b9358d2`.
The exact source tag is
[`v1.20.1-10.4.16.80`](https://github.com/mekanism/Mekanism/releases/tag/v1.20.1-10.4.16.80)
at `95b03e838aa94128596db42154a1527048372999`. The base artifact
matches the published [Modrinth file](https://modrinth.com/mod/mekanism/version/uxe1WQp4).
The matching Generators, Tools, and Additions SHA-256 values are
`be2d5b8553f8638cfabf491002f95cef6acef210f627addb391f5af713502512`,
`29089222fd52d272d767d7d2f62b9e6b401b3280a212be096eaedb0fc48aacfb`,
and `980a86196b872ca7a66a76d37fe2119097beb8e9cc7f0fad44aa0bb47f7d83a4`.

## Research before authoring

The four installed jars carry no Patchouli guide item and no native Tips
entries. Mekanism's in-game references are its 94 base advancements, localized
machine GUIs, item descriptions and JEI recipes. Generators adds its own
advancements and JEI categories. Auram also installs Just Enough Mekanism
Multiblocks 4.16, whose in-game views supply layer diagrams, storage and
steam/flow estimates. Consult the installed JEI recipe whenever an official
wiki example predates 1.20.1. For example the wiki commonly quotes whole ore
blocks, and 1.20.1's raw ore recipes have separate inputs and outputs.

| Native system | Installed evidence and sign of success |
| --- | --- |
| First line and documentation | A Metallurgic Infuser crafts from four Iron Ingots, two Furnaces, two Redstone and an Osmium Ingot. The paid Carbon process goes Iron → Enriched Iron → Steel Dust, with 10 mB of the Carbon infusion per step. Redstone with Osmium makes Basic Control Circuits and Redstone with Iron makes Infused Alloy. The Configurator reads or changes the chosen transmission type and side. Dictionary, Network Reader, items and GUI are native references. The generic Osmium Ingots root advancement is easy to acquire incidentally, so it is not a suitable enrollment condition. See `metallurgic_infuser`, `processing/steel/enriched_iron_to_dust` and the [official starter tutorial](https://wiki.aidancbrady.com/wiki/Getting_Started). |
| Electricity, factory and storage | Heat, wind, solar, Bio and Gas-Burning Generators form independent supply options. Auram's conversion is 2.5 J per FE. Cables cross connected networks. Energy Cubes use side colors to decide intake and output. Factories add process slots. Installers keep available upgrades and existing work when native upgrade conditions are met. The Induction Matrix pairs cells for capacity with providers for transfer; opposite port modes expose input and output. The native `BlockMekanism.setPlacedBy` assigns or preserves a machine's secure owner. See [Induction Matrix](https://wiki.aidancbrady.com/wiki/Induction_Matrix), `energy_cube/basic`, and `machine-usage.toml`. |
| Ores and reagents | An Enrichment Chamber turns a Silk-Touched Iron Ore into two Dusts or three Raw Iron into four Dusts. Purification makes three Clumps from one block or two from one Raw Iron with oxygen consumption. Injection makes four Shards from an ore block, or eight from three Raw Iron, using Hydrogen Chloride. Dissolution produces 1,000 mB of dirty slurry from a block or 2,000 from three raw, using Sulfuric Acid. The Washer uses water to clean slurry; the Crystallizer uses 200 mB per crystal. Processing thousands of mB depends on continuously paying chemical reagents, so the recipe's item output count does not specify total operating gas. See the installed `processing/iron` recipes and the [ore processing chart](https://wiki.aidancbrady.com/wiki/Ore_Processing). |
| Factory plumbing and checks | Items use Logistical Transporters and Sorters, liquids Mechanical Pipes, gases and other chemicals Pressurized Tubes, heat Thermodynamic Conductors, and FE Universal Cables. The GUI separates transmission type, side and auto-eject decisions. Electrolytic Separator water produces two parts Hydrogen and one part Oxygen. A full output can halt the line. Use balanced storage or an explicit dump setting for a deliberately unused safe product. Brine electrolysis also provides Sodium and Chlorine. The 4×4 Evaporation Plant with controller and valves makes brine from water, or lithium from brine. HEAT and FLUID must be routed separately. See the installed separating/evaporating recipe types and [Thermal Evaporation Plant](https://wiki.aidancbrady.com/wiki/Thermal_Evaporation_Plant). |
| Field operations | Atomic Disassembler and Meka-Tool are rechargeable tools. Mode and equipped modules affect function. Digital Miner filters set the ore/tag and scan bounds. Auram caps radius at 32, uses 80 ticks per unupgraded mine and charges 12× for Silk Touch. Native `tryMineBlock` checks filters, actual allowed replacement, and whether drops fit before inserting drops and emitting the destruction event. Preview and scan count are insufficient. The owner identifies the player who commissioned the machine. Robit, Teleporters, Dimensional Stabilizer and Quantum Entangloporter offer independent automation and mobility routes. See [Digital Miner](https://wiki.aidancbrady.com/wiki/Digital_Miner) and `config/Mekanism/general.toml`. |
| QIO and programmable storage | Drives hold items and item types, and go into the Drive Array. The array and dashboard need the same frequency. Importers and exporters use filters and redstone adapters watch a count. A portable dashboard can use that same owner/frequency. Suit, tool and drive progress branch off post-waste pellet materials. Applied Mekanistics bridges chemical handling into AE2 and Evolved Mekanism provides additional machinery; their optional extras do not alter the stock exercise receipts. See [QIO](https://wiki.aidancbrady.com/wiki/QIO), the installed `qio_drive_array` and Drive recipes. |
| Fission and waste | Prepare an in-game fuel chain from Yellow Cake through Uranium Oxide, Hydrofluoric Acid and Uranium Hexafluoride to Fissile Fuel using installed recipes. An assembled reactor has fuel assemblies and control rod tops, shell and accessible ports. The heat requires continuous coolant and the steam/turbine loop or the sodium/boiler loop. Auram defaults the burn rate to 0.1 mB/t and enables radiative damage and meltdowns. A safe teaching sequence fills coolant, prepares steam and waste output, checks the controls, and tests at low rate. Barrels hold 512,000 mB and decay one supported mB every 20 ticks, with the native decay deny tag remaining authoritative. A barrel with waste and a blocked waste drain are different conditions. See [Fission Reactor](https://wiki.aidancbrady.com/wiki/Fission_Reactor), [Turbine](https://wiki.aidancbrady.com/wiki/Industrial_Turbine), and the installed Generators config. |
| Pellets, fusion, and antimatter | Ten mB Nuclear Waste produces one mB Polonium in the Solar Neutron Activator or one mB Plutonium in the Isotopic Centrifuge. The PRC makes a pellet from 1,000 mB of the relevant gas, 1,000 mB water and Fluorite Dust. It produces 1,000 mB Spent Nuclear Waste as an output. The Fusion Reactor uses Deuterium and Tritium or D-T Fuel and a charged ignition arrangement. The SPS uses Polonium and an energy input through a coil. Auram uses 1,000 mB Polonium per one mB Antimatter, and the installed Antimatter Pellet recipe consumes a further 1,000 mB Antimatter. Verify the gas and power sides in JEI's SPS view. See [official SPS notes](https://wiki.aidancbrady.com/wiki/Supercritical_Phase_Shifter), and `processing/lategame`. |
| Gear, protection, and extras | A charged MekaSuit uses its modules, including shielding and environment aids, within the native gear configuration. Radiation monitoring has separate environmental and personal readings. Hexafluoride, radioactive products, and waste should stay in suitable contained pipe paths. Tools supplies Paxels and material armor beyond vanilla gear. Additions brings reinforced plastic, balloons and related utility/cosmetic blocks. Additional teaching routes cover QIO-linked storage, transmitters, modules, and cross-mod chemical storage without forcing every variant. See the matching native advancements and [MekaSuit reference](https://wiki.aidancbrady.com/wiki/MekaSuit). |

Auram's tracked CraftTweaker recipes use Mekanism materials in cross-mod
parts, including storage cells and quarry tiers. The original basic Infuser,
Enrichment Chamber, ore and pellet examples still use their installed native
recipes. Auram's `RockLootModifier` replaces mapped ore drops with rock
stacks, including a Digital Miner extraction. Four matching Iron Rocks
craft one Raw Iron and four matching Osmium Rocks craft one Raw Osmium in
the shipped cache. A Rock Catalyst can perform the same conversion. See
`auram:gen_iron_rock` and `config/auram/rock_recipes.json`. Mekanist can use a configured early service item or stock workshop
hardware rather than use the Raw Osmium advancement as a proxy.

The common native `RecipeCacheLookupMonitor` constructs recipe caches
after finding real matched inputs. `CachedRecipe.process` debits energy
and calls its existing completion callback only after performing positive
operations and applying outputs. The Digital Miner invokes its block
destruction feedback only after successful native replacement and insertion
of drops. These locations distinguish paid work from accepted UI, preview,
uncleared product slots, empty inputs, and idle automation.

## Industrial work orders

The 61-quest Journal uses the Configurator icon, acid-green Mekanist
`#CEED67`, green work orders and orange inspection notes. The main line
runs from the first Carbon batches to Antimatter. Ore processing, fluid
handling, workshop controls, and power draw occupy separate branches.
The Generators, Additions, and Tools variants use their own icons and
native reference pages.

Hold a Configurator in either hand, build a qualifying workshop machine
or find the native evidence of an existing shop. Qualifying hardware
includes the Metallurgic Infuser, Enrichment Chamber, Basic Energy Cube,
Electrolytic Separator, Steel Casing, Digital Miner, and Chemical
Crystallizer. Possession of ore, ordinary ingots or an unrelated guide
does not open the chapter. FTB shares completed orders at the team
level. Personal workshop enrollment establishes each player's claim rights.

The company sign-off requires actual Steel Dust, enrichment, separation,
a successful Digital Miner extraction, and an Antimatter Pellet. Main
equipment precedes consumption. Existing workshop advancements qualify for
discovery, but a historical batch with no native operation record needs a
repeat. The owner stays authoritative when a carried forward security binding
already exists. The eligible owner must be online to receive live work
credit. Borrowed outputs and recipe previews do not issue a receipt.

## Skill XP and installed adaptations

Admission pays 15 raw XP. Personally crafting each core hardware type
or selected tool/module bench earns 10 on its first craft. The first
completed recipe per machine family pays 12–24 XP. One repeat completion
pays 3 up to 50 per family in each five-minute window. First Enriched Iron
from the Carbon route adds 12, Steel Dust adds 18, and the Antimatter
Pellet adds 45. The first working Digital Miner output pays 24, then 5
per result up to 75 per five minutes. A real Configurator reading on an
owned machine pays 8 once. Collecting a mined stack from your own Miner
with an empty-handed tap pays 8 once and unlocks Miner's Stencil.

The recipe callback follows the native output and energy commit. It covers
owned base and supported factory recipes across infusion, enrichment,
separation, ore purification, injection, dissolution, washing,
crystallizing, smelting, reactions, nuclear conversion and synthesis.
Miner receipts occur after the native placement and drops have succeeded.
A failed output, missing power, anonymous automation, an idle scan and an
unrelated player's action do not generate XP for the operator.

Earn each unlock yourself. Each power takes one Power slot. Ranks cost 3, 3 and 4 Knowledge before discounts. To tap, sneak and left-click once.
 Existing saves keep the same IDs. Prior unlocks can carry over through the save upgrade. A party quest alone does not unlock a power.

#### Infusion Tap (`auram:mekanist/low_loss_winding`)

Finish a metal infusion. Tap your Infuser with an empty tank. Swap with a full tank and a spare empty one offhand. Hold sticks offhand to choose a factory lane by count. Save leftover infusion in a Chemical Tank.

At II, swap the buffer for a different infusion without dumping it. At III, feed each factory lane from a separate tank in your pack. Tap again to unlink.

Uses the recipe’s normal charge. Stay within 64 blocks. Turn factory sorting off.

#### Ore Passport (`auram:mekanist/screened_feed`)

Run an Enrichment Chamber. Hold ore offhand and tap your machine with paper. See which recipes turn your ore into ingots.

At II, check your machines within eight blocks for missing gas, blocked slots or power problems. At III, tap with a clock instead to send one recipe batch to the first machine on the longest working route. If blocked, try a shorter route.

Uses normal inputs and power.

#### Gas Bank (`auram:mekanist/parallel_manifold`)

Split fluid in an Electrolytic Separator. Tap your Separator with the tank. Hold a torch offhand for the right outlet. Tap any block with gear offhand to refill it. Dock with a lever offhand. Fill a portable Chemical Tank from a Separator outlet.

At II, refill compatible tools or breathing gear from the tank. At III, return unused gas to the same Separator outlet.

Transfers only what fits. Repeat to move more.

#### Miner's Stencil (`auram:mekanist/survey_return`)

Sneak and left-click your Digital Miner empty-handed to collect mined output. Use a stick to tap your Miner, then two corners to define the mining area. Tap the Miner with paper offhand to erase.

At II, hold shears offhand to cut out a protected area inside the box. At III, hold a solid filler block offhand to queue up to eight boxes. Stock the Miner with the matching fillers.

Uses normal mining power and one filler per replacement. Stay within 64 blocks. Reset and start a new search after edits.

#### Chemical Lock (`auram:mekanist/service_lamp`)

Use a Configurator on the side of your machine without sneaking. Tap a Pressurized Tube with the Configurator to find a blocked connection.

At II, hold iron bars offhand to clamp or reopen just that tube. At III, hold a compatible Chemical Tank offhand to drain the tube. It reopens when empty.

Transfers only what fits. Repeat to finish draining.

## Supply schedules

| Tier and earliest draw | Weighted entries |
| --- | --- |
| Maintenance Bin, Common (`7AAF00000000F001`), Release the First Steel | 8 Steel Ingots (6), 12 Basic Universal Cables (5), 4 Basic Control Circuits (4), 6 Infused Alloys (5). Stock supports the bench already opened. |
| Process Stores, Rare (`7AAF00000000F002`), Clock a Yield Test | 6 Reinforced Alloys (6), 4 Advanced Control Circuits (5), 3 Energy Upgrades (5), 16 Basic Pressurized Tubes (4). Parts support the now accessible process branches without providing a complete machine. |
| Commissioning Inventory, Epic (`7AAF00000000F003`), Commission the Industrial Works | 4 Ultimate Control Circuits (5), 8 Atomic Alloys (6), 4 Polonium Pellets (4), 1 Antimatter Pellet (2). The full paid Antimatter milestone leads the table. |

Each roll requires a separate manual claim. The Industrial Works also
pays one permanent Power, eight Atomic Alloys and two Ultimate Control
Circuits. The 23 shop notes live under
`minecraft/kubejs/assets/auram/tips/mekanism/`.

## Quest ledger

| Work order | Prerequisites | Evidence | XP / Knowledge / Power | Parts and roll | Installed reference |
| --- | --- | --- | --- | --- | --- |
| Open a Work Order (`7AAF000000000100`) | — | `discovery` | 12 / 1 / 0 | — | `Native advancements and the JEI Infuser category` |
| Set Up the Infuser (`7AAF000000000200`) | Open a Work Order | `mekanism:metallurgic_infuser` | 14 / 1 / 0 | — | `metallurgic_infuser` |
| Power the First Bench (`7AAF000000000300`) | Open a Work Order | `mekanismgenerators:heat_generator` | 13 / 1 / 0 | — | `Generators JEI: Heat Generator` |
| Make a Paid Carbon Batch (`7AAF000000000400`) | Set Up the Infuser | `work/carbon` | 18 / 2 / 0 | — | `JEI: Metallurgic Infusing with Carbon` |
| Release the First Steel (`7AAF000000000500`) | Make a Paid Carbon Batch | `work/steel` | 22 / 2 / 0 | Basic Universal Cable ×6, Common roll | `processing/steel/enriched_iron_to_dust` |
| Switch the Supplement (`7AAF000000000600`) | Set Up the Infuser | `mekanism:basic_control_circuit`, `mekanism:alloy_infused` | 16 / 1 / 0 | — | `JEI: Redstone Infusing` |
| Set the Material Scale (`7AAF000000000700`) | Release the First Steel | `mekanism:enrichment_chamber` | 15 / 2 / 0 | — | `JEI: Enriching` |
| Clock a Yield Test (`7AAF000000000800`) | Set the Material Scale | `work/enrich` | 21 / 2 / 0 | Rare roll | `processing/iron/dust/from_raw_ore` |
| Close the Smelting Loop (`7AAF000000000900`) | Clock a Yield Test | `work/smelt` | 18 / 2 / 0 | — | `JEI: Energized Smelting` |
| Repeat with More Lanes (`7AAF000000000A00`) | Close the Smelting Loop | `mekanism:basic_enriching_factory`, `mekanism:advanced_tier_installer` | 18 / 2 / 0 | — | `native factory and installer advancements` |
| Produce Refined Stock (`7AAF000000000B00`) | Repeat with More Lanes | `mekanism:osmium_compressor`, `mekanism:ingot_refined_obsidian` | 18 / 2 / 0 | — | `JEI: Compressing` |
| Run the Oxygen Line (`7AAF000000000C00`) | Clock a Yield Test | `work/purify` | 22 / 2 / 0 | — | `processing/iron/clump/from_ore` |
| Crush and Clean (`7AAF000000000D00`) | Run the Oxygen Line | `mekanism:crusher`, `mekanism:dirty_dust_iron` | 16 / 2 / 0 | — | `JEI: Crushing` |
| Process with Chloride (`7AAF000000000E00`) | Run the Oxygen Line | `work/inject` | 24 / 2 / 0 | — | `processing/iron/shard/from_raw_ore` |
| Prepare Raw Slurry (`7AAF000000000F00`) | Process with Chloride | `work/dissolve` | 24 / 2 / 0 | — | `processing/iron/slurry/dirty/from_ore` |
| Wash Through a Separate Line (`7AAF000000001000`) | Prepare Raw Slurry | `work/wash` | 23 / 2 / 0 | — | `processing/iron/slurry/clean` |
| Crystallize the Clean Slurry (`7AAF000000001100`) | Wash Through a Separate Line | `work/crystallize` | 27 / 3 / 0 | — | `JEI: Crystallizing Clean Iron Slurry` |
| Recover Offcuts (`7AAF000000001200`) | Produce Refined Stock | `mekanism:precision_sawmill` | 14 / 1 / 0 | — | `JEI: Sawing` |
| Make Separate Fluid Routes (`7AAF000000001300`) | Release the First Steel | `mekanism:basic_mechanical_pipe`, `mekanism:electric_pump` | 16 / 2 / 0 | — | `native fluid transport and pump advancements` |
| Prove Water Separation (`7AAF000000001400`) | Make Separate Fluid Routes | `work/separate` | 22 / 2 / 0 | — | `JEI: Separating Water` |
| Run a Chemical Manifold (`7AAF000000001500`) | Prove Water Separation | `mekanism:basic_pressurized_tube`, `mekanism:basic_chemical_tank` | 17 / 2 / 0 | — | `native chemical transport advancement` |
| Burn a Kept Byproduct (`7AAF000000001600`) | Run a Chemical Manifold | `mekanismgenerators:gas_burning_generator` | 17 / 2 / 0 | — | `Generators JEI: Gas-Burning Generator` |
| Raise an Evaporation Plant (`7AAF000000001700`) | Prove Water Separation | `mekanism:thermal_evaporation_controller`, `mekanism:thermal_evaporation_valve`, `mekanism:resistive_heater` | 21 / 2 / 0 | — | `JEI: Thermal Evaporation Plant` |
| Combine Chlorine and Hydrogen (`7AAF000000001800`) | Raise an Evaporation Plant | `mekanism:chemical_infuser` | 19 / 2 / 0 | — | `chemical_infusing/hydrogen_chloride` |
| Close the Acid Line (`7AAF000000001900`) | Combine Chlorine and Hydrogen | `mekanism:chemical_oxidizer`, `mekanism:rotary_condensentrator` | 20 / 2 / 0 | — | `chemical_infusing/sulfuric_acid` |
| Color without Rebuilding (`7AAF000000001A00`) | Raise an Evaporation Plant | `mekanism:painting_machine`, `mekanism:pigment_extractor`, `mekanism:pigment_mixer` | 16 / 1 / 0 | — | `JEI: Pigment Mixing and Painting` |
| Operate a Multi-Input Press (`7AAF000000001B00`) | Close the Acid Line | `work/reaction` | 20 / 2 / 0 | — | `JEI: Pressurized Reaction` |
| Balance the Fluid Helpers (`7AAF000000001C00`) | Color without Rebuilding | `mekanism:fluidic_plenisher`, `mekanism:nutritional_liquifier` | 16 / 1 / 0 | — | `native Plenisher and Full Canteen advancements` |
| Run a Cabled Bench (`7AAF000000001D00`) | Release the First Steel | `mekanism:basic_universal_cable`, `mekanism:basic_energy_cube` | 18 / 2 / 0 | — | `energy_cube/basic` |
| Read a Side in Service Mode (`7AAF000000001E00`) | Run a Cabled Bench | `work/service` | 18 / 2 / 0 | — | `native Configurator side inspection` |
| Set Up a Routed Output (`7AAF000000001F00`) | Read a Side in Service Mode | `mekanism:logistical_sorter`, `mekanism:basic_logistical_transporter` | 18 / 2 / 0 | — | `native Item Transport and Diversion advancements` |
| Bridge a Service Gap (`7AAF000000002000`) | Set Up a Routed Output | `mekanism:quantum_entangloporter` | 20 / 2 / 0 | — | `native Quantum Entangloporter advancement` |
| Build the Shop Assistant (`7AAF000000002100`) | Read a Side in Service Mode | `mekanism:robit`, `mekanism:chargepad` | 16 / 1 / 0 | — | `native Robit advancement` |
| Specify the Survey Target (`7AAF000000002200`) | Build the Shop Assistant | `mekanism:digital_miner` | 23 / 2 / 0 | — | `native Digital Miner filter screen` |
| Recover a Filtered Block (`7AAF000000002300`) | Specify the Survey Target | `work/miner` | 29 / 2 / 0 | — | `native Digital Miner extraction` |
| Keep a Worksite Active (`7AAF000000002400`) | Recover a Filtered Block | `mekanism:dimensional_stabilizer` | 17 / 1 / 0 | — | `native Stabilizing Chunks advancement` |
| Register a Service Destination (`7AAF000000002500`) | Recover a Filtered Block | `mekanism:teleporter`, `mekanism:portable_teleporter` | 18 / 2 / 0 | — | `native Teleporter advancements` |
| Set a Generation Budget (`7AAF000000002600`) | Release the First Steel | `mekanismgenerators:wind_generator`, `mekanismgenerators:solar_generator` | 18 / 2 / 0 | — | `Generators JEI: Wind and Solar` |
| Commission a Storage Shell (`7AAF000000002700`) | Set a Generation Budget | `mekanism:induction_casing`, `mekanism:basic_induction_cell`, `mekanism:basic_induction_provider`, `mekanism:induction_port` | 24 / 2 / 0 | — | `JEI: Induction Matrix` |
| Light the Fusion Plant (`7AAF000000002800`) | Commission a Storage Shell | `mekanismgenerators:fusion_reactor_controller`, `mekanismgenerators:laser_focus_matrix`, `mekanism:laser_amplifier` | 30 / 3 / 0 | — | `Generators JEI: Fusion Reactor` |
| Stop and Redirect the Beam (`7AAF000000002900`) | Commission a Storage Shell | `mekanism:laser`, `mekanism:laser_tractor_beam`, `mekanism:laser_amplifier` | 16 / 1 / 0 | — | `native Stopping Lasers and Playing with Fire advancements` |
| Prepare the Fission Line (`7AAF000000002A00`) | Release the First Steel | `mekanism:yellow_cake_uranium`, `mekanism:isotopic_centrifuge` | 20 / 2 / 0 | — | `processing/uranium/fissile_fuel` |
| Read Two Radiation Gauges (`7AAF000000002B00`) | Prepare the Fission Line | `mekanism:geiger_counter`, `mekanism:dosimeter`, `mekanism:hazmat_mask` | 18 / 2 / 0 | — | `native Personal and Environmental Radiation advancements` |
| Leave Room for Waste (`7AAF000000002C00`) | Prepare the Fission Line | `mekanism:radioactive_waste_barrel`, `mekanism:basic_pressurized_tube` | 20 / 2 / 0 | — | `config/Mekanism/general.toml radiation` |
| Build and Interlock Fission (`7AAF000000002D00`) | Leave Room for Waste | `mekanismgenerators:fission_reactor_casing`, `mekanismgenerators:fission_reactor_port`, `mekanismgenerators:fission_fuel_assembly`, `mekanismgenerators:control_rod_assembly` | 27 / 3 / 0 | — | `Generators JEI: Fission Reactor` |
| Route Steam through a Rotor (`7AAF000000002E00`) | Build and Interlock Fission | `mekanismgenerators:turbine_valve`, `mekanismgenerators:turbine_rotor`, `mekanismgenerators:turbine_blade` | 25 / 2 / 0 | — | `Generators JEI: Industrial Turbine` |
| Exchange Heat in a Closed Loop (`7AAF000000002F00`) | Route Steam through a Rotor | `mekanism:boiler_valve`, `mekanism:superheating_element`, `mekanism:pressure_disperser` | 24 / 2 / 0 | — | `JEI: Thermoelectric Boiler` |
| Process Two Waste Products (`7AAF000000003000`) | Build and Interlock Fission | `mekanism:pellet_polonium`, `mekanism:pellet_plutonium` | 29 / 3 / 0 | — | `processing/lategame pellet recipes` |
| Shift the Phase (`7AAF000000003100`) | Process Two Waste Products | `mekanism:sps_casing`, `mekanism:sps_port`, `mekanism:supercharged_coil` | 30 / 3 / 0 | — | `JEI: Supercritical Phase Shifter` |
| Collect a Paid Antimatter Pellet (`7AAF000000003200`) | Shift the Phase | `work/antimatter` | 42 / 3 / 0 | — | `processing/lategame/antimatter_pellet/from_gas` |
| Commission the Industrial Works (`7AAF000000003300`) | Collect a Paid Antimatter Pellet | `work/antimatter`, `work/steel`, `work/enrich`, `work/separate`, `work/miner` | 50 / 4 / 1 | Atomic Alloy ×8, Ultimate Control Circuit ×2, Epic roll | `Auram commissioning proofs` |
| Fit the Charged Suit (`7AAF000000003400`) | Process Two Waste Products | `mekanism:mekasuit_bodyarmor`, `mekanism:modification_station` | 23 / 3 / 0 | — | `native MekaSuit and Modification Station advancements` |
| Module Test Bench (`7AAF000000003500`) | Fit the Charged Suit | `mekanism:meka_tool` | 22 / 2 / 0 | — | `native Meka-Tool gear screen` |
| Test a Recipe with Antimatter (`7AAF000000003600`) | Collect a Paid Antimatter Pellet | `work/synthesize` | 27 / 2 / 0 | — | `JEI: Antiprotonic Nucleosynthesizing` |
| Start a Drive Frequency (`7AAF000000003700`) | Process Two Waste Products | `mekanism:qio_drive_array`, `mekanism:qio_drive_base`, `mekanism:qio_dashboard` | 22 / 2 / 0 | — | `native QIO Drive Array and Dashboard advancements` |
| Control the QIO I/O (`7AAF000000003800`) | Start a Drive Frequency | `mekanism:qio_importer`, `mekanism:qio_exporter`, `mekanism:qio_redstone_adapter` | 20 / 2 / 0 | — | `native QIO I/O advancements` |
| Take the Stores on the Road (`7AAF000000003900`) | Control the QIO I/O | `mekanism:portable_qio_dashboard` | 20 / 2 / 0 | — | `native Portable QIO Dashboard advancement` |
| Work with a Paxel (`7AAF000000003A00`) | Set a Generation Budget | `mekanismtools:osmium_paxel` | 14 / 1 / 0 | — | `Mekanism Tools Paxel advancement` |
| Fabricate a Durable Casing (`7AAF000000003B00`) | Open a Work Order | `mekanismadditions:blue_plastic` | 15 / 1 / 0 | — | `Mekanism Additions recipes` |
| Select Your Tool Mode (`7AAF000000003C00`) | Build the Shop Assistant | `mekanism:atomic_disassembler` | 20 / 2 / 0 | — | `native Disassembler advancement` |
| Find the Correct Tag (`7AAF000000003D00`) | Open a Work Order | `mekanism:dictionary`, `mekanism:network_reader` | 15 / 1 / 0 | — | `native Dictionary and Network Reader advancements` |

- Commissioning and standard work award 883 Mekanist XP, 85 Knowledge and 1 permanent Power.
- Electives award 384 Mekanist XP, 33 Knowledge and 0 permanent Power.

## Rendered Journal

The muted background Forge client opened the chapter through the in-game
Journal. The images show the first work order, the workbench route, and a
fully revealed review of the branch layout. The layout review found no
crossing prerequisite lines. In normal play only the next eligible work
orders appear.

- [First work order](mekanism/welcome.jpg)
- [Fully revealed layout review](mekanism/overview.jpg)
- [Steel and ore processing route](mekanism/ore-line.jpg)
- [Enrichment work order and Mekanist reward icons](mekanism/detail.jpg)

## Forge verification before the redesign

A dedicated Forge fixture tested initial discovery from either hand,
crafting and a returning inventory. It exercised native energy and
reagent costs, full outputs, unowned machines, all 15 adaptation ranks,
and the five personal commissioning receipts. The first Miner run used
its full native scan. The rank checks supplied individual scan results
to the native extraction routine. The fixture supplied power, machines
and Antimatter gas to verify paid work, including the full 1,000 mB
Crystallizer batch. Reactor and SPS stages were reviewed against the
installed recipes and JEI multiblock diagrams.

The FTB run checked distinct starter and late reward pools, voluntary
claims, the one-time Power reward, and separate enrollment for a late
teammate. The background client loaded all 18 new notices. Forge logged
a NightConfig exception on integrated-server shutdown after reporting
that the test world was saved.

AuramCore 1.0.137 passed 127 unit tests. A restart with the release jar
preserved the claimed Power, the Adapt rank and a separate player's
explicit unassignment. The combined Forge run loaded all five new
chapters, 259 quests and 15 reward pools.
