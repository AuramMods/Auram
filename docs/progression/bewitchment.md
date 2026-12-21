# Bewitchment

## Installed build and sources

- Minecraft 1.20.1 with Forge 47.4.10. The client and server ship `bewitchment-1.20-7-nopoppet.jar` (Fabric mod ID `bewitchment`, SHA-256 `294db8060a43a06eb35a10bbcd3eed7aacfbdc3f524db16ed7e799e863195900`). Connector `1.0.0-beta.47+1.20.1` transforms it to the Forge runtime. The relevant dependencies are Connector Extras `1.11.2+1.20.1`, Forgified Fabric API `0.92.6+1.11.14+1.20.1`, Patchouli `1.20.1-84.1-FORGE`, Pehkui `3.7.12+1.20.1-forge`, and Trinkets `3.7.1`. A disposable dedicated server booted and stopped with these dependencies and the existing AuramCore 1.0.151.
- Compared the installed JAR entry by entry with the [publisher’s 1.20-7 release](https://modrinth.com/mod/bewitchment/version/riuujyHL). Every shared entry has the same uncompressed payload except `bewitchment.mixins.json`. The pack removes four `mixin/poppet` classes and their config entries for item entities, item stacks, living entities and potions. Recipes and book entries for poppets remain. Their listed protection, repair and retaliatory effects cannot be used as universal completion criteria in Auram. The native brazier’s curse-poppet interception is still in the brazier code.
- [Upstream revision e41d3ac8](https://github.com/MoriyaShiine/bewitchment/tree/e41d3ac88cac494c218f3616d7c8ff1ddefad5c1) sets `mod_version=1.20-7` and precedes the release upload by minutes on January 8, 2024. Confirmed hook signatures in the installed archive after Connector remapping. This is the linked Bewitchment implementation and has separate recipes and progression from Auram’s Witchery mod.
- The installed Book of Shadows has 152 English entries across nine categories with 421 pages, including recipe cards, circle diagrams, and hidden entries unlocked by getting components or visiting the Nether. Examined its introduction, brewing and oils, contracts, creatures, curses, tools, rituals, sigils, and poppet sections against the shipped recipes and implementation. The native starter item is `bewitchment:book_of_shadows`, made from a book and Mandrake Root. Auram’s Akashic Tome recipe includes that exact item when transformed to Bewitchment.
- Auram keeps `enableCurses = true` and the Witch Altar distribution radius at 24 blocks. The pack adds a shapeless Cypress Sapling recipe using a Regions Unexplored Larch Sapling and Aconite Seeds.

## What players do in the installed mod

| Route | Native prerequisites and results | Evidence in the installed build |
| --- | --- | --- |
| Crops and wild materials | Grass yields Aconite, Belladonna, Garlic and Mandrake. Gather Salt near the surface and smelt Raw Silver. Put Silver against unholy mobs or line paths with Salt. Elder, Juniper and Cypress are Overworld trees. Dragon’s Blood Saplings come from Nether Fortress chests. | Book Introduction, ore and tree features, Nether Fortress loot, athame recipes and tags. Obtaining generic ore or wild seeds proves collection. |
| Athame and altar | Craft an Athame from Silver and Flint. Cut suitable logs to reveal stripped logs with a native two-thirds chance to collect bark. A cut natural Dragon’s Blood Log grows resin. Cook bark over a Campfire for Wood Ash. Put carpet on a Witch Altar base and surround it with varied plants. Put swords on top for multiplied storage, skulls or gems for generation, and light sources for extra capacity. | `AthameItem`, `DragonsBloodLogBlock`, `WitchAltarBlock` and `WitchAltarBlockEntity`. Native altar power and capacity are saved on its block entity. The native Book collection unlocks are inventory advancements. |
| Six elemental oils | Heat the Witch Cauldron over a tagged heat source, fill with water and toss in the three recipe items. Bottle the oils when their recipes match. Earth Ichor uses Spruce Bark, Stone and Aconite. Cleansing Balm uses Elder Bark, Salt and Garlic. Fiery Serum uses Oak Bark, Coal and Poppy. Heaven Extract uses Juniper Bark, Feather and Mandrake. Aqua Cerate uses Birch Bark, fish and Kelp. Grim Elixir uses Cypress Bark, Snake Tongue and Belladonna. | `WitchCauldronBlockEntity` accepts item entities after the cauldron heats. The block delivers actual output through `BWUtil.addItemToInventoryAndConsume`. Wood Ash empties a bad batch. |
| Custom brews and clothing | Add Mandrake Root first to switch from oils to brewing. Each occupied ingredient slot adds 150 ME to the batch cost, charged when the first bottle is filled. Potions can carry multiple effects. Redstone extends duration and Glowstone raises strength while shortening duration. Alchemist clothing and Leonard’s pledge affect the native result. Three tailored armor sets serve different purposes. A named cauldron and Ender Pearl enable the separate cauldron teleport route. | 48 cauldron brewing recipes, brew and tool pages, clothing recipes, brew `CustomPotionEffects` and `BewitchmentBrew` NBT. A failed or empty bottle interaction has no meaningful product. |
| Chalk and world rites | Golden Chalk draws the center. Follow the native book’s 7-by-7 inner and optional 11-by-11 outer diagrams, using Normal, Fiery or Eldritch Chalk by recipe. Drop separated recipe items inside the circle and activate. Sunrise is 150 ME. Propagate and Barrier need two normal rings and 300 ME each. Imbue uses a normal inner circle, eldritch outer circle and 600 ME, then consumes five experience levels per enchanted item. Warp uses an eldritch inner circle and a bound location holder. | 25 ritual recipes and `GlyphBlockEntity` check chalk, required sacrifice or precondition, and an actual ME balance before taking inputs. Effects start after a 100-tick warmup. The glyph stores the running function, countdown, and effective position. |
| Links, wards and divination | A successful Taglock captures a valid target from behind or from a bed. Slippery can block acquisition. An altar-powered Crystal Ball spends 500 ME and can assign a fortune or use a filled player Taglock to scry, subject to Shadows. Sigils may be standalone or applied to Dragon’s Blood blocks. Elder lockable blocks accept silver and Taglocks, while Juniper blocks collect Taglocks from other users. | `TaglockItem`, `CrystalBallBlock`, `SigilHolder`, Elder and Juniper block implementations. Genuine linked stacks preserve target identity and scrying fields. |
| Incense and curses | Braziers hold four items and light with Flint and Steel. Natural incense effects apply to nearby sleepers when they wake. The Extending Sigil can double their native duration. Curses require the specific recipe, nearby altar, and a filled Taglock for an available target. Cleansing rites and specific boss offerings address curses or transformations. | Seven native incense recipes, thirteen curses, `BrazierBlockEntity` and the sleep event callback in `Bewitchment`. The brazier’s nearest-player lookup is used for native effect rules. It gives no trustworthy caster ownership on its own. |
| Familiars and flight | Binding uses a Taglock of the eligible tamed creature, Demon Heart, Mandrake Root and Ectoplasm, fiery and eldritch rings, and 850 ME. Cat decreases ritual cost. Owl removes broom fuel cost. Other familiars provide their own benefits. Broom variants differ and use the internal energy buffer while forwarding on a paid movement packet. | `BindFamiliarRitualFunction`, `BWUniversalWorldState`, `BroomEntity` and `TogglePressingForwardPacket`. Broom item ownership and the currently mounted rider are separate facts. |
| Demons and contracts | Hunt Hellhounds in the Nether for Demon Horns. Besmirched Armor allows trading with demons. Summon Demon uses Fiery rings, 666 ME and an eligible humanoid sacrifice with the Athame. The merchant directly applies an active contract. Contract items can also apply one when used. Greater-demon rites cost 850 ME and require a sheep sacrificed with the Athame. Baphomet offers cheaper contracts when pledged and drops the Caduceus. Leonard boosts brews, helps with cauldron transit, and drops the Scepter. | Ritual files, native predicates in `BWRitualFunctions`, `ContractItem`, `GrotestqueStewItem`, demon trading and boss loot. The Scepter stores four uses of an applied splash brew. Both charged relics spend 2 personal ME per cast. |
| Transformation and final encounters | Vampirism and Lycanthropy can arise from curses. Summon Herne by performing the Mortal Coil incense workflow with a wolf in a native forest or taiga tag at night. Summon Lilith with a chicken in a native mountain or icy tag. A pledge grants control related to the corresponding form. Herne drops the Horned Spear, and Lilith drops Harbinger. Offer Aconite to Herne or Garlic to Lilith for the native cure. | `Bewitchment` kill callback, Mortal Coil recipe, biome and entity tags, transformation/pledge components and boss loot. The boss loot can exist without a prior pledge or voluntary transformation. |

The twelve native hidden unlock advancements are inventory-based and support book visibility or returning-player discovery. They provide no personal proof of a paid ritual, a bottled brew, a successful spell, or a bond by themselves.

## Wicked design

Use the existing Journal chapter list with the Book of Shadows as the chapter and task badge. The center is a private invitation from the player’s first meaningful contact. Seven readable routes spread out from there with short, gated cross-links for ingredients and expertise.

| Route | Journal sequence |
| --- | --- |
| The Hedge | Mandrake and Book of Shadows, four herbs, silver and salt, Athame, bark and Wood Ash, all four wood families, resin, commissioned living altar and furnishings. |
| The Cauldron | Heat, water and first elemental oil, six oils, first true brew and compound brew, Alchemist/Hedgewitch/Besmirched gear, a named cauldron and a witnessed teleport. |
| The Circles | Normal and Golden Chalk, a paid simple rite, Propagate or Barrier, coloured rings, linked targets, Imbue, Cleansing and an optional Wither rite. |
| Signs and Incense | Fill a Taglock, cast a fortune, scry or use a Waystone, sigils and Dragon’s Blood surfaces, lockable or collecting wood, cast a supported curse, wake to incense and ward against curses. |
| Familiars and Flight | Befriend native animals, bind a valid familiar, learn each creature’s trade-off, make a broom, sustained flight, variants and the flight harness. |
| Infernal Trade | Hellhound hunt, Demon Horn, Besmirched equipment, summon or encounter a lesser demon, real contract trade and pact, summon/defeat or pledge to each greater demon, and use their relics. |
| Moonbound | Mortal Coil, Herne and Lilith’s independent biome routes, their cures and optional transformations, Coffin, voluntary form control and the trophy relics. A caster and a hunter path will each have an independent endgame. |

### Discovery and rewards

Learn Wicked when holding the actual Book of Shadows in either hand, including the corresponding transformed Akashic Tome, or after obtaining and holding an Athame or Witch Cauldron through play. Successful native work can enroll the player immediately even with the Journal closed. Progressed saves qualify from retained equipment, charged relics, live native pledges, transformations or a confirmed familiar upon login. Raw ore, salt, naturally dropped herbs and ambient enemies remain incidental. Record discrete personal proofs when products, native effects or valid committed casts occur. Early possession milestones may match ownership through trades, while tasks that ask the player to do the work require a work receipt. Per-recipe and per-encounter receipts exclude fake players and simulations. Use FTB completion visibility and personal reward eligibility, and keep every XP, Knowledge, loot or Power payment manual.

Common random rewards go to the early hedge route and contain plants, bark, salts and workshop consumables. Rare goes after working oils and ward or rite competence and contains prepared oils, basic chalk and secondary supplies. Epic goes on a proven late encounter or mastery and contains useful crafted gear plus late consumables. Legendary boss relics and each route’s required drops remain earned natively. Each independent final capstone pays one permanent Power.

### Gameplay pay and attribution

| Work | Real payment condition and attribution | XP |
| --- | --- | --- |
| Athame and hedge | Native bark extraction/stripping, collected resin, crafted signature gear and confirmed altar or ward setup. Award the player who performed it. | First 6–16, repeating leatherwork/hedge actions 1–2 up to 24 per activity in five minutes. |
| Oils and brewing | Successful native item delivery after a matching cauldron recipe and full native cost, distinct oil receipts, original brewer for each bottled result. | First 12–18, repeating 1–2 up to 30 per activity. |
| Glyphs | Distinct accepted, paid casts retain caster UUID until the native ritual begins, including starting after a server restart. Binding separately checks the actual persistent familiar bond. | First 16 per rite group, finisher/summons 22–28, repeating 2 up to 36. |
| Divination and wards | Fortune committed to player component, successful filled Taglock/scry result, consumed or applied native Sigil, successful paid curse and actual incense effect on its recipient. | First 10–19, repeating 1–2 up to 30. |
| Brooms | Mounted passenger and actual travel sustained across server sample intervals, with a short grace for stopped or teleported riders. | First 18, repeating 2 up to 28. |
| Infernal and moonbound | Actual trade, signed contract, changed pledge or native transformation, attributed kills and native relic projectiles. | First 14–32, repeating attacks or trades 1–2 up to 32. |

### Ranked adaptations

Earn the unlock yourself. Ranks I, II and III cost 3, 3 and 4 Knowledge
before modifiers. One power uses one Power slot, even at rank III.
Each rank keeps the earlier effects. Use Alt+Adapt to choose an action
and Ctrl+Adapt to mute prompts. Sneak+Adapt can change the action.

Returning players can open Skills, select a power marked **Review** and
choose **Keep rank** or **Full refund**. The effect waits for your choice.
The refund uses the recorded payment, not the price of a new purchase.

| Power and saved ID | Personal unlock | Control | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| Witness Tree `auram:wicked/bark_reader` | Strip bark with an Athame. | Strip a tree, then aim at it with your Athame and press Adapt. Sneak to send your familiar. | Ask a stripped tree which creature last passed it. | See the last few seconds through the tree's eyes. | Pass the view to your familiar and follow the trail on foot. |
| Bitter Bottle `auram:wicked/bottle_keeper` | Bottle a cauldron brew. | Press Adapt with a glass bottle at a Witch Cauldron. Both crouch and aim there to draw from a guest. At III, aim the filled bottle at a monster and press Adapt. | Bottle a harmful effect from yourself in a Witch Cauldron. | Draw it from a willing companion instead. | Break the bottle to inflict the effect on a monster. |
| Circle of Appeal `auram:wicked/circle_economy` | Complete a glyph rite. | Press Adapt with chalk at a gold glyph. Use it to preview cost, then again to pay within 30 seconds. Aim at a crouching guest facing you to exclude them. Sneak to swap. | Pause a rite before payment and see who it will affect. | Strike a willing guest off the target list. | Name a willing stand-in to take the rite in your place. |
| Walking Sigil `auram:wicked/sigil_engraving` | Apply a sigil. | Press Adapt with a shield to spend one offhand sigil. Get 32 uses or 64 with a snake familiar. Wait 1 second between triggers. Sneak at a door to guard it. | Wear a finite sigil on a shield and trigger it on a block. | Plant the shield to guard a doorway. | Call the sigil back with its unused charges. |
| Forked Fortune `auram:wicked/quick_omen` | Receive a fortune. | Stay within 8 blocks of the Crystal Ball. Press Adapt within 30 seconds to accept. Sneak for the second or aim at a crouching friend facing you to give it. | See a fortune before you accept it. Refusal spends the reading. | Pick one of two futures at the same reading. | Give that future to a willing friend instead. |
| Dream Watch `auram:wicked/long_incense` | Wake with an incense effect. | Bring your familiar to a burning incense brazier. Press Adapt there, then sleep within 10 blocks of it in the next 30 seconds. | Burn incense to let your familiar guard you while you sleep. | Watch the room through its eyes. | Wake on a threat and send the familiar after the intruder. |
| Fine Print `auram:wicked/lasting_pact` | Sign a demon contract. | Press Adapt with paper to spend a day of the first pact. Sneak to suspend it. Offer a demon heart to a demon to end it. | Trade a day of your contract for an immediate second use. | Suspend the bargain and its benefits until the next sunset. | Buy out the remaining term with a final offering to the demon. |

### Verification

Exercise the exact release artifact using the pack’s Connector/Forgified Fabric environment. Render the Journal and Book of Shadows in a muted isolated background client. On a native dedicated server trigger the real craft, bottle, chalk, Taglock, sigil, fortune, incense, contract, and familiar paths, take at least one meaningful late route through the installed boss mechanics, and record cross-party claims, failures and reload continuity. Verify all ranked effects with native inputs and the release artifact.

## Quest ledger

| Order | Dependencies | Personal proof or hardware | XP / Knowledge / Power | Supplies | Reference |
| --- | --- | --- | --- | --- | --- |
| Open the Book of Shadows (`7AB5000000000100`) | — | `discovery` | 10 / 1 / 0 | — | Book of Shadows and native discovery |
| Plant the Hedge (`7AB5000000000200`) | Open the Book of Shadows | `bewitchment:aconite_seeds`, `bewitchment:belladonna_seeds`, `bewitchment:garlic`, `bewitchment:mandrake_root` | 12 / 1 / 0 | Common roll | Book of Shadows · Crops |
| Silver and Salt (`7AB5000000000300`) | Plant the Hedge | `bewitchment:silver_ingot`, `bewitchment:salt` | 14 / 2 / 0 | — | Book of Shadows · Salt and Silver |
| Grind an Athame (`7AB5000000000400`) | Silver and Salt | `bewitchment:athame` | 12 / 2 / 0 | — | Athame recipe and Book of Shadows |
| Read the Grain (`7AB5000000000500`) | Grind an Athame | `hedge/strip` | 14 / 2 / 0 | — | AthameItem.useOnBlock |
| Make Wood Ash (`7AB5000000000600`) | Read the Grain | `bewitchment:wood_ash` | 14 / 2 / 0 | — | Wood Ash campfire recipe |
| Start a Witches’ Grove (`7AB5000000000700`) | Plant the Hedge | `bewitchment:elder_sapling`, `bewitchment:cypress_sapling`, `bewitchment:juniper_sapling` | 14 / 2 / 0 | — | Book of Shadows · Trees and Auram Cypress recipe |
| Tap Dragon’s Blood (`7AB5000000000800`) | Start a Witches’ Grove | `bewitchment:dragons_blood_resin` | 16 / 2 / 0 | — | Nether Fortress loot and DragonsBloodLogBlock |
| Wake a Living Altar (`7AB5000000000900`) | Silver and Salt | `hedge/altar` | 17 / 3 / 0 | — | WitchAltarBlock and Book of Shadows |
| Furnish the Altar (`7AB5000000000A00`) | Wake a Living Altar | `bewitchment:silver_candelabra` | 14 / 2 / 0 | — | Book of Shadows · Altars and Candelabras |
| Dress for Gathering (`7AB5000000000B00`) | Read the Grain | `bewitchment:hedgewitch_robes`, `bewitchment:hedgewitch_pants` | 14 / 2 / 0 | — | Book of Shadows · Hedgewitch Armor |
| Set a Cauldron to Boil (`7AB5000000000C00`) | Open the Book of Shadows | `bewitchment:witch_cauldron` | 13 / 2 / 0 | — | Book of Shadows · Witch Cauldron |
| Bottle Earth Ichor (`7AB5000000000D00`) | Set a Cauldron to Boil | `oil/earth_ichor` | 15 / 2 / 0 | minecraft:glass_bottle ×6 | Oil recipe · earth_ichor |
| Bottle Fiery Serum (`7AB5000000000E00`) | Bottle Earth Ichor | `oil/fiery_serum` | 14 / 2 / 0 | — | Oil recipe · fiery_serum |
| Bottle Cleansing Balm (`7AB5000000000F00`) | Bottle Earth Ichor | `oil/cleansing_balm` | 14 / 2 / 0 | — | Oil recipe · cleansing_balm |
| Bottle Heaven Extract (`7AB5000000001000`) | Bottle Earth Ichor | `oil/heaven_extract` | 14 / 2 / 0 | — | Oil recipe · heaven_extract |
| Bottle Aqua Cerate (`7AB5000000001100`) | Bottle Earth Ichor | `oil/aqua_cerate` | 14 / 2 / 0 | — | Oil recipe · aqua_cerate |
| Bottle Grim Elixir (`7AB5000000001200`) | Bottle Earth Ichor | `oil/grim_elixir` | 14 / 2 / 0 | — | Oil recipe · grim_elixir |
| Draw Your First Witch Brew (`7AB5000000001300`) | Set a Cauldron to Boil | `brew/bottled` | 19 / 3 / 0 | — | WitchCauldronBlockEntity and Book of Shadows · Brewing Basics |
| Keep Two Effects in One Bottle (`7AB5000000001400`) | Draw Your First Witch Brew | `brew/compound` | 19 / 3 / 0 | Rare roll | WitchCauldronBlockEntity.getPotion |
| Clothe an Alchemist (`7AB5000000001500`) | Draw Your First Witch Brew | `bewitchment:alchemist_hat`, `bewitchment:alchemist_robes`, `bewitchment:alchemist_pants` | 15 / 2 / 0 | — | Book of Shadows · Alchemist Armor |
| Grow a Useful Bramble (`7AB5000000001600`) | Bottle Earth Ichor | `bewitchment:glowing_bramble`, `bewitchment:fruiting_bramble` | 14 / 2 / 0 | — | Book of Shadows · Brambles |
| Travel Between Two Cauldrons (`7AB5000000001700`) | Draw Your First Witch Brew | `brew/transit` | 22 / 3 / 0 | — | Book of Shadows · Witch Cauldron and CauldronTeleportPacket |
| Draw the First Circle (`7AB5000000001800`) | Open the Book of Shadows | `bewitchment:chalk`, `bewitchment:golden_chalk` | 14 / 2 / 0 | — | Book of Shadows · Rituals and Golden Chalk recipe |
| Work a Paid Sunrise Rite (`7AB5000000001900`) | Draw the First Circle | `circle/turn_to_day` | 18 / 3 / 0 | — | Recipe · rituals/sunrise |
| Rouse the Garden (`7AB5000000001A00`) | Work a Paid Sunrise Rite | `circle/grow` | 17 / 2 / 0 | — | Recipe · rituals/propagate |
| Raise a Salt Barrier (`7AB5000000001B00`) | Work a Paid Sunrise Rite | `circle/push_mobs` | 17 / 2 / 0 | — | Recipe · rituals/barrier |
| Mix the Coloured Chalks (`7AB5000000001C00`) | Work a Paid Sunrise Rite | `bewitchment:fiery_chalk`, `bewitchment:eldritch_chalk` | 14 / 2 / 0 | — | Book of Shadows · Rituals and chalk recipes |
| Imbue a Piece of Gear (`7AB5000000001D00`) | Mix the Coloured Chalks | `circle/imbued_gear` | 22 / 3 / 0 | — | Recipe · rituals/imbue |
| Cleanse a Linked Target (`7AB5000000001E00`) | Mix the Coloured Chalks | `circle/cleanse` | 20 / 3 / 0 | — | Recipe · rituals/cleansing |
| Warp with a Bound Destination (`7AB5000000001F00`) | Mix the Coloured Chalks | `circle/teleport_entities` | 20 / 3 / 0 | — | Recipe · rituals/warp |
| Fill a Taglock (`7AB5000000002000`) | Open the Book of Shadows | `signs/taglock` | 13 / 2 / 0 | — | Book of Shadows · Taglock and TaglockItem.useTaglock |
| Ask the Crystal Ball (`7AB5000000002100`) | Fill a Taglock | `signs/fortune` | 17 / 2 / 0 | — | CrystalBallBlock |
| Follow a Voluntary Link (`7AB5000000002200`) | Ask the Crystal Ball | `signs/scry` | 19 / 3 / 0 | — | Book of Shadows · Crystal Ball |
| Lay a Working Sigil (`7AB5000000002300`) | Fill a Taglock | `ward/sigil` | 17 / 3 / 0 | — | Book of Shadows · Using Sigils and SigilItem |
| Engrave the Extending Sigil (`7AB5000000002400`) | Lay a Working Sigil | `ward/extending_sigil` | 16 / 2 / 0 | — | Book of Shadows · Extending and Bewitchment sleep callback |
| Keep a Warded Cabinet (`7AB5000000002500`) | Lay a Working Sigil | `bewitchment:elder_door`, `bewitchment:juniper_chest`, `bewitchment:dragons_blood_door` | 17 / 2 / 0 | — | Book of Shadows · Elder, Juniper and Dragon’s Blood |
| Wake to Incense (`7AB5000000002600`) | Fill a Taglock | `signs/incense` | 19 / 3 / 0 | — | Air Incense recipe and native sleep callback |
| Complete a Brazier Curse (`7AB5000000002700`) | Wake to Incense | `signs/curse` | 21 / 3 / 0 | — | Book of Shadows · Conducting Curses and BrazierBlockEntity |
| Wear a Nazar (`7AB5000000002800`) | Lay a Working Sigil | `bewitchment:nazar` | 16 / 2 / 0 | — | Book of Shadows · Nazar |
| Start with a Broom (`7AB5000000002900`) | Open the Book of Shadows | `bewitchment:juniper_broom` | 16 / 2 / 0 | — | Juniper Broom recipe and Book of Shadows |
| Fly a Measured Route (`7AB5000000002A00`) | Start with a Broom | `flight/ride` | 19 / 3 / 0 | — | BroomEntity and TogglePressingForwardPacket |
| Build a Broom Rack (`7AB5000000002B00`) | Fly a Measured Route | `bewitchment:elder_broom`, `bewitchment:cypress_broom`, `bewitchment:dragons_blood_broom` | 20 / 3 / 0 | — | Native broom recipes and entity classes |
| Bind a Familiar (`7AB5000000002C00`) | Start with a Broom | `familiar/bound` | 23 / 3 / 0 | — | Recipe · rituals/binding and BindFamiliarRitualFunction |
| Wear the Zephyr Harness (`7AB5000000002D00`) | Fly a Measured Route | `bewitchment:zephyr_harness` | 17 / 2 / 0 | — | Book of Shadows · Zephyr Harness |
| Know Your Familiar’s Gift (`7AB5000000002E00`) | Bind a Familiar | `bewitchment:druid_band` | 18 / 3 / 0 | — | Book of Shadows · Creatures and Druid Band |
| Follow the Hellhound Trail (`7AB5000000002F00`) | Open the Book of Shadows | `hunt/hellhound`, `bewitchment:demon_horn` | 16 / 2 / 0 | — | Book of Shadows · Hellhound and native loot |
| Wear Besmirched Armor (`7AB5000000003000`) | Follow the Hellhound Trail | `bewitchment:besmirched_hat`, `bewitchment:besmirched_robes`, `bewitchment:besmirched_pants` | 15 / 2 / 0 | — | Book of Shadows · Besmirched Armor and Demon |
| Bring a Demon into the Circle (`7AB5000000003100`) | Follow the Hellhound Trail | `circle/summon_demon` | 24 / 3 / 0 | — | Recipe · rituals/summon_demon |
| Buy a Demon’s Bargain (`7AB5000000003200`) | Wear Besmirched Armor | `demon/trade` | 19 / 2 / 0 | — | Book of Shadows · Contracts and DemonScreenHandler |
| Sign a Real Contract (`7AB5000000003300`) | Buy a Demon’s Bargain | `demon/contract` | 20 / 3 / 0 | — | ContractItem.finishUsing |
| Recover a Demon Heart (`7AB5000000003400`) | Follow the Hellhound Trail | `hunt/demon`, `bewitchment:demon_heart` | 20 / 3 / 0 | — | Demon loot and Book of Shadows |
| Prepare an Offering of Stew (`7AB5000000003500`) | Recover a Demon Heart | `bewitchment:grotesque_stew` | 14 / 2 / 0 | — | Book of Shadows · Grotesque Stew |
| Call the Lord of Contracts (`7AB5000000003600`) | Recover a Demon Heart | `circle/summon_baphomet` | 25 / 4 / 0 | — | Recipe · rituals/summon_baphomet |
| Call the Lord of Brews (`7AB5000000003700`) | Recover a Demon Heart | `circle/summon_leonard` | 25 / 4 / 0 | — | Recipe · rituals/summon_leonard |
| Serve Baphomet for a Price (`7AB5000000003800`) | Call the Lord of Contracts | `pledge/baphomet` | 22 / 3 / 0 | — | Book of Shadows · Baphomet |
| Learn from the Lord of Brews (`7AB5000000003900`) | Call the Lord of Brews | `pledge/leonard` | 22 / 3 / 0 | — | Book of Shadows · Leonard and WitchCauldronBlockEntity |
| Cast with the Caduceus (`7AB5000000003A00`) | Call the Lord of Contracts | `hunt/baphomet`, `relic/caduceus` | 28 / 4 / 0 | — | Baphomet loot and CaduceusItem |
| Cast with Leonard’s Scepter (`7AB5000000003B00`) | Call the Lord of Brews | `hunt/leonard`, `relic/scepter` | 28 / 4 / 0 | — | Leonard loot, Scepter recipe and ScepterItem |
| Summon the Wither by Chalk (`7AB5000000003C00`) | Call the Lord of Contracts | `circle/summon_wither` | 22 / 3 / 0 | — | Recipe · rituals/summon_wither |
| Keep the Two Greater Relics (`7AB5000000003D00`) | Cast with Leonard’s Scepter, Cast with the Caduceus | `relic/caduceus`, `relic/scepter` | 34 / 5 / 1 | minecraft:netherite_ingot ×1, Epic roll | Caduceus and Scepter native projectile work |
| Prepare Mortal Coil (`7AB5000000003E00`) | Open the Book of Shadows | `bewitchment:brazier`, `bewitchment:demon_heart` | 17 / 2 / 0 | — | Book of Shadows · Herne, Lilith and Mortal Coil |
| Answer the Wild Hunt (`7AB5000000003F00`) | Prepare Mortal Coil | `hunt/herne` | 27 / 4 / 0 | — | Bewitchment native combat callback, Herne loot |
| Meet the Mountain Queen (`7AB5000000004000`) | Prepare Mortal Coil | `hunt/lilith` | 27 / 4 / 0 | — | Bewitchment native combat callback, Lilith loot |
| Make a Daytime Refuge (`7AB5000000004100`) | Prepare Mortal Coil | `bewitchment:white_coffin` | 15 / 2 / 0 | — | Book of Shadows · Coffins |
| Survive Lycanthropy (`7AB5000000004200`) | Prepare Mortal Coil | `moon/werewolf` | 23 / 3 / 0 | — | Book of Shadows · Lycanthropy and Herne |
| Survive Vampirism (`7AB5000000004300`) | Make a Daytime Refuge | `moon/vampire` | 23 / 3 / 0 | — | Book of Shadows · Vampirism and Lilith |
| Run Under Your Own Moon (`7AB5000000004400`) | Survive Lycanthropy | `pledge/herne`, `moon/wolf` | 24 / 4 / 0 | — | Book of Shadows · Herne and TransformationAbilityPacket |
| Take Wing Under the Moon (`7AB5000000004500`) | Survive Vampirism | `pledge/lilith`, `moon/bat` | 24 / 4 / 0 | — | Book of Shadows · Lilith and TransformationAbilityPacket |
| Survive Both Hunts (`7AB5000000004600`) | Answer the Wild Hunt, Meet the Mountain Queen | `hunt/herne`, `hunt/lilith` | 34 / 5 / 1 | Silver Ingot ×8, Epic roll | Herne and Lilith world encounters and native loot |
| Keep a Poppet Shelf (`7AB5000000004700`) | Keep a Warded Cabinet | `bewitchment:elder_poppet_shelf`, `bewitchment:protection_poppet` | 13 / 2 / 0 | — | Book of Shadows · Poppet Practice and Auram’s nopoppet build |

The Journal awards 1309 Wicked XP, 186 Knowledge, and 2 Power across the chapter.

## Random rewards

| Table | First roll | Items and weights |
| --- | --- | --- |
| Hedge Basket | Plant the Hedge | Mandrake Seeds ×5 (4), Salt ×6 (5), Spruce Bark ×5 (4), Garlic ×4 (3), Belladonna Seeds ×5 (3). |
| Working Apothecary | Keep Two Effects in One Bottle | Earth Ichor ×2 (5), Aqua Cerate ×2 (5), Heaven Extract ×2 (4), Chalk ×2 (3), Silver Ingot ×4 (3). |
| Witch’s Reserve | Keep the Two Greater Relics or Survive Both Hunts | Nazar ×1 (4), Silver Candelabra ×2 (5), Alchemist Robes ×1 (2), Heaven Extract ×5 (5), Ectoplasm ×5 (4). |

The oil receipts require bottling, so a reward bottle leaves the relevant native practice intact. Both late capstones have their own Epic roll and one permanent Adapt Power. The greater relics capstone also pays a Netherite Ingot for repair, and the hunt capstone pays eight Silver Ingots.

## Rendered review

The isolated macOS client ran in the background with the narrator prompt and sound disabled. It opened the actual [Book of Shadows](bewitchment/wicked-book.png) and checked the [fresh Journal welcome](bewitchment/wicked-welcome.png), [all seven connected routes](bewitchment/wicked-overview.png), [the cauldron cluster at playing zoom](bewitchment/wicked-workshop.png), and [a formatted brewing quest](bewitchment/wicked-detail.png). The two hexagonal capstones each have two visible predecessors. The layout check found no crossed dependency segments or overlaps and a minimum center distance of 1.702 quest units. The 26 new `auram:bewitchment/*` tips loaded beside 81 other tips.

## Native verification before the redesign

AuramCore 1.0.153 passed 134 unit tests. The Forge dedicated fixture used the production JAR, installed Bewitchment and the pack’s Connector dependencies. Independent players discovered Wicked with the held book, the transformed-book stack, the Forge starter-craft event or recorded historical crafting. Held Mandrake alone kept the Journal hidden. The fixture tested the following behavior.

- Form an altar with carpet and strip a real log, including the charged durability and all three Bark Reader amounts.
- Make all six oils by feeding actual items into a heated Witch Cauldron and bottling results. Bottle a compound brew, charge the native 300 ME ingredient cost, and check the increased effect duration at all three ranks.
- Bind a native Taglock, apply a real Sigil with finite charges, receive a Crystal Ball fortune while paying 500 ME, and receive Air Incense with the Extending Sigil at all ranks.
- Reject a Sunrise cast when the altar is one ME short. Read the reduced cost on three ranks of successful casts that consume ingredients and actually turn the world to day. Bind a real Cat familiar, verify the stacked familiar and Wicked discounts, and verify that Imbue consumes five levels from the actual payer and yields an enchanted sword.
- Sign a native contract item at each rank and apply a real merchant offer with its full health cost. Execute the paid Baphomet circle and warmup, pledge using Grotesque Stew, defeat the entity and launch the native Caduceus and Scepter projectiles.
- Exercise the two greater relics with a supplied Scepter and paid magic. The native transformation component separately recorded the acquired Vampire and Werewolf conditions and the later Bat and Wolf forms. The optional Mortal Coil and multi-cauldron routes were source- and recipe-checked. Their Journal completion path is tested with saved elective progress.

The dedicated fixture exercised all 71 Journal nodes with measured receipts and supplied elective save progress. Both capstones and all four rolls from the three tables paid their configured rewards. A teammate could claim shared Power once but needed personal discovery to claim Wicked XP. The shipped material and gear checks use the same non-consuming possession task and display the actual item name and icon.

A separate native server restart confirmed the saved skill and rank III, early work receipts, both capstone Power claims, and a worker’s explicit unassignment. The published JAR matched the production JAR loaded by the client and the dedicated server.
