# Embers Rekindled progression in Auram

Auram ships **Embers Rekindled 1.20.1-1.4.7** on Forge. The Journal chapter is
**Embers Rekindled** and its Adapt skill is **Pyrosmith**
(`auram:pyrosmith`, gold-orange `#F6A332`, Ancient Codex icon).
The mechanics below follow the installed jar’s Ancient Codex, recipe data
and matching source at `c900e391`. [Installed release](https://www.curseforge.com/minecraft/mc-mods/embers-rekindled/files/7446478) · [Codex graph](https://github.com/RCXcrafter/EmbersRekindled/blob/c900e391c21d21ec35f17f17fba92b96a6fee37e/src/main/java/com/rekindled/embers/research/ResearchManager.java)

## Auram settings

The pack leaves staged Codex progression enabled and requires the Codex in
the hotbar for inventory-entry lookup. The Bore’s base interval is 200
ticks and its fuel cost is 3 per processing tick. Mechanical Core chains
reach three blocks, each Reservoir ring adds 40,000 mB, and each Injector
has a one-block reach. Mini Boiler rupture remains enabled. Curios enables
the portable Mantle Bulb and Ember cost jewellery. The installed Forge
build does not expose the commented-out Mystical Mechanics, Matter and
Core chapters of the Codex as playable progression.
[Embers common config](../../minecraft/config/embers-common.toml) · [Client config](../../minecraft/config/embers-client.toml)

## Progression graph

```mermaid
flowchart TD
    Entry["Read the Ancient Codex or exchange a hit with an Ancient Golem"]
    Entry --> Golem["Hunt an Ancient Golem"]
    Entry --> Ceramic["Caminite ceramics"]
    Entry --> Codex["Craft a Codex"]
    Ceramic --> Survey["Survey near bedrock"]
    Ceramic --> Access["Hammer, Lens and Mechanical Core"]
    Access --> Logistics["Pipe networks, filter routes and tank storage"]
    Survey --> Bore["Bore on bedrock"]
    Access --> Bore
    Bore --> Excavation["Gravel and snow excavation"]
    Bore --> Crystal["Harvest Ember Crystal"]
    Crystal --> Activator["Activate crystals"]
    Activator --> Link["Link Emitter to Receptor"]
    Link --> Buffer["Copper Cell, dials and relays"]
    Buffer --> Hearth["Hearth Coil and speed/heat upgrades"]
    Link --> Melt["Melter and output fluids"]
    Melt --> Separator["Recover additional ore products"]
    Melt --> Stamp["Stamp Base and dies"]
    Stamp --> Dawnstone["Centrifuge and Dawnstone casting"]
    Dawnstone --> Steam["Pressure Refinery, pump and Mini Boiler"]
    Dawnstone --> Distribute["Crystal Cell, Ejector and Beam Splitter"]
    Dawnstone --> Jar["Charged Mantle Jar"]
    Jar --> Clockwork["Funded tools and weapons"]
    Dawnstone --> Ash["Ash and Aspecti"]
    Ash --> Tablet["Tablet, pedestals and Beam Cannon"]
    Tablet --> Code["Waste, Slate and recipe notes"]
    Tablet --> Exchange["Retrieve a successful transmutation"]
    Exchange --> Equipment["Tyrfing, Ashen armor and Glimmer"]
    Exchange --> Supply["Adhesive, Materia and reusable supplies"]
    Exchange --> Cluster["Ember Crystal Cluster"]
    Cluster --> Chart["Field Chart and Curios Mantle Bulb"]
    Cluster --> Wildfire["Wildfire Core"]
    Wildfire --> Reactor["Combustion, catalysis and Ignem Reactor"]
    Wildfire --> Seeds["Metal seeds and Ember Injectors"]
    Steam --> Upgrades["Catalytic Plug and Wildfire Stirling"]
    Wildfire --> Upgrades
    Wildfire --> Anvil["Finish a manual Dawnstone Anvil operation"]
    Anvil --> Automation["Automatic Hammer and equipment retuning"]
    Anvil --> Temper["Recover levelled Inferno Forge equipment"]
    Temper --> Master["Apply a slot-consuming augment by hand"]
    Master --> Outfit["Combine augment slots with Inflictor sockets"]
    Equipment --> Outfit
```

The center of the Journal follows fuel, casting and transmutation. Early
support projects sit on the outside. Portable equipment and industrial
power branch to the left. Ashen equipment and the Forge sit to the right.
The Inferno Forge and successful augment are endgame milestones. The
Ignem Reactor is a parallel goal for an industrial workshop.

## Discovery and evidence

The Ancient Codex screen opens on the client in the installed Embers build.
When it opens, AuramCore sends a discovery message over its optional Forge
channel. The server verifies the sender and looks for the registered Codex
in their hotbar or offhand. This includes the Codex while selected in the
Book of Holding, as well as opening a Codex entry from a block or tooltip.
Possession on its own stays hidden. Switching to the Astral Tome continues
to unlock Astral Sorcery through its existing discovery hook.

A successful direct melee hit on an Ancient Golem also enrolls the attacker.
Positive damage from a golem enrolls the victim. Its native ember fireball
names the golem as the causing entity, so both its projectile and melee
strike qualify. The sleeping Journal entry completes on a normal task poll
and subsequent nodes appear as their dependencies complete.

The player’s Forge persisted data stores discovery and successful personal
milestones. A prior checked Codex page gives durable evidence for returning
players. Prior unchecked book openings and old combat hits are unavailable
as historical records. Adapt stores a separate enrollment receipt, so a
later administrative unassignment persists. An existing successfully
tempered item qualifies for the tempering possession milestone. Team
members can share task completion and visibility. Each player still needs
their own discovery to claim their individual skill XP and Knowledge.

Machine and material quests use non-consuming inventory evidence where
possession is the milestone. For the successful exchange and Wildfire
Core, remove the result directly from the Exchange Tablet. Piping it out
or sending it straight to a Bin skips hand collection. For the Anvil
milestones, land the successful finishing blow with a Tinker Hammer.
Successfully tempering gear records progress for its thrower. Carrying already tempered gear also satisfies the Journal task. The capstone
requires an augment that uses a slot, so attaching a Motive Core alone
cannot claim its reward.

## Gameplay XP

Raw XP is passed through Adapt’s normal gameplay XP handling. Repeat
budgets apply per player and activity over a five-minute window. First-time
receipts persist. Anonymous automation and unfunded uses earn no XP.
A failed Tablet test counts as an attempt, not a successful collection.

| Action | Attribution | Raw XP |
| --- | --- | --- |
| Discover Embers | Accepted Codex open, actual golem combat or existing Codex evidence | 20 once |
| Craft workshop equipment | Forge crafting result after discovery, once per listed workshop item | 9 each |
| Defeat an Ancient Golem | Player credited for the kill | 18 once plus 12 per credited kill up to 120 per window |
| Fund a Clockwork use | Stock tool’s charge path actually spent stored Ember | 14 once plus 3 per use up to 105 per window |
| Fund a Staff or Ray charge | The weapon use actually spent stored Ember | 14 once plus 4 per charge up to 80 per window |
| Deal Ember damage to a hostile | Native Embers damage source with player attribution | 7 per hit up to 105 per window |
| Slay a hostile with Tyrfing | Direct attack with Tyrfing | 9 once plus 9 per kill up to 120 per window |
| Finish a Tablet test | Load the center yourself and finish the recipe, even if it makes waste | 12 once plus 6 per failed test up to 100 per window |
| Collect a successful transmutation | Actual finished output removed from its Tablet by hand | 24 once plus 16 per collection up to 160 per window |
| Finish an Anvil recipe by hand | Player who lands the blow that completes the recipe | 20 once plus 14 per completion up to 140 per window |
| Temper gear in the Inferno Forge | Successful native item level increase credited to its player thrower | 30 once plus 19 per success up to 150 per window |
| Fit a slot-consuming augment | Finished native augment recipe on the Anvil | 36 once |

## Adaptations

Set **Adapt action** in Controls. The default is `;`. Tap it to use the
selected power. Hold Alt and tap to cycle powers, or Ctrl and tap to hide
or show hints. On Mac, use Option and Command respectively. Crouching
doesn't change the selection. Ordinary item use still works.

Earn each unlock yourself, even in a party. The Journal can stay closed.
Ranks cost 3, 3 and 4 Knowledge before modifiers. Each power uses one Power
slot across all three ranks. These powers replace the old bonuses and keep
their save keys under `auram:pyrosmith/`. Ember costs are before native discounts.

| Power and save key | Personal unlock | I | II adds | III adds |
| --- | --- | --- | --- | --- |
| Cinder Catch `golem_ward` | Defeat an Ancient Golem. | Hold a powered tool in your main hand. It catches one golem fireball for 5 Ember. Tap to release it. | Aim at a machine within 5 blocks to feed it 50 Ember. | Aim ahead to roll the shot along the ground for up to 12 blocks. It deals 8 damage and sets monsters on fire for 5 seconds. |
| Clockwork Claw `clockwork_economy` | Spend Ember using a Clockwork tool. | Aim the tool at a loose item within 12 blocks and tap to pull it for 5 Ember. Cooldown: 1 second. | Aim at a high ledge to climb it for 20 Ember. | Hold a lead in your other hand to winch a dropped block up behind you for 5 more Ember. |
| Ash Memory `cinder_economy` | Load the center of an Alchemy Tablet and finish a test. Waste counts. | Record ash counts and clues from subsequent tests. Hold a Codebreaking Slate and tap to read the latest notes. | Rule out combinations that contradict your clues. | With one solution left, aim at a loaded Tablet. Hold the Slate in your offhand and leave your main hand empty. Tap to fill empty pedestals from your inventory. |
| Armor Tax `tyrfing_edge` | Kill a hostile mob with a direct Tyrfing strike. | Strike an armored monster with Tyrfing to remove 2 armor for 5 seconds. | Hit the same side again within 5 seconds. Anyone can attack through its broken guard for 5 seconds. | Tap with Tyrfing within 5 seconds of loosening a plate to lunge. Block one shieldable monster hit in the next second. |
| Smoke Screen `ashen_insulation` | Collect a successful transmutation by hand. Waste and automated collection don't count. | Hold an Embers item or leave your main hand empty. Tap to spend 25 Ember on a stationary cloud 2.5 blocks in radius. It lasts 3 seconds. Cooldown: 8 seconds. | The radius grows to 3.5 blocks. Allies inside get cover and sparks show you movement in the cloud. | Leave the cloud holding a Cinder Staff to ignite it. Monsters caught inside take 4 damage and burn for 4 seconds. |

Smoke Screen breaks ordinary monsters' line of sight through the ash. It
doesn't stop incoming attacks, blind other players or hide you from a
Warden or boss. [Compressed Vent](pneumaticcraft.md#adaptations-and-server-evidence)
opens the same lane for both sides. Without shaders, look for the ash and
the pale sparks marking the jet. Cinder Catch, Ash Memory and Armor Tax
have no added cooldown.

[Journal chapter](../../minecraft/config/ftbquests/quests/chapters/embers_rekindled.snbt) · [Ten Embers tips](../../minecraft/kubejs/assets/auram/tips/embers/)

## Tiered reward tables

All three tables make one weighted roll on manual claim. The draw joins the
quest’s separate XP, Knowledge and any fixed supplies. The full chapter
offers 609 manual Pyrosmith XP, 94 Pyrosmith Knowledge and 1 permanent
Adapt Power. Power is awarded by **A Work Worth Keeping**, after applying
a slot-consuming augment to finish Inferno Forge progression.

| Tier and earliest claim | Each choice as item × count (weight) |
| --- | --- |
| Common · First Draw, after obtaining Ember Crystal | Caminite Brick ×8 (5), Caminite Plate ×5 (3), Ember Shard ×5 (4), Ember Crystal ×2 (2) |
| Rare · First Dawnstone, after obtaining Dawnstone | Dawnstone Ingot ×5 (5), Dawnstone Plate ×5 (4), Silver Ingot ×8 (3), Ember Crystal ×8 (3) |
| Epic · A Work Worth Keeping, after tempering and fitting an augment | Ember Crystal Cluster ×8 (5), Ancient Motive Core ×3 (3), Dawnstone Plate ×20 (4), Dawnstone Ingot ×20 (4) |

The Common table restocks ceramics and fresh fuel. Rare gives alloy and
inputs already within reach of a Dawnstone workshop. Epic finances more
gear, heat cores and high-output fuel after the player has used those
systems. Each table is also available for future Embers chapters at the
same milestones.

## Quest and reward ledger

| Quest | Journal prerequisites | Evidence | XP / Knowledge / Power | Other rewards | Ancient Codex entry |
| --- | --- | --- | --- | --- | --- |
| Under the Ash (`7A8A000000000100`) |  | `discovery` | 0 / 0 / 0 | — | `ancient_golem` |
| A Spark in the Ruins (`7A8A000000000200`) | Under the Ash | `golem` | 10 / 2 / 0 | minecraft:bread ×4 | `ancient_golem` |
| The Dwarven Field Manual (`7A8A000000000300`) | Under the Ash | `item:ancient_codex` | 6 / 1 / 0 | minecraft:paper ×4 | `ancient_golem` |
| Clay with a Backbone (`7A8A000000000400`) | Under the Ash | `item:caminite_brick`, `item:caminite_plate` | 7 / 1 / 0 | Caminite Blend ×6 | `caminite` |
| Measure the Deep (`7A8A000000000500`) | Clay with a Backbone | `item:atmospheric_gauge` | 9 / 1 / 0 | — | `gauge` |
| One Port, Many Jobs (`7A8A000000000600`) | Clay with a Backbone | `item:mechanical_core`, `item:tinker_hammer`, `item:tinker_lens` | 11 / 2 / 0 | Caminite Plate ×3 | `access` |
| The Workshop Has Veins (`7A8A000000000700`) | One Port, Many Jobs | `item:item_extractor`, `item:fluid_extractor`, `item:item_pipe`, `item:fluid_pipe` | 10 / 1 / 0 | Item Pipe ×6, Fluid Pipe ×6 | `valves` |
| A Bore into Bedrock (`7A8A000000000800`) | Measure the Deep, One Port, Many Jobs | `item:ember_bore` | 12 / 2 / 0 | minecraft:coal ×8 | `bore` |
| Extra Teeth (`7A8A000000000900`) | A Bore into Bedrock | `item:excavation_buckets` | 8 / 1 / 0 | minecraft:gravel ×8 | `excavation_buckets` |
| First Draw (`7A8A000000000A00`) | A Bore into Bedrock | `item:ember_crystal` | 11 / 2 / 0 | Common roll | `crystals` |
| Sorted Stock and Spare Tanks (`7A8A000000000B00`) | The Workshop Has Veins | `item:item_transfer`, `item:fluid_vessel`, `item:reservoir` | 11 / 2 / 0 | Caminite Plate ×4 | `reservoir` |
| Wake the Ember (`7A8A000000000C00`) | First Draw | `item:ember_activator` | 12 / 2 / 0 | minecraft:redstone ×6 | `activator` |
| Catch the Burst (`7A8A000000000D00`) | Wake the Ember | `item:ember_emitter`, `item:ember_receiver` | 13 / 2 / 0 | Copper Plate ×4 | `linking` |
| Bounce the Line (`7A8A000000000E00`) | Catch the Burst | `item:ember_relay`, `item:mirror_relay` | 10 / 1 / 0 | — | `relays` |
| A Copper Reserve (`7A8A000000000F00`) | Catch the Burst | `item:copper_cell`, `item:ember_dial` | 10 / 2 / 0 | Caminite Plate ×4 | `copper_cell` |
| A Hearth That Stays Hot (`7A8A000000001000`) | A Copper Reserve | `item:hearth_coil`, `item:heat_insulation` | 10 / 2 / 0 | minecraft:raw_iron ×6 | `hearth_coil` |
| Metal That Pours (`7A8A000000001100`) | Catch the Burst | `item:melter` | 14 / 2 / 0 | minecraft:raw_copper ×8 | `melter` |
| Read the Tailings (`7A8A000000001200`) | Metal That Pours | `item:geologic_separator` | 9 / 1 / 0 | — | `geo_separator` |
| Two Blocks and a Die (`7A8A000000001300`) | Metal That Pours | `item:stamper`, `item:stamp_base`, `item:plate_stamp` | 16 / 2 / 0 | Plate Stamp ×1 | `stamper` |
| Gold Meets Copper (`7A8A000000001400`) | Two Blocks and a Die | `item:mixer_centrifuge` | 12 / 2 / 0 | minecraft:gold_ingot ×4, minecraft:copper_ingot ×4 | `mixer` |
| First Dawnstone (`7A8A000000001500`) | Gold Meets Copper | `item:dawnstone_ingot` | 14 / 3 / 0 | Rare roll | `dawnstone` |
| Pressure Pays (`7A8A000000001600`) | First Dawnstone | `item:pressure_refinery` | 12 / 2 / 0 | minecraft:copper_ingot ×6 | `pressure_refinery` |
| Capture the Waste Heat (`7A8A000000001700`) | Pressure Pays | `item:mini_boiler`, `item:mechanical_pump` | 11 / 2 / 0 | Fluid Pipe ×8 | `mini_boiler` |
| Split and Store (`7A8A000000001800`) | First Dawnstone | `item:crystal_cell`, `item:ember_ejector`, `item:beam_splitter` | 12 / 2 / 0 | — | `splitter` |
| Ember in Your Pocket (`7A8A000000001900`) | First Dawnstone | `item:copper_charger`, `item:ember_jar` | 12 / 2 / 0 | Ember Crystal ×3 | `jars` |
| A Tool with a Pulse (`7A8A000000001A00`) | Ember in Your Pocket | `clockwork` | 14 / 2 / 0 | Ember Shard ×5 | `clockwork_tools` |
| Cinder and Ray (`7A8A000000001B00`) | Ember in Your Pocket | `weapon` | 13 / 2 / 0 | Ember Shard ×5 | `cinder_staff` |
| Keep the Ash (`7A8A000000001C00`) | First Dawnstone | `item:cinder_plinth`, `item:ash` | 10 / 1 / 0 | minecraft:charcoal ×6 | `cinder_plinth` |
| Metal with an Alignment (`7A8A000000001D00`) | First Dawnstone | `item:copper_aspectus`, `item:iron_aspectus` | 11 / 2 / 0 | Ember Shard ×4 | `aspecti` |
| The Exchange Table (`7A8A000000001E00`) | Keep the Ash, Metal with an Alignment | `item:alchemy_tablet`, `item:alchemy_pedestal`, `item:beam_cannon` | 16 / 3 / 0 | Caminite Plate ×4 | `alchemy` |
| Read the Scars in the Ash (`7A8A000000001F00`) | The Exchange Table | `item:codebreaking_slate` | 12 / 2 / 0 | Ash ×6 | `slate_alchemy_recap` |
| The First True Exchange (`7A8A000000002000`) | The Exchange Table | `alchemy` | 18 / 3 / 0 | Ash ×8 | `waste` |
| Write Down the Answer (`7A8A000000002100`) | Read the Scars in the Ash | `item:mnemonic_inscriber`, `item:alchemical_note` | 10 / 2 / 0 | minecraft:paper ×8 | `mnemonic_inscriber` |
| An Alchemist’s Supply Shelf (`7A8A000000002200`) | The First True Exchange | `item:adhesive`, `item:isolated_materia` | 11 / 2 / 0 | Ash ×4 | `materia` |
| Light for the Deep (`7A8A000000002300`) | An Alchemist’s Supply Shelf | `item:glimmer_crystal` | 9 / 1 / 0 | minecraft:quartz ×4 | `glimmer` |
| Thread through Ash (`7A8A000000002400`) | The First True Exchange | `item:ashen_cloak` | 13 / 2 / 0 | minecraft:string ×6 | `ashen_cloak` |
| A Blade for Armoured Foes (`7A8A000000002500`) | The First True Exchange | `tyrfing` | 13 / 2 / 0 | Lead Ingot ×4 | `tyrfing` |
| A Smaller Ember Reserve (`7A8A000000002600`) | From Shards to Clusters | `item:ember_bulb` | 10 / 1 / 0 | — | `mantle_bulb` |
| From Shards to Clusters (`7A8A000000002700`) | The First True Exchange | `item:ember_crystal_cluster` | 15 / 2 / 0 | Ember Shard ×8 | `cluster` |
| Read the Ember Field (`7A8A000000002800`) | From Shards to Clusters | `item:field_chart` | 10 / 1 / 0 | — | `field_chart` |
| Tame the Cluster (`7A8A000000002900`) | From Shards to Clusters | `wildfire` | 20 / 3 / 0 | Ash ×8 | `wildfire` |
| Twin Chambers (`7A8A000000002A00`) | Tame the Cluster | `item:combustion_chamber`, `item:catalysis_chamber` | 13 / 2 / 0 | Ember Grit ×8 | `catalyzer` |
| Fire on an Industrial Scale (`7A8A000000002B00`) | Twin Chambers | `item:ignem_reactor` | 18 / 3 / 0 | Ember Crystal Cluster ×2 | `reactor` |
| Water a Seed with Ember (`7A8A000000002C00`) | Tame the Cluster | `item:ember_injector` | 13 / 2 / 0 | Dawnstone Plate ×4 | `injector` |
| Steam Does the Work (`7A8A000000002D00`) | Tame the Cluster, Capture the Waste Heat | `item:catalytic_plug`, `item:wildfire_stirling` | 14 / 2 / 0 | Fluid Pipe ×8 | `stirling` |
| A Hammer Blow in Dawnstone (`7A8A000000002E00`) | Tame the Cluster | `anvil` | 14 / 2 / 0 | Dawnstone Ingot ×4 | `dawnstone_anvil` |
| Teach the Metal Heat (`7A8A000000002F00`) | A Hammer Blow in Dawnstone | `tempered` | 20 / 3 / 0 | Ember Crystal Cluster ×2 | `inferno_forge` |
| A Work Worth Keeping (`7A8A000000003000`) | Teach the Metal Heat | `augment` | 27 / 4 / 1 | Dawnstone Plate ×12, Epic roll | `augments` |
| Break Down and Build Again (`7A8A000000003100`) | A Hammer Blow in Dawnstone | `item:automatic_hammer` | 11 / 1 / 0 | Dawnstone Ingot ×3 | `dismantling` |
| Two Ways to Wear the Forge (`7A8A000000003200`) | Thread through Ash, A Work Worth Keeping | `item:inflictor_gem`, `item:ashen_goggles` | 12 / 2 / 0 | Ashen Fabric ×3 | `inflictor` |

## Playtest evidence

The redesign test used a disposable Forge 47.4.10 server with two connected
test players. It checked all three purchases and refunds for each power.
An actual failed Adhesive recipe recorded the wrong Aspectus. With one
solution left, missing ingredients left both pedestals empty. Supplying them
produced six Adhesive. A caught shot added 50 Ember to a Copper Cell.
Clockwork pulls, climbs and cargo moves spent 5, 20 and 25 Ember. Tyrfing
strikes took a monster from 10 armor to 8, then zero. The shield stopped one hit.

The joined test checked zombie sight, ally cover, a vent through the cloud,
the return of cover, expiry at 60 ticks and ignition on exit. Warden, boss
and player sight stayed intact. The fixtures staged equipment and positions.

A hidden Forge client replayed the cloud and jet in front of a lit target.
With AuramBliss on and off, the jet revealed the center and left ash on
both sides. The client loaded all 10 Embers tips. FTB Library parsed all
50 quests. With simulated keys, crouch plus Adapt action sent Smoke Screen
to the server. Alt selected Compressed Vent without firing. Ctrl hid its hint.

### Earlier chapter tests, before the redesign

The background Forge client ran with game sound muted, the narrator prompt
disabled, and its GLFW window kept out of focus. A new survival player
held an Ancient Codex without revealing Embers. Using the book opened the
native Codex, enrolled the player and revealed the welcome and its
immediate branches. The fixture then staged the completed chapter to
review the wide layout, the closest branches at playing zoom, and the
formatted Exchange Tablet dialog with the native task icon and Pyrosmith
reward icon. [Welcome](embers/welcome.jpg) · [Chapter overview](embers/overview.jpg) · [Alchemy branches](embers/alchemy.jpg) · [Quest detail](embers/detail.jpg)

The dedicated fixture used real ServerPlayers and exercised native melee,
golem projectile damage, funded and unfunded equipment use, a failed
Tablet exchange and a successful one, Inferno Forge tempering and the
manual Dawnstone Anvil finish. It checked every adaptation at each paid
rank and after deactivation. Machine inputs and elapsed work were staged
for the fixture. Visible progression and rewards were also checked
through FTB Quests, including each of the three random claims, separate
team-member claims and duplicate prevention. A repeat-use test exhausted
Clockwork’s window budget. A server restart preserved assignment, a
purchased rank and a paid reward without replaying the discovery XP. An
explicitly unassigned player stayed unassigned after reconnect. The fixture staged quest
progress to check the whole reward ledger and late layout.

The minimal integrated client recorded a pre-existing Forge config
exception during world teardown, after taking screenshots and saving the
world. The same teardown exception occurred in the preceding Blood
Magic fixture.
