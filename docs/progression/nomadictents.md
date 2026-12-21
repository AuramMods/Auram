# Nomadic Tents progression in Auram

## Installed release and evidence

Auram installs Nomadic Tents 20.1.1, the Forge 1.20.1 release with CurseForge file ID 6155502. The installed JAR is byte-identical to the published download with SHA-256 `57bf4b44756c5e8d8d4d9403f8da6150764e4872cae020be27af3fba98d35ae6`. The matching source branch at `34c114ddd76155effccbe129cd6b898e5fac1b4c` declares 20.1.1 and includes the release's launch fix. The archive has 142 actual recipes, 40 recipe-unlock advancements and 60 structure templates, split evenly between tent shell and decor. It has item tooltips and the recipe viewer as in-game references, with no shipped guidebook or Tips resources. No pack recipe or configuration override for this mod was found. [Published Forge build](https://www.curseforge.com/minecraft/mc-mods/nomadic-tents/files/6155502) · [Matching Forge sources](https://github.com/skyjay1/Nomadic-Tents/tree/34c114ddd76155effccbe129cd6b898e5fac1b4c).

## Research before authoring

| Region | Evidence from the installed build |
| --- | --- |
| Materials | Tent Canvas uses two vertical pieces of Wool, any of the vanilla colors. Normal Mallet uses one Canvas, two Iron Ingots and three Sticks. The Golden Mallet replaces the two Iron Ingots with Gold Blocks. Yurt panels use canvas, Bedouin panels wool, Tepee panels leather, Indlu panels leaves and Shamiyana panels wool plus canvas. Each style consumes wooden rods in its panel recipe. Some styles have alternate native recipes. First deliberate equipment comes from crafting a Mallet or a tent, with no special book dependency. See `tent_canvas`, `mallet`, `golden_mallet` and each `*_section` recipe. |
| Styles and sizes | Yurt, Tepee, Bedouin, Indlu and Shamiyana each have Tiny, Small, Medium, Large, Giant and Mega tiers. The archived interior templates range across square footprints 5 / 7 / 9 / 11 / 13 / 15 blocks for all five styles. Their roof heights differ. Mega Yurt is 8 blocks high in its template and Mega Tepee reaches 19. By default Tiny through Medium deploy a Tiny outer shell, and Large through Mega deploy a Small outer shell. The server has a full-size option. The exterior's block count depends on the style even at equal size. See `TentPlacer.getOverworldSize` and archived `structures/tent`. |
| Pitching | Hold use on an open site and maintain aim. The item places a temporary door frame and builds its charge in stages. It cancels if interrupted before the native threshold. The finished placement creates an outer door carrying the tent ID and owner and adds unfinished wall and roof frames. Only an accepted placement with native structure frames consumes the tent. Dimensions can be blacklisted and nested tent placement is refused. See `TentItem.useOn`, `onUseTick`, `releaseUsing` and `placeTentFrameWithDoor`. |
| Assembly | Work the unfinished frames with a Tent Mallet. A normal swing adds the configured base two stages plus two per Efficiency level, capped at seven. A completed frame uses one tool durability and becomes its proper panel. The Golden Mallet can finish a connected set in one action, still paying native wear on each frame. The mod checks the template against the actual outside shell to decide whether the door now allows access. Unbuilt frames, ghost structures and fresh tent items do not establish a completed camp. See `MalletItem.useOn`, `useInstant` and `TentPlacer.isTent`. |
| Pocket travel | Use the outer door or walk through with the default collision settings. The first confirmed entrance opens or creates a separate named dimension under the mod's namespace. A saved mapping from tent ID to UUID keeps its contents associated with the same tent. The inner door stores the latest valid external return point and rotation. Default portal cooldown is 60 ticks. Owner restrictions and nearby-monster checks are configurable. The base configuration allows guests, and both player and non-player collision travel are enabled. `TentDoorBlockEntity`, `DynamicDimensionHelper`, and `NTSavedData`. |
| Leave, pack and relocate | Leave through the inner door. Use a Mallet on the complete outer door to pack it and pick up the item. Redeployment with the original ID brings back the same interior, even after changing campsite. Keep a safe path around the new door and let the cooldown expire. The server defaults to strict overworld sleeping coordination and restricts native Ender Pearl and Chorus Fruit teleport inside. An unfinished tent, denied door use, or creative copy is no confirmed work. See `TentDoorBlockEntity.use`, `canEnter`, `canRemove` and `NTEvents`. |
| Room upgrades | Upgrade the current packed tent and use the same native style panels. Upper tiers add tier-specific stock or alternate crossbeam recipes where the installed data supplies them. A bigger recipe copies the input tent's data to the larger item, including ID, depth and color. Place it and re-enter to apply native room changes to the same pocket. Preserve player furnishings outside new shell positions. Generic paired item checks do not prove that the player took the native size result. See `TentSizeRecipe.assemble`, the archived size recipes, and `placeOrUpgradeTent`. |
| Floor upgrades | Digging recipes use the appropriate shovel, six slots of Dirt-tag material, a tier block and the packed tent. Each recipe needs the previous layer and returns the tent with its actual next layer. Small through Mega can have one through five purchased layers. Tiny allows zero. The five native shovels are Stone, Iron, Golden, Obsidian and Diamond. The interior uses normal floor blocks and a final Rigid Dirt barrier. The same pocket ID is used when an existing basement expands. `TentLayerRecipe.matches`, `TentLayers`, `placePlatform` and `upgradePlatform`. |
| Color and decorations | The Shamiyana takes a surrounding ring of eight matching dyes while white. A water cauldron removes the last color and uses one water level. The recipes preserve the size, ID and depth through a dye. Tepee panel motifs come from native decorated blocks and the configured placement chance. The shell and decoration template sets are distinct. Native initial decor is on and automatic decoration on upgrade is off. See `TentColorRecipe`, `TentItem.WASH_TENT`, `TepeeStructureProcessor` and `ShamiyanaStructureProcessor`. |

Native recipe unlock advancements indicate ingredient access and can arrive before crafting. Existing saves can recover true hardware crafting from Minecraft's item stats. A packed item's existing native ID, size or layer proves its properties for equipment recognition. It cannot generally establish who performed a past construction, relocation, dye, or floor upgrade. A live owner completing the native door and interior workflow gives stronger personal evidence. The Journal can use size recipes, verified exterior completion, actual door travel, and restored interior data to teach all the major systems.

## Nomadic design

Register `auram:nomadic` as **Nomadic** with the Tent Mallet icon and a muted gold accent. Reveal the Journal on a real mallet or tent craft, a successful first pitch, native frame completion, or genuine tent travel. The shipped mod has no book. Keeping a previously crafted mallet or tent's vanilla crafting statistic recovers enrollment on an existing save. Loose canvas, rods and dye do not reveal the chapter.

Use branches for campsite and door work, five tent styles, room upgrades, and layers and color. Move an actual tent to a new site and return to its same persistent pocket. Validate the long route by crafting the six sizes, layering a Mega tent five times and opening the resulting native pocket. The short campsite route establishes a portable home, and the deep-room route establishes a persistent native workshop. Let those two capstones award personal Adapt Power. Use fixed materials and manually claimed Common, Rare and Epic tables. Keep valuable tier pieces after their matching workshop path. Add loading tips for the native mechanics and the earned adaptations.

Earn each unlock yourself, even with the Journal closed. A prior personal unlock counts for the same save key. Ranks add to one another and cost 3, 3 and 4 Knowledge before modifiers. Each power uses 1 Power in total. The old bonuses no longer apply.

Press Adapt for the action shown. Alt + Adapt cycles choices. Ctrl + Adapt mutes the prompt. Sneaking changes specific actions. Unless stated otherwise, powers add no cooldown. Tips: `minecraft/kubejs/assets/auram/tips/nomadictents/`.

- **Hanging Camp** (`auram:nomadic/sure_pegs`): Finish a frame panel with a mallet. Aim a packed tent at a cliff and press Adapt. Leave room for the frame and front step. Pay one Tent Canvas for the whole deck, plus one white wool per deck block. II accepts water at least two blocks deep. At III, aim at a ceiling with room below for a ladder. Bring four ladders and three extra wool. Finish the shell normally. The platform stays after packing.
- **Camp Porter** (`auram:nomadic/mallet_steward`): Pitch a tent normally. With a packed tent, press Adapt to call your nearest owned, chested donkey or mule within 16 blocks. It needs a free slot. At II, point a goat horn at solid ground within 12 blocks and press Adapt to pitch the first tent in its cargo. At III, point at your finished door instead to pack the same tent. Everyone must be outside. The animal follows while carrying a tent.
- **Porch Light** (`auram:nomadic/trail_legs`): Leave a tent through its door. At your inner door, press Adapt empty-handed to see a five-second model of the doorstep. Red marks hostiles, green other creatures. At II, sneak and press Adapt with a compass to cycle sides. Stand and press again to leave. At III, a camper within three blocks of the door can sneak and press Adapt empty-handed. Keep sneaking until the owner does the same inside, within ten seconds. Native door rules and portal cooldown still apply. Both doors must be loaded.
- **Pass Through** (`auram:nomadic/braced_joinery`): Upgrade a room with Crossbeams. Hold a hopper and press Adapt on a chest within five blocks of your outer door, then on an indoor receiver. It moves one item a second. At II, use a bucket to link tanks for up to 250 mB a second. At III, use redstone dust to link a power output and input for up to 1,000 FE a second. Stay within eight blocks of the inner door and receiver. Both ends must stay loaded. Sneak + Adapt to disconnect that channel. Reconnect after login.
- **Cellar Lift** (`auram:nomadic/careful_excavation`): Craft a Layer Upgrade. Place a closed trapdoor flush with the floor and dig a clear landing under it, or beside it for shallow layers. Stand on it and press Adapt empty-handed to descend. At II, call it from a purchased floor. On foot, Sneak + Adapt goes up. At III, ride your own horse over the trapdoor in a tall shaft. Press Adapt to descend and again to return without dismounting. To take a loaded chest cart instead, stand beside it and lay aligned rails at both ends.

A native accepted pitch can pay small bounded repeat XP. Normal and Golden Mallet frame use should check an actual frame conversion and use the native door associated with the shell. Check completion only after a successful frame change. Entrance and departure require the server player to end up in a different actual dimension after the stock method returns. The native cooldown, failed assembly, installation options and permission checks remain authoritative. A native packed tent can be credited only when a complete outer shell was removed and the matching tent item was produced. Store the last packed location, the same tent ID, and the pocket's native dimension identifier to certify one relocation without accumulating a history of every campsite. A player returning to the same pocket at a different site proves relocation. Use paid crafting result events to detect the native size, dye and layer branches. Do not credit crafting previews, mere block placement, creative copies, arbitrary teleports or fake players.

Verify real pitch charge, wrong and correct frame handling, all five styles and six sizes, retained interior inventory, native layer and color data, all adaptation ranks and disabled behavior, denied door actions and saved cooldown state. Check discovery before opening the Journal. Verify the production mod is optional and test the read-only Journal, Tips and actual tent exterior and pocket on a muted background client.

## Personal work and skill rewards

| Work | What verifies it | First XP | Repeat per five minutes |
| --- | --- | ---: | --- |
| Discover | Paid mallet or tent craft, actual fieldwork or exact saved crafting statistics | 10 | — |
| Equipment and materials | Take a tent or the registered tools, panels, canvas, and crossbeam results from an actual craft | 7 per tool or supply, 8 per tent | 1 XP, 12 maximum |
| Pitch | The native charge consumes the tent and leaves its owned outer door. A later qualified pitch can begin the relocation path. | 9 plus 10 for a changed site | 1 XP, 10 maximum |
| Build | A real frame becomes a panel with a registered door. Finishing a full shell and doing a first style also award XP. | 8 / 13 / 6 | 1 or 2 XP, assembly window |
| Enter and leave | Real native tent door travel, including verified size and layer metadata on the inside door | 12 / 8, plus 8 for each first room tier and 7 + layer for each new depth | 1 XP, 8 maximum |
| Pack and relocate | Native removal gives a real packed tent. A completed relocation reopens the same persistent room from a different outside site. | 10 / 17 | Packing 1 XP, 10 maximum |
| Advance size | Actual next-size result preserves the tent's variables. A separate receipt recognizes paid crossbeams. | 12 per new size, 9 for the first beam upgrade | 2 XP, 16 maximum |
| Excavate | Take an actual next-layer result with the same tent identity and size. | 8 plus 9 per layer | 1 XP, 10 maximum |
| Dye | Take a newly colored Shamiyana result retaining the rest of its tent data | 9 | 1 XP, 8 maximum |

The installed one-argument packed-tent decoder misreads the order of the registry path. Auram reads the exact registered `<size>_<style>` path and supplies both values to the native data decoder, preserving the existing item and saved world format. Successful native door travel is handled at the native call. A different teleport into a tent dimension won't satisfy that milestone. For the relocation path, pack the last room you visited and re-enter it at the second site. Ordinary one-time work claims remain independent of the Journal's shared completion.

## Caravan supply tables

| Tier | Weighted stacks, quantity / weight | Earliest payout |
| --- | --- | --- |
| Common | Tent Canvas 3 / 5, Yurt Wall Section 1 / 5, each of Tepee, Bedouin, Indlu and Shamiyana Wall Sections 1 / 4, Sticks 8 / 4 | After the first small campsite, style-material or craft milestone. No finished tents. |
| Rare | Tent Canvas 6 / 5, Tent Mallet 1 / 4, White Wool 6 / 4, Leather 8 / 4, Iron Ingot 6 / 4, Lantern 4 / 3 | First finished shelter and traveling, or the arranged workshop and color branches. |
| Epic | Golden Tent Mallet 1 / 3, Golden Crossbeams 1 / 4, Tent Canvas 12 / 5, Lantern 8 / 4, Chest 8 / 4, Leather 12 / 4 | Only after a successful relocation or the fully deep native workshop. |

Every roll pays one manually claimed stack. Both capstones have a separate personal Power claim. The chapter adds 18 new Tips under `minecraft/kubejs/assets/auram/tips/nomadictents`.
## Quest ledger

| Order | Dependencies | Personal proof or hardware | XP / Knowledge / Power | Supplies | Reference |
| --- | --- | --- | --- | --- | --- |
| The Nomadic Workshop (`7AFF000000000100`) | — | `discovery` | 10 / 1 / 0 | — | mallet.json |
| Choose a Campsite (`7AFF000000000200`) | The Nomadic Workshop | `site/pitched` | 17 / 2 / 0 | Tent Canvas ×2, Common roll | TentItem.useOn |
| Set the First Panel (`7AFF000000000300`) | Choose a Campsite | `frame/finished` | 19 / 3 / 0 | Common roll | MalletItem.useOn |
| A Complete Outside Shell (`7AFF000000000400`) | Set the First Panel | `frame/assembled` | 21 / 4 / 0 | Rare roll | TentPlacer.isTent |
| Raise a Shell in One Sweep (`7AFF000000000500`) | Set the First Panel | `nomadictents:golden_mallet` | 18 / 4 / 0 | Rare roll | MalletItem.useInstant |
| Step Into the Pocket (`7AFF000000000600`) | A Complete Outside Shell | `travel/enter` | 23 / 5 / 0 | minecraft:torch ×16, Rare roll | TentDoorBlockEntity.onEnter |
| Find the Real Door Again (`7AFF000000000700`) | Step Into the Pocket | `travel/exit` | 25 / 5 / 0 | Rare roll | DynamicDimensionHelper.exitTent |
| Fold the Campsite (`7AFF000000000800`) | Find the Real Door Again | `site/packed` | 27 / 5 / 0 | minecraft:chest ×1, Rare roll | TentDoorBlockEntity.use |
| A Home That Travels (`7AFF000000000900`) | Fold the Campsite | `move/pocket` | 44 / 8 / 1 | Tent Mallet ×1, Epic roll | NTSavedData |
| Canvas and Wall Sections (`7AFF000000000A00`) | The Nomadic Workshop | `nomadictents:tent_canvas` | 14 / 2 / 0 | Common roll | tent_canvas.json |
| Canvas Yurt (`7AFF000000000B00`) | Canvas and Wall Sections | `nomadictents:tiny_yurt` | 16 / 3 / 0 | Common roll | tiny_yurt.json |
| Leather Tepee (`7AFF000000000C00`) | Canvas and Wall Sections | `nomadictents:tiny_tepee` | 16 / 3 / 0 | Common roll | TepeeStructureProcessor |
| Wool Bedouin (`7AFF000000000D00`) | Canvas and Wall Sections | `nomadictents:tiny_bedouin` | 16 / 3 / 0 | Common roll | tiny_bedouin.json |
| Leaf-Walled Indlu (`7AFF000000000E00`) | Canvas and Wall Sections | `nomadictents:tiny_indlu` | 16 / 3 / 0 | Common roll | tiny_indlu.json |
| The Shamiyana (`7AFF000000000F00`) | Canvas and Wall Sections | `nomadictents:tiny_shamiyana` | 16 / 3 / 0 | Common roll | tiny_shamiyana.json |
| Color for the Camp (`7AFF000000001000`) | The Shamiyana | `color/dyed` | 21 / 4 / 0 | Rare roll | TentColorRecipe |
| Larger Rooms from the Same Roll (`7AFF000000001100`) | The Nomadic Workshop | `size/small` | 17 / 2 / 0 | Common roll | TentSizeRecipe |
| A Medium Workshop (`7AFF000000001200`) | Larger Rooms from the Same Roll | `size/medium` | 19 / 3 / 0 | minecraft:stick ×12, Rare roll | TentPlacer.getOverworldSize |
| Brace the Large Room (`7AFF000000001300`) | A Medium Workshop | `size/large`, `size/crossbeams` | 21 / 4 / 0 | Rare roll | large_yurt.json |
| Raise a Giant Room (`7AFF000000001400`) | Brace the Large Room | `size/giant` | 23 / 5 / 0 | Rare roll | giant_yurt.json |
| The Mega Workshop (`7AFF000000001500`) | Raise a Giant Room | `size/mega`, `pocket/mega` | 25 / 5 / 0 | — | mega_yurt.json |
| Make Room Below (`7AFF000000001600`) | The Nomadic Workshop | `floor/1` | 17 / 2 / 0 | Common roll | TentLayerRecipe |
| A Valid Second Layer (`7AFF000000001700`) | Make Room Below | `floor/2` | 19 / 3 / 0 | minecraft:dirt ×8, Rare roll | TentLayers |
| Work a Third Level (`7AFF000000001800`) | A Valid Second Layer | `floor/3` | 21 / 4 / 0 | Rare roll | TentPlacer.upgradePlatform |
| The Obsidian Cut (`7AFF000000001900`) | Work a Third Level | `floor/4` | 23 / 5 / 0 | Rare roll | TentLayerRecipe |
| Open the Fifth Layer (`7AFF000000001A00`) | The Obsidian Cut | `floor/5`, `pocket/layer_5` | 25 / 5 / 0 | — | mega_yurt_layer5.json |
| A Workshop Beyond the Door (`7AFF000000001B00`) | The Mega Workshop, Open the Fifth Layer | `pocket/mega`, `pocket/layer_5` | 44 / 8 / 1 | Diamond Crossbeams ×1, Epic roll | TentPlacer.placeOrUpgradeTent |

The Journal awards 573 Nomadic XP, 104 Knowledge, and 2 Power across the chapter.

## Earlier chapter verification

AuramCore 1.0.181 passed all 139 clean-build tests. The reobfuscated production JAR booted on dedicated Forge 47.4.10 with the stock Nomadic Tents 20.1.1 and with it absent. The native fixture tested interrupted and paid pitch, incomplete and unauthorized doorway use, normal and Golden Mallets, and successful dimension crossings. It verified that the same tent ID moved to a different campsite and later grew from Tiny to Mega with all five floor purchases while retaining the same pocket and chest contents. The saved Mega door, pocket, inventory, capstone claims and active rank III survived server restart. The stock config gates continued to apply.

These checks predate the new powers. Isolated native Forge exercised the five starter style recipes, the entire size and depth route, and a paid dye change. It completed all 27 quests, claimed 24 manual loot rolls across all three tiers and verified two once-only personal Power payouts for both team members. The fixture provided supplies for gear checks and ran real native actions for the workshop milestones.

The muted client showed the chapter initially hidden, its actual reveal from a paid Mallet craft, and the completed map in read-only mode. The workshop and capstone views show connected lines, the real task and skill icons and formatted step text. It also rendered the native exterior and entered the furnished pocket. The 18 new Tips loaded alongside 81 existing Tips. The known Forge NightConfig unload exception appeared on isolated client shutdown after screenshots and world saves.

- Journal, exterior, and pocket views are under `/private/tmp/auram-nomadic-qa/client181-layout/screenshots`.
- Dedicated evidence is under `/private/tmp/auram-nomadic-qa/dedicated-native-release181.log` and `/private/tmp/auram-nomadic-qa/dedicated-reload-release181.log`.
- The production JAR SHA-256 is `2cd726f455c2fadd36e257c7dbe280697aaa8f1c9e8f397665c3a7025f587db1`. [AuramCore 1.0.181](https://github.com/AuramMods/AuramCore/releases/tag/1.0.181).
