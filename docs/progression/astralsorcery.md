# Astral Sorcery progression in Auram

Astral Sorcery is the Journal chapter for the Forge 1.20.1 port
`astralsorcery 2.0.11+forge.1.20.1`. This chapter uses FTB Quests 2001.4.17.
Auram calls the practice **Astrosorcery**. The **Astrosorcerer** Adapt line
is `auram:astrosorcerer`, with an Astral Tome icon and a dark blue
`#344C92` theme. The Journal describes that native mod in its own terms.
[Installed Forge release](https://github.com/AuramMods/AstralSorcery/releases/tag/v2.0.11%2Bforge.1.20.1)

All stages use the Forge port's Tome and recipes. The Tome lives in
Auram's Book of Holding, and Auram disables the native free copy on join.
The startup configuration adds Constellation Paper and artifact shard
sources to listed dungeon, ruin, treasure and ship loot tables. The
installed ObserverLib supplies the multiblock observer and Curios supplies
the supported amulet slot.
[Book of Holding](../../minecraft/scripts/tome.zs) ·
[Pack's Astral server defaults](../../minecraft/config/serverconfig/astralsorcery.toml) ·
[Forge port's Tome entries](https://github.com/AuramMods/AstralSorcery/blob/84d233ffefd48bbd403111d438afd3f45b695d45/src/main/resources/assets/astralsorcery/lang/en_us.json) ·
[Astral startup config](../../minecraft/config/astralsorcery-startup.toml)

## Playable progression

```mermaid
flowchart TD
    Start["Aquamarine or Astral Tome selection"] --> Shimmer
    Shimmer --> Paper["Find paper and chart constellations"]
    Shimmer --> Focal["Find a focal point"]
    Focal --> Tools["Wand and buried Rock Crystal"]
    Focal --> Illumination["Illuminated Crafting Table"]
    Illumination --> Well["Lightwell and Liquid Starlight"]
    Illumination --> Metal["Starmetal and Stardust"]
    Illumination --> Starfall["Shooting Star or Akashic Singularity → Artifact"]
    Well --> Resonance["Resonating Crafting Table and relay floors"]
    Metal --> Crystals["Crystal growth, cutting and tools"]
    Well --> Crystals
    Resonance --> Infusion["Infuser, Chalices and Resonating Gem"]
    Resonance --> Attune["Attunement plaza"]
    Paper --> Attune
    Attune --> Personal["Personal attunement, perks and gems"]
    Attune --> Crystal["Crystal attunement"]
    Resonance --> Gateway["Gateway travel and utilities"]
    Resonance --> Flower["Luminous flowers and elemental arrays"]
    Flower --> CrystalLumen["Lumen crystallization and binding"]
    Flower --> Filament["Lumen filament transport"]
    Infusion --> Luminance["Luminous Altar and outer relay ring"]
    Metal --> Luminance
    Luminance --> Optics["Focus Crystal, Linking Tool, Lens and Prism"]
    Crystal --> Optics
    Crystal --> Refine["Iridescent tools and Resplendent Prism"]
    Luminance --> Refine
    Luminance --> Alchemy["Lumen Alchemy"]
    CrystalLumen --> Alchemy
    CrystalLumen --> Radiance
    Optics --> Radiance["Iridescent Altar with elemental lumen and Armara light"]
    Alchemy --> Prismatic["Compound → third tier → Prismatic"]
    Radiance --> Stellar["Stellar Filaments"]
    Radiance --> Enhance["Artifact Enhancement"]
    Prismatic --> Enhance
    Starfall --> Enhance
```

- **Shimmer and Illumination.** Astral Aquamarine comes from shallow
  Aquamarine Shale. The Astrolabe charts constellations and finds focal
  points. The Forge port combines the first wand and table at a focal point.
  The Illuminated table opens the Lightwell, crystal tools, relays and
  the first utility wands. Starmetal comes from iron in a focal point.
  Chiseling the ingot gives Stardust for later work. [Focal Combine recipes](https://github.com/AuramMods/AstralSorcery/tree/84d233ffefd48bbd403111d438afd3f45b695d45/src/generated/resources/data/astralsorcery/recipes/focal_combine)
- **Resonance.** The upgraded table uses a relay floor and opens attunement,
  the Infuser, Chalices, Gateway, early lumen, and the field utility branches.
  The same plaza serves personal and crystal attunement. Rewards follow the
  successful activity wherever the port publishes one. [Tome research nodes](https://github.com/AuramMods/AstralSorcery/tree/84d233ffefd48bbd403111d438afd3f45b695d45/src/generated/resources/data/astralsorcery/research)
- **Luminance.** The outer relays, dropped Stardust, and Chalices finish
  the next upgrade. This opens constellation focus recipes, including
  crystal optics, iridescent tools and the prism. Lumen alchemy uses nearby
  direct array inputs. Lumen filaments serve supported consumers and
  move charges for other routes. [Luminous Altar recipe](https://github.com/AuramMods/AstralSorcery/blob/84d233ffefd48bbd403111d438afd3f45b695d45/src/generated/resources/data/astralsorcery/recipes/altar/altar_luminance.json)
- **Radiance.** The last altar combines Armara light, elemental lumen,
  a matching focus, fluids, and dropped reagents. From there, players can
  strengthen focal points with Stellar Filaments or solve an Artifact's
  requests and use it in a Prismatic enhancement. [Iridescent Altar recipe](https://github.com/AuramMods/AstralSorcery/blob/84d233ffefd48bbd403111d438afd3f45b695d45/src/generated/resources/data/astralsorcery/recipes/altar/altar_radiance.json)

The Journal groups the east-side lumen workshop, west-side attunement and
optics, and the north-to-south altar upgrades. The fieldwork rows also
cover soft utility systems such as thrown powders, Cave Illuminator, Tree
Beacon, Stardew, Shifting Stars and building wands. Their purpose is to
teach a useful sample and point players to the corresponding Tome pages.
The Tome's Knowledge Sharing Scroll shares native research using its own
rules. Each team member still earns their own Adapt assignment and claim
receipt.

## Chapter visibility and evidence

Find Astral Aquamarine, break its native shale as a player, or switch the
Book of Holding to the Astral Tome. The server recognizes the morphed
Astral item once the selection reaches the player's hand. Auram also recognizes existing native Tome
navigation, research tiers, focal point and constellation records, or prior
attunement. A player who climbed to a high peak has an opportunity to build
an observatory and still needs one of the chapter's discovery actions.

The first discovery completes a hidden entry task. The rest of the map
reveals one eligible frontier at a time. FTB can share a visible chapter
with a team. Adapt assignment is personal and stored after the first
successful assignment, so deliberate withdrawal is preserved. Skill
rewards are personal manual claims. The early entry supply is manually
claimable using the same FTB team and item reward rules as the rest of
the chapter.

Native research tiers, advancements, discovered constellations and
attunements already exist in saved player progress. Item tasks accept the
matching inventory item and leave it available for crafting. The binding milestone reads
the mod's stored-lumen binding on an item.
AuramCore saves attribution for new successful altar crafts, infusions and
real gateway travel from the native events. A completed action of that
type predating this integration can be repeated to record personal credit
if it has no native persisted marker. Personal recipe credit uses the player recorded as the recipe owner.

## Gameplay XP

| Action | Base Astrosorcerer XP | Attribution and repeat limit |
| --- | --- | --- |
| Astral crafting-grid recipe | 6 | Crafter. Up to 100 XP per five-minute window. |
| Mine Aquamarine Shale, Rock Crystal Ore, or Starmetal Ore | 4 / 9 / 7 | Miner. Shared budget of 64 XP per window. |
| Complete a Starlight Altar craft | 15 / 22 / 32 / 44 | Stored recipe owner, by altar tier. Up to 260 XP per window. |
| Finish a Starlight Infuser recipe | 26 | Stored recipe owner. Up to 240 XP per window. |
| Complete a focal-point craft | 16 | One owner across all contributing items. Up to 160 XP per window. |
| Finish a liquid-starlight recipe | 10 | Owner of its consumed input. Up to 120 XP per window. |
| Attune an item | 20 | Owner credited by the native attunement. Up to 140 XP per window. |
| Discover a constellation, focal point, or lumen | 18 / 12 / 15 | Discoverer, once per registered discovery. |
| Attune the player | 36 | Attuned player, once per constellation. |
| Arrive through a Celestial Gateway | 30 | Traveler, once per player. |

Switching the Book of Holding to the Astral Tome welcomes the player and
assigns Astrosorcerer. The XP amounts above are raw Adapt gameplay XP.
The Journal supplies the primary Adapt Knowledge and a separate smaller
XP bonus.

AuramCore 1.0.114 was verified on headless Forge with Astral Sorcery
2.0.11. The fixture selected the Astral Tome from the Book of Holding,
mined Aquamarine Shale, discovered a constellation, and completed two
native Starlight Infuser crafts. The server loaded all 47 quests and
processed manual XP and Knowledge claims on a representative quest.

## Implemented adaptations

Earn the unlock yourself. Ranks I, II and III cost 3, 3 and 4 Knowledge
before modifiers. One power uses one Power slot, even at rank III.
Each rank keeps the earlier effects. Use Alt+Adapt to choose an action
and Ctrl+Adapt to mute prompts. Sneak+Adapt can change the action.

Returning players can open Skills, select a power marked **Review** and
choose **Keep rank** or **Full refund**. The effect waits for your choice.
The refund uses the recorded payment, not the price of a new purchase.

| Power and saved ID | Personal unlock | Control | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| Sky Surveyor `auram:astrosorcerer/sky_surveyor` | Reach Illumination. | Aim the Resonating Wand at an altar or lens and press Adapt. At III, mark the lens, then sneak and press Adapt at the new target and again at the altar. | See the exact altar blocks that are missing or block the sky. | Trace a weak beam back to its first bad link. | Turn a marked lens from the altar and watch the beam move. |
| Star Calendar `auram:astrosorcerer/night_reader` | Trace a constellation. | Use Adapt with an Astrolabe. Sneak to pin a constellation. Hold a Rock Crystal in your offhand to save or use an alignment. | See tonight's known constellations and when each returns. | Pin a ritual to get a reminder on the right night. | Save one alignment in a crystal for a single ritual on a cloudy night. |
| Moonwell `auram:astrosorcerer/precision_infusion` | Finish an infusion. | Aim a Resonating Wand at a Chalice or Infuser and press Adapt. | Drain a stalled Infuser back into its chalices. | Crouch and press Adapt to reserve liquid starlight. Press again to refill the Infuser. | Stay within 32 blocks at moonrise to refill and start the Infuser automatically. |
| Prism Cut `auram:astrosorcerer/facet_keeper` | Obtain a Rock Crystal. | Aim a crystal tool at a receiver and press Adapt. Sneak for the second receiver. Use Adapt at an empty armor stand to mount the tool. | Cut a crystal tool to catch a beam and point it by hand. | Split the beam between two receivers. | Set the tool in a stand to track a moving receiver. |
| Star Ferry `auram:astrosorcerer/gateway_stride` | Travel by Gateway. | Crouch and press Adapt inside the destination Gateway. Both gates must be loaded in the same dimension. | Hold Adapt in the other gate to look through before you travel. | Press Adapt while riding your own horse to take it through. | Hold Adapt to let crouching teammates through while both gates stay lit. |
| Second Sky `auram:astrosorcerer/astral_momentum` | Attune to a constellation. | Press Adapt with constellation paper under a clear night sky. Use the paper by day to spend the charge. | Aim at a complete Attunement Altar to save 30 seconds of your constellation's power. | Recharge without visiting the altar. | Aim at a friend who crouches and faces you within 12 blocks to lend them the echo. Keep your attunement. |

## Journal milestones and payouts

Object IDs below are the full quest IDs. The chapter ID is `7A5A000000000000`.
Item evidence accepts shared equipment and ordinary inventory acquisition.
Native completion evidence and Adapt rewards are personal.

### Shimmer and the first table

| Quest | Evidence | Journal prerequisites | Skill XP / Knowledge / Power | Other rewards |
| --- | --- | --- | ---: | --- |
| A Stone That Remembers Light (`7A5A000000000100`) | `discovery` | — | 0 / 0 / 0 | `parchment` ×2 |
| The Astral Tome (`7A5A000000000200`) | `tome` | A Stone That Remembers Light | 5 / 0 / 0 | — |
| Stone for the Observatory (`7A5A000000000300`) | `item/marble_raw` | The Astral Tome | 6 / 0 / 0 | — |
| A Map of the Stars (`7A5A000000000400`) | `memorized` | The Astral Tome | 8 / 0 / 0 | — |
| Raise the Astrolabe (`7A5A000000000500`) | `item/astrolabe` | The Astral Tome | 8 / 0 / 0 | — |
| Connect the Stars (`7A5A000000000600`) | `charted` | A Map of the Stars, Raise the Astrolabe | 14 / 1 / 0 | — |
| Where Starlight Falls (`7A5A000000000700`) | `focal_point` | Raise the Astrolabe | 14 / 1 / 0 | — |
| A Tuning Fork for Starlight (`7A5A000000000800`) | `item/wand` | Where Starlight Falls, Stone for the Observatory | 14 / 1 / 0 | — |
| The Illuminated Crafting Table (`7A5A000000000900`) | `tier/illumination` | Where Starlight Falls, Stone for the Observatory | 20 / 2 / 0 | Common |
| Cut the Sooty Floor (`7A5A000000000A00`) | `item/sooty_marble_raw` | Stone for the Observatory | 8 / 0 / 0 | `marble_raw` ×6 |

### Illumination workshop

| Quest | Evidence | Journal prerequisites | Skill XP / Knowledge / Power | Other rewards |
| --- | --- | --- | ---: | --- |
| Listen Below the Stone (`7A5A000000000B00`) | `advancement/rock_crystal` | A Tuning Fork for Starlight | 13 / 1 / 0 | — |
| Starlight in a Bucket (`7A5A000000000C00`) | `item/liquid_starlight_bucket` | The Illuminated Crafting Table, A Tuning Fork for Starlight | 18 / 1 / 0 | `aquamarine` ×2 |
| A Ring of Relays (`7A5A000000000D00`) | `item/focus_relay` | The Illuminated Crafting Table, A Tuning Fork for Starlight | 11 / 0 / 0 | `marble_runed` ×4 |
| Write Starlight into Iron (`7A5A000000000E00`) | `item/starmetal_ingot` | The Illuminated Crafting Table | 14 / 1 / 0 | — |
| Dust from an Ingot (`7A5A000000000F00`) | `item/stardust` | Write Starlight into Iron | 13 / 1 / 0 | — |
| Grow a Celestial Crystal (`7A5A000000001000`) | `advancement/celestial_crystal` | Listen Below the Stone, Starlight in a Bucket, Dust from an Ingot | 22 / 2 / 0 | — |
| Tools Cut from Crystal (`7A5A000000001100`) | `item/crystal_pickaxe` | Listen Below the Stone, The Illuminated Crafting Table | 15 / 1 / 0 | — |
| Wood Steeped in Starlight (`7A5A000000001200`) | `item/infused_wood_infused` | Starlight in a Bucket | 12 / 0 / 0 | — |
| Build and Exchange (`7A5A000000001300`) | `item/exchange_wand` | The Illuminated Crafting Table | 13 / 1 / 0 | — |
| A Pocketful of Starlight (`7A5A000000001400`) | `item/illumination_powder` | Dust from an Ingot | 12 / 0 / 0 | — |
| Follow the Falling Star (`7A5A000000002000`) | `artifact` | The Illuminated Crafting Table | 22 / 2 / 0 | — |

### Resonance and attunement

| Quest | Evidence | Journal prerequisites | Skill XP / Knowledge / Power | Other rewards |
| --- | --- | --- | ---: | --- |
| Raise the Resonating Table (`7A5A000000001500`) | `tier/resonance` | Starlight in a Bucket, A Ring of Relays, Cut the Sooty Floor | 29 / 2 / 0 | `sooty_marble_raw` ×12 |
| Lay Out an Attunement Plaza (`7A5A000000001600`) | `item/attunement_altar` | Raise the Resonating Table | 19 / 1 / 0 | — |
| Enter a Constellation (`7A5A000000001700`) | `attuned` | Lay Out an Attunement Plaza | 28 / 3 / 0 | — |
| Bottle a Pattern in Crystal (`7A5A000000001800`) | `advancement/attune_crystal` | Lay Out an Attunement Plaza | 23 / 2 / 0 | — |
| Build a Perk Path (`7A5A000000001900`) | `advancement/perk_level_10` | Enter a Constellation | 22 / 2 / 0 | — |
| Cut and Socket a Dynamism Gem (`7A5A000000001A00`) | `advancement/socket_gem` | Enter a Constellation | 22 / 2 / 0 | — |
| Keep a Starlight Reserve (`7A5A000000001B00`) | `item/chalice` | Raise the Resonating Table | 14 / 1 / 0 | `aquamarine` ×3 |
| Build the Starlight Infuser (`7A5A000000001C00`) | `item/infuser` | Raise the Resonating Table, Dust from an Ingot | 17 / 1 / 0 | — |
| Pressure into a Gem (`7A5A000000001D00`) | `recipe/infusion/resonating_gem` | Build the Starlight Infuser, Keep a Starlight Reserve | 26 / 2 / 0 | Rare |
| Two Gates, One Sky (`7A5A000000001E00`) | `gateway` | Raise the Resonating Table | 25 / 2 / 0 | — |
| Leave Light Behind (`7A5A000000001F00`) | `item/tree_beacon` | Raise the Resonating Table | 16 / 1 / 0 | — |

### Lumen workshop

| Quest | Evidence | Journal prerequisites | Skill XP / Knowledge / Power | Other rewards |
| --- | --- | --- | ---: | --- |
| Flowers from a Focal Point (`7A5A000000002100`) | `item/hyacinth` | Raise the Resonating Table | 14 / 1 / 0 | — |
| Charge a Lumen Array (`7A5A000000002200`) | `item/lumen_array` | Flowers from a Focal Point, Keep a Starlight Reserve | 16 / 1 / 0 | `sooty_marble_raw` ×8 |
| Harvest Solid Lumen (`7A5A000000002300`) | `item/lumen_crystal` | Charge a Lumen Array | 22 / 1 / 0 | — |
| Bind a Lumen Charge (`7A5A000000002400`) | `bound_lumen` | Harvest Solid Lumen | 19 / 1 / 0 | — |
| Join the Lumen Workshops (`7A5A000000002500`) | `item/lumen_filament` | Charge a Lumen Array | 16 / 1 / 0 | — |

### Luminance and networks

| Quest | Evidence | Journal prerequisites | Skill XP / Knowledge / Power | Other rewards |
| --- | --- | --- | ---: | --- |
| Raise the Luminous Altar (`7A5A000000002600`) | `tier/luminance` | Raise the Resonating Table, Pressure into a Gem | 40 / 3 / 0 | `sooty_marble_runed` ×8 |
| Put a Star to Work (`7A5A000000002700`) | `item/starlight_focus_rock_crystal` | Raise the Luminous Altar, Bottle a Pattern in Crystal | 25 / 1 / 0 | — |
| Bend the Starlight (`7A5A000000002800`) | `item/linking_tool`, `item/lens`, `item/prism` | Put a Star to Work | 24 / 2 / 0 | — |
| Reforge an Iridescent Tool (`7A5A000000002900`) | `iridescent_tool` | Raise the Luminous Altar, Bottle a Pattern in Crystal | 36 / 3 / 0 | — |
| Tune a Resplendent Prism (`7A5A000000002A00`) | `item/enchantment_amulet` | Raise the Luminous Altar, Bottle a Pattern in Crystal | 26 / 2 / 0 | — |
| Blend New Aspects (`7A5A000000002B00`) | `item/lumen_alchemy_array`, `advancement/lumen` | Raise the Luminous Altar, Harvest Solid Lumen | 30 / 2 / 0 | — |

### Radiance and capstones

| Quest | Evidence | Journal prerequisites | Skill XP / Knowledge / Power | Other rewards |
| --- | --- | --- | ---: | --- |
| Raise the Iridescent Altar (`7A5A000000002C00`) | `tier/radiance` | Raise the Luminous Altar, Bend the Starlight, Harvest Solid Lumen | 60 / 3 / 0 | Epic |
| Make the Prismatic Spectrum (`7A5A000000002D00`) | `advancement/lumen_prismatic` | Blend New Aspects | 45 / 3 / 0 | — |
| Raise a Crown of Filaments (`7A5A000000002E00`) | `recipe/altar/stellar_filament` | Raise the Iridescent Altar | 48 / 3 / 0 | `stellar_filament` ×1, Epic |
| A Work Beyond the Last Page (`7A5A000000002F00`) | `artifact_enhanced` | Raise the Iridescent Altar, Make the Prismatic Spectrum | 68 / 3 / 1 | `stardust` ×16, `stellar_filament` ×3, Epic |

## Tiered rewards

| Table and ID | Earliest claim | All quests with this roll |
| --- | --- | --- |
| [Common](../../minecraft/config/ftbquests/quests/reward_tables/astralsorcery_common.snbt) `7A5A00000000F001` | The Illuminated Crafting Table | The Illuminated Crafting Table |
| [Rare](../../minecraft/config/ftbquests/quests/reward_tables/astralsorcery_rare.snbt) `7A5A00000000F002` | Pressure into a Gem | Pressure into a Gem |
| [Epic](../../minecraft/config/ftbquests/quests/reward_tables/astralsorcery_epic.snbt) `7A5A00000000F003` | Raise the Iridescent Altar | Raise the Iridescent Altar, Raise a Crown of Filaments, A Work Beyond the Last Page |

| Tier | Drop | Count | Relative weight | Balance |
| --- | --- | ---: | ---: | --- |
| Common | `astralsorcery:marble_raw` | 12 | 4 | Surface marble is needed in volume for the first structures. |
| Common | `astralsorcery:marble_bricks` | 8 | 3 | Decorative brick can already be cut from the gathered marble. |
| Common | `astralsorcery:aquamarine` | 3 | 2 | Aquamarine already opened the first fieldwork and refuels a Lightwell. |
| Rare | `astralsorcery:stardust` | 6 | 3 | The Infuser route already includes making Stardust. |
| Rare | `astralsorcery:aquamarine` | 8 | 3 | A common refill for the Lightwell and Infuser. |
| Rare | `astralsorcery:sooty_marble_raw` | 20 | 2 | The player already built the Resonance floor. |
| Rare | `astralsorcery:starmetal_ingot` | 3 | 2 | The route already taught Starmetal and its conversion into Stardust. |
| Epic | `astralsorcery:stardust` | 24 | 3 | The final altar already consumed Stardust in its upgrade. |
| Epic | `astralsorcery:starmetal_ingot` | 12 | 2 | The early metalwork is already complete on the Radiance route. |
| Epic | `astralsorcery:sooty_marble_runed` | 24 | 2 | This is a spare construction material for the final floor. |
| Epic | `astralsorcery:focus_relay` | 12 | 1 | The Luminous upgrade already required two relay rings. |

The chapter grants 992 Skill XP, 64 Knowledge, and 1 permanent Ability Power in total.
The final enhancement guarantees sixteen Stardust and three Stellar Filaments.
The first filament craft supplies a useful extra filament and an Epic roll.
The pools contain supplies from stages already reached.
Native completion milestones still require evidence of the actual actions.

## Playtest and delivery before the redesign

- [Full chapter fitted in the Journal](astralsorcery/overview.jpg)
- [Attunement, lumen workshop, and the Radiance branches at playing zoom](astralsorcery/lumen-workshop.jpg)
- [Luminous Altar instructions and native quest icons](astralsorcery/altar-detail.jpg)

The first fit view exposed several floating branches. The final map
connects the nearby workshop and capstone nodes and uses the native
recipe or ceremony for alternate upgrade paths. The cross-map connectors
for Celestial Crystal growth stay out of the overview. Its prerequisite
quests are in the quest detail. The final view uses normal player mode
and shows all 47 completed quests.

An isolated Forge 47.4.10 client started muted with the narrator prompt
disabled and its window hidden. It verified that the chapter appeared on
Akashic Tome selection and that early Luminance evidence waited for its
Journal prerequisites. The late-game fixture seeded native advancement
and recipe evidence, completed every quest, and checked actual item
payouts for all three manual reward tiers. It also verified the named
Astrosorcerer XP reward, the Tome and Astrolabe icons, and the milestone
tooltip and colored description.

The fixture exercised all six adaptations. The native Infuser became
eligible to finish at 200, 180, and 150 ticks with no rank, rank I, and
rank III. The native tool wear and successful gateway checks exercised
actual held tools and gateway structures. Night Reader and Sky
Surveyor sent their normal action-bar reports. Astral Momentum changed
the native perk award while the player was attuned under a clear night
sky. A dedicated Forge server verified Aquamarine discovery, a
teammate's separate skill assignment and claim, and a restart with
saved ranks and one-time receipts.

The final gallery and dedicated server ran with [AuramCore 1.0.104](https://github.com/AuramMods/AuramCore/releases/tag/1.0.104),
Astral Sorcery 2.0.11, Adapt 3.0.1, and FTB Quests 2001.4.17.
