# Dimension Journal progression in Auram

The Journal’s Dimensions group follows eight exact world IDs. Each chapter stays available after the player’s first physical arrival, including first login or respawn in a realm. Zero, pocket worlds, books, loot carried elsewhere, generic XP and team progress alone do not assign a dimension skill. Existing saves start recording visits from this version. The next physical visit enrolls a returning player. Native book ownership still works independently in Books.

Each minute of eligible survival play in a realm pays 5 silent Adapt XP. Twenty minutes at 20 TPS, or 24,000 player ticks, pays 100 base XP. Moving across dimensions, death or restart preserves the partial minute already spent in each realm. Sleep and clock commands cannot skip the residence timer.

The Journal also credits 12 ordinary gameplay XP once for each personal fieldwork advancement. The proof records the exact realm and qualifying action before a player opens the Journal. Early work is held until its visible dependencies complete. A teammate can share FTB quest completion, but the personal arrival still gates the chapter and all its rewards. Adaptation purchases require the buyer’s own native proof. The fixed Adapt XP, Knowledge and Power rewards are silent, and the player claims items and tier rolls separately.

The 24 adaptations keep their original save IDs. Ranks I, II and III cost 3, 3 and 4 Knowledge before modifiers. Each learned adaptation reserves 1 Power across all ranks. Each rank adds to the last. Personal arrival is mandatory, even for an unlock carried over from an older save. Once learned, powers work in other realms under the same conditions.

Rebind **Adapt action** in Controls. Press **Alt + action** to cycle offers or **Ctrl + action** to mute hints. Crouching changes some powers without changing the selection. Turn individual powers off in Adapt. Actions are free unless a cost is listed.

Defeating the Ender Dragon, defeating the Pharaoh and reaching the Final Plateau via the forest boss route each pay 1 permanent Adapt Power. The tables each roll one weighted entry. Fixed supplies and rolls are independent and use stable FTB object IDs. Earlier rolls avoid handing out a later quest’s target item. The ten new tips per chapter live under `minecraft/kubejs/assets/auram/tips/dimensions/<skill>/`. Five are available during general loading and five use the installed Tips dimension-type predicate.

## The Overworld · Earthling

`minecraft:overworld` · `auram:earthling` · Minecraft 1.20.1. Vanilla village, outpost and ancient city structures. The Wither is an optional fight for this Overworld route. The recipe book, vanilla advancements and this Journal.

| Adaptation ID | Personal proof | Rank I | Rank II | Rank III |
| --- | --- | --- | --- | --- |
| `auram:earthling/trail_rations` · Storm Sense | Reach an inhabited Overworld settlement. `village` | Hear and see a lightning warning within 32 blocks, 3 seconds before impact | Locate a reachable roof within 8 blocks | Ground the strike in an exposed lightning rod within 16 blocks |
| `auram:earthling/deep_delver` · Sounding Pick | Recover a diamond in the Overworld. `diamonds` | Sound stone for the nearest opening up to 16 blocks below | Distinguish water, lava and empty caves | Trace the roof and find a shaft away from lava |
| `auram:earthling/blast_cover` · Hold the Door | Defeat a creeper in the Overworld. `creeper` | Face a creeper with a raised shield to protect blocks behind you | Brace a door against one blast | Protect a 7-block cube from one blast while someone is inside |

For Storm Sense, aim at the rod during the warning and tap **Adapt action**. For Sounding Pick, aim a pick at stone and tap the same key. The pick takes no wear. Cooldown: 2 seconds.

The pack-owned `auram:dimensions/earthling/village` advancement keeps its five vanilla witnesses and one OR row. It also accepts active Integrated Villages settlements, Trek village replacements and inhabited medium or rare Trek settlements, Atmospheric scrubland, inhabited BYG villages, both Moogs Missing Villages variants and Underground Villages. Empty or unrelated structures remain excluded.

For Hold the Door, tap **Adapt action** on a door or crouch and tap it on a shelter block. One mark lasts 60 seconds or until it stops a blast. Storm Sense and Hold the Door have no cooldown.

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
| `auram:hellscape/cinder_stomach` · Cinder Stomach | Defeat a blaze in the Nether. `blaze` | Spend 1 saturation to absorb a fire hit and put yourself out | Breathe fire in an 8-block cone to clear smoke and ignite monsters | Fuel an idle furnace, smoker or blast furnace for 20 seconds instead |
| `auram:hellscape/ashen_edge` · Ash Walker | Defeat a wither skeleton in the Nether. `wither_skeleton` | Launch over lava from a magma block | Land on a temporary island of cooled lava | Sprint across lava and leave a path for others |
| `auram:hellscape/withering_resolve` · Wither Crown | Recover ancient debris in the Nether. `ancient_debris` | Catch a Wither effect before it hurts you | Pass it to a monster with your next melee hit | Spend it to shatter an incoming wither skull and stun nearby monsters for 3 seconds |

Cinder Stomach catches one hit every 3 seconds and stores one flame from rank II. Tap **Adapt action** to breathe fire or aim at an idle furnace with a valid recipe and room for the output. Wither Crown catches once every 10 seconds. Face an incoming skull within 8 blocks and tap **Adapt action** to shatter it.

For Ash Walker, stand on magma and tap **Adapt action**. Cooldown: 8 seconds. Each patch of crust supports you for 3 seconds without replacing the lava.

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
| `auram:heavenly/cloudstep` · Cloudstep | Gather a Skyroot Log in the Aether. `skyroot` | Jump while falling to plant a cloud underfoot for 3 seconds | Sprint off the edge to lay up to 8 more clouds | Friends and mounts can cross your path |
| `auram:heavenly/crosswind` · Crosswind | Defeat a Slider in the Aether. `slider` | Ride a gust to the right while gliding or wearing an Aether cape | Turn into the gust within 1.5 seconds to climb | Leave a 5-second current for the next glider or active Jet Boots pilot |
| `auram:heavenly/sky_vanguard` · Valkyrie Dive | Defeat a Valkyrie Queen in the Aether. `valkyrie_queen` | Dive at a monster within 12 blocks, break its guard and land safely | Kick off for a second dive within 3 seconds | Land with a raised shield to launch nearby monsters |

Press **Jump** during a fall for Cloudstep. Tap **Adapt action** in flight for Crosswind, or aim at a monster below while falling for Valkyrie Dive. Each has its own 8-second cooldown. The second dive uses the first dive’s cooldown.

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
| `auram:umbral/gloam_sight` · Gloam Sight | Reach a Midnight cavern biome. `caverns` | See monster silhouettes through smoke and haze within 12 blocks | Raise a lantern to clear a narrow viewing lane | Share the lane at a hanging lantern for 30 seconds |
| `auram:umbral/night_skin` · Rockshroom Veil | Gather Rockshroom in the Midnight. `rockshroom` | Spend a Rockshroom for 30 seconds of shade that hides you from monsters more than 6 blocks away | Crouch to carry your shade | Join two growing Rockshrooms up to 12 blocks apart to hide everyone crossing for 30 seconds |
| `auram:umbral/shadow_feed` · Shadow Hunt | Defeat a Hunter in the Midnight. `hunter` | Send a slain monster’s shadow up to 12 blocks into darkness | Lunge to the shadow when it finds a monster | Kill the quarry to send the shadow after another monster |

Tap **Adapt action** with a lantern to raise or lower it, or aim at a hanging lantern to share the view. To grow shade, hold a Rockshroom and tap **Adapt action**. At rank III, aim at each growing mushroom in turn and tap the same key. Only one patch lasts at a time.

Within 10 seconds of a kill, aim into darkness and tap **Adapt action** to send the shadow. Tap again to lunge when it finds a target. None of these abilities has a cooldown.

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
| `auram:alien/pearl_skin` · Pearl Brake | Defeat an Enderman in the End. `enderman` | Recall a flying Ender Pearl to cancel the jump | Suspend it for up to 10 seconds or release it early | Arm safe landing so an unsafe pearl waits for footing or returns |
| `auram:alien/still_air` · Levitation Pilot | Defeat a Shulker in the End. `shulker` | Steer Levitation sideways or crouch to hold altitude | Dive and land without fall damage | Store the remaining lift in a Shulker Shell for your next climb |
| `auram:alien/void_anchor` · Void Anchor | Defeat the Ender Dragon in the End. `dragon` | Return to your last safe footing in this dimension every 180 seconds | Bring your mount and cargo back too, every 120 seconds | Catch one consenting teammate too, every 75 seconds |

Tap **Adapt action** before impact to recall a pearl. Only a pearl you spent comes back as an item. Crouch and tap to suspend or release it. Crouch and look up when you tap to arm safe landing.

While levitating, hold **Adapt action** to steer. Look steeply down to dive. At rank III, hold one Shulker Shell in your main hand and tap to store or release lift. Neither ability adds a cooldown.

Void Anchor acts automatically during a fall into the void. Keep the landing clear and loaded. At rank III, a teammate within 16 blocks can opt in with `/voidanchor follow <player>` or leave with `/voidanchor stop`. Both players must be falling into the void within 16 blocks of each other. A successful save also starts a 30-second cooldown shared with other rescues.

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
| `auram:arid/caravan_rations` · Sandsight | Find an oasis in Atum. `oasis` | See 16 blocks through blowing sand and spot cover | Find shelter downwind of a wall or dune | Raise a moving windbreak up to 16 blocks long and 6 wide for teammates |
| `auram:arid/sun_tempered` · Dune Surf | Defeat a bandit in Atum. `bandits` | Slide downhill on sand and gravel | Spend a gust from the descent to climb a block | Leave a second of dust that breaks a monster's line of sight |
| `auram:arid/pharaohs_guard` · Scarab Guard | Defeat a Pharaoh in Atum. `pharaoh` | Blind a monster for 2 seconds with a last-second block | Leave a sand double for 4 seconds to draw the next hit | Break the double to send scarabs around cover for 6 damage |

Sandsight works automatically in blowing sand. Solid terrain stops the view and the windbreak. Hide its directions separately in Adapt. At rank III, tap **Adapt action** or use `/sandsight lead`. Teammates within 16 blocks can use `/sandsight follow <leader>` and stay downwind. Use `/sandsight stop` to leave or lower the windbreak. For Dune Surf, face downhill and hold **Adapt action**. Look to steer and release to stop. Neither ability costs an item or has a cooldown.

For Scarab Guard, raise your shield 5 to 10 ticks before an ordinary monster hits you from within 16 blocks. The shield wears normally. Cooldown: 8 seconds. At rank III, use the double to break it early. The scarabs chase for up to 4 seconds.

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
| `auram:soul/quiet_soles` · Stolen Sound | Reach the Echoing Forest in the Otherside. `echoing_forest` | Catch the vibration of your next step, splash or landing | Throw the sound up to 12 blocks | Record up to 16 vibrations over 8 seconds and replay them along another passage |
| `auram:soul/sonic_ward` · Sound Barrier | Reach an Ancient Temple in the Otherside. `temple` | Time a shield block to split a sonic boom | Shelter anyone directly behind you within 5 blocks | Send the waves sideways to knock flanking monsters back |
| `auram:soul/soul_insulation` · Echo Map | Recover a Reinforced Echo Shard in the Otherside. `reinforced_echo` | Tap an Echo Shard to sketch openings within 12 blocks in the dark | See moving creatures as ripples even during Darkness | Map silently from a noise heard in the last 5 seconds |

Tap **Adapt action** before moving to catch a vibration. At rank II, aim and tap again to throw it. At rank III, crouch when you start to record a crossing. For Sound Barrier, face the source and raise your shield 5 to 10 ticks before impact. Neither ability has a cooldown.

For Echo Map, hold an Echo Shard and tap **Adapt action** in low light or during Darkness. At rank III, crouch when you tap to use a recent sound. You keep the shard. Cooldown: 2 seconds.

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
| `auram:nightowl/dusk_hunter` · Serpent's Wake | Defeat a Naga in the Twilight Forest. `naga` | Dash in a curve through forest smoke | Steer around obstacles and clear a trail for friends | Raise a wall of scales against pursuing monsters |
| `auram:nightowl/winter_hide` · Yeti Mantle | Defeat an Alpha Yeti in the Twilight Forest. `alpha_yeti` | Catch freezing cold before you freeze solid | Spend the cold to slam an ice ridge toward a target | Throw a chilled monster into the ridge to shatter it |
| `auram:nightowl/twilight_recovery` · Lich's Last Trick | Defeat a Lich in the Twilight Forest. `lich` | At 40% health or less, leave a mirror image to draw the next monster hit | Shatter the struck image to heal for the hit | Raise three images that each fire a bolt back when struck |

Tap **Adapt action** on foot to dash. Look to steer, or crouch at the start to raise scales. Cooldown: 8 seconds. A dash stops at obstacles and respects forest progression.

Yeti Mantle catches cold automatically. Tap **Adapt action** on the ground to slam, then aim at a chilled monster and tap again to throw it. No cooldown. Mirrors last 6 seconds. Tap **Adapt action** near a cracked mirror to heal. The next set can appear after 30 seconds.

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

## Earlier Journal verification

These checks covered the original Journal and reward flow, not the redesigned rank effects.

The isolated Forge 47.4.10 server loaded eight chapters, 72 quests, 64 fieldwork advancements and 24 reward tables. Two connected test players exercised personal arrival and party reward gating. The fixture physically traveled to all eight realms, fired the native Blaze kill criterion both outside and inside the Nether, and staged the remaining fieldwork proofs to check all 72 quests and claim every reward tier. It checked 100 silent residence XP per 24,000 survival ticks, progress after a server restart, and the paid ranks for all 24 adaptations.

The Twilight Forest sync check used four test players on Forge with `tfEnforcedProgression` enabled. A player completed the boss quests through FTB using the native mob kill criteria and a staged Final Plateau discovery. The fixture verified immediate unlocks for a teammate in another realm, catch-up on reconnect, catch-up on the first visit, catch-up when joining a progressed party, and isolation from a separate FTB team. It also verified that an existing native unlock retained its criteria and that shared unlocks left personal kill proofs with the player who earned them.

The muted background macOS client loaded 80 new tips in a pool of 207. It opened the archived Aether and Atum guides without carrying the books and rendered each chapter’s full tree and quest details with FTB editing off. The screen review used seeded quest progress to expose the full trees. The fresh-character check separately verified first-visit visibility.
