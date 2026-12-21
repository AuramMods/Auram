# Ars Nouveau progression in Auram

Auram installs Ars Nouveau 4.12.7 for Forge 1.20.1. The installed all jar
matches the published [Modrinth artifact](https://modrinth.com/mod/ars-nouveau/version/Hw2aD01e)
at SHA-256 `1f1debc282a0c379c1141f2840ea294eede6f6b544c589663f40bbe17b59a1af`.
The matching gameplay source is
[`2c74064bc753600d9b6600f102f8163e2d6764dd`](https://github.com/baileyholl/Ars-Nouveau/tree/2c74064bc753600d9b6600f102f8163e2d6764dd).
That revision sets 4.12.7 and has identical gameplay sources to the preceding
June 23 build commit. The installed manifest carries the 4.12.7 version.

## Research before authoring

The installed Worn Notebook is the actual item `ars_nouveau:worn_notebook`.
The Book of Holding script selects this item with Akashic Tome metadata.
Auram sets native `general.spawnBook = false`.
The jar carries 262 English Patchouli entries including illustrations and
recipe pages, 641 recipes and 36 non-recipe native advancements. It carries
no native Tips resources. The pack's staged Ars Nouveau line is commented
out. The visible matching CraftTweaker recipe is Extra Utilities' quarry
using Thread of Heights, which does not alter the Ars Nouveau recipe.
Auram also ships Ars Elemental, Ars Creo, Ars Additions, Ars Controle,
Ars Occultas, Ars Technica, Ars Extended Glyphs, Starbunclemania and other
integrations. The base curriculum uses base book, items, rituals and spells.
Ars Magica: Legacy is a different mod with its own Archmage chapter.

| Native system | Installed evidence and sign of success |
| --- | --- |
| First casting | `getting_started/spell_casting` and `spell_mana` describe a Form followed by Effects, with each Augment applying immediately to its left. The Novice book recipe uses a Book, Iron Sword, Axe, Shovel, and Pickaxe. Starter Touch and Break let a player reach a tangible result before any station. `SpellResolver` spends mana only on a cast that asks to spend it. `IDamageEffect.attemptDamage` posts SpellDamageEvent.Post after successful damage. Effect resolution can contain no-op effects, so it cannot alone prove an effect happened. |
| Glyph study and tiers | `machines/scribes_block`, `glyphs_1/glyph_light`, and `equipment/spell_books`. The Scribe's Table accepts a book to select a recipe, charges real experience, consumes inputs and drops the glyph. Light costs 27 XP, a Torch and a Lantern. A player must use the glyph item to add it to the persisted personal Ars capability. Apprentice requires the Novice book, three Diamonds, one Obsidian, two Quartz Blocks and two Blaze Rods. Archmage requires Apprentice, a Nether Star, a Wilden Tribute, two Emeralds, three Ender Pearls and a Totem of Undying. Both upgrade recipes carry forward the spell data. |
| Source and imbuement | `getting_started/obtaining_gems`, `machines/imbuement_chamber` and Source pages. Lapis and Amethyst make Source Gems. The Lapis recipe requires 500 Source; the Chamber builds its own slowly and borrows from jars two blocks away. Essence recipes require additional reusable displayed pedestal ingredients. Agronomic rewards ordinary nearby growth, excluding bonemeal; Mycelial consumes food, Volcanic burns fuel and can turn stone through magma to lava, Vitalic uses life and death, and Alchemical consumes brewed potions from adjacent jars. Source Jars have comparator readout. Ordinary source relays use jar-to-relay and relay-to-target links up to 30 blocks. Collector, Deposit and Splitter automate different parts of the routing. Warp relays can incur loss over longer routes. |
| Apparatus and field equipment | `machines/enchanting_apparatus`, `getting_started/apparatus_crafting`, the installed `magebloom_crop` recipe and `EnchantingApparatusTile`. Place the Core beneath the Apparatus and pedestals within three blocks. Four Source Gems around an ordinary seed produce the first Magebloom Seed at zero external Source. A transaction consumes any required Source at acceptance, processes for 211 ticks, writes the result, and clears paid pedestal inputs. Gear branches include caster tools, discount rings, flasks and charm items. `enchantments/how_to_enchant` explains sequential enchantment levels; `equipment/reactive_enchantment` uses inscribed Spell Parchment. |
| Woven armor | `armor/armor`, `armor/armor_upgrade`, `armor/alteration_table`, and `armor/applying_perks`. Magebloom Fiber turns into robe and thread materials. Placing armor on the Alteration Table exposes real slots. Removing the armor applies its new Threads. Slot size matters and duplicates of the same Thread do not stack across the set. Upgrade recipes and the three armor lines widen the allowable build. |
| Constructed automation | `automation/spell_turret`, `spell_sensor`, `spell_prism`, `void_prism`, and `machines/storage_lectern`. Scribe a selected spell by using its book while sneaking on a Scribe's Table with Blank Parchment. Turrets cast on redstone and have separate source costs; their spells cannot represent personal casts. Directional prisms, sensors and relays move or react to projectiles and redstone. A Dominion Wand binds inventories to a Storage Lectern. Bookwyrm Charms from an augmented Awakening add capacity. A connected lectern can extend an upstream lectern and does not have its own built-in inventory. |
| Magical workers and familiars | The automation charm pages and `familiars/summoning_familiars` distinguish workers from personal familiars. Starbuncles run routes, Drygmys work with nearby animals and Mob Jars, Whirlisprigs duplicate supported natural items with a plant diversity requirement, Wixies craft and brew, and Amethyst Golems handle buds. A Ritual of Binding creates Bound Scripts; a script teaches a personal familiar. Selecting it in the book spawns it and applies Familiar Sickness. The Ars capability keeps discovered familiars and last summoned familiar. A charm item alone does not prove summoning. |
| Rituals, movement and scrying | `rituals/performing_rituals` and individual entries show tablet insertion, optional augments before ignition, active Source costs, and finished or ongoing results. Sunrise, Moonfall and Cloudshaping affect the world; Containment captures a creature within three blocks into a Mob Jar. Harvest and Wixie/potion machines offer separate renewable paths. Flight spends Source as it refreshes. Warp Portals use Sourcestone frames, bound Warp Scrolls and a full Source Jar and work in the same dimension. Scryer's Scroll and Oculus require a loaded Scry Crystal. The native portal criterion reports creation, not merely possession of a scroll. |
| Wilden and final book | `rituals/ritual_wilden_summon`: an unaugmented tablet summons ordinary Wilden. Offer a Wing, Horn and Spike before activation to summon the Chimera. The Tribute is a required ingredient for Archmage. The native advancement for Tribute is inventory-only. A personally credited Chimera death can be recorded independently. The pack enforces normal glyph caps and enables Warp Portals. |

The first guide action and the first deliberate book/machine acquisition
can independently admit students. Raw Source Berries, Archwood and generic
ingredients are incidental. Native persisted glyph/familiar data and
advancements can establish eligible history. Active casting, personal
battle damage and completed Apparatus work require verifiable operations.

## Notebook exercises

Nouveoua uses the Novice Spell Book icon and bright Source teal
`#68DBDC`. The 47-quest Journal uses teal exercises and lavender margin
notes. Its clusters cover casting and automation on the left, Source and
the Apparatus around the center, and rituals, Wilden, and workers on the
right. Each exercise reveals the next eligible choices. The Worn
Notebook remains the recipe and mechanics reference.

Hold the Worn Notebook in either hand, directly or selected in the Book
of Holding, or acquire a starter spellbook, Scribe's Table, Imbuement
Chamber, Enchanting Apparatus, or Brazier. An actual early craft can
admit the player before the item enters their inventory. A Worn Notebook
in an ordinary inventory slot, unselected tome books, generic materials,
and Sourceberries do not qualify. The Journal can stay closed during
discovery. Enrollment and Adapt claims are personal. FTB shares the
completed tasks with teammates, who each claim their own rewards after
discovering the skill.

The crafted volumes are possession milestones. Native saved book
advancements, learned glyphs, learned familiars and the last summoned
familiar recover history after an update. Active mana payments and
battle hits, completed Apparatus jobs and rites, and a personally
credited Chimera kill are new receipts. An old action without a reliable
native record needs a repeat. Collecting another player's Tribute does not
by itself record a kill. The Archmage volume, completed Magebloom batch,
successful combat spell, completed Sunrise, and summoned Familiar form
the final seal. Portal creation and many machine demonstrations are
elective.

## Gameplay XP and ranked adaptations

Nouveoua's discovery awards 15 raw XP. The first craft of each qualifying
starter item awards 8. The inventory-based advancement for each spellbook
tier awards 10. Each nonstarting base Ars glyph awards 10, plus 6 for the
first learned glyph. A Bound Script and the first summon earn 14 and
18 respectively. Native portal creation earns 18 and the first
personally credited Chimera death earns 30.

A first paid personal cast awards 12. Subsequent grants use
`2 + min(4, floor(mana spent / 25))` for each personal spellbook
payment, up to 60 per five minutes. The first confirmed hit against a
hostile awards 14, then successful hits award 3 up to 45 per five minutes.
The first personally completed Apparatus recipe awards 14, the first
Magebloom Seed awards another 14, and each distinct output awards 6 once.
Apparatus completions also award 6 up to 60 per five minutes. A finished
native rite awards 16 for each first ritual kind, plus 5 per successful
completion up to 50 per five minutes.

Ars must first accept the cast, hit, ritual or recipe. The Apparatus and
Brazier associate their work with the accepting operator in block-entity
NBT so a normal chunk unload and reload preserves attribution.
Anonymous automation and rejected operations do not earn the player's
crafting or casting XP. Players must be online in survival to receive
live work credit. Adapt's normal permission, active-rank and skill
assignment checks apply to the benefits. Ars block mining supplies Forge's claim hooks
with a temporary player carrying the caster's UUID. AuramCore keeps the
real player bound to Adapt so eligible casts still award XP and the
personal proof can unlock adaptation ranks.

Earn the unlock yourself. Ranks I, II and III cost 3, 3 and 4 Knowledge
before modifiers. One power uses one Power slot, even at rank III.
Each rank keeps the earlier effects. Use Alt+Adapt to choose an action
and Ctrl+Adapt to mute prompts. Sneak+Adapt can change the action.

Returning players can open Skills, select a power marked **Review** and
choose **Keep rank** or **Full refund**. The effect waits for your choice.
The refund uses the recorded payment, not the price of a new purchase.

| Power and saved ID | Personal unlock | Control | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| Overdraw `auram:nouveoua/economy_of_form` | Spend mana on a spellbook cast. | Press Adapt with your book to toggle payments. Heart costs round up. At III, bind a jar and stay within 12 blocks. Pay 1 Source per missing mana first. | Pay 1 heart per 50 missing mana. Stop at 1 heart. | Set a health floor that Overdraw cannot cross. | Take the cost out of a prepared Source jar before spending hearts. |
| Living Margins `auram:nouveoua/living_margin` | Learn a new glyph beyond the starter set. | Save a page with Adapt, then fire a projectile from another page. Pay normal mana. For Touch heals, a friend within 5 blocks must crouch facing you. | Write a second spell that fires when the first misses. | Add a separate spell for a hit. | Let the follow-up pick a different target, such as a hurt ally. |
| Pocket Sunrise `auram:nouveoua/first_light` | Complete Sunrise. | Press Adapt with the book to toggle the lamp. The 8-block cone burns for 5 seconds. Aim at a block to hang the sun, then stay within 16 blocks. | Carry sunlight from a Sunrise ritual as a floating lamp. | Open the book to burn sun-sensitive mobs in a cone. | Hang the sun over a field to light it and wake daylight sensors. |
| Pedestal Chorus `auram:nouveoua/quickened_ring` | Finish an Apparatus recipe. | Press Adapt at the Apparatus with an offhand catalyst to copy. Clear the pedestals. Hold the book within 10 blocks. At II, link an Ender Chest. Pay normal item and Source costs. | Set out an Apparatus recipe from the book in one cast. | Have a familiar fetch the missing ingredients from a chest. | Give it a list of recipes to run as Source becomes available. |
| Familiar Relay `auram:nouveoua/keen_stroke` | Hit a hostile mob with a spell. | Press Adapt with your book within 12 blocks of your familiar. Cast a projectile within 10 seconds. The view ends when you shoot or put the book away. | Cast a spell from your familiar's position. | Send the familiar to a spot and aim through its eyes. | Trade places with it as the spell lands. |

## Supply tables

| Tier and earliest roll | Weighted entries |
| --- | --- |
| Scribe's Satchel, Common (`7AAE00000000F001`), Carry the First Gems | 4 Source Gems (6), 16 Sourcestone (5), 4 Blank Parchment (4), 2 Arcane Pedestals (4). The first gem precedes the roll. |
| Copperleaf Cabinet, Rare (`7AAE00000000F002`), Coax the First Magebloom | 8 Magebloom Fiber (6), 12 Source Gems (6), 3 Blank Threads (4), 1 Source Jar (3). The Apparatus and initial seed are already proven. |
| The Sealed Margin, Epic (`7AAE00000000F003`), Seal the Living Notebook | 1 Ring of Greater Discount (2), 1 Thread of Spell Power (3), 4 Magebloom Blocks (5), 32 Source Gems (6). The Archmage volume and completed trial are required first. |

Each random reward selects one entry and must be claimed. The seal also
gives one permanent Power, 24 Source Gems and 8 Fiber. The 16 supplemental
loading-screen notes live under
`minecraft/kubejs/assets/auram/tips/ars_nouveau/`.

## Quest ledger

| Notebook exercise | Prerequisites | Evidence | XP / Knowledge / Power | Parts and roll | Guide entry |
| --- | --- | --- | --- | --- | --- |
| An Open Notebook (`7AAE000000000100`) | — | `discovery` | 12 / 1 / 0 | — | `getting_started/spell_casting` |
| Write Your First Form (`7AAE000000000200`) | An Open Notebook | `book/novice` | 14 / 1 / 0 | — | `getting_started/spell_casting` |
| Pay in Mana (`7AAE000000000300`) | Write Your First Form | `cast` | 18 / 1 / 0 | — | `getting_started/spell_casting` |
| Set Out the Inks (`7AAE000000000400`) | Write Your First Form | `ars_nouveau:scribes_table` | 12 / 1 / 0 | — | `machines/scribes_block` |
| Learn a Glyph by Heart (`7AAE000000000500`) | Set Out the Inks | `glyph/glyph_light` | 18 / 2 / 0 | Blank Parchment ×2 | `glyphs_1/glyph_light` |
| Hit with a Written Spell (`7AAE000000000600`) | Pay in Mana | `combat` | 19 / 2 / 0 | — | `glyphs_1/glyph_harm` |
| Open the Second Volume (`7AAE000000000700`) | Pay in Mana | `book/apprentice` | 22 / 2 / 0 | — | `equipment/spell_books` |
| Give the Spell an Address (`7AAE000000000800`) | Learn a Glyph by Heart | `ars_nouveau:spell_parchment` | 12 / 1 / 0 | — | `machines/scribes_block` |
| Write on Steel (`7AAE000000000900`) | Give the Spell an Address | `ars_nouveau:enchanters_sword` | 15 / 1 / 0 | — | `equipment/reactive_enchantment` |
| Let a Turret Take a Turn (`7AAE000000000A00`) | Give the Spell an Address | `ars_nouveau:basic_spell_turret` | 16 / 2 / 0 | — | `automation/spell_turret` |
| Thread a Shot Through Glass (`7AAE000000000B00`) | Let a Turret Take a Turn | `ars_nouveau:spell_prism`, `ars_nouveau:spell_sensor` | 18 / 2 / 0 | — | `automation/spell_prism` |
| Copy the Workbook (`7AAE000000000C00`) | Open the Second Volume | `ars_nouveau:annotated_codex` | 15 / 1 / 0 | — | `equipment/annotated_codex` |
| Choose a Casting Instrument (`7AAE000000000D00`) | Write on Steel | `ars_nouveau:wand` | 14 / 1 / 0 | — | `equipment/wand` |
| Let a Gem Wake (`7AAE000000000E00`) | An Open Notebook | `ars_nouveau:imbuement_chamber` | 14 / 1 / 0 | — | `machines/imbuement_chamber` |
| Carry the First Gems (`7AAE000000000F00`) | Let a Gem Wake | `ars_nouveau:source_gem` | 15 / 1 / 0 | Common roll | `getting_started/obtaining_gems` |
| Start a Jar Line (`7AAE000000001000`) | Carry the First Gems | `ars_nouveau:source_jar`, `ars_nouveau:agronomic_sourcelink` | 16 / 2 / 0 | — | `source/agronomic_sourcelink` |
| Set a Direction for Source (`7AAE000000001100`) | Start a Jar Line | `ars_nouveau:relay`, `ars_nouveau:dominion_wand` | 16 / 2 / 0 | — | `source/relay` |
| Compare Four Kinds of Fuel (`7AAE000000001200`) | Set a Direction for Source | `ars_nouveau:volcanic_sourcelink`, `ars_nouveau:mycelial_sourcelink` | 18 / 2 / 0 | — | `source/volcanic_sourcelink` |
| Take the Long Way (`7AAE000000001300`) | Set a Direction for Source | `ars_nouveau:relay_warp` | 18 / 2 / 0 | — | `source/relay_warp` |
| Arrange the Working Ring (`7AAE000000001400`) | Carry the First Gems | `ars_nouveau:enchanting_apparatus`, `ars_nouveau:arcane_core`, `ars_nouveau:arcane_pedestal` | 18 / 2 / 0 | — | `machines/enchanting_apparatus` |
| Coax the First Magebloom (`7AAE000000001500`) | Arrange the Working Ring | `bloom` | 24 / 2 / 0 | Rare roll | `getting_started/apparatus_crafting` |
| Set Out Reusable Catalysts (`7AAE000000001600`) | Carry the First Gems | `ars_nouveau:water_essence` | 16 / 2 / 0 | — | `machines/imbuement_chamber` |
| Wear the Bloom (`7AAE000000001700`) | Coax the First Magebloom | `ars_nouveau:sorcerer_robes` | 18 / 2 / 0 | Magebloom Fiber ×4 | `armor/armor` |
| Dress the Alteration Table (`7AAE000000001800`) | Wear the Bloom | `ars_nouveau:alteration_table`, `ars_nouveau:blank_thread` | 17 / 2 / 0 | — | `armor/alteration_table` |
| Balance Recovery and Cost (`7AAE000000001900`) | Dress the Alteration Table | `ars_nouveau:lesser_discount_ring` | 17 / 2 / 0 | — | `getting_started/trinkets` |
| Kindle the Brazier (`7AAE000000001A00`) | An Open Notebook | `ars_nouveau:ritual_brazier` | 14 / 1 / 0 | — | `rituals/performing_rituals` |
| Turn the Sky to Dawn (`7AAE000000001B00`) | Kindle the Brazier | `ritual/ritual_sunrise` | 20 / 2 / 0 | — | `rituals/ritual_sunrise` |
| Learn a Familiar’s Script (`7AAE000000001C00`) | Kindle the Brazier | `bound` | 20 / 2 / 0 | — | `familiars/summoning_familiars` |
| Call Your First Familiar (`7AAE000000001D00`) | Learn a Familiar’s Script | `familiar` | 24 / 2 / 0 | — | `familiars/summoning_familiars` |
| Fold a Route through Stone (`7AAE000000001E00`) | Turn the Sky to Dawn | `portal` | 24 / 2 / 0 | — | `machines/warp_portal` |
| Call the Wilden (`7AAE000000001F00`) | Kindle the Brazier | `ars_nouveau:ritual_wilden_summon` | 16 / 2 / 0 | — | `rituals/ritual_wilden_summon` |
| Prepare Three Offerings (`7AAE000000002000`) | Call the Wilden | `ars_nouveau:wilden_spike`, `ars_nouveau:wilden_wing`, `ars_nouveau:wilden_horn` | 22 / 2 / 0 | — | `rituals/ritual_wilden_summon` |
| Claim a Chimera Victory (`7AAE000000002100`) | Prepare Three Offerings | `chimera` | 32 / 2 / 0 | — | `rituals/ritual_wilden_summon` |
| Bind the Archmage Volume (`7AAE000000002200`) | Claim a Chimera Victory | `book/archmage` | 32 / 3 / 0 | — | `equipment/spell_books` |
| Seal the Living Notebook (`7AAE000000002300`) | Bind the Archmage Volume, Coax the First Magebloom | `ars_nouveau:archmage_spell_book`, `combat`, `ritual/ritual_sunrise`, `familiar` | 48 / 3 / 1 | Source Gem ×24, Magebloom Fiber ×8, Epic roll | `getting_started/upgrades` |
| Hire a Starbuncle (`7AAE000000002400`) | Kindle the Brazier | `ars_nouveau:starbuncle_charm` | 16 / 1 / 0 | — | `automation/starbuncle_charm` |
| File a Shelf of Inventories (`7AAE000000002500`) | Hire a Starbuncle | `ars_nouveau:storage_lectern` | 16 / 2 / 0 | — | `machines/storage_lectern` |
| Teach a Book to Walk (`7AAE000000002600`) | File a Shelf of Inventories | `ars_nouveau:bookwyrm_charm` | 17 / 2 / 0 | — | `machines/bookwyrm_charm` |
| Grow a Whirlisprig Garden (`7AAE000000002700`) | Hire a Starbuncle | `ars_nouveau:whirlisprig_charm` | 15 / 1 / 0 | — | `automation/whirlisprig_charm` |
| Show a Drygmy the Menagerie (`7AAE000000002800`) | Hire a Starbuncle | `ars_nouveau:drygmy_charm` | 15 / 1 / 0 | — | `automation/drygmy_charm` |
| Leave a Job for a Wixie (`7AAE000000002900`) | Hire a Starbuncle | `ars_nouveau:wixie_charm` | 15 / 1 / 0 | — | `automation/wixie_charm` |
| Brew into a Jar Line (`7AAE000000002A00`) | Leave a Job for a Wixie | `ars_nouveau:potion_jar`, `ars_nouveau:potion_melder` | 17 / 2 / 0 | — | `machines/potion_melder` |
| Give a Golem a Crystal Bench (`7AAE000000002B00`) | Teach a Book to Walk | `ars_nouveau:amethyst_golem_charm` | 17 / 2 / 0 | — | `automation/amethyst_golem_charm` |
| Draw the View from Elsewhere (`7AAE000000002C00`) | Fold a Route through Stone | `ars_nouveau:scryers_oculus`, `ars_nouveau:scryers_crystal` | 16 / 2 / 0 | — | `machines/scryers_oculus` |
| Keep a Landing in Mind (`7AAE000000002D00`) | Turn the Sky to Dawn | `ars_nouveau:ritual_flight` | 17 / 2 / 0 | — | `rituals/ritual_flight` |
| Set the Garden’s Hours (`7AAE000000002E00`) | Turn the Sky to Dawn | `ars_nouveau:ritual_harvest`, `ars_nouveau:ritual_overgrowth` | 18 / 2 / 0 | — | `rituals/ritual_harvest` |
| Keep an Orchard Ledger (`7AAE000000002F00`) | An Open Notebook | `ars_nouveau:red_archwood_sapling`, `ars_nouveau:blue_archwood_sapling` | 14 / 1 / 0 | — | `resources/archwood` |

- Seal and standard exercises award 562 Nouveoua XP, 52 Knowledge and 1 permanent Power.
- Electives award 295 Nouveoua XP, 28 Knowledge and 0 permanent Power.

## Rendered Journal

The muted background client used Forge 47.4.10 with the shipped Ars Nouveau
and Adapt versions. A fresh Journal hid the chapter until the selected Book
of Holding opened the Worn Notebook. The welcome then showed the available
exercises while the seal stayed hidden. For the layout captures alone, the
fixture staged completed exercises to expose the entire tree with editing
off. It verified the Nouveoua reward name and spellbook item icon, the
“below” task tooltip, and the teal and lavender styles. Tips registered
16 Notebook notes and 81 existing entries. The integrated fixture reported
a Forge configuration exception during shutdown, after the capture and save.

- [Fresh welcome](arsnouveau/welcome.jpg)
- [Chapter fit to view](arsnouveau/overview.jpg)
- [Apparatus branch at playing zoom](arsnouveau/apparatus.jpg)
- [Magebloom task, notes, and rewards](arsnouveau/detail.jpg)

## Dedicated Forge verification before the redesign

In the isolated 4.12.7 and Adapt 3.0.1 fixture, a plain Notebook, a selected
Akashic copy in the offhand, an early craft, and existing Imbuement Chamber
stock could each reveal the chapter. A generic book, Sourceberries and an
unselected inventory guide kept it hidden. A real spell mined blocks and
credited XP from actual mana payments. An empty mana pool earned no
credit. The real Adapt profile stayed bound through the mining event.

The fixture used a real Glyph of Light, landed hostile spell damage, paid
all four Apparatus pedestals, ran Sunrise and used the native familiar
summon. A rejected Apparatus recipe left no receipt. The earned effects
were checked at all three ranks and disabled. The augmented Wilden ritual
spawned a Chimera, which went through every phase and awarded its receipt
only after the player's finishing hit. The advanced volume checks used
the native inventory criteria with provisioned books.

The reward run staged unrelated possession exercises, submitted the real
fieldwork to FTB, claimed a correct weighted result from each tier, and
verified separate teammate eligibility and one-time Knowledge and Power.
Dedicated restart preserved the assignment, purchased rank, completed
entry and personal Power claim. A deliberately unassigned player stayed
unassigned. All 127 AuramCore unit tests passed.
