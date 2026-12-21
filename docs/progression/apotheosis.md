# Apotheosis progression in Auram

## Installed version and references

Auram installs Apotheosis 1.20.1-7.4.8 with Forge, Placebo 8.6.3, Apothic
Attributes 1.3.7, and Patchouli 84.1. The installed Apotheosis jar has
SHA-256 `5ed8c17cf62837bb649d1054e3e4fe93c4d9bdec98fe9f332e2637a260da30da`.
Its SHA-512 matches the published Forge file. The Source Archive and
the `1.20` branch identify revision
`785d26e1f755bdcd97351b33f203cb9d9a33948a`.
[Published Forge artifact](https://modrinth.com/mod/apotheosis/version/tT3CLYvK) ·
[Exact upstream source](https://github.com/Shadows-of-Fire/Apotheosis/tree/785d26e1f755bdcd97351b33f203cb9d9a33948a) ·
[Source archive](https://www.curseforge.com/minecraft/mc-mods/apotheosis/files/6461961)

The Chronicle of Shadows is `patchouli:guide_book` with
`"patchouli:book": "apotheosis:apoth_chronicle"`. Its model is
`apotheosis:book`. Auram disables the native first-join gift in
`minecraft/config/apotheosis/apotheosis.cfg` and adds the Chronicle to
the Akashic Tome in `minecraft/scripts/tome.zs`. The configured morph is
the same guide stack with Akashic’s identifying tags. All six native
modules are enabled. The English Chronicle has 114 entries under
`assets/apotheosis/patchouli_books/apoth_chronicle/en_us/entries`.
The jar has no Tips resources.

| Chronicle section | English entries | Main references |
| --- | ---: | --- |
| Enchanting | 48 | Levels 1–30, 30–60, 60–80, 80–100, Enchanting Stats and Power, Infusion, the item/slot/power/weight screenshots in The Info Menu, Enchantment Library, Filtering, Scrapping, Anvil Splitting and Obliteration |
| Adventure | 41 | Affixes, Rarities, Salvaging, Gems, Gem Cutting, Reforging, Augmenting, boss dungeons, invading bosses, and rogue spawners |
| Potion | 15 | Brewing ingredients, potion effects, the charm grid, the Curios note, and Unbreakable Charms |
| Spawner | 4 | Silk harvesting, Capturing, the modifier table, and individual stat meanings |
| Garden | 4 | Cactus, Sugar Cane, Bamboo, and Ender Lead |
| Village | 2 | Fletching and Wandering Trader |

## Research before authoring

### Enchanting and shelves

A visible enchant offer shows the level requirement and lapis cost. Each
point of Eterna contributes two levels to the maximum offer and each
shelf can cap its contribution. Quanta governs the random power range.
Rectification narrows the lower side of that range. Arcana reweights
rarities and can guarantee at least two choices at 25% and three at 75%.
Enchantability contributes Arcana in this version. Sightshelves add
preview clues. The question-mark panel has the per-slot breakdown,
possible enchantments, compatibility and the power range.

The standard first stage is 15 valid Bookshelves for level 30. Low-end
stat tools include Candles, Skulls, Amethyst Clusters, Beeshelves,
Melonshelves, and Stoneshelves. Sparkly blocks can have small specific
contributions and need valid shelf positions. The Hellshelf is a
generated recipe (six Nether Bricks, Blaze Rod, tagged bookshelf, Potion
of Regeneration). The generated Seashelf is six Prismarine Bricks, Water
Bottle, tagged bookshelf, and Pufferfish. A typical setup mixes ordinary
and specialty shelves before infusing the first one in the third slot.

| Infusion or station | Exact installed requirements and evidence |
| --- | --- |
| Infused Hellshelf | Hellshelf, at least 22.5 Eterna and 30 Quanta. The glowing/blazing upgrades use that result. See `enchanting/infused_hellshelf` and the generated recipes in `EnchModule.init`. |
| Infused Seashelf | Seashelf, at least 22.5 Eterna, 15 Quanta, 10 Arcana. The Crystal upgrade uses Prismarine Crystals. The Heart upgrade uses a Heart of the Sea and Prismarine Shards. The Filtering shelf accepts up to six single-enchantment books. |
| Deepshelf | Dormant Deepshelf (six tagged Deepslate and three books), at least 30 Eterna, 40 Quanta, 40 Arcana. Echo Shards and Candles make the Echoing version. Sculk and Soul Lantern make the Soul-Touched version. Either route can reach a Sculkshelf using a Warden Tendril, Sculk Catalyst, and Sculk. The Warden loot modifier supplies the tendril. |
| Endshelf | Infuse Dragon’s Breath at 40+ Eterna, 15–25 Quanta, and 60+ Arcana to get three Infused Dragon’s Breath. Craft with End Stone Bricks, a tagged bookshelf, and an Ender Pearl. Pearl Endshelves use End Rods and pearls. The Draconic Endshelf requires a Dragon Head, an Endshelf, and five Ender Pearls. Its stat definition allows the 50 Eterna used by a level-100 table. |
| Enchantment Library | Four Ender Chests, four tagged infused shelves, and an Enchanting Table. It accepts enchantments up to XVI. Click to remove one level or shift-click to withdraw as many as allowed, up to the highest level that was deposited. The upgraded Library of Alexandria reaches XXXI and preserves data through its infusion at exactly 50 Eterna, 45–50 Quanta, and exactly 100 Arcana. |
| Unbreakable Potion Charm | Infuse the real charm at exactly 50 Eterna, 8.5–13.5 Quanta, and 32.5–37.5 Arcana. This is a different table setup from the Library of Alexandria. |
| Scrapping and extraction | Eight books around an Anvil produce eight Tomes of Scrapping. Scrapping destroys the donor and keeps roughly half its enchantments, rounded up. Superior Scrapping keeps all and still consumes the donor. Extraction keeps both. The superior infusion uses 22.5+ Eterna, 25–50 Quanta, 35+ Arcana. Extraction uses 30+ Eterna, 25–75 Quanta, 45+ Arcana. |
| Other utilities | A normal Cobweb strips enchantments in an anvil. A Prismatic Cobweb strips curses. Deepshelf of Arcane Treasures makes treasure enchantments eligible. Typed tomes limit the enchantment pool. Anvils with Splitting separate a multienchantment book when dropped onto it. Obliteration turns a single-enchantment book into two books a level lower. Infusion also handles honey-bottle XP, an Inert Trident and a bounded golden-carrot example. |

These thresholds come from `data/apotheosis/recipes/enchanting`, generated
recipes in `EnchModule.init`, and the individual blocks in
`data/apotheosis/enchanting_stats`. Some JEI recipes are generated
during setup and therefore have no standalone JSON file in the jar.
In `ApothEnchantmentMenu.clickMenuButton`, the native boolean can also
mean the menu accepted a button. The actual paid operation changes the
input, consumes lapis and triggers the extended enchant criterion with
level, Eterna, Quanta, Arcana and Rectification. Its native advancements
record actual level-30/60/80/100 results and several stat combinations.
The 30–100 labels are offer levels, not quantities of Eterna.

### Adventure, affixes and gem work

Normal loot, bosses, existing chests and Wandering Trader offers are
separate provenance routes. Pack adventure defaults use 7.5% random
affix equipment, 4.5% gem drop chance and a 33 percentage-point boss
gem bonus before native eligibility checks. The allowed rarity ladders
are dimension-specific. The Overworld normal affix conversion range
ends at Rare, Nether and Twilight Forest at Epic, and End at Mythic.
Bosses use the installed boss tables. A real boss has a native
`apoth.boss` entity marker and its signature drop has `apoth_boss`
on the item. Named minibosses and brutal or swarm spawners are separate
encounters. Current structures, possible loot, and names come from the
installed data, not a future Apocalypse-tier release.

| Operation | Installed cost and proof |
| --- | --- |
| Inspect gear | Common/Uncommon largely add stats, with sockets possible at Uncommon. Rare and higher can add effects and durability affixes. A colored item name alone does not establish an affix. The native inventory predicates inspect affix, rarity, source, socket or gem data. |
| Salvage | Crushed gems produce Gem Dust. The Salvaging Table uses three copper ingots, an Iron Pickaxe, Smithing Table, Iron Axe, two Gem Dust, and a Lava Bucket. Its native outputs depend on known recipes, rarity, and equipment condition. Salvage common through Mythic gear for the matching material. Horse armor has an independent reclaim recipe. Actual work supplies nonempty outputs. |
| Reforge | The Simple Reforging Table uses an iron ingot, two Gem Dust, Enchanting Table and three Smooth Stone. It supports Common to Rare. Upgrading it costs a Netherite Ingot, two Epic materials and three Nether Bricks. Each choice charges one, two or three times the rarity's base level, material and sigil costs. Common uses two levels, one material and no sigil for the first option. Mythic uses 50 levels, two materials and five sigils. The native result slot consumes real ingredients when taken. |
| Socket, add or withdraw | Smith at the native table with an eligible gem and empty socket. A Unique gem cannot be repeated within the same piece. Sigils of Socketing can bring equipment to the recipe’s three-socket cap. A Sigil of Withdrawal returns the socketed gems and keeps the item. A matching preview is not paid work. `SocketingRecipe.assemble` is previewable and `WithdrawalRecipe.onCraft` runs on actual take. |
| Cut gems | Two copies of the same gem at the same rarity are required. Each cut consumes `1 + 2 × current rarity ordinal` Gem Dust, plus 3 materials of the same grade, 1 from the next grade, or 9 from the previous grade. Each gem has its own maximum grade. The button consumes the inputs before emitting its native criterion, replacing the first Gem Cutting Table slot with the improved gem. |
| Augment | The other late station uses a Nether Star, two Godforged Pearls, an Enchanting Table and three Polished Blackstone. One Enhancement Sigil rerolls a selected affix within type, and two upgrade that affix's internal step by 0.25, subject to the native cap. The native menu consumes actual sigils and only edits the selected affix. |

The Ancient loot rarity has a zero stock roll weight and no normal
reforging recipe. Ancient *gems* are playable through the Gem Cutting
Table for gem types that support it. The Endersurge gem is unique, appears
in the End at Epic or higher, and defines bonuses through Ancient.
Auram’s quarry recipe consumes precisely the Ancient Endersurge gem.
See `minecraft/scripts/quarry.zs`, `gems/the_end/endersurge.json`,
`rarities/ancient.json` and `GemCuttingMenu.RarityUpgrade`.
The progression account must distinguish these from ordinary Ancient gear.
The pack also has Apothic Equipment, Apothic Materials, Apothic
Amendments, Supplementaries compatibility and mutant head support.
They can add candidate gear, supplies and stat sources. JEI and actual
server recipes are authoritative when those optional sources overlap.

### Spawners, potions, villages and garden

The native Spawner block can be silk-harvested at level I in Auram.
The configured durability charge is 100. The dropped spawner carries
its block-entity data. Use an eligible Spawn Egg to change its creature.
Capturing gives 0.4% per level on compatible mob deaths. The installed
`spawner.cfg` can prohibit particular creature IDs. Variants from combat
autofarms and automatically produced eggs are separate from player
Capturing.

The spawner accepts a modifier in either hand and consumes it only
when a stat changes. Sugar reduces minimum delay by ten and Clocks
reduce maximum by ten, both to twenty ticks. Fermented Spider Eye adds
one spawn count (cap 16), Ghast Tear adds two nearby entities (cap 32),
Prismarine Crystals add two player range (cap 48), and Blaze Rod adds
one spawn range (cap 32). Comparator enables redstone control, Soul
Lantern ignores light, Chorus Fruit enables No AI, Nether Star ignores
players, Turtle Egg enables baby mobs, and Wool silences them. Dragon
Egg ignores other conditions. Many operations accept Quartz in the
other hand for a reversed action while retaining the Quartz. The
individual recipe JSON, native table caps and visible resulting stats
are better proof than mere possession of the modifier.

The Potion module's native mixes include Awkward plus Mushroom Stew
for Haste, Golden Apple for Absorption, Shulker Shell for Resistance,
Experience Bottle for Ancient Knowledge, Sweet Berries for Vitality,
and Lucky Rabbit’s Foot for Luck. Inversions cover Mining Fatigue,
Sundering, and Grievous Wounds. Wither uses the registered Skull
Fragment if available, or a Wither Skeleton Skull. Stock Redstone and
Glowstone commonly change length and strength. The Flying chain starts
with Slow Falling plus Fermented Spider Eye to make Levitation, then
Popped Chorus Fruit. Later Redstone steps add duration. Some of these
mixes are registered directly by `PotionModule`. The charm grid uses
three identical drinkable single-effect potions across the middle and
six Blaze Powder across the other rows. Active charms replenish the
effect in intervals and spend durability. Auram allows inventory use
and the Curios charm route.

A Fletching Table opens a native crafting menu. Flint, Stick and
Feather make six plain arrows. Iron Ingot or Obsidian substitutes for
Flint and makes six Broadhead or Obsidian Arrows. A Fire Charge,
Gunpowder and plain Arrow make one Explosive Arrow. There are
iron and diamond-pickaxe ammunition recipes for 12 and 24 Mining
Arrows. The native result slot consumes its crafting matrix on take.
Pack settings permit underground Wandering Traders, keep the usual
generic/rare offers and enable explosive arrow block damage. The
trade data also adds Apotheosis affix offers. Inspect the actual
trader or register a paid native exchange. A visible offer is a preview.

Garden config uses cactus height five, bamboo setting 32, and sugar
cane setting 255. In this implementation values above 32 pick the
uncapped column code for reeds. Bamboo's final height still varies.
Cactus and cane may be composted. The Ender Lead is a generated
shapeless recipe using an Ender Pearl, Lead, and Gold Ingot. Use it
on an animal to store its serialized data, then release it at a valid
block face. The native release spends durability from its 15 uses.

### Native receipt candidates

- Enchanting has persisted native result advancements and actual
  `ApothEnchantmentMenu` payment. Exact output identity can distinguish
  infusion results, native XP bottles and converted shelf families.
- Adventure persists affix and gem rarity, provenance, socketed gem
  count and the native Gem Cut advancements. A resultant augmented
  item usually has no personal operator receipt by itself. Native
  Reforging, Salvaging, Augmenting and paid Smithing are useful hooks.
- Apotheosis Spawner checkouts can use the native modifier trigger,
  spawner loot and individual persisted stat criteria. A new change
  compares the accepted modifier or actual tile stats. Repeated empty
  clicks leave no result. Regional farming with an unidentified
  automated operator does not establish personal work.
- Potion Charm inventory ticks and Curios share the actual effect
  application path. Credit actual accepted refresh or a paid craft.
  Use a completed result in the Fletching menu and an actual native
  Ender Lead release in the other two modules. An arbitrary vanilla
  plant pickup says little about the Garden extension.

## Apotheology design

The skill ID is `auram:apotheology`. The icon is Apotheosis’ Sigil of
Rebirth and the accent is Chronicle violet `#9D7ADF`. First contact can
come from holding the exact Chronicle, choosing it in the Akashic Tome,
crafting identifiable native equipment, obtaining an affixed item or
gem, or completing a real Apotheosis action. The server reconciles what
the mod records in its native advancements, crafting statistics and
gear data. The entry gate is personal. FTB completion is shared and
each member claims their own Adapt XP and Knowledge after enrolling.

The Journal presents six branches around an intake. The library follows
a shelf route from level 30 to 100. Nether and sea infusions offer two
independent routes through the first shelf upgrade. Deep Dark and End
materials open the advanced table, followed by optional archive,
extraction, curse, and alternate stat targets. Adventure separates the
field branches from the salvage, reforging, and gem benches. A fully
paid Mythic reforge, an augmentation and an Ancient cut demonstrate
master relic work. Spawners split into retrieval, controlled farms,
and Capturing. Potions split into brewing, ordinary charm use and
late infusion. Village and garden paths teach Fletching, merchant
exchange, tall crops and actual animal transport. A player with an old
enchanting setup can start the other branches independently.

Earn each unlock yourself, even with the Journal closed. A prior personal unlock counts for the same save key. Ranks add to one another and cost 3, 3 and 4 Knowledge before modifiers. Each power uses 1 Power in total. The old bonuses no longer apply.

Press Adapt for the action shown. Alt + Adapt cycles choices. Ctrl + Adapt mutes the prompt. Sneaking changes specific actions. Unless stated otherwise, powers add no cooldown. Tips: `minecraft/kubejs/assets/auram/tips/apotheosis/`.

- **Held Offer** (`auram:apotheology/economical_inscription`): Enchant at the table. Inspect a new offer, close the table, then aim at it and press Adapt holding 1, 2 or 3 lapis to pin that row. Repeat to clear. Keep the original Eterna or higher and the same enchanting seed. II lists shelves whose removal would break the pin. III accepts another compatible item. Pay the table’s current XP and lapis price.
- **Heirloom** (`auram:apotheology/reclaimers_eye`): Salvage rarity material. At a Salvaging Table hold an unsocketed donor with matching gear of the same rarity offhand. Sneak + Adapt cycles trades. Adapt consumes the donor to transfer an affix instead of taking scrap. II keeps it through the next paid reforge. III lets you replace a different affix with one from a second donor after that reforge.
- **Split Setting** (`auram:apotheology/gemcutters_hand`): Cut a gem. At a Gem Cutting Table hold socketed gear with a spare gem offhand. Adapt spends the gem to give one socket a second facet. Press Adapt away from the table to flip it. II lets you use Sneak + Adapt to switch on draw or shield raise. III flips all equipped pairs together.
- **Keeper's Bell** (`auram:apotheology/spawner_handling`): Silk Touch a spawner. Aim a bell at it and press Adapt to pause or wake it. Stay within 32 blocks. II adds a limit of 3 mobs within 8 blocks. III lets you link up to 6 spawners with Sneak + Adapt. Press Adapt into the air to start a wave from each room in turn. Kill the batch to advance.
- **Potion Reflex** (`auram:apotheology/measured_draught`): Use a Potion Charm. Press Adapt with a disabled charm to cycle fire, fall, health loss and off. Each trigger costs normal charm wear. II lets you aim at a friend to protect them instead. They press Adapt to accept and stay within 8 blocks. III lets you hold a second disabled charm offhand during setup. It fires when the first effect ends.
- **Trick Fletching** (`auram:apotheology/fletchers_batch`): Fletch arrows. At a Fletching Table press Adapt with an arrow and string offhand. Shoot it with a bow, then sneak under the embedded arrow to climb for up to a minute. II accepts an iron nugget instead of string to pin a grounded monster for 5 seconds. III lets you sneak at either end of two rope shots up to 32 blocks apart to ride between them. Even Infinity spends the arrow.

Paid work and field discoveries provide the main XP. One-time proofs
record the work, the Journal opens the next routes, and repeat activity
uses existing per-player limits. The foundational draw follows the
first actual salvage. The Rare draw follows a paid reforge and a working
socket. The Epic draw follows master relic work. Separate late successes
in the library or in the field get fixed native materials appropriate to
their routes.

## Manual reward tables

Each table is a single weighted draw. The Journal also pays modest
one-time Adapt XP and Knowledge. The two advanced capstones each
have one manual permanent Power reward.

| Tier | First awarding quest | Contents and weights |
| --- | --- | --- |
| Common · Salvager’s Drawer (`7AB200000000F001`) | Sort the Salvage | Gem Dust ×4 (5), Common material ×3 (4), Gem-Fused Slate ×8 (4), Copper Ingots ×6 (3) |
| Rare · Relic Workshop Stock (`7AB200000000F002`) | Carry a Rare Pattern | Sigils of Rebirth ×8 (5), Rare material ×3 (4), Gem Dust ×10 (6), Uncommon material ×6 (4) |
| Epic · Master Relic Reserves (`7AB200000000F003`) | Record a Master Relic | Sigils of Enhancement ×6 (5), Mythic material ×3 (3), Epic material ×6 (4), XP Bottles ×32 (3) |

The Common draw replenishes basic salvage materials after a paid return.
The Rare draw follows native socketing and a paid Rare reforge. Its highest
rarity material matches the player’s current bench. Master Relic asks for
a paid Mythic reforge, a single-affix augmentation, and an Ancient gem
upgrade. It guarantees four Enhancement Sigils and twelve Gem Dust.
The Archive of Alexandria capstone guarantees three Infused Dragon’s
Breath and one Extraction Tome. All table entries are reusable.

## Gameplay XP and personal evidence

| Activity | Paid result or observation | First XP | Repeat XP and five-minute limit |
| --- | --- | --- | --- |
| Open the Chronicle | Exact held tome variant, starter gear, native affix discovery, or verified work | 13 | — |
| Native gear discovery | Persisted progression, affix provenance and rarity, or a valid gem | 12 per milestone | — |
| Paid enchanting | Native extended result trigger after the table applies the chosen result and consumes lapis | 14 plus recorded native level or stat milestones | 3 up to 48 |
| Infusion | Same paid table operation through the Infusion branch, with exact resulting identity | 18, plus 13 per recognized output, 27 for Unbreakable Charm | Part of enchanting |
| Craft or install equipment | Recognized native craft or installation. Craft receipts record source XP and both paths can complete hardware proof | 8 per craft type | 1 up to 30 |
| Salvage | Nonempty native result from a consumed accepted stack, with an extra receipt for actual rarity material | 12 and 15 for rarity reclaim | 2 up to 38 |
| Cut a gem | Native button accepts its inputs and returns a higher gem. A separate receipt records Ancient | 18 and 26 for Ancient | 3 up to 38 |
| Reforging and Augmenting | Real consumed base item for Reforging, or consumed Enhancement Sigils after a mutation. Rare and Mythic have their own reforge receipts | 19 for Reforging, 19 Rare, 27 Mythic, and 24 Augmenting | 4 up to 42 for Reforging and 4 up to 32 for Augmenting |
| Smithing a socket | Native smithing take for adding a gem, creating another socket, or returning existing gems | 16 per operation | 2 up to 28 |
| Bosses and trade | Defeat of an actual marked Apotheosis boss, Warden work after enrollment, or an affixed exchange with a Wandering Trader | 26, 22, and 18 | 5 up to 45 for bosses and 3 up to 18 for trade |
| Spawner | Native Silk Touch harvest, applied modifier, accepted egg species change, native Capturing drop | 18, 15, 19, 20, with extra native stat receipts | 2 up to 24 for pickup, 2 up to 32 for modifiers, 3 up to 24 for Capturing |
| Brewing and charms | Take a completed native potion from a brewing stand, or receive an actual effect refresh from an enabled charm | 13 for brewing with extra receipts for its families, 16 for a charm | 2 up to 26 for brewing, 2 up to 32 for charms |
| Fletching | A paid result in the native Fletching Table | 15, plus crafted ammunition evidence | 2 up to 28 |
| Animal transport | Native Ender Lead capture or successful animal spawn on release | 12 and 16 | 3 up to 24 for release |

The native server records personal receipts in the player's persisted
data and uses Adapt for earning and spending. Its `field/adventure`
proof accepts either an acquired affix or a valid gem. Login can read
exact native advancements and crafting statistics. Existing players
can also show a native starter shelf, station, charm or lead, or expose
a recognized item through gameplay. Earlier versions did not persist the
player responsible for most paid bench operations, so those specific
receipts come from work under this release.

The six powers keep their 16×16 icons and save keys. Fletching recipes
give their normal output. To make a trick arrow, spend string or an iron
nugget at the table after crafting the arrow.

## Quest ledger

| Order | Dependencies | Personal proof or hardware | XP / Knowledge / Power | Supplies | Reference |
| --- | --- | --- | --- | --- | --- |
| Open the Chronicle (`7AB2000000000100`) | — | `discovery` | 12 / 1 / 0 | — | Apoth Chronicle and Auram’s tome recipe |
| Pay for the First Inscription (`7AB2000000000200`) | Open the Chronicle | `work/enchant` | 15 / 2 / 0 | — | Enchanting Table · Power and Info |
| Raise the Ordinary Library (`7AB2000000000300`) | Pay for the First Inscription | `table/30` | 17 / 2 / 0 | — | Levels 1–30 and enchanting/30ench |
| Read the Three Meters (`7AB2000000000400`) | Pay for the First Inscription | `table/stats` | 14 / 2 / 0 | — | Enchanting Stats and enchanting/enchanting_stats |
| Raise the Lower Bound (`7AB2000000000500`) | Read the Three Meters | `apotheosis:rectifier` | 14 / 2 / 0 | — | Enchanting Stats and rectifier.json |
| Narrow the Selection (`7AB2000000000600`) | Pay for the First Inscription | `apotheosis:weapon_tome`, `apotheosis:pickaxe_tome` | 13 / 2 / 0 | — | Chronicle of Shadows · Tomes |
| Bring Back a Hellshelf (`7AB2000000000700`) | Raise the Ordinary Library | `apotheosis:hellshelf` | 14 / 2 / 0 | — | EnchModule.init and Levels 30–60 |
| Infuse the Hellshelf (`7AB2000000000800`) | Bring Back a Hellshelf | `infusion/infused_hellshelf` | 20 / 3 / 0 | — | enchanting/infused_hellshelf |
| Choose Fire or Glowstone (`7AB2000000000900`) | Infuse the Hellshelf | `apotheosis:glowing_hellshelf`, `apotheosis:blazing_hellshelf` | 15 / 2 / 0 | — | Generated Hellshelf upgrade recipes |
| Bring Back a Seashelf (`7AB2000000000A00`) | Raise the Ordinary Library | `apotheosis:seashelf` | 14 / 2 / 0 | — | EnchModule.init and Levels 30–60 |
| Infuse the Seashelf (`7AB2000000000B00`) | Bring Back a Seashelf | `infusion/infused_seashelf` | 20 / 3 / 0 | — | enchanting/infused_seashelf |
| Shape the Ocean Shelves (`7AB2000000000C00`) | Infuse the Seashelf | `apotheosis:crystal_seashelf`, `apotheosis:heart_seashelf` | 15 / 2 / 0 | — | Generated Seashelf upgrade recipes |
| Blacklist an Enchantment (`7AB2000000000D00`) | Infuse the Seashelf | `apotheosis:filtering_shelf` | 16 / 2 / 0 | — | enchantment utility · Filtering |
| Put Sixty Levels to Work (`7AB2000000000E00`) | Raise the Ordinary Library | `table/60` | 22 / 3 / 0 | — | Chronicle · Levels 30–60 and enchanting/60ench |
| Wake a Dormant Deepshelf (`7AB2000000000F00`) | Put Sixty Levels to Work | `infusion/deepshelf` | 20 / 3 / 0 | — | enchanting/deepshelf |
| Collect the Echo in the Dark (`7AB2000000001000`) | Wake a Dormant Deepshelf | `apotheosis:echoing_deepshelf` | 14 / 2 / 0 | — | echoing_deepshelf.json |
| Make a Soul-Touched Shelf (`7AB2000000001100`) | Wake a Dormant Deepshelf | `apotheosis:soul_touched_deepshelf` | 14 / 2 / 0 | — | soul_touched_deepshelf.json |
| Take the Warden Tendril (`7AB2000000001200`) | Wake a Dormant Deepshelf | `apotheosis:warden_tendril` | 22 / 3 / 0 | — | WardenLootModifier and Levels 60–80 |
| Build a Sculk Shelf (`7AB2000000001300`) | Take the Warden Tendril | `table/80` | 22 / 3 / 0 | — | Two Sculkshelf recipes and enchanting/80ench |
| Leave Room for Treasure (`7AB2000000001400`) | Wake a Dormant Deepshelf | `apotheosis:treasure_shelf` | 17 / 2 / 0 | — | treasure_shelf.json and Chronicle · Treasure |
| Stabilize Dragon’s Breath (`7AB2000000001500`) | Build a Sculk Shelf | `infusion/infused_breath` | 23 / 3 / 0 | — | enchanting/infused_breath |
| Survey the Outer End (`7AB2000000001600`) | Stabilize Dragon’s Breath | `apotheosis:endshelf`, `apotheosis:draconic_endshelf` | 24 / 3 / 0 | — | Endshelf recipe and EnchModule.init |
| Shape a Hundred-Level Inscription (`7AB2000000001700`) | Survey the Outer End | `table/100` | 27 / 4 / 0 | — | enchanting/100ench |
| Bank the Spare Books (`7AB2000000001800`) | Put Sixty Levels to Work | `apotheosis:library` | 14 / 2 / 0 | — | library.json and Enchantment Library |
| Found the Archive of Alexandria (`7AB2000000001900`) | Shape a Hundred-Level Inscription, Bank the Spare Books | `infusion/ender_library` | 33 / 5 / 1 | Infused Dragon's Breath ×3, Tome of Extraction ×1 | enchanting/ender_library |
| Recover an Unwanted Enchant (`7AB2000000001A00`) | Infuse the Hellshelf | `apotheosis:scrap_tome` | 14 / 2 / 0 | — | Chronicle · Scrapping and generated scrap_tome |
| Preserve the Donor (`7AB2000000001B00`) | Bank the Spare Books | `infusion/extraction_tome` | 18 / 3 / 0 | — | enchanting/extraction_tome |
| Separate a Curse (`7AB2000000001C00`) | Read the Three Meters | `apotheosis:prismatic_web` | 14 / 2 / 0 | — | Chronicle · Cobwebs |
| Read the Mark of an Affix (`7AB2000000001D00`) | Open the Chronicle | `field/adventure` | 14 / 2 / 0 | — | Chronicle · Affixes and Gems |
| Find a Marked Cache (`7AB2000000001E00`) | Read the Mark of an Affix | `field/cache` | 14 / 2 / 0 | — | AdventureConfig and affix/chests |
| Follow the Invasion Signal (`7AB2000000001F00`) | Read the Mark of an Affix | `field/boss` | 21 / 3 / 0 | — | Chronicle · Boss Dungeons and Invading Bosses |
| Keep a Boss Trophy (`7AB2000000002000`) | Follow the Invasion Signal | `field/trophy` | 19 / 3 / 0 | — | ApothBoss and affix/boss |
| Compare the Gem Families (`7AB2000000002100`) | Read the Mark of an Affix | `field/gem` | 14 / 2 / 0 | — | Chronicle · Gems and affix/gem |
| Crush a Spare Gem (`7AB2000000002200`) | Compare the Gem Families | `apotheosis:gem_dust` | 15 / 2 / 0 | — | Chronicle · Gem Dust |
| Sort the Salvage (`7AB2000000002300`) | Crush a Spare Gem | `work/salvage`, `work/reclaim` | 18 / 3 / 0 | Common roll | salvaging table recipe and native salvage intake |
| Compare the Reclaim Yield (`7AB2000000002400`) | Sort the Salvage | `apotheosis:common_material`, `apotheosis:uncommon_material` | 14 / 2 / 0 | — | salvaging common and uncommon recipes |
| Cut the First Matched Pair (`7AB2000000002500`) | Sort the Salvage | `work/cut` | 20 / 3 / 0 | — | GemCuttingMenu.RarityUpgrade |
| Fill a Real Socket (`7AB2000000002600`) | Compare the Gem Families | `work/socket` | 19 / 3 / 0 | — | SocketingRecipe and native Smithing result |
| Open Another Socket (`7AB2000000002700`) | Fill a Real Socket | `work/socket_space` | 17 / 2 / 0 | — | add_sockets.json and sigil_of_socketing.json |
| Withdraw the Gem Intact (`7AB2000000002800`) | Fill a Real Socket | `work/withdraw` | 17 / 2 / 0 | — | WithdrawalRecipe.onCraft |
| Pay for the First Reforge (`7AB2000000002900`) | Sort the Salvage | `work/reforge` | 19 / 3 / 0 | — | Simple table, ReforgingMenu and common recipe |
| Carry a Rare Pattern (`7AB2000000002A00`) | Pay for the First Reforge, Fill a Real Socket | `reforge/rare` | 21 / 3 / 0 | Rare roll | reforging/rare.json |
| Build the Full Reforging Table (`7AB2000000002B00`) | Carry a Rare Pattern | `apotheosis:reforging_table` | 23 / 3 / 0 | — | reforging_table.json |
| Complete a Mythic Reforge (`7AB2000000002C00`) | Build the Full Reforging Table | `reforge/mythic` | 26 / 4 / 0 | — | reforging/mythic.json |
| Tune a Single Affix (`7AB2000000002D00`) | Complete a Mythic Reforge | `work/augment` | 24 / 4 / 0 | — | augmenting_table.json and AugmentingMenu |
| Refine an Ancient Gem (`7AB2000000002E00`) | Cut the First Matched Pair | `cut/ancient` | 26 / 4 / 0 | — | Gem Cutting Table and Auram quarry recipe |
| Record a Master Relic (`7AB2000000002F00`) | Tune a Single Affix, Refine an Ancient Gem | `reforge/mythic`, `work/augment`, `cut/ancient` | 35 / 5 / 1 | Sigil of Enhancement ×4, Gem Dust ×12, Epic roll | Paid Reforging, Augmenting and Gem Cutting paths |
| Lift a Working Spawner (`7AB2000000003000`) | Open the Chronicle | `spawner/harvest` | 18 / 3 / 0 | — | Spawner silk harvest and spawner.cfg |
| Move Two Different Timers (`7AB2000000003100`) | Lift a Working Spawner | `spawner/modify` | 18 / 2 / 0 | — | spawner/min_delay and max_delay |
| Keep the Spawn Area Manageable (`7AB2000000003200`) | Move Two Different Timers | `spawner/numeric` | 14 / 2 / 0 | — | Four numeric modifier recipes |
| Wire a Redstone Cutoff (`7AB2000000003300`) | Move Two Different Timers | `spawner/redstone` | 18 / 3 / 0 | — | spawner/redstone_control and native advancement |
| Make the Mobs Easier to Move (`7AB2000000003400`) | Wire a Redstone Cutoff | `spawner/noai` | 18 / 3 / 0 | — | spawner/no_ai and Chronicle · Stats |
| Let in the Light (`7AB2000000003500`) | Wire a Redstone Cutoff | `spawner/light` | 15 / 2 / 0 | — | spawner/ignore_light |
| Run Outside Player Range (`7AB2000000003600`) | Let in the Light | `spawner/remote` | 21 / 3 / 0 | — | spawner/player_range and ignore_players |
| Change the Spawn Conditions (`7AB2000000003700`) | Let in the Light | `spawner/conditions` | 23 / 4 / 0 | — | spawner/ignore_conditions |
| Capture a Mob’s Egg (`7AB2000000003800`) | Lift a Working Spawner | `spawner/capturing` | 19 / 3 / 0 | — | CapturingEnchant and Chronicle · Capturing |
| Change the Spawner’s Species (`7AB2000000003900`) | Capture a Mob’s Egg, Move Two Different Timers | `spawner/egg` | 21 / 3 / 0 | — | Native Spawn Egg interaction and banned mobs |
| Bottle a New Effect (`7AB2000000003A00`) | Open the Chronicle | `charm/brew` | 17 / 2 / 0 | — | PotionModule and Chronicle · Potion Recipes |
| Turn the Effect Around (`7AB2000000003B00`) | Bottle a New Effect | `brew/inversion` | 13 / 2 / 0 | — | PotionModule · inversion recipes |
| Prepare for Long Work (`7AB2000000003C00`) | Bottle a New Effect | `brew/knowledge` | 13 / 2 / 0 | — | Chronicle · Ancient Knowledge and Haste |
| Make the Three-Bottle Charm (`7AB2000000003D00`) | Bottle a New Effect | `apotheosis:potion_charm` | 17 / 2 / 0 | — | potion_charm.json and PotionCharmRecipe |
| Use a Charm in the Field (`7AB2000000003E00`) | Make the Three-Bottle Charm | `charm/use` | 18 / 3 / 0 | — | PotionCharmItem.inventoryTick |
| Follow the Flying Recipe (`7AB2000000003F00`) | Bottle a New Effect | `brew/flying` | 14 / 2 / 0 | — | PotionModule Flying mixes |
| Infuse an Unbreakable Charm (`7AB2000000004000`) | Use a Charm in the Field | `charm/unbreakable` | 27 / 4 / 0 | minecraft:blaze_powder ×12 | potion_charm_enchanting.json |
| Make the First Fletching Batch (`7AB2000000004100`) | Open the Chronicle | `village/fletch` | 16 / 2 / 0 | — | fletching/arrow.json |
| Give the Arrow a Heavier Head (`7AB2000000004200`) | Make the First Fletching Batch | `apotheosis:obsidian_arrow`, `apotheosis:broadhead_arrow` | 15 / 2 / 0 | — | fletching/broadhead_arrow and obsidian_arrow |
| Set Up a Clearing Shot (`7AB2000000004300`) | Give the Arrow a Heavier Head | `apotheosis:explosive_arrow` | 15 / 2 / 0 | — | fletching/explosive_arrow and village.cfg |
| Fletch a Mining Arrow (`7AB2000000004400`) | Give the Arrow a Heavier Head | `apotheosis:iron_mining_arrow`, `apotheosis:diamond_mining_arrow` | 17 / 2 / 0 | — | Native Iron and Diamond Mining Arrow recipes |
| Pay for an Itinerant Relic (`7AB2000000004500`) | Open the Chronicle | `field/trade` | 17 / 2 / 0 | — | Village module and affixed merchant offers |
| Craft an Ender Lead (`7AB2000000004600`) | Open the Chronicle | `apotheosis:ender_lead` | 14 / 2 / 0 | — | GardenModule generated recipe |
| Pick Up a Farm Animal (`7AB2000000004700`) | Craft an Ender Lead | `garden/capture` | 15 / 2 / 0 | — | EnderLeadItem.onLeftClickEntity |
| Move It into the New Pen (`7AB2000000004800`) | Pick Up a Farm Animal | `garden/release` | 17 / 2 / 0 | — | EnderLeadItem.useOn |
| Plan for Taller Columns (`7AB2000000004900`) | Craft an Ender Lead | `minecraft:cactus`, `minecraft:sugar_cane`, `minecraft:bamboo` | 12 / 1 / 0 | — | GardenModule and garden.cfg |
| Return the Surplus (`7AB2000000004A00`) | Plan for Taller Columns | `minecraft:composter` | 12 / 1 / 0 | — | GardenModule.items |

The Journal awards 1327 Apotheology XP, 187 Knowledge, and 2 Power across the chapter.

## Journal review

The Forge client fixture captures the chapter after discovery and again
after making all six routes visible. The [opening page](apotheosis/apotheology-welcome.png)
shows the actual Chronicle icon and the immediately available routes.
The [overview](apotheosis/apotheology-overview.png) and [Adventure workshop](apotheosis/apotheology-workshop.png)
show the authored quest spacing. The [Salvaging detail](apotheosis/apotheology-detail.png)
shows the task instructions, Apotheology skill icon, and manual rewards.
The same launch loaded all 22 new Tips entries alongside 81 prior tips.

FTB Quests shares chapter completion within a party. Each player needs
personal Apotheology discovery to claim Apotheology XP or Knowledge.
Each completed capstone offers one separately claimed point of global
Adapt Power to each party member with a ready Adapt profile.

## Earlier chapter verification

The dedicated-server fixture used the production AuramCore 1.0.146 jar,
the installed Apotheosis build and its pack config, and actual Forge
player, block, menu, trade and loot paths. The small fixture provides
starting equipment and supplies. It verifies results and payments at
the real workstations and supplies registered items for collection tasks.

It checked ordinary and existing-player discovery, the held and morphed
Chronicle, availability of the early branches, all 74 quests, and all
three manually claimed reward tiers. Native actions covered the level-100
shelf setup, Library of Alexandria and Unbreakable Charm infusions,
Ancient Endersurge cutting, salvage, Rare and Mythic reforging,
augmentation, socketing and withdrawal, Spawner handling and modifiers,
Capturing V, live brewing, Fletching and its XP cap, a generated cache,
a native boss and its trophy, a paid Wanderer trade, and an Ender Lead
capture and release. The rank checks covered the former powers.
The team verified separate claims, both capstones,
and duplicate prevention.

The combined Forge boot loaded eight chapters, 431 quests, and 24 tables.
All 131 AuramCore unit tests passed.

A clean restart retained the player's discovery and both capstone claims,
the former inscription rank, native augmentation and Ender Lead
receipts, and a different player's explicit unassignment.
