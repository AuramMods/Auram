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
