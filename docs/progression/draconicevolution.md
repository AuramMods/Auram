# Draconic Evolution

## Installed build and sources

- Auram ships `Draconic-Evolution-1.20.1-3.1.2.621-universal.jar` (mod ID `draconicevolution`, SHA-256 `06ae009929799d7f912adcf83498b83328395bd53c90e4e03eb07d710b40441a`). Its SHA-512 matches the [official 3.1.2.621 release](https://modrinth.com/mod/draconic-evolution/version/YR33MHbk). The release shipped with the Energy Transfuser duplication fix. The corresponding [upstream source revision](https://github.com/Draconic-Inc/Draconic-Evolution/tree/4e7fc310f025a255b685c9e9754d2369f8d7b561) matches the JAR manifest date, version, and Transfuser code.
- Forge is 47.4.10 with Brandon's Core 3.2.1.302 and CodeChickenLib 4.4.0.516. All three installed archives loaded together on a fresh dedicated world with AuramCore 1.0.153 and the Journal dependencies.
- The JAR ships 179 recipes, 51 loot tables, all eight core definitions, and English names for the equipment, modules and machines. The [publisher's Project Intelligence guide](https://github.com/Draconic-Inc/PI-Docs/tree/f3af412e67da7859f1e779b28954085ee014a160/ModDocs/draconicevolution/3.0.0/en_us) explains the assemblies and UI. Its examples predate this build. Recipe tiers, energy costs, thresholds and block distances below come from the installed artifact and Auram's configuration.
- The Information Tablet is `draconicevolution:info_tablet`, also supplied by Auram's Akashic Tome. `InfoTablet.openPIGui` delegates to Project Intelligence, which is absent from the pack. Without it the item shows a link for the missing guide. The Journal can use the tablet as discovery and provide directions players can follow using JEI and the native machine screens.
- The pack already lets VeinST use modular pickaxes and staves. DE appears in the GameStages known-stage list. Checked the active KubeJS and CraftTweaker inputs for DE adjustments. Cross-mod recipes use DE items, while native recipes examined for this chapter keep the installed mod's progression.

## What players do in the installed mod

| Route | Native progression and limits | Evidence |
| --- | --- | --- |
| Draconium and workshop | Deep Overworld Draconium generates at Y−64 through −48. The Nether feature targets Y4–16, and the End uses three ore passes in Y0–70. Smelt the ore or dust as shown in JEI. Make a Draconium Core, then make the Wyvern Core and Wyvern Energy Core for equipment, storage, and automation. The native Generator burns solid fuel. The Draconium Chest can run its powered smelting functions. | Ore placed features, component recipes, `TileGenerator`, and `TileDraconiumChest`. |
| Fusion | Set a Fusion Crafting Core and point each injector inward. Keep the line to the core clear. In Auram the scan reaches 16 blocks along the axes, with a one-block side offset and a cardinal distance strictly greater than two. Supply energy to the occupied injectors and put the catalyst in the core. Each recipe checks the tiers of ingredient-bearing injectors, validates the layout again at completion, consumes inputs and creates the output. | `TileFusionCraftingCore.updateInjectors`, `IFusionRecipe`, the installed `brandon3055/DraconicEvolution.cfg`, and the JEI category. |
| Tier sequence | The Basic injector is a regular crafting recipe. The Wyvern upgrade takes 32,000 OP at Draconium tier. The Awakened injector takes 256,000 at Wyvern tier. The Chaotic injector takes 8,000,000 at Draconic tier. A Dragon Heart, four draconium blocks, and six cores produce four Awakened Draconium Blocks at Wyvern tier for 50,000,000. Chaotic Core fusion takes 100,000,000 at Draconic tier. | Installed injector, Awakened Draconium and Chaotic Core recipes. The registered `awakened_crafting_injector` is the Draconic Fusion Crafting Injector in English. |
| Modular equipment | Wyvern tools use their vanilla counterparts as catalysts and generally cost 8,000,000 OP, Draconic equipment typically uses the matching Wyvern item at 32,000,000, and Chaotic upgrades typically use their Draconic equivalents at 128,000,000. The Draconic Staff has a separate 256,000,000 recipe. Both Chaotic Staff recipes take 1,024,000,000. Use the modular-item screen to fit modules to the appropriate device grid and the configuration screen to adjust speed, area, flight or other options. | Shipped tool and module recipes, `ModuleGrid`, `ModuleHost`, `PropertyData`, and the configured equipment values. Bare modular items start with zero OP capacity at Auram defaults. Install an Energy Module before charging. Tier, slot dimensions and duplicate-module limits apply. |
| Mining, combat and armor | A powered pick or staff can mine in a configurable area when an AOE module fits. Native AOE checks each block's Forge break event and harvest eligibility. A powered modular bow checks charge and ammunition or its module before launching. The chestpiece accepts shield controllers and shield capacity, flight and last-stand modules. Shield strength, passive draw, recharge cost, and damage handling have separate rules. Capacitors, the Transfuser and an installed energy-link module provide several charging options. | `IModularMiningTool`, `ModularBow`, `ModularChestpiece`, `ShieldControlEntity`, `LastStandEntity`, `EnergyLinkEntity`, and `TileEnergyTransfuser`. |
| Energy networks | A binder creates links from real endpoints. I/O crystals attach to adjacent blocks and toggle between input and output. Relay crystals extend the network, and wireless crystals connect compatible machines by face. Both ends must have range and free link capacity. Flux Gates regulate OP flow. The pack ships links and energy storage as separate native systems. | `BinderHandler`, `TileCrystalBase`, the three crystal classes, and Flux Gate recipe and tile. |
| Energy core | Build one of eight shell patterns, add four suitable stabilizers, and validate the core. Stabilizers are within 16 blocks and share a plane around the center. Tiers 5–8 need advanced stabilizers. The Guide displays the missing shell, and Assemble can use your inventory. A glass-topped or glass-bottomed Pylon forms an endpoint for insertion or extraction. Using two Pylons with independent modes lets you charge and draw. Tier 1 starts at 45,500,000 OP. Tier 7 stores 2,140,000,000,000 and tier 8 uses the native large-capacity implementation. | `TileEnergyCore`, `TileEnergyCoreStabilizer`, `TileEnergyPylon`, eight shipped structures and configured capacities. |
| Transport | Bind a plain Dislocator to a location, and look for the life/durability cost when using it. The Advanced Dislocator remembers several destinations and uses Ender Pearls. The configured defaults are 32 blocks of blink range, four blinks per pearl, a five-tick blink cooldown, and a 1,024-pearl capacity. Receptacles and portal frames, pedestals, and paired or player-bound Dislocators support distinct transport setups. | `Dislocator`, `DislocatorAdvanced`, `BoundDislocator`, `TileDislocatorReceptacle`, `TileDislocatorPedestal`, and the installed routing recipes. |
| Automation and utility | Tier cores convert vanilla spawners into Stabilized Spawners. Capture a Mob Soul with Reaper and use it to set the target. Auram disables boss soul drops. Spawner delays progress from 200–800 ticks at the first tier to 25–100 at Chaotic. The Mob Grinder needs 80 OP per health point at Auram defaults. The Disenchanter moves enchantments onto books for XP. The Celestial Manipulator can spend energy to alter time or weather. Particle Generator, Potentiometer, Entity Detector, Rain Sensor, Magnet, and decorative blocks round out the workshop. | `StabilizedSpawner`, `TileStabilizedSpawner`, `LootEventHandler`, `TileGrinder`, `DisenchanterMenu`, `TileCelestialManipulator`, and machine data. |
| Dragons and Chaos | The Ender Dragon yields an item Dragon Heart and Draconium Dust. The Chaos Islands appear near multiples of 10,000 on the End grid, away from the central island. The Guardian heals from its crystals. Crystal shields must be opened by the Guardian's attacks or bypassed with suitable Chaotic damage. The center crystal remains protected until the world's Guardian fight is cleared. Mining it produces up to the configured five Chaos Shards and removes the native crystal structure. This release leaves the old island implosion unimplemented. | `LootEventHandler`, `ChaosIslandFeature`, `GuardianFightManager`, `GuardianCrystalEntity`, `ChaosCrystal`, and the installed config. Default Guardian health/shield are 1,000/16,000. |
| Reactor | Use Chaotic fusion for the Reactor Core (64,000,000 OP), the Injector (16,000,000), and each of four Stabilizers (16,000,000 each). Put stabilizers on a single plane and point their front faces at the center. The native scan accepts facing components four through seven blocks away. Place the input injector on an unused axis. Feed Awakened Draconium and charge. The native Activate check requires 2,000 °C and at least half saturation and shield when warming up. Regulate energy flowing into the injector and out of a stabilizer independently. Keep an input reserve and enable failsafe while learning. For a native safe stop, keep power to the shield while the reactor cools and the failsafe handles the configured state transition. | `TileReactorCore`, native components and menus, Chaotic recipes, `FluxGate`, and Project Intelligence's Reactor Basic Operation and Regulation guides. Meltdowns are enabled in Auram, so the Journal covers containment and shutdown. |

Native hooks with clear player attribution include manual fusion requests followed by committed output, legal module insertion from the modular inventory, accepted block removal and paid ranged shots, player crystal links, activation through native Energy Core and Reactor menus, and completed personal Dislocator moves. Redstone can start fusion without a player. The power network can transfer while nobody is using its UI. Forge's break event precedes the actual removal. Proof should come from the resulting native change in each case.

## Journal and integration design

The **Draconic** skill covers the entire installed mod. Assign it when an online survival player holds an Information Tablet, including the active tablet in an Akashic Tome, crafts a qualifying workshop item, or succeeds at attributable native DE work. Inventory possession is useful for catching up on past work once enrolled. Loose ore or dust, an inactive Tome, a normal End Dragon kill with unrelated gear, and a teammate's discovery do not enroll a player. The chapter remains visible to an enrolled player and only reveals eligible nodes and earlier completed work.

- **Workshop** follows the basic cores through generation, storage, smelting, item retrieval, monitoring, the Disenchanter, Transfuser and Celestial Manipulator.
- **Fusion** introduces build geometry and power first, then Basic through Chaotic injectors. Players will see their catalyst, typical power draw and the JEI recipe in the node descriptions. Give a completed manual fusion its own milestone. The Dragon Heart route supplies the Awakened chapter branches.
- **Equipment** covers native modular crafting across all three tiers, tool configuration, AOE, the bow, armor shield and utility modules, capacitors and wireless charging, last stand and flight. Award repeat XP for actual paid modular digging and projectile launches.
- **Energy** covers wires independent of crystals, all crystal classes, actual links, Flux Gate flow regulation, eight Energy Core tiers and input/output Pylons. A validated high-tier activation gates the Energy Storage Power reward.
- **Dislocation and mob automation** covers simple and advanced bindings, pearl fuel and blink, a paired portal, pedestals and magnets, converted spawners, Reaper and souls, grinder and mob redstone control.
- **Chaos and reactor** covers the configured End grid, Guardian crystals, shard collection, Chaotic equipment, reactor assembly, a powered start and a controlled cooldown. Equipment, energy storage, and the reactor each have independent branches. A safe reactor cycle with native state transitions gates the second Power reward.

All XP, Knowledge, Power and table rolls are manually claimed through FTB Quests. Each completed node gets a small amount of XP and most technical nodes give Knowledge. Keep three tiered tables reusable by the rest of the pack. Common rewards supplement basic Draconium assemblies with ore, dust, ingots or builder supplies. Rare rewards provide workshop wiring and surplus Basic components once players have built early machinery. Epic rewards provide appreciable quantities of previously reached materials and equipment infrastructure. Keep Dragon Hearts, Chaos Shards, Awakened output, late-tier equipment and Reactor components out of random draws. Place each branch in a separate region with connecting prerequisite lines, four-color descriptions with steps and field notes, and icons from native items. Write roughly two dozen native-mechanics Tips because this installation has no working tablet reader.

Record manual fusion, native module installs, paid mining and ranged work, shield recovery after damage, player-directed crystal links, validated Energy Core starts, real personal teleports, and validated reactor starts/stops with the responsible player. Use existing gameplay XP windows for repeat actions, and one-time receipts for tiered milestones. Paid results can catch up already enrolled players when they repeat them. Possession and genuine vanilla/DE crafting history cover equipment paths retroactively. Record core and reactor snapshots by world and position. A nearby player never inherits anonymous machine XP. Restart or unload should preserve permanent milestones. Store fusion attribution with the native transaction and clear it on cancellation or completion. If the operator is offline when fusion or reactor cooldown finishes, queue their first-time proof for the next eligible login.

### Adaptations

Earn each unlock yourself. Each power takes one Power slot. Ranks cost 3, 3 and 4 Knowledge before discounts. To tap, sneak and left-click once.
 Existing saves keep the same IDs. Prior unlocks can carry over through the save upgrade. A party quest alone does not unlock a power.

#### Fusion Memory (`auram:draconic/fusion_timing`)

Finish a fusion. Tap the core with paper to save or a torch to show. Use a stick to switch. Save two layouts per session. Light the injectors for the selected job.

At II, tap with a hopper to fill from your pack by tier. At III, tap with a clock to queue both jobs for up to 10 minutes. Stay under 16 blocks away and take each result. Tap again to cancel.

Uses your ingredients and normal fusion power. No cooldown.

#### Lifeline (`auram:draconic/efficient_link`)

Charge gear through an Energy Link. Tap the machine with a linked tool. Keep holding it within 12 blocks. Beam OP to a machine for 15 seconds.

At II, hold redstone offhand to follow a nearby player who stays crouched in sight. At III, hold a torch offhand to charge your gear and visible crouching players' gear within six blocks of the spot.

Up to 2,000 OP per tick per player or machine. Tap again to stop.

#### Dragon's Eye (`auram:draconic/efficient_release`)

Fire a modular bow. Shoot while sneaking with string offhand. Hang a shot up to six blocks ahead. It fires at a passing monster.

At II, sneak and hit a monster with the bow to aim the shot. At III, sneak and shoot with a tripwire hook offhand to hang 2 to 6 shots, up to 24 blocks apart. A monster crossing the line fires them all.

Normal shot cost. Shots wait 30 seconds, then fly on.

#### Impact Battery (`auram:draconic/shield_recovery`)

Let your shield recover after a hit. Tap the ground with redstone dust. Save the last blocked hit for a blast within six blocks.

At II, shoot a modular bow while sneaking with dust offhand to add the hit to your shot. At III, tap with a redstone block for a six-block dome. Each point stops one incoming shot for up to 10 seconds.

One worn or held item must supply 1,000 OP per point, up to 40 points. No cooldown.

#### Return Rift (`auram:draconic/pearl_reserve`)

Blink with an Advanced Dislocator. Tap a block with the Dislocator within four blocks of where you landed. Return to your starting point within five seconds.

At II, hold a hopper offhand to fetch a dropped item at the start. At III, tap with a pearl offhand to extend the rift to 15 seconds. Tap again to return. A companion at your landing spot can then tap with a pearl to follow.

Normal blink cost. Extending the rift spends one extra stored pearl. No cooldown.

## Quest ledger

| Order | Dependencies | Personal proof or hardware | XP / Knowledge / Power | Supplies | Reference |
| --- | --- | --- | --- | --- | --- |
| Open the Information Tablet (`7AC6000000000100`) | — | `discovery` | 10 / 1 / 0 | — | InfoTablet and Auram Tome |
| Start with Draconium (`7AC6000000000200`) | Open the Information Tablet | `draconicevolution:draconium_ingot`, `draconicevolution:draconium_core` | 13 / 2 / 0 | Common roll | Installed ore features and components/draconium_core |
| Build Wyvern Controllers (`7AC6000000000300`) | Start with Draconium | `draconicevolution:wyvern_energy_core`, `draconicevolution:wyvern_core` | 16 / 2 / 0 | — | components/wyvern_core and wyvern_energy_core |
| Burn Fuel for OP (`7AC6000000000400`) | Start with Draconium | `draconicevolution:generator` | 14 / 2 / 0 | minecraft:coal ×12 | TileGenerator |
| Smelt from Your Storage (`7AC6000000000500`) | Burn Fuel for OP | `draconicevolution:draconium_chest` | 14 / 2 / 0 | — | Draconium Chest menu and recipes |
| Wire a Charging Station (`7AC6000000000600`) | Build Wyvern Controllers | `draconicevolution:energy_transfuser` | 17 / 2 / 0 | Rare roll | TileEnergyTransfuser |
| Salvage an Enchantment (`7AC6000000000700`) | Build Wyvern Controllers | `draconicevolution:disenchanter` | 14 / 2 / 0 | minecraft:book ×6 | DisenchanterMenu |
| Read Weather and Signal (`7AC6000000000800`) | Burn Fuel for OP | `draconicevolution:rain_sensor`, `draconicevolution:potentiometer` | 14 / 2 / 0 | — | Rain Sensor and Potentiometer |
| Create a Sky Control Station (`7AC6000000000900`) | Build Wyvern Controllers | `draconicevolution:celestial_manipulator` | 23 / 3 / 0 | — | TileCelestialManipulator and LootEventHandler |
| Fit Out the Workshop (`7AC6000000000A00`) | Read Weather and Signal | `draconicevolution:particle_generator`, `draconicevolution:infused_obsidian` | 14 / 2 / 0 | — | Registered construction blocks and recipes |
| Set Up Fusion Crafting (`7AC6000000000B00`) | Open the Information Tablet | `draconicevolution:crafting_core`, `draconicevolution:basic_crafting_injector` | 17 / 3 / 0 | Draconium Ingot ×4 | TileFusionCraftingCore.updateInjectors |
| Complete a Paid Fusion (`7AC6000000000C00`) | Set Up Fusion Crafting | `fusion/paid` | 19 / 3 / 0 | — | IFusionRecipe and native Start packet |
| Upgrade to Wyvern Injectors (`7AC6000000000D00`) | Complete a Paid Fusion | `draconicevolution:wyvern_crafting_injector` | 16 / 2 / 0 | — | machines/wyvern_crafting_injector |
| Recover a Dragon Heart (`7AC6000000000E00`) | Upgrade to Wyvern Injectors | `draconicevolution:dragon_heart` | 22 / 3 / 0 | — | LootEventHandler |
| Awaken Draconium (`7AC6000000000F00`) | Recover a Dragon Heart | `draconicevolution:awakened_draconium_block` | 25 / 4 / 0 | — | awakened_draconium_block recipe |
| Prepare Draconic Cores (`7AC6000000001000`) | Awaken Draconium | `draconicevolution:awakened_core`, `draconicevolution:draconic_energy_core` | 20 / 3 / 0 | — | components/awakened_core and draconic_energy_core |
| Upgrade to Draconic Injectors (`7AC6000000001100`) | Awaken Draconium | `draconicevolution:awakened_crafting_injector` | 19 / 3 / 0 | — | machines/awakened_crafting_injector |
| Finish a Chaotic Injector Array (`7AC6000000001200`) | Upgrade to Draconic Injectors | `draconicevolution:chaotic_crafting_injector` | 24 / 3 / 0 | — | machines/chaotic_crafting_injector |
| Build a First Modular Tool (`7AC6000000001300`) | Open the Information Tablet | `draconicevolution:wyvern_pickaxe` | 19 / 3 / 0 | — | tools/wyvern_pickaxe and module screen |
| Fit Your First Module (`7AC6000000001400`) | Build a First Modular Tool | `module/installed` | 16 / 2 / 0 | — | ModuleGrid.cellClicked and recipe module_core |
| Excavate with an Area Module (`7AC6000000001500`) | Fit Your First Module | `draconicevolution:item_wyvern_aoe`, `tool/aoe` | 19 / 3 / 0 | — | IModularMiningTool and installed AOE |
| Equip a Wyvern Tool Rack (`7AC6000000001600`) | Build a First Modular Tool | `draconicevolution:wyvern_axe`, `draconicevolution:wyvern_shovel`, `draconicevolution:wyvern_hoe`, `draconicevolution:wyvern_sword` | 19 / 2 / 0 | — | Wyvern tool fusion recipes |
| Tune Speed and Capacity (`7AC6000000001700`) | Fit Your First Module | `draconicevolution:item_wyvern_speed`, `draconicevolution:item_wyvern_energy` | 14 / 2 / 0 | — | ModuleTypes SPEED and ENERGY |
| Fire a Modular Bow (`7AC6000000001800`) | Build a First Modular Tool | `draconicevolution:wyvern_bow`, `tool/bow` | 20 / 3 / 0 | — | ModularBow.releaseUsing |
| Tune the Projectile (`7AC6000000001900`) | Fire a Modular Bow | `draconicevolution:item_wyvern_proj_velocity`, `module/item_wyvern_proj_velocity` | 14 / 2 / 0 | — | ProjectileData and native bow launch |
| Power a Modular Chestpiece (`7AC6000000001A00`) | Build a First Modular Tool | `draconicevolution:wyvern_chestpiece` | 18 / 3 / 0 | — | tools/wyvern_chestpiece |
| Recover Your Shield (`7AC6000000001B00`) | Power a Modular Chestpiece | `draconicevolution:item_wyvern_shield_control`, `draconicevolution:item_wyvern_shield_capacity`, `tool/shield` | 20 / 3 / 0 | — | ShieldControlEntity |
| Prepare Flight and Last Stand (`7AC6000000001C00`) | Power a Modular Chestpiece | `draconicevolution:item_wyvern_flight`, `draconicevolution:item_wyvern_undying` | 19 / 3 / 0 | — | Flight and Undying modules |
| Power Gear from a Capacitor (`7AC6000000001D00`) | Fit Your First Module | `draconicevolution:wyvern_capacitor` | 16 / 2 / 0 | — | DraconiumCapacitor.handleTick |
| Draw through an Energy Link (`7AC6000000001E00`) | Power Gear from a Capacitor | `draconicevolution:item_wyvern_energy_link`, `energy/link_charge` | 22 / 3 / 0 | — | EnergyLinkEntity.tick |
| Build a Draconic Armory (`7AC6000000001F00`) | Equip a Wyvern Tool Rack | `draconicevolution:draconic_pickaxe`, `draconicevolution:draconic_sword`, `draconicevolution:draconic_bow`, `draconicevolution:draconic_chestpiece`, `draconicevolution:draconic_capacitor` | 25 / 4 / 0 | Epic roll | Draconic equipment recipes |
| Fuse a Draconic Staff (`7AC6000000002000`) | Build a Draconic Armory | `draconicevolution:draconic_staff` | 27 / 4 / 0 | — | tools/draconic_staff |
| Master the Chaotic Staff (`7AC6000000002100`) | Fuse a Draconic Staff | `draconicevolution:chaotic_staff`, `draconicevolution:chaotic_chestpiece` | 32 / 5 / 0 | — | tools/chaotic_staff, chaotic_staff_alt and chaotic_chestpiece |
| Wire Basic Energy Crystals (`7AC6000000002200`) | Open the Information Tablet | `draconicevolution:crystal_binder`, `draconicevolution:basic_io_crystal`, `draconicevolution:basic_relay_crystal`, `energy/link` | 18 / 3 / 0 | — | BinderHandler and TileCrystalBase |
| Add a Wireless Endpoint (`7AC6000000002300`) | Wire Basic Energy Crystals | `draconicevolution:basic_wireless_crystal`, `energy/wireless_link` | 18 / 3 / 0 | — | TileCrystalWirelessIO |
| Extend Relay Range and Capacity (`7AC6000000002400`) | Add a Wireless Endpoint | `draconicevolution:wyvern_relay_crystal`, `draconicevolution:wyvern_io_crystal`, `draconicevolution:draconic_relay_crystal`, `draconicevolution:draconic_io_crystal`, `draconicevolution:draconic_wireless_crystal` | 20 / 3 / 0 | Rare roll | Crystal tier recipes and TileCrystalBase |
| Regulate Power and Fluid (`7AC6000000002500`) | Wire Basic Energy Crystals | `draconicevolution:flux_gate`, `draconicevolution:fluid_gate` | 17 / 2 / 0 | minecraft:redstone ×8 | Transport gates and recipes |
| Activate the First Energy Core (`7AC6000000002600`) | Wire Basic Energy Crystals | `draconicevolution:energy_core`, `draconicevolution:energy_core_stabilizer`, `energy/tier_1` | 20 / 3 / 0 | — | TileEnergyCore and native multiblock definitions |
| Use an Input and Output Pylon (`7AC6000000002700`) | Activate the First Energy Core | `draconicevolution:energy_pylon`, `energy/pylon_input`, `energy/pylon_output` | 20 / 3 / 0 | — | TileEnergyPylon.handleRemoteClick |
| Grow the Core to Tier 2 (`7AC6000000002800`) | Activate the First Energy Core | `energy/tier_2` | 15 / 2 / 0 | — | DE core definition tier 2 |
| Assemble the Tier 3 Shell (`7AC6000000002900`) | Grow the Core to Tier 2 | `energy/tier_3` | 15 / 2 / 0 | — | DE core definition tier 3 |
| Bring Tier 4 Online (`7AC6000000002A00`) | Assemble the Tier 3 Shell | `energy/tier_4` | 19 / 2 / 0 | — | DE core definition tier 4 |
| Make Advanced Stabilizers (`7AC6000000002B00`) | Bring Tier 4 Online | `energy/tier_5` | 21 / 3 / 0 | — | DE core definition tier 5 and TileEnergyCoreStabilizer |
| Commission Tier 6 Capacity (`7AC6000000002C00`) | Make Advanced Stabilizers | `energy/tier_6` | 22 / 3 / 0 | — | DE core definition tier 6 |
| Store Trillions of OP (`7AC6000000002D00`) | Commission Tier 6 Capacity | `energy/tier_7` | 25 / 4 / 0 | — | DE core definition tier 7 and Auram capacities |
| Complete the Tier 8 Energy Core (`7AC6000000002E00`) | Store Trillions of OP | `energy/tier_8` | 35 / 5 / 1 | Epic roll | DE core definition tier 8 and native activated tier |
| Bind a Personal Dislocator (`7AC6000000002F00`) | Open the Information Tablet | `draconicevolution:dislocator`, `transport/teleported` | 18 / 3 / 0 | — | Dislocator.use and native move |
| Save Several Destinations (`7AC6000000003000`) | Bind a Personal Dislocator | `draconicevolution:advanced_dislocator` | 19 / 3 / 0 | minecraft:ender_pearl ×4 | tools/advanced_dislocator and native GUI |
| Make a Fueled Blink (`7AC6000000003100`) | Save Several Destinations | `transport/blink` | 19 / 3 / 0 | — | DislocatorAdvanced.handleBlink |
| Prepare Paired Routes (`7AC6000000003200`) | Bind a Personal Dislocator | `draconicevolution:p2p_dislocator_unbound`, `draconicevolution:player_dislocator_unbound` | 14 / 2 / 0 | — | BoundDislocator and two unbound recipes |
| Build an Infused Portal (`7AC6000000003300`) | Prepare Paired Routes | `draconicevolution:dislocator_receptacle`, `draconicevolution:dislocator_pedestal`, `draconicevolution:infused_obsidian` | 21 / 3 / 0 | — | TileDislocatorReceptacle and TileDislocatorPedestal |
| Pull and Protect Loose Drops (`7AC6000000003400`) | Bind a Personal Dislocator | `draconicevolution:magnet`, `draconicevolution:dislocation_inhibitor` | 15 / 2 / 0 | — | Magnet.updateMagnet and Dislocation Inhibitor |
| Upgrade Your Item Dislocator (`7AC6000000003500`) | Pull and Protect Loose Drops | `draconicevolution:advanced_magnet` | 14 / 2 / 0 | — | Awakened Item Dislocator recipe |
| Stabilize a Vanilla Spawner (`7AC6000000003600`) | Bind a Personal Dislocator | `draconicevolution:stabilized_spawner` | 18 / 3 / 0 | — | StabilizedSpawner and spawner conversion |
| Collect a Mob Soul (`7AC6000000003700`) | Stabilize a Vanilla Spawner | `draconicevolution:mob_soul` | 21 / 3 / 0 | — | LootEventHandler and TileStabilizedSpawner |
| Build a Controlled Mob Room (`7AC6000000003800`) | Collect a Mob Soul | `draconicevolution:grinder`, `draconicevolution:entity_detector`, `draconicevolution:entity_detector_advanced` | 20 / 3 / 0 | Rare roll | TileGrinder and Entity Detector recipes |
| Navigate to the Outer End (`7AC6000000003900`) | Open the Information Tablet | `draconicevolution:end_draconium_ore` | 17 / 3 / 0 | — | End placed ore features and ChaosIslandFeature |
| Defeat the Chaos Guardian (`7AC6000000003A00`) | Navigate to the Outer End | `dragon/guardian` | 39 / 5 / 0 | — | GuardianFightManager and GuardianCrystalEntity |
| Recover the Heart of the Island (`7AC6000000003B00`) | Defeat the Chaos Guardian | `draconicevolution:chaos_shard`, `draconicevolution:large_chaos_frag` | 29 / 4 / 0 | — | TileChaosCrystal and fragment recipes |
| Make a Chaotic Core (`7AC6000000003C00`) | Recover the Heart of the Island | `draconicevolution:chaotic_core`, `draconicevolution:chaotic_energy_core` | 25 / 4 / 0 | — | components/chaotic_core and chaotic_energy_core |
| Upgrade to Chaotic Equipment (`7AC6000000003D00`) | Make a Chaotic Core | `draconicevolution:chaotic_pickaxe`, `draconicevolution:chaotic_sword`, `draconicevolution:chaotic_bow`, `draconicevolution:chaotic_capacitor` | 30 / 4 / 0 | Epic roll | Chaotic equipment recipes |
| Fuse the Reactor Components (`7AC6000000003E00`) | Make a Chaotic Core | `draconicevolution:reactor_core`, `draconicevolution:reactor_injector`, `draconicevolution:reactor_stabilizer`, `draconicevolution:chaotic_crafting_injector` | 28 / 4 / 0 | Flux Gate ×2 | Installed reactor recipes |
| Charge Containment Before Starting (`7AC6000000003F00`) | Fuse the Reactor Components | `reactor/warm` | 26 / 4 / 0 | — | TileReactorCore.canCharge and structure scan |
| Start a Controlled Reactor Run (`7AC6000000004000`) | Charge Containment Before Starting | `reactor/run` | 32 / 5 / 0 | — | TileReactorCore.canActivate and RUNNING |
| Bring a Running Reactor Back to Cold (`7AC6000000004100`) | Start a Controlled Reactor Run | `reactor/safe_stop` | 42 / 6 / 1 | Epic roll | TileReactorCore STOPPING, COOLING and COLD |
| Tame the Mining Beam (`7AC6000000004200`) | Excavate with an Area Module | `draconicevolution:item_wyvern_mining_stability`, `draconicevolution:item_wyvern_ender_collection`, `draconicevolution:item_wyvern_junk_filter` | 19 / 3 / 0 | — | Mining Stability, Ender Collection and Selective Incineration modules |
| Collect a Whole Tree (`7AC6000000004300`) | Tame the Mining Beam | `draconicevolution:item_wyvern_tree_harvest` | 14 / 2 / 0 | — | Tree Harvest module recipes and native action |
| Fit a Travel Chestpiece (`7AC6000000004400`) | Power a Modular Chestpiece | `draconicevolution:item_wyvern_auto_feed`, `draconicevolution:item_wyvern_aqua_adapt`, `draconicevolution:item_wyvern_night_vision` | 18 / 3 / 0 | — | Auto Feed, Aqua Adapt and Night Vision modules |
| Tune Ground Movement (`7AC6000000004500`) | Prepare Flight and Last Stand | `draconicevolution:item_wyvern_jump`, `draconicevolution:item_wyvern_hill_step` | 14 / 2 / 0 | — | Jump and Hill Step modules |
| Configure the Bow’s Flight Path (`7AC6000000004600`) | Tune the Projectile | `draconicevolution:item_wyvern_proj_accuracy`, `draconicevolution:item_wyvern_auto_fire`, `draconicevolution:item_wyvern_proj_grav_comp`, `draconicevolution:item_wyvern_proj_penetration` | 20 / 3 / 0 | — | ProjectileData and Auto Fire |
| Advance the Modular Loadout (`7AC6000000004700`) | Build a Draconic Armory | `draconicevolution:item_draconic_proj_anti_immune`, `draconicevolution:item_draconic_damage`, `draconicevolution:item_draconic_ender_collection`, `draconicevolution:item_draconic_flight` | 25 / 4 / 0 | — | Draconic module set and Flight data |

The Journal awards 1433 Draconic XP, 209 Knowledge, and 2 Power across the chapter.

## Reward tables and field notes

| Tier | Reusable table | Example rolls |
| --- | --- | --- |
| Common | Draconic Evolution · Draconium Supplies | Five Draconium Dust, four Draconium Ingots, or construction supplies. |
| Rare | Draconic Evolution · Powered Workshop | Two Draconium Cores, four Basic Relay Crystals, or ten Draconium Ingots. |
| Epic | Draconic Evolution · Workshop Reserve | Three Wyvern Energy Controllers, eight Draconium Cores, or three Flux Gates. |

The chapter links eight manual single-stack rolls across the three tables. Thirty-one Tips cover the native workshop, power, modules, transport, and the two End encounters.

## Earlier release verification

- AuramCore 1.0.156 passed the reobfuscated Forge production build and 136 unit tests. The dedicated fixture verified fresh personal discovery by holding the tablet or its morphed equivalent, crafting a core, and historical crafting. Picking up dust and storing a tablet left a fresh profile hidden. It then exercised native fusion with real recipes and injector charging, area mining and module placement, arrow and OP consumption, shield recovery, pearl-fueled displacement, actual crystal endpoints and Energy Link payments.
- Constructed and activated all eight Energy Core tiers using the shipped multiblock definitions. Verified 3×3 stabilizers and actual tier-8 storage beyond a signed long. The reactor fixture formed the full structure and charged from Cold, entered Running only after reaching the native thresholds, ran for 650 ticks with containment power, and passed Stopping and Cooling to Cold.
- All 71 Journal nodes completed in dependency order with their typed tasks. Some elective receipts, including the Chaos Guardian encounter, were supplied by the fixture after checking the installed native conditions and drops. The fixture checked all eight table rolls, all five Adapt prerequisites and ranks, personal XP and Knowledge, and two unique Power payouts per eligible party member. A fresh dedicated restart retained enrollment, native proof, rank III, explicit unassignment, and both Power claims.
- The muted, no-focus client checked native tablet behavior without Project Intelligence, personal reveal, future-node visibility, reward titles and icons, all 26 Tips, and chapter layout at two scales. The capture shows the fully revealed chapter after supplying fixture progress. [Welcome](draconicevolution/welcome.png) · [Full chapter](draconicevolution/overview.png) · [Route detail](draconicevolution/workshop.png) · [Styled quest](draconicevolution/detail.png).
