# Dimension Journal progression in Auram

The Journal’s Dimensions group follows eight exact world IDs. Each chapter stays available after the player’s first physical arrival, including first login or respawn in a realm. Zero, pocket worlds, books, loot carried elsewhere, generic XP and team progress alone do not assign a dimension skill. Existing saves start recording visits from this version. The next physical visit enrolls a returning player. Native book ownership still works independently in Books.

Each minute of eligible survival play in a realm pays 5 silent Adapt XP. Twenty minutes at 20 TPS, or 24,000 player ticks, pays 100 base XP. Moving across dimensions, death or restart preserves the partial minute already spent in each realm. Sleep and clock commands cannot skip the residence timer.

The Journal also credits 12 ordinary gameplay XP once for each personal fieldwork advancement. The proof records the exact realm and qualifying action before a player opens the Journal. Early work is held until its visible dependencies complete. A teammate can share FTB quest completion, but the personal arrival still gates the chapter and all its rewards. Adaptation purchases require the buyer’s own native proof. The fixed Adapt XP, Knowledge and Power rewards are silent, and the player claims items and tier rolls separately.

All 24 adaptations use the standard Adapt rank curve with base Knowledge cost 2, initial Knowledge cost 1, three ranks and the normal Adapt power check. Every adaptation works in any dimension once learned and enabled. The original action listed below is the server-side eligibility proof for the first purchase. Dark conditions use combined local light level. Defensive percentage modifiers stack multiplicatively.

Defeating the Ender Dragon, defeating the Pharaoh and reaching the Final Plateau via the forest boss route each pay 1 permanent Adapt Power. The tables each roll one weighted entry. Fixed supplies and rolls are independent and use stable FTB object IDs. Earlier rolls avoid handing out a later quest’s target item. The ten new tips per chapter live under `minecraft/kubejs/assets/auram/tips/dimensions/<skill>/`. Five are available during general loading and five use the installed Tips dimension-type predicate.

## The Overworld · Earthling

`minecraft:overworld` · `auram:earthling` · Minecraft 1.20.1. Vanilla village, outpost and ancient city structures. The Wither is an optional fight for this Overworld route. The recipe book, vanilla advancements and this Journal.

| Adaptation ID | Personal proof | Rank I | Rank II | Rank III |
| --- | --- | --- | --- | --- |
| `auram:earthling/trail_rations` · Trail Rations | Reach a village. `village` | Ordinary food restores up to 2 extra saturation points | Ordinary food restores up to 4 extra saturation points | Ordinary food restores up to 6 extra saturation points |
| `auram:earthling/deep_delver` · Deep Delver | Recover a diamond in the Overworld. `diamonds` | Earn 30% more mining experience from Overworld ores | Earn 60% more mining experience from Overworld ores | Earn 100% more mining experience from Overworld ores |
| `auram:earthling/blast_cover` · Blast Cover | Defeat a creeper in the Overworld. `creeper` | Take 20% less damage from creeper blasts | Take 35% less damage from creeper blasts | Take 50% less damage from creeper blasts |

| Quest | Prerequisites | Adapt XP / Knowledge / Power | Fixed items | Roll |
| --- | --- | --- | --- | --- |
| Surface Country | Physical arrival | 35 / 0 / 0 | `minecraft:bread` ×6, `minecraft:torch` ×12 | — |
| Roofs on the Horizon | arrival | 72 / 1 / 0 | `minecraft:bread` ×12 | — |
| Trade in Town | village | 60 / 0 / 0 | `minecraft:emerald` ×3 | — |
| Tools for the Descent | arrival | 60 / 0 / 0 | `minecraft:coal` ×8 | Common |
| Below the Slate | iron | 100 / 1 / 0 | `minecraft:torch` ×24 | Rare |
| A Quiet Visit | diamonds | 150 / 0 / 0 | `minecraft:white_wool` ×32 | — |
| Green Fuse | arrival | 70 / 1 / 0 | `minecraft:arrow` ×12 | — |
| Banner at the Gate | creeper | 110 / 0 / 0 | `minecraft:arrow` ×24, `minecraft:bread` ×8 | — |
| A Storm Underground | raid | 210 / 0 / 0 | `minecraft:golden_apple` ×3, `minecraft:obsidian` ×8 | Epic |

| Table | Earliest claim | Entries (count, relative weight) |
| --- | --- | --- |
| Common | iron | `minecraft:coal` (8, 5), `minecraft:bread` (8, 5), `minecraft:oak_log` (8, 4), `minecraft:torch` (16, 4), `minecraft:cobbled_deepslate` (16, 3) |
| Rare | diamonds | `minecraft:iron_ingot` (10, 5), `minecraft:lapis_lazuli` (12, 4), `minecraft:redstone` (16, 4), `minecraft:golden_carrot` (8, 4), `minecraft:white_wool` (20, 3) |
| Epic | wither | `minecraft:obsidian` (12, 5), `minecraft:gold_ingot` (18, 4), `minecraft:iron_block` (4, 4), `minecraft:golden_apple` (3, 3), `minecraft:glass` (32, 3) |

## The Nether · Hellscape

`minecraft:the_nether` · `auram:hellscape` · Minecraft 1.20.1. Fortress, bastion and lower Nether are independent. Auram disables vanilla fortresses in YUNG’s configuration, so the fortress proof accepts `betterfortresses:fortress` as well as `minecraft:fortress`. The pack disables Nether mob loot. The Blaze and Wither Skeleton quests credit the kills, and the rewards provide brewing supplies. Ancient Debris requires a diamond-tier pick. The recipe book, vanilla Nether advancements and this Journal.

| Adaptation ID | Personal proof | Rank I | Rank II | Rank III |
| --- | --- | --- | --- | --- |
| `auram:hellscape/cinder_stomach` · Cinder Stomach | Defeat a blaze in the Nether. `blaze` | Absorb a fire hit and snuff its flames for 45 hundredths of saturation per point of damage | Absorb a fire hit and snuff its flames for 32 hundredths of saturation per point of damage | Absorb a fire hit and snuff its flames for 20 hundredths of saturation per point of damage |
| `auram:hellscape/ashen_edge` · Ashen Edge | Defeat a wither skeleton in the Nether. `wither_skeleton` | Deal 24% more direct melee damage to hostile undead | Deal 40% more direct melee damage to hostile undead | Deal 60% more direct melee damage to hostile undead |
| `auram:hellscape/withering_resolve` · Withering Resolve | Recover ancient debris in the Nether. `ancient_debris` | Take 35% less damage from Wither and wither skulls | Take 60% less damage from Wither and wither skulls | Take 85% less damage from Wither and wither skulls |

| Quest | Prerequisites | Adapt XP / Knowledge / Power | Fixed items | Roll |
| --- | --- | --- | --- | --- |
| Across the Flame | Physical arrival | 45 / 0 / 0 | `minecraft:cobblestone` ×24, `minecraft:flint_and_steel` ×1 | — |
| Black Bridges | arrival | 90 / 0 / 0 | `minecraft:cobblestone` ×24, `minecraft:bread` ×8 | Common |
| Bank the Flame | fortress | 115 / 1 / 0 | `minecraft:nether_wart` ×4, `minecraft:glass_bottle` ×6 | Rare |
| Charcoal Guard | fortress | 110 / 1 / 0 | `minecraft:golden_carrot` ×6 | — |
| Heat in a Bottle | blaze | 115 / 0 / 0 | `minecraft:magma_cream` ×3, `minecraft:redstone` ×3 | — |
| Gilded Walls | arrival | 135 / 0 / 0 | `minecraft:gold_ingot` ×5, `minecraft:crying_obsidian` ×2 | — |
| Gold on the Ground | bastion | 95 / 0 / 0 | `minecraft:gold_ingot` ×6 | — |
| Under the Netherrack | arrival | 150 / 1 / 0 | `minecraft:gold_ingot` ×8, `minecraft:crying_obsidian` ×4 | Epic |
| The Ball Comes Back | arrival | 115 / 0 / 0 | `minecraft:arrow` ×24, `minecraft:glass_bottle` ×4 | — |

| Table | Earliest claim | Entries (count, relative weight) |
| --- | --- | --- |
| Common | fortress | `minecraft:nether_brick` (12, 5), `minecraft:cobblestone` (32, 5), `minecraft:glowstone_dust` (6, 4), `minecraft:crimson_stem` (8, 3), `minecraft:warped_stem` (8, 3) |
| Rare | blaze | `minecraft:nether_wart` (8, 5), `minecraft:glass_bottle` (12, 4), `minecraft:magma_cream` (4, 4), `minecraft:golden_carrot` (6, 4), `minecraft:glowstone_dust` (8, 3) |
| Epic | ancient_debris | `minecraft:crying_obsidian` (6, 5), `minecraft:quartz` (24, 4), `minecraft:gold_ingot` (12, 4), `minecraft:netherite_scrap` (1, 2), `minecraft:golden_apple` (3, 3) |

## The Aether · Heavenly

`aether:the_aether` · `auram:heavenly` · The Aether 1.5.2. `incubate_moa` uses the native incubation trigger. Bronze, Silver and Gold correspond to Slider, Valkyrie Queen and Sun Spirit. The base dungeons can be explored in parallel. The native Book of Lore is registered in Books.

| Adaptation ID | Personal proof | Rank I | Rank II | Rank III |
| --- | --- | --- | --- | --- |
| `auram:heavenly/cloudstep` · Cloudstep | Gather a Skyroot Log in the Aether. `skyroot` | Subtract 5 blocks from the fall distance used for fall damage | Subtract 9 blocks from the fall distance used for fall damage | Subtract 14 blocks from the fall distance used for fall damage |
| `auram:heavenly/crosswind` · Crosswind | Defeat a Slider in the Aether. `slider` | Take 30% less projectile damage while falling or using an elytra | Take 50% less projectile damage while falling or using an elytra | Take 70% less projectile damage while falling or using an elytra |
| `auram:heavenly/sky_vanguard` · Sky Vanguard | Defeat a Valkyrie Queen in the Aether. `valkyrie_queen` | Deal 24% more direct melee damage to monsters while falling | Deal 40% more direct melee damage to monsters while falling | Deal 58% more direct melee damage to monsters while falling |

| Quest | Prerequisites | Adapt XP / Knowledge / Power | Fixed items | Roll |
| --- | --- | --- | --- | --- |
| The Far Side of the Clouds | Physical arrival | 45 / 0 / 0 | `aether:skyroot_planks` ×24, `minecraft:bread` ×8 | — |
| Skyroot at Hand | arrival | 64 / 1 / 0 | `aether:ambrosium_torch` ×12 | Common |
| Purple Veins | skyroot | 90 / 0 / 0 | `aether:ambrosium_shard` ×8 | — |
| An Altar for Ambrosium | zanite | 95 / 0 / 0 | `aether:ambrosium_shard` ×12 | Rare |
| Gravity Goes Both Ways | altar | 166 / 0 / 0 | `aether:ambrosium_shard` ×20 | — |
| A Mount of Your Own | skyroot | 110 / 0 / 0 | `aether:ambrosium_shard` ×12 | — |
| The Bronze Trial | arrival | 168 / 1 / 0 | `minecraft:golden_apple` ×2 | — |
| The Silver Trial | arrival | 210 / 1 / 0 | `minecraft:golden_apple` ×3, `aether:ambrosium_shard` ×16 | — |
| The Gold Trial | arrival | 240 / 1 / 0 | `minecraft:golden_apple` ×4, `aether:ambrosium_shard` ×24 | Epic |

| Table | Earliest claim | Entries (count, relative weight) |
| --- | --- | --- |
| Common | skyroot | `aether:skyroot_planks` (24, 5), `aether:ambrosium_torch` (12, 5), `aether:ambrosium_shard` (6, 4), `aether:holystone` (16, 4), `aether:cold_parachute` (1, 3) |
| Rare | altar | `aether:ambrosium_shard` (20, 5), `aether:zanite_gemstone` (3, 4), `aether:skyroot_planks` (32, 4), `minecraft:golden_carrot` (8, 4), `aether:blue_aercloud` (8, 3) |
| Epic | sun_spirit | `aether:ambrosium_shard` (32, 5), `minecraft:golden_apple` (4, 4), `aether:zanite_gemstone` (8, 4), `aether:blue_aercloud` (16, 3), `aether:skyroot_planks` (48, 3) |

## The Midnight · Umbral

`midnight:the_midnight` · `auram:umbral` · The Midnight 0.6.7. The installed advancements teach Rockshroom, Nagrilite, the Tenebrum Smithing Table and caverns. The Forgotten Library is a structure milestone. The tested release supplies no dedicated boss encounter for this route. The native Midnight advancements and the recipe book.

| Adaptation ID | Personal proof | Rank I | Rank II | Rank III |
| --- | --- | --- | --- | --- |
| `auram:umbral/gloam_sight` · Gloam Sight | Reach a Midnight cavern biome. `caverns` | Gain Night Vision at combined light level 4 or below | Gain Night Vision at combined light level 7 or below | Gain Night Vision at combined light level 10 or below |
| `auram:umbral/night_skin` · Night Skin | Gather Rockshroom in the Midnight. `rockshroom` | Take 22% less monster damage at light level 5 or below | Take 37% less monster damage at light level 5 or below | Take 52% less monster damage at light level 5 or below |
| `auram:umbral/shadow_feed` · Shadow Feed | Defeat a Hunter in the Midnight. `hunter` | Restore 2 health from a hostile kill at light level 5 or below, at most once every 3 seconds | Restore 3 health from a hostile kill at light level 5 or below, at most once every 3 seconds | Restore 4 health from a hostile kill at light level 5 or below, at most once every 3 seconds |

| Quest | Prerequisites | Adapt XP / Knowledge / Power | Fixed items | Roll |
| --- | --- | --- | --- | --- |
| A World Without Dawn | Physical arrival | 50 / 0 / 0 | `minecraft:torch` ×16, `minecraft:cooked_beef` ×8 | — |
| Beneath the Gloom | arrival | 95 / 1 / 0 | `minecraft:torch` ×24, `minecraft:bread` ×8 | — |
| Ore Below the Dark | caverns | 120 / 0 / 0 | `minecraft:coal` ×10 | — |
| A Deeper Alloy | nagrilite | 155 / 0 / 0 | `midnight:ebonite` ×10, `minecraft:golden_apple` ×3 | Epic |
| A Shield from the Wild | arrival | 84 / 1 / 0 | `midnight:ebonite` ×5 | Common |
| Rockshroom Buckler | rockshroom | 90 / 0 / 0 | `midnight:rockshroom` ×4, `minecraft:arrow` ×16 | Rare |
| What Hunts Back | arrival | 115 / 1 / 0 | `minecraft:cooked_beef` ×8, `minecraft:arrow` ×16 | — |
| Corrupted Country | hunter | 120 / 0 / 0 | `midnight:violeaf` ×3 | — |
| The Forgotten Library | corruption | 165 / 0 / 0 | `minecraft:golden_apple` ×3, `minecraft:lantern` ×6 | — |

| Table | Earliest claim | Entries (count, relative weight) |
| --- | --- | --- |
| Common | rockshroom | `midnight:rockshroom` (6, 5), `minecraft:torch` (16, 5), `midnight:ebonite` (6, 4), `minecraft:cooked_beef` (8, 4), `midnight:dark_willow_planks` (16, 3) |
| Rare | shield | `midnight:rockshroom` (12, 5), `midnight:violeaf` (3, 4), `minecraft:arrow` (24, 4), `midnight:ebonite` (10, 4), `minecraft:lantern` (8, 3) |
| Epic | tenebrum | `midnight:tenebrum_ingot` (4, 5), `midnight:nagrilite_ingot` (5, 4), `minecraft:golden_apple` (4, 4), `midnight:ebonite` (24, 3), `minecraft:coal` (32, 3) |

## The End · Alien

`minecraft:the_end` · `auram:alien` · Minecraft 1.20.1. The dragon and outer-island exploration are independent Journal branches. Bridges can reach the islands even if someone else finishes the dragon. The outer-island proof also accepts the three Nullscape biomes from the installed End generator. End Cities and Shulkers develop into an End Ship search. The recipe book, End advancements and this Journal.

| Adaptation ID | Personal proof | Rank I | Rank II | Rank III |
| --- | --- | --- | --- | --- |
| `auram:alien/pearl_skin` · Pearl Skin | Defeat an Enderman in the End. `enderman` | Take 45% less damage from your ender pearl teleport | Take 75% less damage from your ender pearl teleport | Take 100% less damage from your ender pearl teleport |
| `auram:alien/still_air` · Still Air | Defeat a Shulker in the End. `shulker` | 50% chance to resist a new Levitation effect | 75% chance to resist a new Levitation effect | 100% chance to resist a new Levitation effect |
| `auram:alien/void_anchor` · Void Anchor | Defeat the Ender Dragon in the End. `dragon` | Escape the void to your last safe footing in this dimension once every 180 seconds | Escape the void to your last safe footing in this dimension once every 120 seconds | Escape the void to your last safe footing in this dimension once every 75 seconds |

| Quest | Prerequisites | Adapt XP / Knowledge / Power | Fixed items | Roll |
| --- | --- | --- | --- | --- |
| Dry Land in the Void | Physical arrival | 48 / 0 / 0 | `minecraft:cobblestone` ×32, `minecraft:bread` ×8 | — |
| Something Looks Back | arrival | 92 / 1 / 0 | `minecraft:ender_pearl` ×3, `minecraft:ladder` ×12 | Common |
| Break the Healing Beams | arrival | 220 / 1 / 1 | `minecraft:golden_apple` ×3, `minecraft:ender_pearl` ×8 | — |
| Through the Gateway | arrival | 105 / 0 / 0 | `minecraft:obsidian` ×8, `minecraft:cobblestone` ×32 | Rare |
| Fruit That Moves You | gateway | 88 / 0 / 0 | `minecraft:end_stone` ×12 | — |
| Towers Against the Black | gateway | 125 / 0 / 0 | `minecraft:arrow` ×24, `minecraft:water_bucket` ×1 | — |
| Shells Under the Stairs | city | 145 / 1 / 0 | `minecraft:phantom_membrane` ×3 | — |
| A Ship Without Water | shulker | 215 / 0 / 0 | `minecraft:firework_rocket` ×24, `minecraft:phantom_membrane` ×3 | Epic |

| Table | Earliest claim | Entries (count, relative weight) |
| --- | --- | --- |
| Common | enderman | `minecraft:ender_pearl` (4, 5), `minecraft:cobblestone` (32, 5), `minecraft:ladder` (20, 4), `minecraft:arrow` (20, 4), `minecraft:golden_carrot` (6, 3) |
| Rare | gateway | `minecraft:obsidian` (8, 5), `minecraft:ender_pearl` (8, 5), `minecraft:water_bucket` (1, 4), `minecraft:arrow` (32, 4), `minecraft:golden_carrot` (10, 3) |
| Epic | elytra | `minecraft:firework_rocket` (48, 5), `minecraft:phantom_membrane` (8, 4), `minecraft:ender_pearl` (12, 4), `minecraft:golden_apple` (4, 3), `minecraft:shulker_shell` (2, 3) |

## Atum · Arid

`atum:atum` · `auram:arid` · Atum 2.3.5. The native Sarcophagus Ritual guide and `QuandaryBlock.Helper.canSpawnPharaoh` agree on four lit Nebu Torches in the marked sockets. A matching named set selects the god. The Oasis, Tomb and Pyramid branches start independently. The native Atum Patchouli guide is registered in Books.

| Adaptation ID | Personal proof | Rank I | Rank II | Rank III |
| --- | --- | --- | --- | --- |
| `auram:arid/caravan_rations` · Caravan Rations | Find an oasis in Atum. `oasis` | Build up 22% less hunger exhaustion | Build up 40% less hunger exhaustion | Build up 58% less hunger exhaustion |
| `auram:arid/sun_tempered` · Sun-Tempered | Defeat an Atum bandit in the sands. `bandits` | Take 18% less monster melee damage in hot biomes | Take 32% less monster melee damage in hot biomes | Take 46% less monster melee damage in hot biomes |
| `auram:arid/pharaohs_guard` · Pharaoh's Guard | Defeat a Pharaoh in Atum. `pharaoh` | 40% chance to prevent shield wear when blocking a hit | 65% chance to prevent shield wear when blocking a hit | 90% chance to prevent shield wear when blocking a hit |

| Quest | Prerequisites | Adapt XP / Knowledge / Power | Fixed items | Roll |
| --- | --- | --- | --- | --- |
| Into the Sands | Physical arrival | 50 / 0 / 0 | `atum:date` ×8, `atum:linen_bandage` ×3 | — |
| Shade and Dates | arrival | 90 / 1 / 0 | `atum:date` ×12, `atum:linen_bandage` ×3 | Common |
| The Limestone Village | oasis | 100 / 0 / 0 | `atum:linen_cloth` ×8, `atum:date` ×8 | — |
| Eyes on the Dunes | arrival | 110 / 1 / 0 | `atum:linen_bandage` ×4, `minecraft:arrow` ×16 | — |
| Beneath the Ruins | bandits | 120 / 0 / 0 | `atum:nebu_torch` ×12, `atum:linen_bandage` ×4 | Rare |
| Wash Off the Sand | tomb | 135 / 0 / 0 | `atum:linen_cloth` ×8, `atum:date` ×12 | — |
| Under the Pyramid | arrival | 120 / 0 / 0 | `atum:linen_bandage` ×6, `minecraft:golden_apple` ×1 | — |
| The Pharaoh Stirs | pyramid | 230 / 1 / 1 | `atum:linen_bandage` ×8, `minecraft:golden_apple` ×3 | Epic |

| Table | Earliest claim | Entries (count, relative weight) |
| --- | --- | --- |
| Common | oasis | `atum:date` (12, 5), `atum:linen_thread` (10, 5), `atum:linen_bandage` (3, 4), `atum:papyrus` (6, 4), `minecraft:torch` (16, 3) |
| Rare | tomb | `atum:nebu_torch` (16, 5), `atum:linen_bandage` (6, 5), `atum:linen_cloth` (12, 4), `atum:date` (16, 4), `minecraft:arrow` (24, 3) |
| Epic | pharaoh | `atum:nebu_ingot` (4, 5), `atum:nebu_torch` (24, 4), `atum:linen_bandage` (12, 4), `minecraft:golden_apple` (4, 3), `atum:golden_date` (4, 3) |

## The Otherside · Soul

`deeperdarker:otherside` · `auram:soul` · Deeper and Darker 1.3.3. The Ancient Temple, biome tour, native hostiles and echo tools are fieldwork in the Otherside. The vanilla Warden encounter belongs to the Overworld branch of the broader sculk journey. The mod’s native advancements and the recipe book.

| Adaptation ID | Personal proof | Rank I | Rank II | Rank III |
| --- | --- | --- | --- | --- |
| `auram:soul/quiet_soles` · Quiet Soles | Reach the Echoing Forest in the Otherside. `echoing_forest` | 45% chance to muffle your step, swim, and landing vibrations | 72% chance to muffle your step, swim, and landing vibrations | 95% chance to muffle your step, swim, and landing vibrations |
| `auram:soul/sonic_ward` · Sonic Ward | Reach an Ancient Temple in the Otherside. `temple` | Take 55% less damage from sonic booms | Take 75% less damage from sonic booms | Take 90% less damage from sonic booms |
| `auram:soul/soul_insulation` · Soul Insulation | Recover a Reinforced Echo Shard in the Otherside. `reinforced_echo` | 45% chance to resist a new Darkness or Blindness effect | 70% chance to resist a new Darkness or Blindness effect | 95% chance to resist a new Darkness or Blindness effect |

| Quest | Prerequisites | Adapt XP / Knowledge / Power | Fixed items | Roll |
| --- | --- | --- | --- | --- |
| More Than a Frame | Physical arrival | 55 / 0 / 0 | `minecraft:white_wool` ×20, `minecraft:bread` ×8 | — |
| An Echo in the Trees | arrival | 95 / 1 / 0 | `minecraft:white_wool` ×20 | Common |
| Where the Sculk Blooms | arrival | 120 / 0 / 0 | `minecraft:ladder` ×16, `minecraft:torch` ×20 | — |
| Movement in the Dark | caverns | 125 / 0 / 0 | `minecraft:arrow` ×20, `minecraft:golden_carrot` ×8 | — |
| An Ancient Temple | arrival | 165 / 1 / 0 | `minecraft:white_wool` ×24, `minecraft:golden_apple` ×2 | Rare |
| Stronger Echoes | temple | 140 / 1 / 0 | `minecraft:echo_shard` ×3, `minecraft:golden_carrot` ×8 | — |
| Find Your Way Back | reinforced_echo | 150 / 0 / 0 | `minecraft:obsidian` ×8, `minecraft:ender_pearl` ×4 | — |
| A Voice Across the Dark | reinforced_echo | 200 / 0 / 0 | `minecraft:golden_apple` ×3, `minecraft:echo_shard` ×4 | Epic |

| Table | Earliest claim | Entries (count, relative weight) |
| --- | --- | --- |
| Common | echoing_forest | `minecraft:white_wool` (20, 5), `deeperdarker:echo_planks` (20, 5), `minecraft:ladder` (16, 4), `minecraft:torch` (16, 4), `minecraft:bread` (8, 3) |
| Rare | temple | `minecraft:echo_shard` (4, 5), `minecraft:white_wool` (32, 5), `minecraft:golden_carrot` (8, 4), `minecraft:arrow` (24, 4), `minecraft:golden_apple` (2, 3) |
| Epic | sonorous_staff | `deeperdarker:reinforced_echo_shard` (3, 5), `minecraft:echo_shard` (8, 4), `minecraft:golden_apple` (4, 4), `deeperdarker:echo_planks` (48, 3), `minecraft:white_wool` (48, 3) |

## Twilight Forest · Nightowl

`twilightforest:twilight_forest` · `auram:nightowl` · Twilight Forest 4.3.2508. Native `progress_naga` and `progress_lich` introduce the world. The Journal uses the boss tree for guidance and records personal kill proof in any order. After Lich, the forest branches toward Hydra, Ur-Ghast and Snow Queen. The Lamp and Final Plateau are the endpoint supported by this build. Use the Magic Map, the native advancement tree and this Journal.

FTB party completion grants each teammate the matching native boss advancement once they have visited the forest. This happens alongside the automatic Journal rewards, including for teammates currently in another dimension. Login, first arrival and changes to FTB party membership reconcile completed quests. Players keep native advancements they already earned, and the Journal never needs to pay a reward again to restore an unlock.

The Minoshroom quest grants `progress_labyrinth`; the Knight Phantom quest grants `progress_trophy_pedestal` and `progress_knights`; Through the Thorns grants `progress_merge`, `progress_troll` and `progression_end`. The other boss quests grant their corresponding native `progress_*` advancements. Magic Maps and Hollow Hills have their own native discovery criteria. Personal kill proofs still govern Nightowl adaptations and fieldwork XP. The pack's existing `tfEnforcedProgression` default is off; the sync also works when a server turns it on.

| Adaptation ID | Personal proof | Rank I | Rank II | Rank III |
| --- | --- | --- | --- | --- |
| `auram:nightowl/dusk_hunter` · Dusk Hunter | Defeat a Naga in the Twilight Forest. `naga` | Deal 18% more damage to monsters at light level 5 or below | Deal 33% more damage to monsters at light level 5 or below | Deal 48% more damage to monsters at light level 5 or below |
| `auram:nightowl/winter_hide` · Winter Hide | Defeat an Alpha Yeti in the Twilight Forest. `alpha_yeti` | Take 45% less freezing damage | Take 75% less freezing damage | Take 100% less freezing damage |
| `auram:nightowl/twilight_recovery` · Twilight Recovery | Defeat a Lich in the Twilight Forest. `lich` | Monster damage can restore 4 health when it leaves you below 40% health, once every 75 seconds | Monster damage can restore 4 health when it leaves you below 40% health, once every 55 seconds | Monster damage can restore 4 health when it leaves you below 40% health, once every 40 seconds |

| Quest | Prerequisites | Adapt XP / Knowledge / Power | Fixed items | Roll |
| --- | --- | --- | --- | --- |
| Under Perpetual Dusk | Physical arrival | 45 / 0 / 0 | `minecraft:torch` ×16, `minecraft:bread` ×8 | — |
| Cartography by Firefly | arrival | 85 / 0 / 0 | `minecraft:paper` ×12, `minecraft:torch` ×12 | Common |
| Something Under the Hill | map | 110 / 0 / 0 | `minecraft:torch` ×16, `minecraft:arrow` ×16 | — |
| The Courtyard Serpent | arrival | 130 / 1 / 0 | `minecraft:golden_carrot` ×6, `minecraft:arrow` ×16 | — |
| The Shielded Tower | naga | 170 / 1 / 0 | `minecraft:golden_apple` ×2, `minecraft:arrow` ×24 | Rare |
| Maze Beneath the Swamp | lich | 155 / 0 / 0 | `minecraft:torch` ×24, `minecraft:golden_carrot` ×8 | — |
| Heads Above the Fire | minoshroom | 200 / 0 / 0 | `minecraft:golden_apple` ×3, `minecraft:arrow` ×24 | — |
| The Trophy Pedestal | lich | 170 / 0 / 0 | `minecraft:iron_ingot` ×8, `minecraft:golden_carrot` ×8 | — |
| A Storm Over Darkwood | knights | 215 / 0 / 0 | `minecraft:golden_apple` ×4, `minecraft:arrow` ×24 | — |
| A Cold Welcome | lich | 160 / 1 / 0 | `minecraft:golden_carrot` ×12, `minecraft:torch` ×16 | — |
| Above the Glacier | alpha_yeti | 210 / 0 / 0 | `minecraft:golden_apple` ×4, `minecraft:arrow` ×20 | — |
| Through the Thorns | hydra, ur_ghast, snow_queen | 240 / 2 / 1 | `minecraft:golden_apple` ×5, `twilightforest:charm_of_life_1` ×1 | Epic |

| Table | Earliest claim | Entries (count, relative weight) |
| --- | --- | --- |
| Common | map | `twilightforest:torchberries` (10, 5), `minecraft:paper` (16, 5), `minecraft:torch` (20, 4), `minecraft:arrow` (20, 4), `minecraft:bread` (12, 3) |
| Rare | lich | `minecraft:golden_carrot` (10, 5), `minecraft:arrow` (32, 5), `twilightforest:torchberries` (16, 4), `minecraft:golden_apple` (2, 4), `minecraft:iron_ingot` (12, 3) |
| Epic | highlands | `twilightforest:charm_of_life_1` (1, 5), `twilightforest:carminite` (8, 4), `twilightforest:arctic_fur` (16, 4), `minecraft:golden_apple` (5, 3), `minecraft:golden_carrot` (32, 3) |

## Verification

The isolated Forge 47.4.10 server loaded eight chapters, 72 quests, 64 fieldwork advancements and 24 reward tables. Two connected test players exercised personal arrival and party reward gating. The fixture physically traveled to all eight realms, fired the native Blaze kill criterion both outside and inside the Nether, and staged the remaining fieldwork proofs to check all 72 quests and claim every reward tier. It checked 100 silent residence XP per 24,000 survival ticks, progress after a server restart, and the paid ranks for all 24 adaptations.

The Twilight Forest sync check used four test players on Forge with `tfEnforcedProgression` enabled. A player completed the boss quests through FTB using the native mob kill criteria and a staged Final Plateau discovery. The fixture verified immediate unlocks for a teammate in another realm, catch-up on reconnect, catch-up on the first visit, catch-up when joining a progressed party, and isolation from a separate FTB team. It also verified that an existing native unlock retained its criteria and that shared unlocks left personal kill proofs with the player who earned them.

The muted background macOS client loaded 80 new tips in a pool of 207. It opened the archived Aether and Atum guides without carrying the books and rendered each chapter’s full tree and quest details with FTB editing off. The screen review used seeded quest progress to expose the full trees. The fresh-character check separately verified first-visit visibility.
