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
Auram’s generated rock recipes convert four matching Cobalt Rocks into
Raw Cobalt. The Cobalt Shard remains a separate native resource. See
`config/auram/rock_recipes.json` and `auram:gen_tconstruct_cobalt_rock`.
TConstruct’s own jar contains no Tips resources.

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

## The workshop and the slimewilds

Forging is `auram:forging`, using the Tinker Station icon and hot copper
`#DF8756`. The Journal speaks in Selena’s practical bench and field
notes. The map keeps six independent starting routes for the cold bench,
metalworking, Traveler’s Gear, ranged tools, the slimewilds and gadgets.
The first pass at any of them is useful on its own. The optional manual
collector references the complete native library.

Hold any of the six manuals, use a selected form from the Akashic Tome,
craft Tinkers’ hardware, perform a successful workshop action, or qualify
through a native discovery. Natural materials and volumes sitting unread
in a normal inventory slot leave the chapter hidden. On login the bridge
reconciles the native evidence that persists, including formed facilities,
island visits and first steps toward the native Ancient Tools, Plate Armor
and Slimesuit advancements. The older game saved no personal evidence for
some individual tool builds, repairs and cast collections. Repeat those
activities to open the corresponding techniques.

Players can follow several branches with the Journal closed. FTB teams
share completion, and each member earns their own Adapt line before
claiming their own Forging XP and Knowledge. The capstone, Mark the Master’s
Piece, needs real assembled tools, one collected metal part, both formed
controllers, a broad-tool assembly and a picked-up high-heat alloy. The
island, gadget, armor and ranged routes remain playable independently.

| Tier | First eligible order | Single weighted draw |
| --- | --- | --- |
| Bench Drawer, common | Take a Part off the Table | Pattern ×12 (5), Seared Brick ×8 (5), Blank Sand Cast ×6 (5), Grout ×12 (4) |
| Stock for the Second Heat, rare | Combine the First Alloy | Seared Channel ×4 (5), Seared Drain ×2 (4), Seared Fuel Tank ×1 (4), Seared Faucet ×3 (5) |
| The Masters’ Toolroom, epic | Mark the Master’s Piece | Hepatizon Ingot ×8 (4), Manyullyn Ingot ×8 (5), Queen’s Slime Ingot ×8 (5), Cobalt Ingot ×12 (6) |

The common table replenishes supplies from the first Melter and Part
Builder. Rare adds plumbing the player can already make for the formed
Smeltery. The high-heat alloy condition ensures the entire epic table is
within the player’s established toolchain. The capstone guarantees
four Hepatizon Ingots, six Cobalt Ingots and one permanent Power alongside
the epic roll. All claims are manual.

## Forging XP and native work

| Activity | Paid evidence and owner | First XP | Repeat in a personal five-minute bucket |
| --- | --- | ---: | --- |
| Discover Tinkering | Hold a manual, finish eligible work, or obtain a recorded native milestone | 15 | — |
| Make a part | Actual Part Builder take by the player | 10 | 2 per result up to 36 |
| Assemble a tool | Native Station result and material input payment | 16, plus 21 for first broad assembly | 4 per result up to 52 |
| Repair, swap, modify | A restored tool, replaced material, or applied modifier on a native Station transaction | 13 / 13 / 15 | 3 per result up to 42 / 36 / 45 |
| Use the Worktable | Active selected option on a paid native Worktable take | 15 | 3 per result up to 36 |
| Make or collect equipment | Native armor, launcher, and Staff recipes or a qualifying cooled take | 14–20 | Base activity budget applies |
| Work a foundry or Smeltery | Native open-controller proof for a formed structure | 18 each | — |
| Collect the cooled cast | Native result in a table or Basin, then a manual pickup by the player | 17, with bonuses for gold cast (12), metal part (16), alloy (20) and high heat (28) | 4 per collected result up to 60 |
| Harvest with a Tinker tool | Native permitted removal and harvest after Forge validation | 12, plus 15 for the first broad-tool harvest | 2 per block up to 60 |
| Combat and ranged work | Direct hostile melee hit, or hostile hit by the player’s tracked native projectile | 12 / 15, plus 14 for the first thrown-tool hit | 2 / 3 per hit up to 40 / 45 |
| Field-tested gear | Hostile attacks while wearing functional Tinker armor; actual fall in supported boots | 12 each | 3 per armor hit up to 36 |
| Work a Slime Staff | Native paid cast, launch or warp with a Staff | 16 | 3 per launch up to 36 |
| Fish with a hand-built rod | A nonempty, uncanceled catch from the native combat fishing hook | 14 | 3 per catch up to 36 |
| Travel and gadgets | Native island and ancient acquisition receipts, a successful pig pickup, and exact starter and gadget recipes | 9–18 | Gadget crafts and pig carries each 2 per success up to 24 |

Field credit goes to the real survival player who completed the action.
The durability test runs after native mod hooks. Projectile attribution
follows the thrown entity so a later inventory swap cannot steal or lose
the proof. For a cooled output, a private block-entity receipt follows the
native stack through redstone swapping and save/load. No custom data is
added to the item. A hopper can extract the cast without issuing personal XP.
A player who retrieves their unfilled pattern earns no casting credit.

## Ranked adaptations

Earn each unlock yourself. Ranks cost 3, 3 and 4 Knowledge before modifiers. The first rank also uses one Power. Use Alt + Adapt to pick an action and Ctrl + Adapt to mute its prompt.

#### Cut to Shape (`forging/hammer_cadence`)

Mine a block with a suitable Tinker tool. Hold stone stairs offhand, aim at the foot of a wall and press Adapt. Repeat within five seconds to mine the steps for normal wear. At II, use a stone slab for an arch or a stone button for a round shaft. At III, hold a stick offhand and sneak + Adapt on up to 16 blocks of one wall. Mark the first block again to start over. Stand up and press Adapt at a new wall to rotate the saved cut.

#### Molten Edge (`forging/heat_treat`)

Collect a cooled metal part. Aim your tool at a tank and press Adapt to spend 90 mB of molten metal. The next 16 blocks drop their furnace results where a recipe exists. At II, sneak + Adapt when dipping for 16 armor charges instead. Each melee hit on a monster with damageable armor spends one charge on one piece. At III, hold blaze powder offhand and sneak + Adapt at a block to spend the coat on a hot wall. It lasts one second per charge left.

#### Spare Head (`forging/field_patch`)

Repair a Tinker tool. With a compatible head offhand, press Adapt to fit it and recover the old part. Wear stays on the tool. At II, sneak when fitting the head to carry the other one on the tool. Press Adapt with an empty offhand to flip. At III, put a full compatible set in your hotbar and hold paper offhand to change all parts together.

#### Bowyer's Knot (`forging/true_draw`)

Hit a monster with a Tinker bow or crossbow. Press Adapt with the launcher and fire within 20 seconds. Each armed shot costs one string, even on a miss. Hit a wall within 16 blocks to stretch a tripwire from where you fired for 30 seconds. At II, arm another arrow and hit a second wall within 16 blocks of the first. At III, sneak + Adapt with the launcher to snap the cord and fling trapped monsters.

#### Breakaway Plate (`forging/plate_temper`)

Make Plate armor. Wear it and hold an iron nugget. Press Adapt to escape a grab, cobweb or powder snow onto clear ground. At II, aim at a monster with a wall behind it to pin it for five seconds. Either move costs 8 durability. At III, press Adapt again during the pin to recall the plate and knock down monsters in its path.

#### Slime Sling (`forging/slime_tread`)

Land a fall in Traveler's Boots or Slime Boots. Look sideways and press Adapt in the air to aim a bounce on landing within five seconds. At II, face an adjacent solid wall and press Adapt in midair to kick off it. Horizontal speed stays between 0.8 and 2.5 blocks per tick. Wait eight ticks between kicks. At III, sneak + Adapt in midair to launch nearby monsters on landing instead. Each launch or kick costs 2 durability.

Loading tips: `minecraft/kubejs/assets/auram/tips/tconstruct/`.

## Quest ledger

| Order | Depends on | Evidence | XP / Knowledge / Power | Supplies | Reference |
| --- | --- | --- | --- | --- | --- |
| A Place at the Tinker Bench (`7AB0000000000100`) | — | `discovery` | 12 / 1 / 0 | — | Materials & You · Welcome |
| Cut Your First Patterns (`7AB0000000000200`) | A Place at the Tinker Bench | `tconstruct:pattern`, `tconstruct:part_builder` | 15 / 2 / 0 | — | tables/pattern and tables/part_builder |
| Shape the Working Parts (`7AB0000000000300`) | Cut Your First Patterns | `work/part` | 18 / 2 / 0 | — | Materials & You · Part Builder |
| Assemble a First Tool (`7AB0000000000400`) | Shape the Working Parts | `work/assemble` | 21 / 3 / 0 | Pattern ×6 | tools/building/pickaxe |
| Give the Tool Honest Work (`7AB0000000000500`) | Assemble a First Tool | `field/harvest` | 14 / 2 / 0 | — | ToolHarvestLogic.breakBlock |
| Compare Reach and Rhythm (`7AB0000000000600`) | Give the Tool Honest Work | `tconstruct:sword`, `field/melee` | 15 / 2 / 0 | — | Materials & You · Tools and Tool damage stats |
| Put a Blade in the Garden (`7AB0000000000700`) | Give the Tool Honest Work | `tconstruct:kama` | 15 / 2 / 0 | — | tools/building/kama and Encyclopedia · Tools |
| Mend the Head (`7AB0000000000800`) | Assemble a First Tool | `work/repair` | 20 / 3 / 0 | — | Materials & You · Repairing and RepairKitItem |
| Keep the Handle, Change the Head (`7AB0000000000900`) | Mend the Head | `work/swap` | 18 / 2 / 0 | — | tables/tinker_station_part_swapping |
| Separate the Scrap (`7AB0000000000A00`) | Keep the Handle, Change the Head | `tconstruct:venom_bottle` | 13 / 1 / 0 | — | Materials & You · Recycling |
| Sort Small Parts (`7AB0000000000B00`) | Cut Your First Patterns | `tconstruct:part_chest`, `tconstruct:tinkers_chest`, `tconstruct:crafting_station` | 14 / 1 / 0 | — | Materials & You · Storage |
| Use an Upgrade Slot (`7AB0000000000C00`) | Assemble a First Tool | `work/modify` | 19 / 3 / 0 | — | Puny Smelting · Upgrades |
| Give Each Slot a Job (`7AB0000000000D00`) | Use an Upgrade Slot | `tconstruct:seared_reinforcement` | 15 / 2 / 0 | — | Encyclopedia · Protection Defense |
| Use the Modifier Worktable (`7AB0000000000E00`) | Use an Upgrade Slot | `tconstruct:modifier_worktable`, `work/worktable` | 21 / 3 / 0 | — | Puny Smelting · Modifier Worktable |
| Bottle a Modifier in Crystal (`7AB0000000000F00`) | Use the Modifier Worktable | `tconstruct:sky_slime_crystal`, `tconstruct:ender_slime_crystal` | 18 / 2 / 0 | — | Puny Smelting · Extract Modifier |
| Choose What the Tool Leaves Behind (`7AB0000000001000`) | Use an Upgrade Slot | `tconstruct:silky_jewel` | 16 / 2 / 0 | — | Mighty Smelting · Harvest Abilities |
| Fire the Clay Before the Metal (`7AB0000000001100`) | A Place at the Tinker Bench | `tconstruct:grout`, `tconstruct:seared_brick` | 15 / 2 / 0 | — | smeltery/seared/grout and Puny Smelting |
| Build the Three-Slot Melter (`7AB0000000001200`) | Fire the Clay Before the Metal | `tconstruct:seared_melter`, `tconstruct:seared_heater`, `tconstruct:seared_table`, `tconstruct:seared_faucet` | 18 / 3 / 0 | — | Puny Smelting · Melter and Faucet |
| Press a Single-Use Mold (`7AB0000000001300`) | Build the Three-Slot Melter | `tconstruct:blank_sand_cast`, `cast/finished` | 20 / 3 / 0 | Blank Sand Cast ×4 | Puny Smelting · Sand Casts |
| Spend One Ingot on a Lifetime Mold (`7AB0000000001400`) | Press a Single-Use Mold | `cast/gold` | 20 / 2 / 0 | — | smeltery/casts/gold/pick_head |
| Take a Part off the Table (`7AB0000000001500`) | Press a Single-Use Mold | `cast/metal` | 22 / 3 / 0 | Common roll | tools/parts/casting/pick_head_*_cast |
| Carry Out the Last Ingots (`7AB0000000001600`) | Build the Three-Slot Melter | `tconstruct:copper_can`, `tconstruct:seared_casting_tank` | 15 / 2 / 0 | — | Puny Smelting · Casting Tank and Copper Can |
| Cast the Smeltery’s Brain (`7AB0000000001700`) | Take a Part off the Table | `tconstruct:smeltery_controller`, `tconstruct:seared_basin` | 20 / 2 / 0 | — | smeltery/casting/seared/smeltery_controller |
| Make the Controller Light (`7AB0000000001800`) | Cast the Smeltery’s Brain | `facility/smeltery` | 22 / 3 / 0 | — | Mighty Smelting · Structure Requirements |
| Drain, Feed, and Filter (`7AB0000000001900`) | Make the Controller Light | `tconstruct:seared_drain`, `tconstruct:seared_chute`, `tconstruct:seared_duct` | 17 / 2 / 0 | — | Mighty Smelting · Drain, Chute, Duct |
| Give the Metal Somewhere to Go (`7AB0000000001A00`) | Drain, Feed, and Filter | `tconstruct:seared_channel` | 17 / 2 / 0 | — | Puny Smelting · Casting Automation and Channels |
| Combine the First Alloy (`7AB0000000001B00`) | Make the Controller Light | `cast/alloy` | 25 / 3 / 0 | Seared Channel ×2, Rare roll | smeltery/alloys/molten_slimesteel |
| Heat Above Lava (`7AB0000000001C00`) | Combine the First Alloy | `tconstruct:blazing_blood_bucket` | 23 / 3 / 0 | — | Fantastic Foundry · Head Melting and Blazing Blood |
| Pour a High-Heat Alloy (`7AB0000000001D00`) | Heat Above Lava | `cast/hot_alloy` | 32 / 4 / 0 | — | smeltery/alloys/molten_hepatizon and molten_manyullyn |
| Set a Lantern at the Pouring Bay (`7AB0000000001E00`) | Pour a High-Heat Alloy | `tconstruct:scorched_lantern` | 15 / 2 / 0 | — | foundry/manyullyn_lanterns |
| Open a Larger Layout (`7AB0000000001F00`) | Combine the First Alloy | `tconstruct:tinkers_anvil` | 20 / 3 / 0 | — | Mighty Smelting · Tinker’s Anvil and tinker_anvil_material |
| Take a Broad Tool from the Anvil (`7AB0000000002000`) | Open a Larger Layout | `work/broad` | 22 / 3 / 0 | — | Encyclopedia · Broad Tools and smeltery/tool_forge |
| Read the Face of the Cut (`7AB0000000002100`) | Take a Broad Tool from the Anvil | `field/broad` | 19 / 2 / 0 | — | ToolHarvestLogic.breakExtraBlock and Mighty Smelting · Designing |
| Build to a Purpose (`7AB0000000002200`) | Take a Broad Tool from the Anvil | `tconstruct:cleaver`, `tconstruct:scythe` | 20 / 2 / 0 | — | Mighty Smelting · Designing Tools |
| Lay Scorched Foundations (`7AB0000000002300`) | Make the Controller Light | `tconstruct:nether_grout`, `tconstruct:scorched_brick` | 17 / 2 / 0 | — | Fantastic Foundry · Scorched Blocks |
| Form a Foundry With Its Corners (`7AB0000000002400`) | Lay Scorched Foundations | `facility/foundry` | 25 / 4 / 0 | — | Fantastic Foundry · Structure Requirements |
| Separate the Byproduct (`7AB0000000002500`) | Form a Foundry With Its Corners | `tconstruct:cobalt_ingot`, `tconstruct:ingot_cast` | 22 / 2 / 0 | — | Fantastic Foundry · Byproducts and tconstruct-common.toml |
| Work from Separate Reagent Tanks (`7AB0000000002600`) | Separate the Byproduct | `tconstruct:scorched_alloyer`, `tconstruct:scorched_fuel_tank` | 22 / 2 / 0 | — | Fantastic Foundry · Alloyer and GUI |
| Fill the Tool’s Own Tank (`7AB0000000002700`) | Work from Separate Reagent Tanks | `tconstruct:scorched_proxy_tank` | 20 / 2 / 0 | — | Fantastic Foundry · Tinker Tank |
| Mark the Master’s Piece (`7AB0000000002800`) | Pour a High-Heat Alloy | `work/assemble`, `cast/metal`, `facility/smeltery`, `facility/foundry`, `work/broad`, `cast/hot_alloy` | 60 / 6 / 1 | Hepatizon Ingot ×4, Cobalt Ingot ×6, Epic roll | Mighty Smelting and Fantastic Foundry · Commissioning |
| Fit Traveler’s Gear (`7AB0000000002900`) | A Place at the Tinker Bench | `tconstruct:travelers_boots`, `tconstruct:travelers_chestplate` | 16 / 2 / 0 | — | Puny Smelting · Traveler’s Armor |
| Take the Workshop into the Field (`7AB0000000002A00`) | Fit Traveler’s Gear | `field/armor` | 17 / 2 / 0 | — | LivingDamageEvent and Encyclopedia · Armor |
| Land on Your Feet (`7AB0000000002B00`) | Fit Traveler’s Gear | `travel/landing` | 16 / 2 / 0 | — | Traveler’s Boots and Slimesuit |
| Fit Wearable Plate (`7AB0000000002C00`) | Take the Workshop into the Field | `gear/plate` | 23 / 3 / 0 | — | Fantastic Foundry · Plate Armor and tools/armor/plate |
| Put the Full Plate Set to Work (`7AB0000000002D00`) | Fit Wearable Plate | `tconstruct:plate_helmet`, `tconstruct:plate_chestplate`, `tconstruct:plate_leggings`, `tconstruct:plate_boots` | 26 / 3 / 0 | — | foundry/plate_armor |
| Build a Launcher that Holds its Draw (`7AB0000000002E00`) | A Place at the Tinker Bench | `tconstruct:crossbow`, `gear/ranged` | 19 / 2 / 0 | — | tools/building/crossbow and Encyclopedia · Ranged |
| Prove Your Grouping (`7AB0000000002F00`) | Build a Launcher that Holds its Draw | `field/ranged` | 20 / 3 / 0 | — | ModifiableBowItem and ModifiableCrossbowItem |
| Plan for the Longer Draw (`7AB0000000003000`) | Prove Your Grouping | `tconstruct:longbow` | 21 / 2 / 0 | — | Encyclopedia · Ranged and tools/building/longbow |
| Carry a Backup You Can Throw (`7AB0000000003100`) | Prove Your Grouping | `tconstruct:javelin`, `field/throw` | 19 / 2 / 0 | — | tools/building/javelin, throwing_axe, shuriken |
| Build a Line for Water (`7AB0000000003200`) | Prove Your Grouping | `tconstruct:fishing_rod`, `field/fishing` | 15 / 1 / 0 | — | tools/building/fishing_rod and Encyclopedia |
| Read the World Outside the Shop (`7AB0000000003300`) | A Place at the Tinker Bench | `tconstruct:tinkers_gadgetry` | 15 / 1 / 0 | — | Tinkers’ Gadgetry · Exploration |
| Walk an Earthslime Island (`7AB0000000003400`) | Read the World Outside the Shop | `visit/earth` | 18 / 2 / 0 | — | world/earth_island and Tinkers’ Gadgetry |
| Look Above the Ground (`7AB0000000003500`) | Read the World Outside the Shop | `visit/sky` | 20 / 2 / 0 | — | world/sky_island and Exploration · Skyslime |
| Survey the Other Shore (`7AB0000000003600`) | Read the World Outside the Shop | `visit/clay` | 16 / 2 / 0 | — | world/clay_island and Exploration · Clay |
| Go Where Ichor Grows (`7AB0000000003700`) | Read the World Outside the Shop | `tconstruct:ichor_slime_crystal` | 22 / 2 / 0 | — | Tinkers’ Gadgetry · Ichor Geodes |
| Work the Cobalt Vein (`7AB0000000003800`) | Go Where Ichor Grows | `tconstruct:cobalt_ingot` | 21 / 2 / 0 | — | Tinkers’ Gadgetry · Cobalt Ore and Cobalt Shard |
| Follow the Bloodshrooms (`7AB0000000003900`) | Go Where Ichor Grows | `visit/blood` | 20 / 2 / 0 | — | world/blood_island and Exploration · Blood Island |
| Reach the Enderslime Islands (`7AB0000000003A00`) | Read the World Outside the Shop | `visit/ender` | 24 / 3 / 0 | — | world/ender_island and Exploration · Enderslime |
| Record a Dragon Scale (`7AB0000000003B00`) | Reach the Enderslime Islands | `tconstruct:dragon_scale` | 25 / 3 / 0 | — | Tinkers’ Gadgetry · Dragon Scales and tconstruct-common.toml |
| Wear an Enderslime Shape (`7AB0000000003C00`) | Reach the Enderslime Islands | `gear/slimesuit` | 24 / 3 / 0 | — | Tinkers’ Gadgetry · Slimesuit |
| Make Slime into a Tool (`7AB0000000003D00`) | Read the World Outside the Shop | `gear/staff` | 22 / 2 / 0 | — | Tinkers’ Gadgetry · Staffs and Encyclopedia · Staff |
| Let the Staff Do the Work (`7AB0000000003E00`) | Make Slime into a Tool | `field/staff` | 19 / 2 / 0 | — | Mighty Smelting · Staff abilities and SlingLaunchModifierHook |
| Recover a Tool with a Past (`7AB0000000003F00`) | Read the World Outside the Shop | `travel/ancient` | 21 / 2 / 0 | — | Tinkers’ Gadgetry · Ancient Tools and world/ancient_tools |
| Carry a Passenger (`7AB0000000004000`) | A Place at the Tinker Bench | `tconstruct:piggy_backpack`, `travel/piggyback` | 18 / 2 / 0 | — | Tinkers’ Gadgetry · Piggybackpack and world/piggybackpack |
| Mark a Display with a Fancy Frame (`7AB0000000004100`) | Carry a Passenger | `tconstruct:gold_item_frame`, `tconstruct:clear_item_frame` | 15 / 1 / 0 | — | Tinkers’ Gadgetry · Fancy Frames |
| Mark the Return Route (`7AB0000000004200`) | Carry a Passenger | `tconstruct:glow_ball` | 14 / 1 / 0 | — | gadgets/glow_ball |
| Bring One Slice of Slime (`7AB0000000004300`) | Carry a Passenger | `tconstruct:sky_cake` | 14 / 1 / 0 | — | Tinkers’ Gadgetry · Cakes and gadgets/cake |
| Bind the Shelf of Manuals (`7AB0000000004400`) | A Place at the Tinker Bench | `tconstruct:materials_and_you`, `tconstruct:puny_smelting`, `tconstruct:mighty_smelting`, `tconstruct:fantastic_foundry`, `tconstruct:tinkers_gadgetry`, `tconstruct:encyclopedia` | 20 / 2 / 0 | — | data/tconstruct/recipes/common and Encyclopedia · Focus |

The Journal awards 1332 Forging XP, 154 Knowledge, and 1 Power across every quest.

## Journal and playtest (before the redesign)

AuramCore 1.0.140 passed 128 unit tests. The dedicated Forge fixture used
the installed Tinkers’ releases to make tool parts, assemble tools, pay
for repairs, mine with proper permissions, hit a hostile creature with
a Longbow, and pick up a pig. A separate pass on the release jar
exercised a charged Springing Staff and a native Fishing Rod catch.
Tests covered all 18 rank effects, including
blocked learning before the relevant work and effects disabled afterward.
A formed Smeltery alloyed Hepatizon from its native reagents and Blazing
Blood. A separate formed Foundry opened its own controller.

Casting tests used the real table ticker and native fluid payment.
A simulated fill, an unfilled mold, and an automation result removed and
reinserted into a table earned no personal credit. A cooled part remained
eligible through a native block-entity save and load. The server accepted
all six capstone receipts and verified the three tiers, personal teammate
enrollment, and one-time manual claims. A restart with the release jar
preserved the purchased rank, the Power claim, and the explicitly revoked
assignment. The combined server registered all six recent skill lines and
loaded 327 quests and 18 reward tables.

The muted background client loaded all 20 Bench Notes and 81 existing
tips alongside them. The first fit-to-view clipped the longest
horizontal routes. The revised map brings the clusters around the
welcome, with the hot shop extending down. Native material data renders
the parts and tools in the Journal, and the casting task uses a Copper
Pick Head icon. Normal players see the welcome and ready choices. The
overview uses a progressed fixture to show the full map. Forge logged
a NightConfig exception after the integrated server reported its save
complete.

- [Fresh welcome](tconstruct/welcome.jpg)
- [Full chapter](tconstruct/overview.jpg)
- [Casting workshop](tconstruct/casting-workshop.jpg)
- [Copper casting task and Forging rewards](tconstruct/detail.jpg)

The tips are under `minecraft/kubejs/assets/auram/tips/tconstruct`.
