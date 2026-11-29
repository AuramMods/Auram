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
recipes. Mekanist can use a configured early service item or stock workshop
hardware rather than use the Raw Osmium advancement as a proxy.

The common native `RecipeCacheLookupMonitor` constructs recipe caches
after finding real matched inputs. `CachedRecipe.process` debits energy
and calls its existing completion callback only after performing positive
operations and applying outputs. The Digital Miner invokes its block
destruction feedback only after successful native replacement and insertion
of drops. These locations distinguish paid work from accepted UI, preview,
uncleared product slots, empty inputs, and idle automation.
