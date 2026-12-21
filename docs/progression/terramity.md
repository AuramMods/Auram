# Terramity progression in Auram

## Installed version and sources

Auram carries Terramity 0.9.8 for Forge 1.20.1 with mod ID `terramity`. The installed jar matches the author's published file byte for byte. Its SHA-256 is `793a356ddb7759c5781fe0a2e25e66ad1dabecef457759383f18529f2e2e1f2c`. The exact Curse Maven coordinate is `curse.maven:terramity-1084134:6054971`. This research uses the installed bytecode and data for behavior. The author includes a handbook and progression diagram. [Terramity 0.9.8](https://www.curseforge.com/minecraft/mc-mods/terramity/files/6054971) · [Terramity project](https://www.curseforge.com/minecraft/mc-mods/terramity)

**Terramity Guidebook** is the Patchouli `patchouli:guide_book` with string tag `"patchouli:book":"terramity:terramity_guidebook"`. Its English edition contains 121 entries in ten categories under `assets/terramity/patchouli_books/terramity_guidebook/en_us`. The guide recipe puts a Book between two Cardboard in a row. The vanilla join-tick advancement normally grants the starter guide through a loot table. Auram's existing starter-book patch suppresses that giveaway. The first substantive native advancement checks for the Cardboard Necklace. GeckoLib 4.8.3, Curios 5.14.1, Caelus 3.2.0 and Patchouli 84.1 are in the pack. The release recommends Better Combat and Auram's installed combat is the native Terramity/Forge path. The jar has no native Tips integration.

The pack config sets Gob to 450 health, Super Sniffer to 550, Ultra Sniffer to 900, Trial Guardian to 800, Virtue to 700, Merlin and Circe to 700 each, and Gundalf to 1,000. Multiplayer health scaling applies. The boss can despawn if its player dies. Mob griefing is enabled. Auram's existing reload hooks keep offhand shields and crouch-to-reload working. [Terramity common config](../../minecraft/config/TerramityCommonConfig.toml)

## Native progression research

| System | Progression and evidence |
| --- | --- |
| First accessories | Two logs make 32 Cardboard. Four Cardboard make a Cardboard Block. The necklace recipe uses that block and five Cardboard. Curios accessories can supply defense, elemental protection, movement, dash moves, cooldown changes and synergistic effects. The handbook's Luck Ring Plus and Lucky Dice combination is one example. Find dwarf trades, gnome barters and gem loot as alternative equipment sources. See `overview/introduction`, `accessories` and `data/terramity/advancements/first_step_advancement.json`. |
| Ores and jewels | Ruby generates in the Nether and selected Overworld terrain. Sapphire follows cold areas, Topaz hot areas, and Onyx the End. Iridescent Shards generate below Y6. Nine different gemstones make a Prismatic Jewel. Daemonium generates high in the Nether. The guide's Y ranges are prospecting bands. Check the placed features and exact tool requirements for each block. |
| Gob | The Court of Gnomes spawns in Dark Forests and the swamp biome tag. A Cave Gnome barters a Diamond for a Red Gnome Hat. The Forest Gnome's blue hat has its own trade. The Golden Gnome Statue takes the red hat and summons Gob. Gob's loot can grant a Dimlite or Virentium template and a music sheet. The trial supports a confirmed player kill and separately identifiable bartering and summon actions. See `misc/gnome_bartering`, `bosses/gob` and `GoldenGnomeStatueOnBlockRightClickedProcedure`. |
| First advanced metals | Dimlite uses deep Dimlite Ore and Echo Shards. Virentium uses Gaianite from lush caves or the Gaia Lily route and Netherite Scrap. Cosmilite uses Stellar Remnants from the End and Gold. Each upgrades Netherite with its respective template. Recipe duplication uses the real template. Guidebook `ores` and `data/terramity/recipes` identify the branches. |
| Sniffers | Hatch a normal Sniffer from an egg found in eligible structures such as an Ancient Outcrop. Use a Lightning Staff to strike near it. A nearby native strike transforms it into a Super Sniffer. Direct strike damage can kill the ordinary Sniffer before the encounter. Super drops Cosmilite/Virentium progression and a music sheet. A second lightning strike when the Super Sniffer is in phase two at no more than 10% health transforms it into the optional Ultra Sniffer. See `bosses/super_sniffer`, `bosses/ultra_sniffer` and `SuperSnifferSpawnProcProcedure`. |
| Trial Spire | An ocean Trial Spire contains Spire Keys and the lock that takes one. The Trial Guardian is immune to projectiles. The fight uses melee or another eligible non-projectile source. Its loot includes the Perish Staff, a returned key and one of the Hellspec, Void or Conductite templates. See `bosses/trial_guardian` and `SpireKeyholeOnBlockRightClickedProcedure`. |
| Bedrock and the next gear tier | The Perish Staff decays the Black Matter Ore in the Nether ceiling at Y126 and Y127, and can decay ordinary Bedrock to obtain Bedrock Dust. The native cooldown is 100 ticks and unsuccessful uses can still spend durability. Iridium requires an advanced tool and generates deep in multiple dimensions. Brimslag and Chthonic Crystal come from the Nether route. Use Iridium and Black Matter with the additional inputs for Hellspec, Void and Conductite, then smith onto Iridium gear. A valid staff adaptation should observe the real block change before adjusting use cost. See `PerishStaffRightclickedProcedure` and the native loot and smithing recipes. |
| Chthonic route | Chthonic Dungeons generate below the Nether lava. Enemies there supply Occult Fabric. Offer it at the pedestal in a Chthonic Cathedral on the Nether roof. The pedestal starts Merlin and Circe. Circe's delayed phase transition summons Gundalf above the pedestal. The real Shadow Wizard encounter supplies Antiprisms. Arena position and staying alive matter while the scripts advance. See `bosses/shadow_wizards`, `OfferingPedestalOnBlockRightClickedProcedure` and `SorceressCirceOnEntityTickUpdateProcedure`. |
| Ranged gear and supply | The native ranged line includes Flintlock, Basic Pistol and Basic Rifle. Pistols, shotguns, automatic and precision rifles, launchers and cooldown weapons use different equipment and ammo. Basic Rifle uses Gold Rounds. Bomb Flowers produce renewable Gunpowder. Gunsmith trades and world loot supply additional parts. The Journal should teach the actual in-game reload controls, applicable ammo, and the Trial Guardian's projectile immunity. See `guns`, `misc/bomb_flower` and the native ammo and weapon recipes. |
| Music | Craft the Ocarina of Power from Sapphire, Oak Wood and a Prismatic Jewel. Sneak-use opens its arrangement screen. Finish playing to activate the selected effects. The five songs vary cooldown, duration, strength or available slots. Three slots are normally active and Elegy of the Night opens the fourth. Music sheets come from fixed world loot and bosses. Some apply positive combat or exploration effects. World songs and curses have separate rules. The Stygian route turns the Life sheet into its Destruction counterpart. See `ocarina`, `OcarinaOfPowerPlayerFinishesUsingItemProcedure` and `OcarinaSlotBuffsProcedure`. |
| Fairies and shrines | Fairy Fountains usually spawn near the stone boundary. Catch a Fairy with a Glass Bottle. A Pink Fairy can restore six hearts by use or provide a native one-time rescue from inventory. The Sword Shrine checks the player's maximum hearts before it grants Excalibur. The underlying advancements can prove actual capture or extraction, including the capture advancement Auram awards through the native procedure. See `valuables/fairy_bottles` and the structures section. |
| Stygian Blood | Black Matter dropped into Stygian Blood becomes Empty Essence. The fluid applies a curse to eligible items and harms unprotected players. The Stygian Safety Talisman and Prism Solution provide distinct protection and clean-up options. Prism Solution also has a separate regenerative use. See `ores/black_matter` and the Stygian entries. |
| Travel and exploration | A Plumber's Wrench links pipes using their native colors and directions. Black pipes route to a white exit. One-way varieties have separate routing. The Warp Whistle needs an uninterrupted use and open Overworld sky. Its brief Tornado is the transport. The casino and optional structures are exploration branches. Include their path and mechanics without requiring a random win for the main route. See `misc/warp_pipes`, `valuables/warp_whistle` and native teleport procedures. |
| End alloys | Profaned Ore is found deep and requires a sufficiently strong tool. Smelt Profanum and combine it with Antiprisms and one branch ingredient per alloy. Nyxium uses Opaline Moonstone from the Moondrill. Reverium uses Angel Feathers from Virtue, summoned by a charged Unholy Lance under open Overworld sky. Exodium uses Cracked Microcosm from the Empty Essence plus Black Hole interaction. If Terramity explosives are disabled, the native Black Hole Bomb output provides an alternative. The Moondrill uses a Battery below it, clear space for its beam and the native time window above 17,500 and below 18,500 ticks. See `misc/moondrill_cannon`, `valuables/opaline_moonstone`, `bosses/virtue` and the end alloy recipes. |

## Evidence boundaries

The default join tick and Patchouli possessions with the wrong book tag are weak discovery signals. The exact selected handbook and the first necklace advancement can be read for returning players. Gear inventories and actual crafting stats can prove named equipment. Encounter summons and drops have distinct meanings when shared between players. Music should use the finished cast and applied effect. Use the damaging player's attributable source for successful hits and the entity's accepted death for boss credit. For Merlin and Circe, Terramity cancels the usual death and instead sets the native defeat marker. Use that marker for each wizard's credit. Dwarf and gnome barter, Fairy capture, staff conversion, and pipe travel have native success points with a player context. Exclude previews, failed input, creative fixture activity and progression inferred solely from a teammate's action.

## Journal and skill design

**Adventuring** registers as `auram:adventuring` with the Cardboard Necklace icon and a muted copper accent (`#D8A676`). Its first line reads “Explore Terramity, master its equipment, and bring down its great encounters.” Open the chapter by holding the exact guidebook, including the selected Akashic Tome form, or making the first necklace. Recognize the saved first-step advancement and prior necklace craft. A native Terramity accomplishment can also reveal the line. Preserve discovered state across death and reconnect and keep task gates tied to the player's own receipts. FTB team progress can share route completion and automatic rewards. Adaptation effects and prerequisites remain personal.

The map starts with the handbook and an early expedition. Place a distinct cluster on each route and reveal only completed dependencies and their immediate next quests.

| Region | Milestone sequence | Native signals and payoff |
| --- | --- | --- |
| Welcome and surface equipment | Handbook → Cardboard Necklace → practical gear, Dwarves, accessories and first dash | Match the guide tag, use durable crafts and `first_step_advancement`, and recognize a successful Curio dash. Show alternatives for accessory builds and field supplies. |
| Prospecting | Gem belts and dimensions → Prismatic Jewel → advanced alloys and harvest tiers | A real survival mining action qualifies for the relevant ore task. Crafted upgrades, components, output and actual smithing equipment can use gear or crafting evidence. |
| Court and Sniffers | Red Hat trade → Gob → first smithing → Lightning Staff and Sniffer egg → Super Sniffer | A successful Diamond barter and personal boss contribution prove encounters. Teach the native phase and threshold for Ultra as an optional continuation. |
| Spire and Chthonic expedition | Trial Spire → Trial Guardian → Perish Staff and Black Matter → Iridium and advanced tier → Cathedral → Shadow Wizards | The Trial Guardian's accepted death, staff block conversion and earned materials are distinct checks. The Cathedral branch covers both opening wizards, then Gundalf. |
| Ranged equipment | Flintlock → pistol/rifle → ammo supply → specialized weapons | Check representative weapon milestones and actual player-owned Terramity ammunition damage. The branches teach bomb flowers, native reload and ammo pairing. |
| Ocarina, fairies and travel | Ocarina → ordinary sheets and accepted support cast → advanced arrangements, weather and curses. Parallel Fairy Fountain, rescue, Warp Whistle and connected pipes | Staged notes fit the five songs and the four-slot option. Catching and drinking a Fairy are separate. Confirm a pipe moved this player before proving transit. |
| Endgame | Profanum and Antiprisms → independent Moondrill, Virtue and Microcosm branches → Nyxium, Reverium and Exodium → final expedition | Use actual named recovered materials and completed gear. Finish the exotic equipment paths separately before the combined capstone. Keep Ultra Sniffer and Excalibur as optional completed branches. |

Reserve one Power for finishing the Shadow Wizard progression and one for the three completed end alloy routes. Award automatic Adapt XP and Knowledge for meaningful milestones and use manual draws and fixed thematic supplies. Common covers Cardboard, starter construction supplies and early ammunition ingredients. Rare supplies useful metal, advanced ammunition ingredients and travel components after players encounter the branches that use them. Epic draws use powerful final-tier supplies at the completed late branches and capstone. Exclude unique encounter keys, progression templates and branch-gating items from random rolls. List each final table's entry, weight, count and earliest awarding route at implementation.

### Gameplay XP and adaptations

Pay first-time XP when the actor's recorded milestone commits. Use first craft by item, first ore extraction by block, first attributable hit by ammunition and first qualifying personal participation in each named boss. Native dash, fairy capture and drinking, accepted Ocarina effects, gnome barter, Perish conversion and pipe travel earn XP independently of Journal progression. Use distinct activity keys and a shared five-minute repeat budget per activity family. Bulk outputs count per action. Exclude creative, spectator, fake players, previews, damage prevented by immunity, and item possession as a proxy for gameplay XP. Limit boss evidence to a player with damage in the last 60 seconds to that boss while still alive in the same dimension, or the credited native finishing hit.

Earn each unlock yourself, even with the Journal closed. A prior personal unlock counts for the same save key. Ranks add to one another and cost 3, 3 and 4 Knowledge before modifiers. Each power uses 1 Power in total. The old bonuses no longer apply.

Press Adapt for the action shown. Alt + Adapt cycles choices. Ctrl + Adapt mutes the prompt. Sneaking changes specific actions. Unless stated otherwise, powers add no cooldown. Tips: `minecraft/kubejs/assets/auram/tips/terramity/`.

#### Sniffer's Spoils (`auram:adventuring/prospectors_edge`)

Mine Terramity ore with a suitable tool. Aim at a Sniffer within 8 blocks.

- **I:** Use Adapt with an ore block or its raw drop. One sample tracks the nearest matching exposed vein within 12 blocks for 30 seconds. No match costs nothing.
- **II:** Put a suitable pick in your offhand, empty your main hand and use Adapt on that Sniffer again. It digs one block and returns the drops. Your pick takes normal wear.
- **III:** A Super Sniffer can find a buried vein under up to 6 blocks of stone or dirt. Digging removes the cover too. Bring enough durability and get permission first. The boss stays hostile.

#### Dash Cancel (`auram:adventuring/short_step`)

Dash with a Terramity Curio. Use its usual dash key and recovery time.

- **I:** Dash during a reload to finish it early. You keep the rounds you paid for.
- **II:** Hit a wall within half a second of dashing to kick backward and up.
- **III:** Dodge a hostile hit in the first 4 ticks to reset dash recovery once. The extra dash cannot earn another.

#### Bank Shot (`auram:adventuring/steady_mark`)

Shoot a hostile mob with a Terramity round. Use a loaded gun, not rockets or antimatter. Normal ammunition and firing cooldown apply.

- **I:** Press Adapt to see a bounce off stone or metal for 10 seconds. Keep holding the gun.
- **II:** Fire to bank the first round once. The return can hit hostiles, not players.
- **III:** Aim at a hostile mob within 24 blocks when pressing Adapt. Shoot a surface behind its shield. The round turns toward the tag if the path is clear. It cannot pierce a wall or a raised shield head-on.

#### Duet (`auram:adventuring/lasting_encore`)

Play a support song on an Ocarina. The song uses its normal cost, duration and cooldown.

- **I:** Leave a tune where you played it. Players within 4 blocks hear its effect once per second.
- **II:** A teammate can use Adapt empty-handed near the tune to carry it. Repeat to leave it there. Stay within 64 blocks of the musician.
- **III:** Overlap two different tunes, yours or a teammate's. Separate them by up to 16 blocks to share both effects along the line.

#### Fairy Medic (`auram:adventuring/fairy_keeper`)

Heal yourself with a Pink Fairy Bottle. Aim a new bottle at a wounded player within 16 blocks and press Adapt. They have 10 seconds to accept with Adapt. One heal or rescue costs one fairy, returns a glass bottle and starts the normal 5-second bottle cooldown.

- **I:** Send the fairy to restore up to 6 hearts.
- **II:** Post it for 60 seconds instead. Keep holding the same bottle within 16 blocks. The ally can dismiss it. Totems go first, then Fairy Medic, then Blood Debt. Adapt rescues share a 30-second recovery per rescued player.
- **III:** Offer a return trip with the rescue. Without a safe landing beside you, the ally recovers in place.

#### Fault Line (`auram:adventuring/patient_decay`)

Decay Bedrock or Black Matter Ore with a Perish Staff. Aim at the first block and keep the same staff in hand.

- **I:** Press Adapt for a free 10-second trace of up to 8 connected blocks. The last marker shows the end of the cast.
- **II:** Aim at the start again and choose Bend to decay just the end, even around a corner.
- **III:** Choose Peel to cast on the whole seam. Bring one charge per block. Casts use normal staff recovery (5 seconds before modifiers). Trace again if the seam changes.

Verify the exact installed jars using a small background Forge client and dedicated server. Run the named personal actions with active ranks I–III and with each adaptation disabled. Compare genuine successful and denied actions, prove fresh and existing discovery, and verify team member rewards, manual random rolls and restarts. Walk all quest routes and capture Journal overview, busy branch, and representative tooltip details with quest editing off.


## Reward tables

Each roll draws one stack. The table IDs are `7B0700000000F001` through `7B0700000000F003`. The [Common](../../minecraft/config/ftbquests/quests/reward_tables/terramity_common.snbt) table starts with the Cardboard Necklace, initial gem prospecting, first ranged kit, Cave Gnome trade and Fairy capture. [Rare](../../minecraft/config/ftbquests/quests/reward_tables/terramity_rare.snbt) starts with the first equipment refinements, dungeon supply and applied Ocarina support. [Epic](../../minecraft/config/ftbquests/quests/reward_tables/terramity_epic.snbt) is available after completing all three end metal routes.

| Tier | Contents | Count / weight |
| --- | --- | --- |
| Common | Cardboard | 12 / 5 |
| Common | Iron Ingots | 5 / 5 |
| Common | Copper Ingots | 6 / 5 |
| Common | Gunpowder | 4 / 4 |
| Common | Glass Bottles | 6 / 4 |
| Common | Leather | 4 / 3 |
| Rare | Ruby, Sapphire, Topaz | Each 3 / 4 |
| Rare | Iridescent Shards | 2 / 3 |
| Rare | Gold Ingots | 10 / 5 |
| Rare | Gold Rounds | 18 / 4 |
| Rare | Steel Shells | 5 / 3 |
| Epic | Nyxium, Reverium, Exodium Superalloy | Each 2 / 3 |
| Epic | Antiprisms | 2 / 4 |
| Epic | Profanum | 4 / 4 |
| Epic | Holy Rounds | 24 / 5 |

Common supplies support repeated crafting and expedition setup. Rare gives components the player can obtain before the advanced tiers and keeps the rarest chapter materials in their original activities. Epic gives duplicates after the player demonstrates all three end alloy recipes. Each Adapt reward quietly collects once for each eligible profile, with fixed items and draws waiting for manual collection.

The [chapter](../../minecraft/config/ftbquests/quests/chapters/terramity.snbt) includes help on equipment and reloads, the ring-and-dash interaction, accepted music effects, fairy healing and actual pipe transit. Twenty-four [Terramity tips](../../minecraft/kubejs/assets/auram/tips/terramity) cover these actions and the expedition routes.

## Layout review

The first rendered overview left some upgrade nodes isolated when their
dependency lines were hidden. The revised layout removes redundant gates,
keeps native material checks on the relevant quests, and connects every
visible node to its prerequisites. All three alloy paths converge on the
final capstone. The compact overview fits the whole map at 1,440 × 1,000.
The section detail uses colored headings, short instructions and separate
field notes. The ranged quest shows checked-off Adapt rewards alongside
its pending item roll.

- [Revised Journal overview](/private/tmp/auram-adventuring-qa/client-release199/screenshots/adventuring-overview.png)
- [Ranged equipment section](/private/tmp/auram-adventuring-qa/client-release199/screenshots/adventuring-ranged-cluster.png)
- [Quest detail and reward icons](/private/tmp/auram-adventuring-qa/client-release199/screenshots/adventuring-detail.png)
- [Native Patchouli guide](/private/tmp/auram-adventuring-qa/client-release199/screenshots/adventuring-native-field-guide.png)

## Quest ledger

| Order | Dependencies | Personal proof or hardware | XP / Knowledge / Power | Supplies | Reference |
| --- | --- | --- | --- | --- | --- |
| Open the Terramity Guidebook (`7B07000000000100`) | — | `discovery` | 10 / 1 / 0 | — | overview/introduction and guide recipe |
| A Cardboard Beginning (`7B07000000000200`) | Open the Terramity Guidebook | `terramity:cardboard_necklace` | 13 / 2 / 0 | Common roll | first_step_advancement and first recipe |
| Pack a Trail Kit (`7B07000000000300`) | A Cardboard Beginning | `terramity:cardboard_pop_up_fort` | 13 / 2 / 0 | Common roll | overview/accessories and fort recipe |
| Trade Under the Hills (`7B07000000000400`) | Pack a Trail Kit | `terramity:ruby` | 16 / 2 / 0 | Common roll | structures, valuables and ruby worldgen |
| Take a Short Step (`7B07000000000500`) | A Cardboard Beginning | `terramity:sarashi`, `dash/completed` | 18 / 3 / 0 | Common roll | DashAbilityOnKeyPressedProcedure |
| Tune Your Dash Kit (`7B07000000000600`) | Take a Short Step | `terramity:agility_ring` | 18 / 3 / 0 | Rare roll | AgilityRingMathProcedure |
| Specialize Your Curios (`7B07000000000700`) | Tune Your Dash Kit | `terramity:swordsmans_sarashi` | 19 / 4 / 0 | Rare roll | accessories and dash procedure |
| Read the Gem Belts (`7B07000000000800`) | Open the Terramity Guidebook | `ore/any` | 14 / 2 / 0 | Common roll | ores/ruby, sapphire and topaz |
| Prospect Below Y6 (`7B07000000000900`) | Read the Gem Belts | `terramity:iridescent_shard` | 16 / 3 / 0 | Common roll | ores/iridescent and placed feature |
| Search the End for Onyx (`7B07000000000A00`) | Read the Gem Belts | `terramity:onyx` | 18 / 3 / 0 | Common roll | ores/onyx |
| Assemble a Prismatic Jewel (`7B07000000000B00`) | Prospect Below Y6, Search the End for Onyx | `terramity:prismatic_jewel` | 24 / 4 / 0 | Rare roll | ores/prismatic and prismatic_jewel recipe |
| Climb to Daemonium (`7B07000000000C00`) | Read the Gem Belts | `terramity:daemonium_shotshells` | 18 / 3 / 0 | Rare roll | ores/daemonium and shell recipe |
| Smelt the Dark Metal (`7B07000000000D00`) | Challenge the King of Gnomes | `terramity:dimlite_ingot` | 23 / 4 / 0 | Rare roll | ores/dimlite and recipe |
| Forge a Lush-Cave Alloy (`7B07000000000E00`) | Challenge the King of Gnomes | `terramity:virentium_alloy_ingot` | 23 / 4 / 0 | Rare roll | ores/virentium and recipe |
| Recover a Stellar Remnant (`7B07000000000F00`) | Wake the Super Sniffer | `terramity:cosmilite_ingot` | 24 / 4 / 0 | Rare roll | ores/cosmilite and Super Sniffer loot |
| Field a Flintlock (`7B07000000001000`) | Open the Terramity Guidebook | `terramity:flintlock_pistol` | 14 / 2 / 0 | Common roll | guns/overview and flintlock recipe |
| Upgrade the Starter Pistol (`7B07000000001100`) | Field a Flintlock | `terramity:basic_pistol` | 16 / 3 / 0 | Common roll | guns and basic_pistol recipe |
| Prove the Loadout (`7B07000000001200`) | Upgrade the Starter Pistol | `round/landed` | 18 / 3 / 0 | Common roll | native projectile damage and guns guide |
| Build the Basic Rifle (`7B07000000001300`) | Upgrade the Starter Pistol | `terramity:basic_rifle`, `terramity:gold_round` | 20 / 3 / 0 | Rare roll | guns/ammunition and basic rifle |
| Grow an Ammunition Supply (`7B07000000001400`) | Build the Basic Rifle | `terramity:bomb_flower_item` | 16 / 2 / 0 | Common roll | misc/bomb_flower |
| Compare Heavy Loadouts (`7B07000000001500`) | Build the Basic Rifle | `terramity:advanced_automatic_rifle`, `terramity:dimlite_round` | 24 / 4 / 0 | Rare roll | guns/gun_types |
| Try a Conductite Rifle (`7B07000000001600`) | Build the Basic Rifle | `terramity:conductite_laser_rifle`, `terramity:conductite` | 27 / 5 / 0 | Rare roll | guns and conductite_laser_rifle recipe |
| Make a Cave Gnome Trade (`7B07000000001700`) | Open the Terramity Guidebook | `barter/red_hat` | 16 / 2 / 0 | Common roll | misc/gnome_bartering |
| Challenge the King of Gnomes (`7B07000000001800`) | Make a Cave Gnome Trade | `boss/gob` | 28 / 5 / 0 | Rare roll | bosses/gob |
| Keep a Smithing Template (`7B07000000001900`) | Challenge the King of Gnomes | `terramity:dimlite_upgrade_smithing_template` | 18 / 3 / 0 | Rare roll | Gob loot and Dimlite smithing recipes |
| Recover a Sniffer Egg (`7B07000000001A00`) | Challenge the King of Gnomes | `minecraft:sniffer_egg`, `terramity:lightning_staff` | 23 / 4 / 0 | Rare roll | structures and super_sniffer |
| Wake the Super Sniffer (`7B07000000001B00`) | Recover a Sniffer Egg | `boss/super_sniffer` | 31 / 6 / 0 | Rare roll | bosses/super_sniffer |
| Face the Ultra Sniffer (`7B07000000001C00`) | Wake the Super Sniffer | `boss/ultra_sniffer` | 46 / 8 / 0 | Gold Round ×24 | bosses/ultra_sniffer |
| Find the Trial Spire (`7B07000000001D00`) | Challenge the King of Gnomes | `terramity:spire_key` | 21 / 4 / 0 | Rare roll | structures/trial_spire |
| Defeat the Trial Guardian (`7B07000000001E00`) | Find the Trial Spire | `boss/trial_guardian` | 33 / 6 / 0 | Rare roll | bosses/trial_guardian |
| Decay the Nether Ceiling (`7B07000000001F00`) | Defeat the Trial Guardian | `perish/converted`, `terramity:black_matter` | 27 / 5 / 0 | Rare roll | PerishStaffRightclickedProcedure and bedrock ore |
| Refine Iridium (`7B07000000002000`) | Defeat the Trial Guardian | `terramity:iridium` | 24 / 4 / 0 | Rare roll | ores/iridium |
| Recover Empty Essence (`7B07000000002100`) | Decay the Nether Ceiling | `terramity:empty_essence` | 22 / 4 / 0 | Rare roll | ores/black_matter and Stygian recipes |
| Salvage Occult Fabric (`7B07000000002200`) | Decay the Nether Ceiling | `terramity:occult_fabric` | 25 / 5 / 0 | Rare roll | structures and shadow_wizards |
| Build with Hellspec (`7B07000000002300`) | Salvage Occult Fabric | `terramity:hellspec_alloy`, `terramity:hellspec_sword` | 26 / 5 / 0 | Rare roll | ores/hellspec and smithing recipe |
| Shape Void Alloy (`7B07000000002400`) | Recover Empty Essence | `terramity:void_alloy`, `terramity:void_sword` | 26 / 5 / 0 | Rare roll | ores/void and smithing recipe |
| Build a Conductite Stage (`7B07000000002500`) | Refine Iridium | `terramity:conductite`, `terramity:conductite_sword` | 26 / 5 / 0 | Rare roll | ores/conductite and smithing recipe |
| Answer the Chthonic Pedestal (`7B07000000002600`) | Salvage Occult Fabric | `boss/enchanter_merlin`, `boss/sorceress_circe` | 34 / 6 / 0 | Rare roll | bosses/shadow_wizards and OfferingPedestal |
| Outlast Archmage Gundalf (`7B07000000002700`) | Answer the Chthonic Pedestal | `boss/gundalf`, `terramity:antiprism` | 45 / 8 / 1 | Chthonic Nectar ×2 | Circe phase transition and Gundalf drops |
| Open the Profaned Ore Tier (`7B07000000002800`) | Outlast Archmage Gundalf | `terramity:profanum` | 28 / 5 / 0 | Rare roll | ores/profanum |
| Charge the Moondrill (`7B07000000002900`) | Open the Profaned Ore Tier | `terramity:moondrill_cannon`, `terramity:battery` | 29 / 5 / 0 | Rare roll | misc/moondrill_cannon |
| Recover Opaline Moonstone (`7B07000000002A00`) | Charge the Moondrill | `terramity:opaline_moonstone` | 30 / 5 / 0 | Rare roll | valuables/opaline_moonstone |
| Forge Nyxium (`7B07000000002B00`) | Recover Opaline Moonstone | `terramity:nyxium`, `terramity:nyxium_knight_helmet` | 33 / 6 / 0 | Rare roll | nyxium and armor recipes |
| Summon Virtue in Open Sky (`7B07000000002C00`) | Open the Profaned Ore Tier | `boss/virtue`, `terramity:angel_feather` | 34 / 6 / 0 | Rare roll | bosses/virtue and UnholyLanceProcProcedure |
| Forge Reverium (`7B07000000002D00`) | Summon Virtue in Open Sky | `terramity:reverium`, `terramity:reverium_paladin_helmet` | 33 / 6 / 0 | Rare roll | reverium and armor recipes |
| Break the Microcosm (`7B07000000002E00`) | Open the Profaned Ore Tier | `terramity:cracked_microcosm` | 31 / 6 / 0 | Rare roll | BlackHoleOnEntityTick and disabled rule fallback |
| Forge Exodium (`7B07000000002F00`) | Break the Microcosm | `terramity:exodium_superalloy`, `terramity:exodium_warlock_helmet` | 33 / 6 / 0 | Rare roll | exodium and armor recipes |
| Complete the Three End Alloys (`7B07000000003000`) | Forge Nyxium, Forge Reverium, Forge Exodium | `terramity:nyxium`, `terramity:reverium`, `terramity:exodium_superalloy` | 54 / 9 / 1 | §6Profanum Ingot ×4, Antiprism ×2, Epic roll | end alloy recipes and branch milestones |
| Craft the Ocarina of Power (`7B07000000003100`) | Open the Terramity Guidebook | `terramity:ocarina_of_power` | 19 / 3 / 0 | Common roll | ocarina and ocarina recipe |
| Play Your First Support Score (`7B07000000003200`) | Craft the Ocarina of Power | `music/support` | 23 / 4 / 0 | Rare roll | ocarina/tempo and finish-use procedure |
| Arrange a Longer Song (`7B07000000003300`) | Play Your First Support Score | `terramity:music_sheet_of_bolstering`, `terramity:music_sheet_of_everlasting` | 26 / 5 / 0 | Rare roll | ocarina modifiers and fourth slot |
| Collect the Gnome King’s Music (`7B07000000003400`) | Play Your First Support Score | `terramity:music_sheet_of_the_gnome_king` | 25 / 5 / 0 | Rare roll | ocarina/music_sheet_of_the_gnome_king |
| Handle the Curse Sheets (`7B07000000003500`) | Arrange a Longer Song | `terramity:music_sheet_of_destruction` | 29 / 5 / 0 | Rare roll | ocarina/life and destruction |
| Catch a Fairy (`7B07000000003600`) | Open the Terramity Guidebook | `fairy/captured` | 17 / 3 / 0 | minecraft:glass_bottle ×4, Common roll | valuables/fairy_bottles and fairy advancement |
| Recover with a Pink Fairy (`7B07000000003700`) | Catch a Fairy | `fairy/healed` | 20 / 3 / 0 | Common roll | PinkFairyBottleRightclickedProcedure |
| Find Other Fairy Colors (`7B07000000003800`) | Catch a Fairy | `terramity:blue_fairy_bottle`, `terramity:green_fairy_bottle` | 19 / 3 / 0 | Common roll | valuables/fairy_bottles |
| Link a Pair of Warp Pipes (`7B07000000003900`) | Catch a Fairy | `terramity:plumbers_wrench`, `travel/warp_pipe` | 23 / 4 / 0 | Rare roll | misc/warp_pipes and native teleport |
| Try the Warp Whistle (`7B07000000003A00`) | Link a Pair of Warp Pipes | `terramity:warp_whistle` | 23 / 4 / 0 | Rare roll | valuables/warp_whistle |
| Pull the Sword from Its Shrine (`7B07000000003B00`) | Recover with a Pink Fairy | `terramity:excalibur` | 31 / 6 / 0 | Rare roll | structures/sword shrine and native pull |
| Follow the Nether Beasts (`7B07000000003C00`) | Recover with a Pink Fairy | `boss/duskrok`, `boss/hellrok` | 28 / 5 / 0 | Rare roll | bestiary and native entity loot |
| Clean Up with Prism Solution (`7B07000000003D00`) | Recover with a Pink Fairy | `terramity:prism_solution_bucket` | 24 / 4 / 0 | Rare roll | misc and Prism Solution recipes |
| Visit the Chthonic Casino (`7B07000000003E00`) | Salvage Occult Fabric | `terramity:slot_machine` | 22 / 3 / 0 | Rare roll | misc/slot_machine |
| Collect a Spectral Soul (`7B07000000003F00`) | Follow the Nether Beasts | `terramity:spectral_soul` | 28 / 5 / 0 | Rare roll | valuables/souls and spectral_soul recipe |
| Study the World Scores (`7B07000000004000`) | Arrange a Longer Song | `terramity:music_sheet_of_time` | 22 / 4 / 0 | Rare roll | ocarina/music_sheet_of_time |
| Combine Two Luck Effects (`7B07000000004100`) | Trade Under the Hills | `terramity:lucky_dice` | 20 / 4 / 0 | Rare roll | overview/accessories and lucky_dice |

The Journal awards 1577 Adventuring XP, 275 Knowledge, and 2 Power across the chapter.

## Earlier chapter verification

AuramCore 1.0.199 passed 144 tests. The isolated Forge 47.4.10 server
used Terramity 0.9.8, the installed Terramity configuration, and Auram's
Fairy advancement override. A fresh player with a different tagged
Patchouli book stayed undiscovered. The exact held guide and a returning
necklace crafter enrolled independently. The dedicated server also
started with Terramity absent.

The native tests covered correct and incorrect ore tools, real Curio
dash cooldowns, a completed Ocarina arrangement, consuming and catching
a Fairy, committed Perish block changes, the Diamond barter, paired
pipe travel, and damage dealt to a hostile mob. The Trial Guardian
refused the projectile. Both Sniffers had to complete their native
phase-one transitions before defeat credit. The test used constructed
encounter fixtures and real damage, including the special
Merlin and Circe defeat paths. Another player received no proof for
those actions. It exercised all six adaptations at ranks I–III and
again disabled. A restart kept the personal receipts and rank III.

The server completed all 65 quest nodes with the verified receipts and
fixture-supplied gear for the equipment tasks. All 132 Adapt rewards
collected automatically. The player could separately claim the fixed
supplies and 62 one-stack draws, including Common, Rare and Epic.
The client test opened the actual morphed Akashic Tome guide, kept
unavailable branches hidden, reviewed the layout in read-only mode,
and loaded all 24 tips alongside its stock pool. The client ran in the
background with sound and narrator disabled.

- [Dedicated server log](/private/tmp/auram-adventuring-qa/dedicated-release-native199d.log)
- [Saved progression after restart](/private/tmp/auram-adventuring-qa/dedicated-reload199d.log)
- [AuramCore 1.0.199](https://github.com/AuramMods/AuramCore/releases/tag/1.0.199)
