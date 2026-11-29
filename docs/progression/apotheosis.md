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

Perks use native successes as their personal prerequisites and
have three ranks.

| Adaptation | Unlock action | Effect by rank |
| --- | --- | --- |
| Economical Inscription | Complete a paid enchant | Spend 5%, 10%, or 15% fewer XP points at Apotheosis’ table. Minimum XP level and lapis use stay at the native values. |
| Reclaimer’s Eye | Actually reclaim rarity material | Up to one more matching rarity material with a 15%, 30% or 45% chance. The recipe’s intact-item yield sets the ceiling. |
| Gemcutter’s Hand | Make any accepted cut | Return 1, 2 or 3 Gem Dust from a paid cut, leaving at least one dust spent. Native eligibility and other inputs apply. |
| Spawner Handling | Silk-harvest an Apotheosis spawner | Cut the extra spawner durability charge by 10%, 20% or 30% of its stock value. |
| Measured Draught | Get an active effect from a potion charm | 10%, 20% or 30% chance that an accepted refresh spends no charm durability. |
| Fletcher’s Batch | Take a paid Fletching result | Add one, two or three to the produced standard, Broadhead or Obsidian Arrow batch. |

Paid work and field discoveries provide the main XP. One-time proofs
record the work, the Journal opens the next routes, and repeat activity
uses existing per-player limits. The foundational draw follows the
first actual salvage. The Rare draw follows a paid reforge and a working
socket. The Epic draw follows master relic work. Separate late successes
in the library or in the field get fixed native materials appropriate to
their routes.
