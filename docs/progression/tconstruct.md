# Tinkers’ Construct progression in Auram

## Installed version and references

Auram installs Tinkers’ Construct 3.11.2.166 and Mantle 1.11.97 for
Minecraft 1.20.1 Forge. The TConstruct jar has SHA-256
`653b49d73481a1325ba78adc7273dee6c765a51bafdf264a7510576d6ef91c43`,
and matches the SHA-512 of the published artifact. The exact source is
`44bfab04f9f79365c963fb8cc087745a03f80823` at tag `v3.11.2.166`.
[Release source](https://github.com/SlimeKnights/TinkersConstruct/releases/tag/v3.11.2.166) ·
[Published artifact](https://modrinth.com/mod/tinkers-construct/version/kJ9LD194)

| Native volume | English entries | Pages for this chapter |
| --- | ---: | --- |
| Materials & You | 37 | `intro/partbuilder` and its pattern diagram, `intro/tinkerstation2` and the three-part slot limit, `tools/repairing`, `tools/part_swapping`, `tools/recycling` |
| Puny Smelting | 148 | `melting/features`, `melting/meltergui2`, `casting/sandcast`, `casting/goldcast`, `casting/automation`, `movingfluids/channel2`, `worktable/extract_modifier`, Traveler’s gear |
| Mighty Smelting | 113 | `smeltery/multiblock`, `smeltery/structurerequirements`, `smeltery/alloying`, `entitymelting/entitymelting`, `intro/tinkers_anvil`, `tools/designing`, `tools/tanks` |
| Fantastic Foundry | 33 | `foundry/structurerequirements`, `foundry/byproducts` and tank diagram, `alloyer/features`, `alloyer/proxy_tank`, `blazing_blood/head`, `blazing_blood/ichor` |
| Tinkers’ Gadgetry | 40 | `exploration/cobalt_ore`, `exploration/island/skyslime`, `exploration/island/enderslime`, `exploration/geode/ichor`, `gadgets/piggybackpack`, `gadgets/fancy_frame`, `ancient/tconstruct_war_pick`, `staffs/tconstruct_ender_staff`, Slimesuit |
| Encyclopedia of Tinkering | 248 | `intro/focus`, `tools/broad`, `tools/staff`, `abilities/harvest`, `defense/protection`, `slotless/bonus`, `armor/info` |

The installed archive provides these pages under
`assets/tconstruct/book/<volume>/en_us`, with shared diagrams under
`assets/tconstruct/book/images`. All six are available directly or in
selected form through Auram’s Akashic Tome. The starter book spawn is disabled.
A blank book plus Pattern makes Materials & You, Grout makes Puny Smelting,
Nether Grout makes Fantastic Foundry, and Skyslime makes Tinkers’ Gadgetry.
Pour 250 mB Seared Stone over a blank book for Mighty Smelting. Pour 90 mB
gold over a blank book for the Encyclopedia. The recipe folder is
`data/tconstruct/recipes/common`. The Encyclopedia is a catalogue of
options. The other volumes give setup and operation instructions.

## Research before authoring

| System | Installed recipe, behavior, and observable success |
| --- | --- |
| First tools | Two planks and two sticks arranged diagonally give six Patterns. Two Patterns plus two matching planklike blocks form a Part Builder. A Tinker Station takes three Patterns and four matching planks. Insert a Pattern and Wood, select a part, and take a material-tagged result. The ordinary Pattern is consumed. The Part Builder computes material leftovers independently. The Station combines a Pick Head, Tool Binding and Tool Handle into a Pickaxe. The output preserves the material order and displays a head-dependent tier. See `tables/pattern`, `tables/part_builder`, `tables/tinker_station` and the Pickaxe tool definition. |
| Repairs and modifier work | The Station repairs tools with eligible part materials and swaps an appropriate replacement part. A compatible Repair Kit can also be right-clicked over a damaged tool in an inventory. Auram uses a 2.0 repair-kit material amount. Material traits, tool traits, upgrades, defenses, abilities, slotless bonuses, and cosmetic modifiers use their own rules. A Modifier Worktable uses wet sponge or venom to remove a modifier. Extraction writes it to a crystal whose capacity matches the slot (Skyslime upgrades, Earthslime defense, Ichor abilities, amethyst slotless, Enderslime general). The selected modifier and the resulting slot count can be inspected. See `tables/tinker_station_repair`, `tables/tinker_station_part_swapping`, the worktable pages and `tools/modifiers`. |
| Melter and casting | Clay ball, sand and gravel yield two Grout. Seared Brick from fired Grout is used for the Melter, tables, faucets, and basin. The Melter takes five Seared Bricks and an empty gauge, fits above a Heater or compatible fuel tank, holds nine ingots, and melts three items at once. A Heater uses solid fuel. A fuel tank uses liquid fuel. A wood part can imprint a one-use sand cast. A poured gold cast consumes its pattern part and takes 90 mB for a Pick Head Cast. The reusable cast survives pouring a metal part, which consumes two ingots for a Pick Head. The result is tangible only after cooling, and the cast stays in the table when used normally. See `smeltery/seared/melter`, `smeltery/casts/gold/pick_head`, and `tools/parts/casting/pick_head_*_cast`. |
| Smeltery and distribution | A Basin casts the Controller with 360 mB Copper around a tagged seared brick block. Build a rectangular usable floor, hollow interior, first wall ring, controller and fuel tank. Corners and edges are optional on the Smeltery. A drain accepts compatible fluid tools and routes the selected lowest tank layer through a faucet. A chute moves items, and a duct mirrors a clicked fluid selection through its filter. The formed controller opens the real tank menu. A channel moves fluids horizontally and down, with direction indicated by arrows. Redstone and hoppers can automate casting. The controller supports multiple metals and alloys only when the input ratios, capacity and temperature permit. See `smeltery/casting/seared/smeltery_controller`, `smeltery/structure` advancement, and Mighty Smelting. |
| Metal ratios and late heat | 90 mB Iron + 250 mB Skyslime + 250 mB Seared Stone gives 180 mB Slimesteel at 900°C. Lava is 1,000°C. 90 mB Cobalt + 90 mB Gold + 250 mB Magma gives 180 mB Queen’s Slime at 1,150°C. 270 mB Cobalt + 90 mB molten Debris yields 360 mB Manyullyn at 1,200°C. 180 mB Copper + 90 mB Cobalt + 100 mB molten Quartz yields 180 mB Hepatizon at 1,400°C. Blazing Blood burns at 1,500°C. Melting a Blaze Head gives 100 mB at 1,000°C. A live Blaze can directly produce 20 mB per accepted entity melt. Guide ratios for ores are per configured recipe. See `smeltery/alloys/molten_*`, `smeltery/melting/fuel`, and `smeltery/entity_melting`. |
| Foundry and precision routing | Magma Cream, Soul Sand or Soul Soil, and Gravel yield two Nether Grout. Make a Foundry Controller in a Basin with a tagged scorched brick block and 1,000 mB Molten Obsidian. Compared with the Smeltery, the Foundry includes all edges and corners, provides more fluid storage and separates primary metal and secondary byproduct, and leaves alloys to a separate machine. In Auram metal yields are 12 nuggets per ore in the Melter and Smeltery, and 9 primary + 3 secondary in the Foundry; copper ore can add Gold and cobalt ore can add Iron. Use both selected fluid layers before draining. A Scorched Alloyer consumes adjacent reagent tanks and a distinct fuel source. The resulting alloy goes to its output. A Proxy Tank handles variable-size contents such as a fluid-capable tool. See `smeltery/casting/scorched/foundry_controller`, `smeltery/scorched/alloyer`, `foundry/structure` advancement, and Fantastic Foundry. |
| Advanced equipment | The Anvil recipe uses the native `tconstruct:anvil_metal` tag. It has the extra spaces needed for a Broad Axe, Sledge Hammer, Cleaver, Longbow and other large tools. Tool speed, durability and weapon role depend on their actual parts. Traveler’s Gear gives early customizable armor. Plate components use casting and maille, and Slimesuit pieces take enderslime materials and a matching base focus. Bow and crossbow use separate draw/load flows, apply the tool’s accuracy before spawning a projectile, and start with native modifier slots. Worktable interaction settings and modifier capacity remain distinct. See the two Anvil recipes, `smeltery/tool_forge`, `tools/travelers_gear`, `foundry/plate_armor`, `world/slimesuit` and the Encyclopedia. |
| Exploration and gadgets | Earth and Skyslime islands and their loots provide exploration branches. Ichor geodes and Cobalt are Nether routes. Enderslime islands occupy the outer End. Ancient tools such as the War Pick have a native acquisition advancement. Piggybackpack records an actual supported mob pickup, and Slime Staffs use distinct materials. Fancy Frames and travel aids are electives. Slimesuit/Kits, heads, and island resources each have separate native evidence. See `advancements/world`, `worldgen/structure`, `tinkering/fluid_effects`, and Tinkers’ Gadgetry. |

Pack-specific references are `minecraft/config/tconstruct-common.toml`,
`minecraft/scripts/tome.zs`, `minecraft/scripts/botania.zs`, and
`minecraft/scripts/colossal.zs`. The last two use material-tagged Large Plates
in cross-mod recipes. Tinkers’ Levelling adds its own tool XP and slots.
Dreamtinker, Tinkers’ Weaponry, Tinkers’ Jewelry, Tinkers’ Unexplored, the
Hoes and Shovels add-ons, and optional NuclearCraft material configurations
expand the catalogue. The core chapter uses the installed TCon routes and
identifies add-on material and tool viability from the current JEI instance.
TConstruct's own jar contains no Tips resources.

### Native player and transaction evidence

`PartBuilderBlockEntity.onCraft`, `TinkerStationBlockEntity.onCraft`, and
`ModifierWorktableBlockEntity.onCraft` fire their paid crafting event only
when the real result amount is positive and a matching recipe has been
selected. Input payment follows in the same take action. The input and result
are available together when distinguishing an assembly, material swap,
repair, or modifier. A plain inventory advancement dates the acquisition
of an item and does not identify its maker.

`CastingBlockEntity.serverTick` revalidates the current recipe and available
fluid, places the finished result in the correct input or output slot
depending on normal or redstone-reversed behavior, and resets the cooling
state. Its manual `interact` transfers the actual stack before clearing its
slot. A personal casting milestone can follow this result through to manual
pickup. Taking back an unfilled cast and anonymous hopper output should
stay outside the personal payout.

`ToolHarvestLogic.breakBlock` calls `Block.playerDestroy` only after Forge
permissions, replacement, and correct native harvesting. Native area tools
run those same checks per affected block. Stamping a bow or crossbow projectile
at its accepted server spawn makes later positive damage attributable without
looking at the item then in the shooter’s hand. `ToolDamageUtil.damage` calls
every native durability hook before committing wear, and `RepairKitItem`
repairs the exact stack only after validation of material and native repair
factors. The stock structure advancements record opening formed controllers,
while the starter acquisition advancements document inventory or placement.
