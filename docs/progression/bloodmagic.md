# Blood Magic progression in Auram

Auram ships Blood Magic 3.3.5-47 on Forge 1.20.1, with its English
**Sanguine Scientiem** in the JAR's Patchouli guide. This chapter uses the
installed recipes, loot, guide diagrams, and completion behavior. The
[matching upstream source archive](https://www.curseforge.com/minecraft/mc-mods/blood-magic/files/7305279)
provides the hook names used by AuramCore. The [installed release](https://www.curseforge.com/minecraft/mc-mods/blood-magic/files/7253333)
is the compatibility target. The pack permits survival dungeon rituals
and excludes target dummies from the Well of Suffering. Living Armour
starts with 100 points and evolves to 300. The Book of Holding offers
the Tome of Peritia in its Blood Magic slot. It stores experience.
Use the Sanguine Scientiem for the Blood Magic field guide.

The Journal chapter is [Blood Magic](../../minecraft/config/ftbquests/quests/chapters/blood_magic.snbt).
The Adapt line is **Demonic** (`auram:demonic`) with the Weak Blood Orb
icon and a muted crimson accent (`#A83D50`).

## Playable progression

```mermaid
flowchart TD
  Start[Blood Altar, Blood Orb or held Blood Magic book] --> Offering[First Life Essence offering]
  Offering --> Slate[Blank Slate] --> Second[Tier II and reinforced runes] --> Third[Tier III and Imbued Slates]
  Offering --> Weak[Weak Orb and Soul Network] --> Table[Alchemy Table]
  Offering --> Snare[Snare and harvest Demon Will] --> Forge[Hellfire Forge]
  Forge --> Sword[Sentient weapons and tools]
  Forge --> Gems[Petty to Lesser Gem]
  Third --> Common[Common and Greater Gems]
  Gems --> Common
  Common --> Will[Crucible, Crystallizer, five Will types]
  Common --> Router[Routing nodes and filters]
  Table --> Arrays[Arrays and sigils]
  Table --> Flask[Flasks and Anointments]
  Arrays --> Gear[Living Armour and training]
  Common --> Gear
  Third --> Magician[Magician’s Orb]
  Magician --> Ritual[Ritual Stones, Diviner and activation]
  Ritual --> Support[Well, terrain and utility rituals]
  Ritual --> Evolution[Living Evolution and Upgrade Tomes]
  Gear --> Evolution
  Will --> Geode[Geode's Bounty]
  Ritual --> Geode
  Ritual --> Edge[Hidden Realm and Antechamber]
  Edge --> Tau[Tau Fruit and Saturated Tau]
  Table --> ARC[Reaction Chamber and ore processing]
  Forge --> ARC
  Tau --> Shard[Weak Blood Shards]
  ARC --> Shard
  Shard --> Fourth[Tier IV Bloodstone capstones]
  Fourth --> Master[Master Orb]
  Shard --> Master
  Master --> Meteor[Meteor and high-cost rituals]
  Edge --> Endless[Endless Realm]
  Endless --> Keys[Iron Key and Foreman's Key]
  Keys --> Mines[Demonite ore in the Mines]
  Mines --> Hellforged[Hellforged metal]
  Hellforged --> Final[Tier V altar and Archmage's Orb]
  Fourth --> Final
  Hellforged --> Tools[Advanced reagents, resonators and charges]
  ARC --> Tools
```

- **Altar spine.** The altar stores LP for transfiguration. The player's
  Soul Network stores LP for bound equipment and rituals. The tier builds
  progress through eight runes, pillars, Large Bloodstone Brick caps, and
  Hellforged caps. JEI and the Sanguine Scientiem show their exact layouts.
- **Will workshop.** Will is independent of LP. A Soul Snare supplies the
  first fragment. The Hellfire Forge consumes Will, the sword makes it
  easier to replenish, and Tartaric Gems raise storage. Crystallization,
  aspected Will, and the Geode ritual use the chunk aura. Routing nodes,
  filters and charge tools are parallel projects.
- **Alchemy and armour.** The table draws from a bound orb's network.
  Ashes start an array, which can make sigils, Living Armour, or a
  functional effect. Flasks and Anointments use the same table. Living
  Armour trains with use and can be evolved or reset through rituals.
  Reaction Chamber tools handle ore processing, reversion and Weak
  Blood Shards.
- **Rituals and delving.** Start affordable rituals before the larger
  reserves. The Hidden Realm gives early Tau and keys. The Endless Realm
  leads through Iron Key seals to the Foreman's Key and Demonite. The farm
  and Reaction Chamber suffice for the Master Orb. The Weak Blood Shard also makes Tier IV’s Large Bloodstone Bricks. The dungeon mines feed
  the later Archmage Orb and the Hellforged workshop.

## Entry and personal evidence

Obtaining or successfully interacting with a Blood Altar, carrying a Blood
Orb, or holding the Sanguine Scientiem or Tome of Peritia in either hand
records discovery. Selecting Blood Magic in the Book of Holding counts
when the Tome of Peritia appears in hand. The login and inventory fallback
also recognizes a returning player who previously used a bound Blood Orb.
Survival discovery enrolls that player in Demonic. Previously recorded
discoveries survive death and reconnect. The enrollment receipt respects deliberate skill
removal. FTB shares chapter task completion with the team, while every
player needs their own discovery and assignment before claiming Demonic
XP and Knowledge.

Tasks for accepted offerings, altar tier interaction, powered recipes,
rituals and dungeon rooms use personal completion evidence. Several
crafted items can also be verified from current inventory and higher
bound orbs can reconcile earlier orb milestones. Older anonymous
machine runs, ritual activations and consumed dungeon keys have no
personal history to migrate. Current evidence counts with the Journal
closed.

## Demonic XP from gameplay

| Action | Base XP | Evidence and limits |
| --- | --- | --- |
| Blood Magic crafting-grid recipe | 4 plus occupied slots | Real crafter with at least two ingredients. Routine dungeon decor is excluded. 120 XP per five-minute window. |
| Own offering which adds LP | 5 plus 1 per 400 LP accepted, capped at 15 | Actual tank increase after a normal knife or incense offering. 70 XP per window. |
| Complete an altar craft | 10 plus 4 per altar tier | Manual ingredient supplier, recorded on the station and invalidated on replacement. Anonymous input has no credit. 260 XP per window. |
| Inspect each higher tier | 8 times tier | Once per tier II through V after successfully using the altar. |
| Capture raw Demon Will | 16 | First picked-up fragment. Charged gems can satisfy Journal evidence. |
| Collect Hellfire output | 17 | Player withdrawing an actual result from the native output slot. 240 XP per window. |
| Collect Reaction Chamber output | 14 | Player collecting a real output from the chamber. 240 XP per five-minute window. |
| Alchemy Table recipe or flask | 13 or 23 | The online bound orb owner, once inputs are consumed and a result is produced. Each has a separate 240-XP window. |
| Complete an Alchemy Array | 16 | Player who personally supplied the second ingredient. 220 XP per window. |
| Start a ritual | 24 plus up to 36 based on its activation cost | Successful activator. First time per ritual kind. |
| First Demon Realm arrival | 45 | The arriving player, once. |
| Open a Demon Realm room | 22 or 40 | Actual key spend with a new room. Foreman's Key pays 40. 220 XP per window. |
| Defeat a hostile mob | 9 with a Sentient Sword and 11 in the Demon Realm | Personally attributed kill. Separate caps of 130 and 150 XP per window. |
| Mine Demonite | 14 | Miner with a suitable tool in the Demon Realm. 140 XP per window. |
| Train Living Armour | 30 | First positive native armour training event. |

The amounts are before Adapt's normal XP modifiers. Each budget is personal
and applies per fixed five-minute window. The Journal remains the source
of Knowledge and its smaller one-time XP bonus.

## Ranked adaptations

Earn the unlock yourself. Ranks I, II and III cost 3, 3 and 4 Knowledge
before modifiers. One power uses one Power slot, even at rank III.
Each rank keeps the earlier effects. Use Alt+Adapt to choose an action
and Ctrl+Adapt to mute prompts. Sneak+Adapt can change the action.

Returning players can open Skills, select a power marked **Review** and
choose **Keep rank** or **Full refund**. The effect waits for your choice.
The refund uses the recorded payment, not the price of a new purchase.

| Power and saved ID | Personal unlock | Control | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| Blood Debt `auram:demonic/crimson_yield` | Feed the altar with your knife. | Keep 25,000 LP in your Soul Network. Rescues share a 30-second cooldown. | Survive a lethal hit with 1 heart for 25,000 LP. | Press Adapt with your bound orb to keep sigils from spending your last 25,000 LP. | Aim the orb at an ally within 12 blocks who crouches and faces you. Choose Protect to rescue them instead of yourself. Leaving the 32-block range ends the link. |
| Blood Type `auram:demonic/swift_brewing` | Brew a flask with your bound orb. | Press Adapt with your orb and a filled flask in your offhand. Carry both. All doses share a 10-second cooldown. | Link the flask and drink through the link. | Drink automatically when you take damage or catch fire. | Aim at an ally within 12 blocks who crouches and faces you. Bind them to the orb, then send them a dose. |
| Reflex Array `auram:demonic/sigil_frugality` | Complete an Alchemy Array. | Press Adapt with your bound Air (50 LP) or Fast Miner (100 LP) sigil. Keep it with you. | Fire the sigil when your shield breaks. | Bind a second sigil to a fall or dive. | Aim at the ground to arm a trigger for the next crouching ally who steps on it. |
| Will Hunt `auram:demonic/sentient_edge` | Kill with a Sentient Sword. | Aim your Sentient Sword and press Adapt. | Lure a monster within 24 blocks toward you for 15 seconds. | Aim at your altar to pull the prey toward it for 5 Will. | Carry a Dagger of Sacrifice to finish the prey at range once it reaches the altar. |
| Muscle Memory `auram:demonic/living_study` | Train Living Armour. | Sneak and press Adapt in Living Armour to store or restore training. Aim at an altar to swap. Switching away from the altar costs 1,000 LP. | Save your Living Armour training as a fighting stance. | Swap two trained stances at a Blood Altar. | Switch stances in a fight by spending LP. |
| Demon Seal `auram:demonic/realm_ward` | Kill a guard from a Demon Realm spawner. | Aim at a cleared doorway and press Adapt. The seal lasts 60 seconds. At III, choose Take one seal home before leaving the realm. | Seal a cleared Demon Realm doorway against reinforcements. | Trigger the seal to trap a pursuing pack between two doors. | Take one seal home to bar a gate against invading monsters. |

## Reward tables

Each roll is a single manual claim. The chapter offers 1,093 Demonic XP,
113 Knowledge and 1 permanent Ability Power across 59 quests. The Archmage
capstone grants the permanent Power, two Ethereal Slates, and an Epic roll.

| Table and ID | Earliest and only awarding quest | Weighted outcomes | Balance |
| --- | --- | --- | --- |
| [Common](../../minecraft/config/ftbquests/quests/reward_tables/bloodmagic_common.snbt) (`7A7A00000000F001`) | Stone into Slate | 3 Blank Slates at 5, 4 Soul Snares at 4, 1 Sacrificial Knife at 1 | Tier I supplies or a spare tool after a functioning altar. |
| [Rare](../../minecraft/config/ftbquests/quests/reward_tables/bloodmagic_rare.snbt) (`7A7A00000000F002`) | Raise Four Pillars | 3 Reinforced Slates at 5, 4 Blank Runes at 3, 8 Blank Slates at 4 | Useful in a Tier III workshop, with access to all recipes already available. |
| [Epic](../../minecraft/config/ftbquests/quests/reward_tables/bloodmagic_epic.snbt) (`7A7A00000000F003`) | The Archmage’s Ledger | 6 Ethereal Slates at 3, 12 Hellforged Ingots at 5, 12 Demonic Slates at 2 | Restocks materials already accessible after the Tier V and Demonite milestones. |

## Journal milestones and payouts

Guide paths below are relative to the installed English Sanguine Scientiem.
Task keys with `item/` accept personal crafting evidence or current inventory.
A plain `item:` key is an FTB possession task.

| Quest | Journal prerequisites | Evidence | XP / Knowledge / Power | Other rewards | Sanguine Scientiem entry |
| --- | --- | --- | --- | --- | --- |
| The Red Ledger (`7A7A000000000100`) |  | `discovery` | 0 / 0 / 0 | — | `utility/getting_started` |
| A First Offering (`7A7A000000000200`) | The Red Ledger | `offering` | 10 / 2 / 0 | minecraft:bread ×4 | `altar/blood_altar` |
| Stone into Slate (`7A7A000000000300`) | A First Offering | `item/blankslate` | 12 / 1 / 0 | Common roll | `altar/slates` |
| A Vessel for LP (`7A7A000000000400`) | A First Offering | `item/weakbloodorb` | 14 / 2 / 0 | Soul Snare ×2 | `altar/soul_network` |
| Your Own Soul Network (`7A7A000000000500`) | A Vessel for LP | `bound_orb` | 8 / 1 / 0 | — | `altar/soul_network` |
| Eight Runes around the Altar (`7A7A000000000600`) | Stone into Slate | `altar_tier/2` | 16 / 2 / 0 | — | `altar/blood_altar` |
| Reinforce the Slate (`7A7A000000000700`) | Eight Runes around the Altar | `item/reinforcedslate` | 12 / 1 / 0 | Blank Slate ×3 | `altar/slates` |
| Apprentice’s Reserve (`7A7A000000000800`) | Eight Runes around the Altar | `item/apprenticebloodorb` | 14 / 2 / 0 | minecraft:redstone ×6 | `altar/soul_network` |
| A Sustainable Altar (`7A7A000000000900`) | Eight Runes around the Altar | `item:incensealtar`, `item/daggerofsacrifice` | 12 / 1 / 0 | — | `utility/incense_altar` |
| Tune Flow and Capacity (`7A7A000000000A00`) | Reinforce the Slate | `item/speedrune`, `item/altarcapacityrune` | 12 / 1 / 0 | Blank Rune ×3 | `altar/redstone_automation` |
| Raise Four Pillars (`7A7A000000000B00`) | Eight Runes around the Altar | `altar_tier/3` | 22 / 2 / 0 | Rare roll | `altar/blood_altar` |
| Imbued in Red (`7A7A000000000C00`) | Raise Four Pillars | `item/infusedslate` | 14 / 2 / 0 | Reinforced Slate ×2 | `altar/slates` |
| The Magician’s Network (`7A7A000000000D00`) | Raise Four Pillars | `item/magicianbloodorb` | 17 / 2 / 0 | — | `altar/soul_network` |
| The Fourth Circle (`7A7A000000000E00`) | Recover a Weak Blood Shard | `altar_tier/4` | 24 / 2 / 0 | — | `altar/blood_altar` |
| Slate of the Fourth Circle (`7A7A000000000F00`) | The Fourth Circle | `item/demonslate` | 15 / 1 / 0 | Imbued Slate ×2 | `altar/slates` |
| The Master’s Blood Orb (`7A7A000000001000`) | The Fourth Circle | `item/masterbloodorb` | 26 / 3 / 0 | — | `altar/soul_network` |
| Hellforged Capstones (`7A7A000000001100`) | The Fourth Circle, Refine Hellforged Metal | `altar_tier/5` | 33 / 3 / 0 | — | `altar/blood_altar` |
| The Ethereal Slate (`7A7A000000001200`) | Hellforged Capstones, Slate of the Fourth Circle | `item/etherealslate` | 22 / 2 / 0 | — | `altar/slates` |
| The Archmage’s Ledger (`7A7A000000001300`) | Hellforged Capstones, The Master’s Blood Orb | `item/archmagebloodorb` | 44 / 4 / 1 | Ethereal Slate ×2, Epic roll | `altar/soul_network` |
| Snare the Will (`7A7A000000001400`) | A First Offering | `will` | 15 / 2 / 0 | Soul Snare ×4 | `demon_will/will_manipulation/soul_snare` |
| Fire of the Hellforge (`7A7A000000001500`) | Snare the Will | `hellfire` | 18 / 2 / 0 | — | `demon_will/will_manipulation/soul_forge` |
| A Blade with a Will (`7A7A000000001600`) | Fire of the Hellforge | `sentient_kill` | 16 / 2 / 0 | — | `demon_will/demonic_items/sentient_sword` |
| Room for More Will (`7A7A000000001700`) | Fire of the Hellforge | `item/soulgemlesser` | 12 / 1 / 0 | minecraft:lapis_lazuli ×4 | `demon_will/will_manipulation/soul_gem` |
| A Deeper Tartaric Gem (`7A7A000000001800`) | Room for More Will | `item/soulgemcommon` | 19 / 2 / 0 | — | `demon_will/will_manipulation/soul_gem` |
| Will in Your Tools (`7A7A000000001900`) | A Blade with a Will, Room for More Will | `item/soulpickaxe` | 12 / 1 / 0 | — | `demon_will/demonic_items/sentient_tools` |
| Put Will into the Air (`7A7A000000001A00`) | A Deeper Tartaric Gem | `item:demoncrucible`, `item:demonwillgauge` | 16 / 2 / 0 | — | `demon_will/will_manipulation/aura` |
| Grow a Will Crystal (`7A7A000000001B00`) | Put Will into the Air | `item:defaultcrystal` | 16 / 2 / 0 | Demon Will Crystal ×1 | `demon_will/will_manipulation/crystallized_will` |
| Give Will an Aspect (`7A7A000000001C00`) | Grow a Will Crystal | `item:corrosivecrystal` | 20 / 2 / 0 | — | `demon_will/will_manipulation/aspected_will` |
| Greater Reserves (`7A7A000000001D00`) | A Deeper Tartaric Gem | `item/soulgemgreater` | 19 / 2 / 0 | — | `demon_will/will_manipulation/soul_gem` |
| Route by Intent (`7A7A000000001E00`) | Greater Reserves | `item:masterroutingnode`, `item:noderouter` | 16 / 2 / 0 | — | `demon_will/item_routing/routing_nodes` |
| A Sorted Ritual Workshop (`7A7A000000001F00`) | Route by Intent | `item:itemrouterfiltercomposite`, `item:mastercorespeed` | 18 / 2 / 0 | — | `demon_will/item_routing/composite_item_filter` |
| An Alchemist’s Workbench (`7A7A000000002000`) | A Vessel for LP | `alchemy` | 15 / 2 / 0 | Arcane Ashes ×1 | `alchemy_table/alchemy_table` |
| Draw a Working Array (`7A7A000000002100`) | An Alchemist’s Workbench | `array` | 15 / 2 / 0 | Arcane Ashes ×2 | `alchemy_array/functional_arrays/crafting_array` |
| The Sigil Toolbelt (`7A7A000000002200`) | Draw a Working Array | `item:divinationsigil`, `item:sigilofholding` | 16 / 2 / 0 | — | `alchemy_array/sigil/holding` |
| Brew a Refillable Flask (`7A7A000000002300`) | An Alchemist’s Workbench | `flask` | 18 / 2 / 0 | minecraft:glass_bottle ×4 | `alchemy_table/potions` |
| Dress the Blade (`7A7A000000002400`) | An Alchemist’s Workbench, Apprentice’s Reserve | `item/melee_anointment` | 14 / 1 / 0 | — | `alchemy_table/anointments` |
| Suit of Living Armour (`7A7A000000002500`) | Draw a Working Array | `item:livinghelmet`, `item:livingplate`, `item:livingleggings`, `item:livingboots` | 19 / 2 / 0 | Arcane Ashes ×2 | `alchemy_array/living_equipment/living_basics` |
| Teach the Armour (`7A7A000000002600`) | Suit of Living Armour | `living_trained` | 16 / 2 / 0 | — | `alchemy_array/living_equipment/training_bracelet` |
| Living Evolution (`7A7A000000002700`) | Teach the Armour, Inscribe at Dusk | `ritual/ritualArmourEvolve` | 27 / 3 / 0 | — | `rituals/ritual_list/ritual_armour_evolve` |
| Tomes, Limits, and Downgrades (`7A7A000000002800`) | Living Evolution | `item:upgradetome` | 14 / 1 / 0 | — | `alchemy_array/living_equipment/living_tomes` |
| A Master in the Centre (`7A7A000000002900`) | The Magician’s Network | `item:masterritualstone`, `item:ritualdiviner`, `item:activationcrystalweak` | 17 / 2 / 0 | Ritual Stone ×4 | `rituals/ritual_basics` |
| Let the Pattern Work (`7A7A000000002A00`) | A Master in the Centre | `ritual` | 19 / 2 / 0 | — | `rituals/ritual_list/ritual_crushing` |
| Inscribe at Dusk (`7A7A000000002B00`) | A Master in the Centre | `item:ritualdivinerdusk` | 18 / 2 / 0 | — | `rituals/ritual_diviner` |
| Feed the Well of Suffering (`7A7A000000002C00`) | Let the Pattern Work, Inscribe at Dusk | `ritual/ritualWellOfSuffering` | 25 / 2 / 0 | Ritual Stone ×8 | `rituals/ritual_list/ritual_well_of_suffering` |
| Five Kinds of Will (`7A7A000000002D00`) | Give Will an Aspect | `ritual/ritualGeode` | 30 / 3 / 0 | — | `rituals/ritual_list/ritual_geode` |
| Call a Meteor (`7A7A000000002E00`) | Let the Pattern Work, The Master’s Blood Orb | `ritual/ritualMeteor` | 28 / 2 / 0 | — | `rituals/ritual_list/ritual_meteor` |
| Edge of the Hidden Realm (`7A7A000000002F00`) | A Master in the Centre | `ritual/ritualSimpleDungeon` | 24 / 2 / 0 | — | `rituals/ritual_list/ritual_simple_dungeon` |
| Through the Inversion Pillar (`7A7A000000003000`) | Edge of the Hidden Realm | `realm` | 18 / 2 / 0 | — | `dungeons/lobby` |
| A Crop That Drinks (`7A7A000000003100`) | Through the Inversion Pillar | `item:weak_tau`, `item:strong_tau` | 14 / 2 / 0 | Tau Fruit ×2 | `dungeons/tau_fruit` |
| Set Up the Reaction Chamber (`7A7A000000003200`) | An Alchemist’s Workbench | `item:alchemicalreactionchamber`, `item:sanguinereverter`, `reaction_chamber` | 16 / 2 / 0 | — | `utility/alchemical_reaction_chamber` |
| The Ore Processing Loop (`7A7A000000003300`) | Set Up the Reaction Chamber | `item:basiccuttingfluid`, `item:ironsand` | 15 / 1 / 0 | Basic Cutting Fluid ×1 | `utility/ore_processing` |
| Recover a Weak Blood Shard (`7A7A000000003400`) | A Crop That Drinks, Set Up the Reaction Chamber | `item:weakbloodshard` | 25 / 3 / 0 | Arcane Ashes ×2 | `utility/alchemical_reaction_chamber` |
| Pathway to the Endless Realm (`7A7A000000003500`) | Through the Inversion Pillar | `ritual/ritualStandardDungeon` | 30 / 3 / 0 | — | `rituals/ritual_list/ritual_standard_dungeon` |
| Beyond the First Seal (`7A7A000000003600`) | Pathway to the Endless Realm | `key/simplekey`, `realm_combat` | 19 / 2 / 0 | Iron Key ×2 | `dungeons/keys` |
| Find the Foreman (`7A7A000000003700`) | Beyond the First Seal | `key/mineentrancekey` | 27 / 3 / 0 | Iron Key ×3 | `dungeons/endless_realm` |
| Delve for Demonite (`7A7A000000003800`) | Find the Foreman | `demonite_mined` | 25 / 2 / 0 | — | `dungeons/demonite` |
| Refine Hellforged Metal (`7A7A000000003900`) | Delve for Demonite | `item:ingot_hellforged` | 22 / 2 / 0 | Hellforged Ingot ×1 | `dungeons/demonite` |
| Finish the Hellforged Workshop (`7A7A000000003A00`) | Refine Hellforged Metal | `item:hellforged_resonator`, `item:advancedcuttingfluid` | 27 / 2 / 0 | Advanced Cutting Fluid ×1 | `utility/ore_processing` |
| Precision Charges (`7A7A000000003B00`) | Finish the Hellforged Workshop | `item:aug_shaped_charge` | 16 / 1 / 0 | — | `demon_will/demonic_items/explosive_charges` |

## In-game layout

The normal Journal initially hides the chapter. Adding a Blood Orb to a
fresh test character's inventory revealed the welcome while the Archmage
capstone stayed hidden. The overview shows all regions on a fixture with
progress staged to inspect them. Long dependencies that duplicated the native
recipe ladder were removed during layout review. The final alchemy lesson
shows the formatted steps, a Blood Magic task icon, and the Demonic XP and
Knowledge icon.

- [Fresh welcome](bloodmagic/welcome.jpg)
- [Whole chapter](bloodmagic/overview.jpg)
- [Alchemy and ritual workshop](bloodmagic/alchemy-wing.jpg)
- [Alchemy lesson at playing zoom](bloodmagic/alchemy-detail.jpg)

## Forge verification before the redesign

AuramCore 1.0.117 passed the production build and 106 unit tests. A dedicated
Forge fixture exercised native altar use, knife offerings, transfigurations,
Alchemy Table crafts and flasks, the Divination Array, Hellfire and Reaction
Chamber outputs, ritual activation, Demon Realm arrival and Demonite mining.
A deterministic room-placement fixture exercised native key consumption for
both ordinary and predesignated rooms and confirmed that a rejected key
awards zero XP.
The fixture placed the native Tier V structure and produced the Archmage's
Blood Orb by paying the full recipe. Each of the six adaptations was
checked at ranks I through III and with its effect inactive.

The fixture loaded all 59 quests and checked the hidden frontier, shared
party completion and independently claimed Demonic XP and Knowledge.
It claimed one roll from each of the three tables and checked that repeated
claims did not pay twice. A server restart preserved skill assignment,
the purchased rank and the reward receipt. The client layout was captured
with the launcher instance muted and its accessibility prompt disabled.
