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
receipts persist. Anonymous automation, failed exchanges and unfunded
uses do not generate player XP.

| Action | Attribution | Raw XP |
| --- | --- | --- |
| Discover Embers | Accepted Codex open, actual golem combat or existing Codex evidence | 20 once |
| Craft workshop equipment | Forge crafting result after discovery, once per listed workshop item | 9 each |
| Defeat an Ancient Golem | Player credited for the kill | 18 once plus 12 per credited kill up to 120 per window |
| Fund a Clockwork use | Stock tool’s charge path actually spent stored Ember | 14 once plus 3 per use up to 105 per window |
| Fund a Staff or Ray charge | The weapon use actually spent stored Ember | 14 once plus 4 per charge up to 80 per window |
| Deal Ember damage to a hostile | Native Embers damage source with player attribution | 7 per hit up to 105 per window |
| Slay a hostile with Tyrfing | Direct attack with Tyrfing | 9 per kill up to 120 per window |
| Collect a successful transmutation | Actual finished output removed from its Tablet by hand | 24 once plus 16 per collection up to 160 per window |
| Finish an Anvil recipe by hand | Player who lands the blow that completes the recipe | 20 once plus 14 per completion up to 140 per window |
| Temper gear in the Inferno Forge | Successful native item level increase credited to its player thrower | 30 once plus 19 per success up to 150 per window |
| Fit a slot-consuming augment | Finished native augment recipe on the Anvil | 36 once |

## Adaptations

All five perks have original 16×16 icons under `adapt-assets/auram` and
three ranks. Their Adapt cost configuration uses initial cost 1 and base
cost 2, with Adapt’s 0.45 rank cost factor. The actual purchase checks the corresponding personal milestone.
Paying the native Ember charge still requires enough stored Ember to pass
the stock charge gate before the discount applies.

| Adaptation path under `auram:pyrosmith/` | Personal unlock | Ranks 1 / 2 / 3 |
| --- | --- | --- |
| `golem_ward` | Defeat an Ancient Golem | 5% / 10% / 15% less damage from Ancient Golems |
| `clockwork_economy` | Fund a successful powered Clockwork use | 7% / 14% / 21% lower Ember spend for Clockwork tools |
| `cinder_economy` | Fund a Cinder Staff or Blazing Ray charge | 6% / 12% / 18% lower Ember spend for the two weapons’ charges |
| `tyrfing_edge` | Defeat a hostile with Tyrfing | 4% / 8% / 12% additional direct Tyrfing damage to hostiles |
| `ashen_insulation` | Retrieve a successful transmutation by hand | 5% / 10% / 15% less fire damage while wearing an Ashen Cloak |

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
