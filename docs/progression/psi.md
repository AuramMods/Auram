# Psi in Auram

## Installed build

Auram ships `Psi-1.20.1-102.jar`, which exposes mod ID `psi` and internal version 2.0.0. Its installed SHA-256 is `79ae09bb3b4d480fbca89d9b14124b558ae375862f49db8c68c2ac1dc77be5a0` and its SHA-1 matches the published Forge 1.20.1 artifact. Patchouli 84.1 meets the dependency. The exact jar booted on a background Forge 47.4.10 dedicated server. It supplies 97 Psi recipe JSONs, an additional Patchouli guide conversion recipe, 126 advancement files including recipe unlocks, and 57 English guide definitions, templates, categories and entries. The jar contains no Tips JSON. [Published build](https://modrinth.com/mod/psi/version/PVwCHaWy) · [Exact source](https://github.com/VazkiiMods/Psi/tree/44006ff87b9994c7bd5f38d0690e3af6cbc6cde8).

The pack uses the native spell cache size of 200, native diamond-level CAD block harvest and server-enabled Magical Psi support. The installed client enables Psi shaders and pauses single-player in the Programmer. Dedicated servers continue running while someone programs. [Common config](../../minecraft/config/psi-common.toml) · [Client config](../../minecraft/config/psi-client.toml).

## Entry and Auram assembly routes

The physical Encyclopaedia Psionica is `patchouli:guide_book` with `patchouli:book = "psi:encyclopaedia_psionica"`. Drop an ordinary Book near an eligible empty-selected-slot CAD and cast to convert it. Drop Redstone Dust the same way to make Psidust. The recipe search is within eight blocks of the caster, and the unslotted burst costs 100 Psi. The Psi master key opens the native guide with both hands free of socketed equipment and opens the socket radial picker when an applicable item is held. The starting Book of Holding currently omits Psi.

Auram replaces the following crafting-table outputs with Extended Crafting Combination Crafting recipes. The first CAD therefore depends on the pack's parts and power progression. The native Programmer and Assembler interactions still apply after obtaining the blocks.

| Output | Combination Crafting FE | Ingredients shown by the pack script |
| --- | --- | --- |
| Iron CAD Assembly | 100,000 | Black Iron Slate, three Iron Ingots and Titanium Quartz |
| Gold CAD Assembly | 500,000 | Black Iron Slate, three Hallowed Gold Ingots and Titanium Quartz |
| Psimetal CAD Assembly | 1,000,000 | Black Iron Slate, two Terrasteel Nuggets, two Psigems, an Ember Shard and a Psimetal Block |
| Ivory Psimetal CAD Assembly | 4,000,000 | Black Iron Slate, Blutonium, Elementium, Grandidierite, Solar Diamond, Ivory Psimetal Block and Azurite |
| Ebony Psimetal CAD Assembly | 10,000,000 | Black Iron Slate, Draconium Core, AE2 Singularity, Gaia Spirit Ingot, Eclipse Diamond, Ebony Psimetal Block and Red Matter |
| Spell Programmer | 100,000 | Tesseract, MV Wire Coil, Redstone Singularity and Draconium Block |
| CAD Assembler | 100,000 | Thermal Machine Frame, Spectral Lens, Coal Singularity and Advanced Control Circuit |

The installed native `psi:gold_to_psimetal_assembly_upgrade` recipe uses Trick: Infusion on a dropped Gold CAD Assembly. It belongs to the separate Psi trick recipe type. Auram's crafting-table removals target the table recipes. This native upgrade is the progression route to show first, since Greater Infusion making Psigems already requires a Psimetal-tier CAD and the Combination Crafter offers another way to make more assemblies after that. [Pack Psi recipes](../../minecraft/scripts/psi.zs) · [Installed build recipe sources](https://github.com/VazkiiMods/Psi/tree/44006ff87b9994c7bd5f38d0690e3af6cbc6cde8/src/generated/resources/data/psi/recipes).

## Native fieldwork

| Route | What the installed mod actually does | Evidence and Journal implications |
| --- | --- | --- |
| Assemble and socket | An Assembly alone produces the CAD for the first material burst. A casting CAD needs a Core and Socket. Batteries provide an overflow reserve, and Colorizers change the visuals. Assembly determines Potency and Efficiency, Core determines Complexity and Projection, Socket governs Bandwidth and slot count. Take the genuine output from the CAD Assembler, load an imprinted bullet, then select it with the Psi key. | `TileCADAssembler`, `SlotCADOutput`, `EnumCADStat` and the guide's hardware/component pages. The preview event and the cancellable take request fire before payment. Use the native output receipt if attributing XP. |
| Program and debug | Place pieces on a nine-by-nine grid and orient input arrows to adjacent pieces. Selectors provide information, Operators transform values and Tricks act on the world. Number Constants, Connectors and Debug make small exercises observable. Green compile status verifies program structure. Imprint with a writable bullet and load it. Spell Drives transfer programs and support duplication. | `BlockProgrammer.setSpell`, `SpellCompiler`, `ISpellAcceptor`, guide tutorials and drive recipes. A save packet or new random spell UUID alone proves neither compilation nor casting. The early Debug trick is deliberately free and should be useful once. |
| Material work | A legal Tier I focus converts Redstone and Books. Trick: Infusion converts Gold to Psimetal and upgrades the Gold Assembly. A Psimetal CAD using Greater Infusion turns Diamonds into Psigems. In the End, a Psimetal CAD using Ebony & Ivory turns Coal or Charcoal into Ebony Substance and Quartz into Ivory Substance. Combine each with Psimetal and use the pack's final assembly recipes. | Native `ItemCAD.craft` commits a conversion by replacing the item entity's stack. Its recipes validate the component, trick and dimension. Charge or recipe metadata alone is insufficient proof. |
| Spell delivery | A Basic Bullet executes against the caster. Projectile executes on impact, Grenade has a three-second fuse, Mine waits for a step and Charge waits for the Detonator. The last two expire after five minutes. Circle has a raycast placement and executes 20 times at four per second. Loopcast executes four times per second while its socket and hand remain selected. The Vector Ruler supplies measured coordinates. | `ItemCAD.cast` posts a launch event before delayed delivery can prove an action. The actual runtime resolves the Focus separately. Follow native outcomes through the shared compiled runtime, so misses, empty loops and unsuccessful spells earn no repeat XP. |
| Tool and exosuit cast | Psimetal tools have sockets and invoke casts from valid block breaks or sword attacks. The tool context supplies the broken or attacked target. A held CAD powers the cast. A damaged stowed tool can repair one point for 150 Psi every 16 ticks while the player's Psi is above half, outside overflow. Exosuit pieces cast according to their own event or applied sensors. The Controller selects armor sockets. Damage events can supply a reservoir credit before the final charge. | `IPsimetalTool`, `ItemPsimetalArmor`, `PsiArmorEvent`, the sensor and tool guide entries. Attach progress to genuine runtime work and preserve the normal self-repair and damage credit conditions. |
| Constructs and utility | Conjure Block and Conjure Light place replaceable positions inside the native field and respect world interaction checks. Optional Time is measured in ticks. A positive time schedules expiration, while omitted or zero time keeps the construct under native rules. Other branches include safe block work, movement, smelting, detection, effects, vector memory and Eidos return. | `PieceTrickConjureBlock`, `CompiledSpell`, and each runtime trick. Piece execution events may run before a trick throws an exception. Use paid outputs or successfully completed focused work as evidence. |
| Energy, overflow and history | The ordinary player pool is 5,000 with 25 Psi per tick at base. A battery ordinarily uses two points of regen to charge one battery point. Manual casts set a native cooldown. Insufficient capacity consumes reserves and can cause overflow damage. The installed version retains its tutorial advancement history and exposes all native pieces unless an addon explicitly denies a knowledge event. | `RegenPsiEvent`, `PlayerDataHandler`, exact advancement data and `CompiledSpell`. Native piece-group advancements are valid historical exposure, while new Journal receipts can distinguish completed effects. |

The native guide includes links to each recovered workflow, the applicable CAD stats, and detailed tutorials for vector math, connectors, parameters, error handling and delivery. Several tutorial advancements use the impossible trigger. Psi exposes a piece-group event before evaluation. This build delegates the advancement grant to addons, so Auram records completed study actions directly for the relevant Journal milestones. Native guide content is the detailed programming reference. The Auram Journal can teach observable exercises, the pack's assembly recipes and the paths to themed Adapt XP.

## Psionic design

Use `auram:psionic`, the Spell Programmer icon and a teal accent. Holding the tagged Encyclopaedia in either hand reveals the chapter, including the transformed Book of Holding. Add the verified guide to the starting Tome. The first accepted CAD assembly, first personal operation or actual craft of a starter device also reveals it. Returners qualify from their starter crafting statistics, native Psidust-conversion advancement and persisted Psionic receipts. Loose materials, the unopened Tome and browsing a station leave it hidden. Successful native pieces record their registered study group after evaluation. Native advancement history supplied by compatible addons can also satisfy the elective Journal tasks. Earn the adaptation proofs through the actual protected action.

Group the Journal into six readable routes. Keep each choice visible once its immediate dependencies complete. Give each node a short colored header, concrete steps and a field note beneath the task.

- **The first focus.** Prepare the powered Combination Crafter, show Auram’s Iron Assembly and CAD Assembler parts and acquire the guide. Take a bare CAD, perform the two unfocused conversions, make the first Core, Socket and Battery, assemble a real casting CAD and give the first loaded slot a color.
- **The programming desk.** Obtain the pack’s Spell Programmer, create a green compile check, imprint a Basic Bullet, use the radial selector, cast Debug and copy to a Spell Drive. Use small constants and connectors, distinguish a caster from the focal point, and build a vector from position or look direction. Branch into count/detection, conditionals, vector memory and error diagnostics. Teach how Complexity, Potency, Projection, Bandwidth and actual energy cost reveal the next practical hardware bottleneck.
- **Material ladder.** Infuse Gold into Psimetal, then convert an Auram Gold Assembly into the first Psimetal Assembly through the native trick. Show the gated Combination Crafting alternative once Psigems exist. Test Greater Infusion with Diamonds, and the End’s Coal and Quartz conversions. Cover the Psimetal, Ivory and Ebony component choices, reserve battery, and the installed high-end assemblies. The optional final tier teaches the actual upgrade costs without handing out either shell. The material capstone pays a manual Power for demonstrating the advanced conversions and working hardware.
- **Focal delivery.** Teach Basic, Projectile, Grenade, Mine, Charge, Circle and Loopcast by what each one changes about position and timing. Use a reversible debug or lighting exercise for tests. Show the Vector Ruler, charge detonation and stopping a loop safely. An empty launch or a projectile that never resolves earns no progress towards practical mastery.
- **Tools and sensor casting.** Use a Psimetal pick, axe or shovel for a real break-triggered action and the sword for a relevant attack target. Explain stowed repair and that a CAD supplies energy. Equip separate Exosuit pieces, bind a native event and one Heat, Water, Stress, Light or Trigger sensor, and use the controller to select the correct slot. Verify a live sensor event and actual resolved spell. Give this route’s capstone one manual Power.
- **Applied spellcraft.** Offer distinct short exercises in temporary lighting and scaffolds, block work or smelting, movement or potion utility, measurement/list/detection, and Eidos return. Each exercise pairs a portable spell with a concrete test outcome. Put longer learning in the Encyclopaedia. Discuss native interaction permissions and the 32-block radius without modifying them.

Each quest has independent manual XP and Knowledge. Use Common reserves for earned Psidust, color and blank spell supplies, Rare for previously demonstrated Psimetal-era materials and basic hardware, and Epic for established endgame maintenance and elective equipment. Exclude Psigems from early random rewards and exclude Auram assemblies, first-time conversions and permanent progression from random tables. Paid material recipes, a real imprinted program and two distinct cast routes are the major gates. Story or optional study can use historically recorded native stages. Give about 20 loading tips drawn from actionable hardware, native controls and these Auram recipes.

### Gameplay attribution and ranked adaptations

Prefer the native APIs for regeneration, established event context and registered pieces. Attribute a CAD to the player who accepted the assembler output after inputs were spent. Attribute conversion to the actual changed item entity or paid imprint operation. Observe the actual compiled spell action after it returns. Launch, preview, recompilation, pre-execution events and new UUIDs earn no practical receipts. Record proof specifically on reversible success for primary work such as conjuring, and on a verified successful tool or sensor cast. Use capped repeats by activity, count once per context and suppress repeated free Debug, loops that do no work and idle equipment. Retain native stack, resource, world and runtime checks.

Keep one CAD in your offhand. Sneak and use the named item in your main hand. Earn each unlock yourself. Ranks add to each other and cost 3, 3 and 4 Knowledge before modifiers. Each power uses one Power. The CAD still limits your spell. Previews cost no Psi.

- **Ghost Cast** (`efficient_focus`). Cast from your CAD. Use paper to trace the selected spell without firing it. At II freeze it with a book and inspect the pieces with a feather. At III aim a compass to test a ghost target. The trace shows trick inputs and stops at the first error. It does not run tricks or predict their effects.
- **Emergency Bullet** (`reserve_tuning`). Assemble a CAD with a battery and spend reserve. Use gunpowder to bank the full cost of the selected Basic bullet. Leave it socketed. Use flint to fire or a snowball to refund. If your battery fills up, make room and use the snowball again. At II toggle automatic fire with redstone dust. Falling three blocks or catching fire trips it. At III select a second Basic bullet and use a repeater. Bank the higher price. The second spell fires only if the first has no target.
- **Moving Geometry** (`lingering_constructs`). Conjure a block or light. Aim a stick at a creature to attach your last light. Stay within 32 blocks. At II point a piston to slide your last platform one block. At III stand on it and use a lead to follow the light. Repeat to unlink. The original expiry still applies.
- **Tool Memory** (`psimetal_tempering`). Trigger a Psimetal tool spell. Tap a block with the tool. Select a Basic bullet that reads Block Broken. Use an iron nugget to cast at that hit. At II tap another block to define a line up to 16 blocks long. At III use a gold nugget to cast down the line. Pay the full Psi cost per cast.
- **Event Horizon** (`sensor_capacitor`). Trigger an Exosuit spell. Check the last sensor event with a clock. At II use an armor stand to replay it against a dummy without firing. At III use a torch to cycle between requiring low light, requiring fire and clearing the extra check.
- **Orbit** (`loop_stabilizer`). Finish a Loopcast with two successful pulses. Sneak-use bamboo aimed at a block up to 24 blocks away. A miss anchors eight blocks ahead. Loopcast a spell that reads Focal Point and stay within 32 blocks of the point. Sneak-use string to clear it. At II mark a second point with bamboo. The loop travels between them. At III sneak-use a rail to mark a minecart. The loop follows it while you ride a minecart within eight blocks. Each pulse costs normal Psi.

Loading tips: `minecraft/kubejs/assets/auram/tips/psi/`.

### Gameplay XP

The repeat budgets below are separate per player in five-minute windows. The Journal pays independent manual XP and Knowledge.

| Personal work | First XP | Repeat rate and cap | Native evidence |
| --- | --- | --- | --- |
| Discover Psi | 10 | — | Held guide, prior qualifying action, starter craft or first paid fieldwork. |
| Make Psi equipment | 4 per item ID | 1, capped at 20 | Forge's completed craft event, with starter pieces or a discovered profile. |
| Assemble and take a CAD | 12, plus 10 per Assembly type, 10 for a socketable CAD, 8 for a battery and 5 for a Colorizer | 2, capped at 24 | Take native output after components were paid. |
| Use a finite reserve | 12 | — | Actual CAD reserve decreases from a paid cast. Emergency Bullet also requires personal battery installation. |
| Convert dropped materials | 7 guide, 10 Psidust, 15 Psimetal or Psimetal Assembly and 20 Psigems or each End substance | 2, capped at 32 except the one-time guide | Actual stack replacement by the native material recipe. |
| Program and carry | 12 for the first bullet and 8 for the first drive | — | A real accepted program write through the relevant native item. |
| Complete a study exercise | 4 per registered group | — | A native operator produces a value or a native trick returns successfully. |
| Resolve a useful spell | 14 per delivery type, plus 12 for finishing a meaningful Loopcast | 1, capped at 26 | Actual supported action with the cast context's caster, focal delivery and source equipment. Free Debug can demonstrate a new focal delivery once. |
| Apply fieldwork | 8 for Debug, 10 for timed placement, 14 each for initial block placement, light, accepted block break and applied status, 13 for motion and 18 for Eidos | 2, capped at 34 for paid practical effects | Native world placement, accepted block mining, applied effects, nonzero motion or entry to active reversal. Distinct milestones count at most once per cast context. |

### Playtest

Use the exact installed Forge and Patchouli versions. Load and render the Journal, guide and actual Programmer in a muted background client. Dedicated native checks should include the two material bursts, a paid assembler take, actual Programmer imprint and cast, Gold to Psimetal and Psigem progression, both End conversions, one delayed focal hit, several bounded Loopcast pulses, one Psimetal trigger and an Exosuit or sensor trigger. Exercise all six adaptations and rejected requests, paid versus free work, canceled/failed runtime and chunk or dimension constraints. Verify the pack’s named Combination Crafting parts separately from the fixture’s supplied assemblies. Check FTB forks, manual rewards, individual team eligibility, retries and restart persistence. Deliver after the production jar and quest data work together.

## Quest ledger

| Order | Dependencies | Personal proof or hardware | XP / Knowledge / Power | Supplies | Reference |
| --- | --- | --- | --- | --- | --- |
| Open the Encyclopaedia (`7AF2000000000100`) | — | `discovery` | 10 / 1 / 0 | — | Guide and personal discovery |
| Put the Iron Assembly on the Pedestals (`7AF2000000000200`) | Open the Encyclopaedia | `psi:cad_assembly_iron` | 14 / 2 / 0 | — | Auram Combination Crafting |
| Power the CAD Assembler Recipe (`7AF2000000000300`) | Put the Iron Assembly on the Pedestals | `psi:cad_assembler` | 16 / 3 / 0 | — | Auram Combination Crafting |
| Take Your First CAD (`7AF2000000000400`) | Power the CAD Assembler Recipe | `cad/assembled`, `cad/cad_assembly_iron` | 21 / 4 / 0 | — | Native CAD output |
| Convert Redstone to Psidust (`7AF2000000000500`) | Take Your First CAD | `material/psidust`, `psi:psidust` | 23 / 5 / 0 | Psidust ×4, Common roll | Unslotted craft recipe |
| Convert an Ordinary Book (`7AF2000000000600`) | Convert Redstone to Psidust | `material/guide` | 25 / 5 / 0 | — | Native Patchouli conversion |
| Build a Casting CAD (`7AF2000000000700`) | Convert Redstone to Psidust | `psi:cad_core_basic`, `psi:cad_socket_basic`, `cad/socketed` | 25 / 5 / 0 | Common roll | Native paid socketed assembly |
| Fit the First Battery (`7AF2000000000800`) | Build a Casting CAD | `psi:cad_battery_basic`, `cad/battery` | 27 / 5 / 0 | — | Native battery component |
| Draw from the Overflow Reserve (`7AF2000000000900`) | Fit the First Battery | `cad/reserve_used` | 29 / 5 / 0 | — | Native reserve debit |
| Color a Casting Focus (`7AF2000000000A00`) | Build a Casting CAD | `cad/colorizer` | 27 / 5 / 0 | — | Native dye component |
| Compare Iron and Gold (`7AF2000000000B00`) | Build a Casting CAD | `psi:cad_assembly_gold` | 24 / 5 / 0 | — | Auram assembly progression |
| Build a Spell Programmer (`7AF2000000000C00`) | Open the Encyclopaedia | `psi:programmer` | 14 / 2 / 0 | — | Auram Combination Crafting |
| Compile a Two-Piece Program (`7AF2000000000D00`) | Build a Spell Programmer | `psi:spell_bullet`, `program/imprinted` | 19 / 3 / 0 | Spell Bullet ×2, Common roll | Native compile and imprint |
| Read Your First Debug Line (`7AF2000000000E00`) | Compile a Two-Piece Program | `exercise/debug` | 21 / 4 / 0 | — | Native debug output |
| Take the Program with You (`7AF2000000000F00`) | Compile a Two-Piece Program | `psi:spell_drive`, `program/drive` | 21 / 4 / 0 | Common roll | Drive copy |
| Make a Number Flow (`7AF2000000001000`) | Read Your First Debug Line | `stage/numbers_intro` | 23 / 5 / 0 | — | Native arithmetic group |
| Route Through a Connector (`7AF2000000001100`) | Make a Number Flow | `stage/tutorial3` | 25 / 5 / 0 | — | Native tutorial 3 |
| Read the Caster's Look Vector (`7AF2000000001200`) | Read Your First Debug Line | `stage/vectors_intro` | 23 / 5 / 0 | Common roll | Native vector group |
| Resolve an Angle (`7AF2000000001300`) | Read the Caster's Look Vector | `stage/trigonometry` | 25 / 5 / 0 | — | Native trigonometry |
| Select a Nearby Entity List (`7AF2000000001400`) | Read the Caster's Look Vector | `stage/entities_intro` | 25 / 5 / 0 | — | Native entity query |
| Inspect an Entity List (`7AF2000000001500`) | Select a Nearby Entity List | `stage/list_operations` | 27 / 5 / 0 | — | Native list operations |
| Probe Items and Blocks (`7AF2000000001600`) | Select a Nearby Entity List | `stage/detection_dynamics` | 27 / 5 / 0 | — | Native detection |
| Gate an Action by a Condition (`7AF2000000001700`) | Make a Number Flow | `stage/flow_control` | 25 / 5 / 0 | — | Native flow control |
| Save and Recall a Vector (`7AF2000000001800`) | Gate an Action by a Condition | `stage/memory_management` | 27 / 5 / 0 | — | Native memory |
| Read the Five Spell Limits (`7AF2000000001900`) | Compile a Two-Piece Program | `psi:cad_socket_large`, `psi:cad_core_conductive`, `psi:cad_assembly_gold` | 18 / 4 / 0 | — | Native metadata |
| Test a Recoverable Spell Error (`7AF2000000001A00`) | Read the Five Spell Limits | `stage/tutorial4` | 23 / 5 / 0 | — | Native troubleshooting |
| Prepare the Infusion Bench (`7AF2000000001B00`) | Open the Encyclopaedia | `psi:cad_core_basic`, `psi:cad_assembly_iron` | 14 / 2 / 0 | — | Native Infusion inputs |
| Infuse Gold into Psimetal (`7AF2000000001C00`) | Prepare the Infusion Bench | `material/psimetal`, `psi:psimetal` | 19 / 3 / 0 | Psimetal Ingot ×2, Rare roll | Native actual Psimetal receipt |
| Infuse the Gold Assembly (`7AF2000000001D00`) | Infuse Gold into Psimetal | `psi:cad_assembly_gold`, `material/cad_assembly_psimetal`, `psi:cad_assembly_psimetal` | 21 / 4 / 0 | — | Native Gold-to-Psimetal recipe |
| Assemble a Psimetal Focus (`7AF2000000001E00`) | Infuse the Gold Assembly | `cad/cad_assembly_psimetal`, `psi:cad_battery_extended` | 23 / 5 / 0 | Rare roll | Native paid advanced assembly |
| Make Your First Psigem (`7AF2000000001F00`) | Assemble a Psimetal Focus | `material/psigem`, `psi:psigem` | 25 / 5 / 0 | Rare roll | Native Greater Infusion |
| Review the Powered Assembly Route (`7AF2000000002000`) | Make Your First Psigem | `psi:cad_assembly_psimetal` | 24 / 5 / 0 | — | Auram alternate recipe |
| Upgrade the Core, Socket and Reserve (`7AF2000000002100`) | Make Your First Psigem | `psi:cad_core_hyperclocked`, `psi:cad_socket_transmissive`, `psi:cad_battery_ultradense` | 24 / 5 / 0 | Rare roll | Native advanced components |
| Tune for the End (`7AF2000000002200`) | Make Your First Psigem | `psi:cad_assembly_psimetal`, `stage/greater_infusion` | 27 / 5 / 0 | — | Native dimension conditions |
| Capture Ebony Substance (`7AF2000000002300`) | Tune for the End | `material/ebony_substance`, `psi:ebony_substance` | 29 / 5 / 0 | — | Native End conversion |
| Capture Ivory Substance (`7AF2000000002400`) | Tune for the End | `material/ivory_substance`, `psi:ivory_substance` | 29 / 5 / 0 | — | Native End conversion |
| Build the Ivory Shell (`7AF2000000002500`) | Capture Ivory Substance | `psi:ivory_psimetal`, `psi:cad_assembly_ivory_psimetal`, `cad/cad_assembly_ivory_psimetal` | 31 / 5 / 0 | — | Auram Ivory CAD |
| Build the Ebony Shell (`7AF2000000002600`) | Capture Ebony Substance | `psi:ebony_psimetal`, `psi:cad_assembly_ebony_psimetal`, `cad/cad_assembly_ebony_psimetal` | 31 / 5 / 0 | — | Auram Ebony CAD |
| Master the Material Spectrum (`7AF2000000002700`) | Tune for the End | `material/psigem`, `material/ebony_substance`, `material/ivory_substance`, `cad/cad_assembly_psimetal` | 44 / 8 / 1 | Epic roll | Personal material capstone |
| Choose a Focal Point (`7AF2000000002800`) | Open the Encyclopaedia | `program/imprinted`, `psi:spell_bullet` | 17 / 2 / 0 | — | Native focal point |
| Do Work with a Basic Bullet (`7AF2000000002900`) | Choose a Focal Point | `cast/manual` | 19 / 3 / 0 | — | Native resolved paid cast |
| Resolve a Projectile on Impact (`7AF2000000002A00`) | Choose a Focal Point | `psi:spell_bullet_projectile`, `cast/projectile` | 19 / 3 / 0 | Common roll | Native projectile runtime |
| Cast on the Fuse (`7AF2000000002B00`) | Resolve a Projectile on Impact | `psi:spell_bullet_grenade`, `cast/grenade` | 21 / 4 / 0 | — | Native grenade runtime |
| Keep a Circle Working (`7AF2000000002C00`) | Resolve a Projectile on Impact | `psi:spell_bullet_circle`, `cast/circle` | 21 / 4 / 0 | — | Native circle runtime |
| Use Your Spell Detonator (`7AF2000000002D00`) | Resolve a Projectile on Impact | `psi:spell_bullet_charge`, `psi:detonator`, `cast/charge` | 21 / 4 / 0 | — | Native charge runtime |
| Trigger a Spell Mine (`7AF2000000002E00`) | Resolve a Projectile on Impact | `psi:spell_bullet_mine`, `cast/mine` | 21 / 4 / 0 | — | Native mine runtime |
| Run and Stop a Loopcast (`7AF2000000002F00`) | Do Work with a Basic Bullet | `psi:spell_bullet_loop`, `cast/loop_ended` | 21 / 4 / 0 | — | Native loop completion |
| Measure the Field with a Ruler (`7AF2000000003000`) | Resolve a Projectile on Impact | `psi:vector_ruler` | 18 / 4 / 0 | — | Native Vector Ruler |
| Socket a Psimetal Tool (`7AF2000000003100`) | Open the Encyclopaedia | `psi:psimetal_pickaxe`, `psi:spell_bullet` | 14 / 2 / 0 | — | Native tool sockets |
| Cast from a Block Break (`7AF2000000003200`) | Socket a Psimetal Tool | `cast/tool` | 19 / 3 / 0 | — | Native tool-triggered work |
| Inspect the Sword's Attack Target (`7AF2000000003300`) | Cast from a Block Break | `psi:psimetal_sword`, `stage/tool_casting` | 21 / 4 / 0 | — | Native sword and target selector |
| Repair a Stowed Tool (`7AF2000000003400`) | Cast from a Block Break | `psi:psimetal_axe`, `psi:psimetal_shovel` | 18 / 4 / 0 | — | Native self-repair |
| Craft the Psimetal Exosuit (`7AF2000000003500`) | Socket a Psimetal Tool | `psi:psimetal_exosuit_helmet`, `psi:psimetal_exosuit_chestplate`, `psi:psimetal_exosuit_leggings`, `psi:psimetal_exosuit_boots` | 16 / 3 / 0 | — | Native armor recipes |
| Wire the Exosuit Controller (`7AF2000000003600`) | Craft the Psimetal Exosuit | `psi:exosuit_controller`, `psi:exosuit_sensor_trigger` | 18 / 4 / 0 | — | Native Controller |
| Resolve a Live Sensor Spell (`7AF2000000003700`) | Wire the Exosuit Controller | `cast/sensor` | 23 / 5 / 0 | Psidust ×12 | Native armor cast runtime |
| Compare the Five Sensors (`7AF2000000003800`) | Resolve a Live Sensor Spell | `psi:exosuit_sensor_heat`, `psi:exosuit_sensor_light`, `psi:exosuit_sensor_stress`, `psi:exosuit_sensor_water`, `psi:exosuit_sensor_trigger` | 22 / 5 / 0 | — | Native sensor recipes |
| Build a Working Spell Toolkit (`7AF2000000003900`) | Resolve a Live Sensor Spell | `cast/tool`, `cast/sensor`, `cast/loop_ended`, `psi:exosuit_controller` | 44 / 8 / 1 | Epic roll | Personal casting capstone |
| Set Up a Safe Testing Field (`7AF2000000003A00`) | Open the Encyclopaedia | `exercise/debug` | 17 / 2 / 0 | — | Native starter Debug proof |
| Place a Temporary Spell Light (`7AF2000000003B00`) | Set Up a Safe Testing Field | `construct/light`, `construct/timed` | 19 / 3 / 0 | — | Native permitted timed light |
| Build a Temporary Platform (`7AF2000000003C00`) | Place a Temporary Spell Light | `construct/block` | 21 / 4 / 0 | — | Native accepted placement |
| Break a Block with a Spell (`7AF2000000003D00`) | Set Up a Safe Testing Field | `exercise/block_work` | 19 / 3 / 0 | — | Native accepted block work |
| Test Spell Smelting (`7AF2000000003E00`) | Break a Block with a Spell | `stage/smeltery` | 21 / 4 / 0 | — | Native smeltery |
| Apply a Small Motion Vector (`7AF2000000003F00`) | Set Up a Safe Testing Field | `exercise/motion` | 19 / 3 / 0 | — | Native nonzero motion |
| Apply a Practical Status Effect (`7AF2000000004000`) | Set Up a Safe Testing Field | `exercise/status` | 19 / 3 / 0 | — | Native effect application |
| Record and Rewind a Moment (`7AF2000000004100`) | Apply a Small Motion Vector | `exercise/eidos` | 21 / 4 / 0 | — | Native Eidos transition |

The Journal awards 1454 Psionic XP, 270 Knowledge, and 2 Power across the chapter.

## Reusable reward tables

Each reward counts as one weighted stack. The ledger shows all twelve rolls.

| Tier | Earliest use | Items × quantity (weight) |
| --- | --- | --- |
| Common `7AF200000000F001` | Convert Redstone to Psidust and introductory programs that use it | Psidust ×12 (6), Redstone ×12 (5), Basic Spell Bullet ×3 (4), Book ×2 (3), White CAD Colorizer ×1 (2), Light Blue CAD Colorizer ×1 (2) |
| Rare `7AF200000000F002` | Infuse Gold into Psimetal | Psimetal ×4 (6), Psidust ×24 (5), Basic Spell Bullet ×6 (4), Basic CAD Battery ×1 (3), Basic CAD Core ×1 (3), Basic CAD Socket ×1 (3) |
| Epic `7AF200000000F003` | Master the Material Spectrum or Build a Working Spell Toolkit | Psimetal Block ×1 (5), Psigem ×2 (4), Extended CAD Battery ×1 (3), Spell Drive ×2 (3), Psionic Colorizer ×1 (3), Basic Spell Bullet ×12 (4) |

The 22 supplemental loading tips are in `minecraft/kubejs/assets/auram/tips/psi`.

## Verification on AuramCore 1.0.168 (before the redesign)

- Six independent dedicated-server profiles exercised the original guide, the native Akashic Tome shift, first-device work, a returning player's prior starter craft and the hidden chapter for loose Psidust and unopened or stored books. A possession-only advancement also left the chapter hidden.
- The native fixture took paid output from the CAD Assembler, converted Redstone and a Book with a bare CAD, imprinted a working program, ran Debug, copied a Spell Drive, and converted Gold, a Gold Assembly and Diamonds. It checked refusal to convert End materials in the Overworld and converted Coal and Quartz after the player and item entities arrived in the actual End.
- Live tests confirmed all six prerequisite denials and rank effects. They checked paid hand casts, failed placement on a solid position, accepted temporary timers, finite reserve drain and recharge, a real Psimetal tool break, stowed repair, a Detonator firing a mounted Trigger Sensor on consecutive ticks, and a sustained native Loopcast. The projectile test launched a real projectile and invoked its native resolution after confirming that the launch itself earned no progress.
- All 65 Journal quests, 12 weighted rolls, two permanent Power claims per teammate and separate XP and Knowledge payments passed. The extended build used the exact Auram `psi.zs` with its installed dependencies. CraftTweaker removed the seven original table routes and registered all seven powered Combination Crafting recipes. The powered stations were verified at recipe load, while the native workshop fixture supplied its component inputs. The graph fixture supplied additional elective program-stage, delivery and high-tier hardware evidence beyond the actions above.
- The exact release ran in a muted client with narrator onboarding disabled. It rendered the [welcome](psi/welcome.png), [whole Journal](psi/overview.png), [material workshop](psi/workshop.png), [quest detail](psi/detail.png), [Encyclopaedia](psi/book.png) and [green-check Programmer](psi/programmer.png). The layout has six branches, minimum spacing of 2.179 and no crossing links. All 22 new tips loaded alongside the existing tips.
- A dedicated restart retained trained rank III, the native conversion and placement receipts, both permanent claims and explicit unassignment. The release build passed 138 checks. A separate Forge run booted with Psi absent.
