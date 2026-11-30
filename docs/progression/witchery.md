# Witchery progression in Auram

## Installed release

Auram installs the Forge 1.20.1 port `witchery-1.0.0.jar`. Its SHA-256 is
`e98dc6327f08484cf0263966596d39af1ed49140d214031bacdac1f9599d6aec`.
The installed file matches the release asset byte for byte. The release tag
points to `e67bcb9093c0d94b5b818c64f980b9a63ac3905b`, which records the
candidate's native tests and survival replays. Research this release
and its current pack overrides for the Witchery skill. Auram separately
installs Bewitchment with its existing Wicked skill and chapter.
[Witchery v1.0.0](https://github.com/AuramMods/Witchery/releases/tag/v1.0.0) ·
[Port verification](https://github.com/AuramMods/Witchery/blob/v1.0.0/PORTING.md#forge-1201-release-gates)

The pack enables the mod integration datapack and allows all saplings for
furnace Wood Ash recipes. The Goddess Statue and Void Bramble recipes are
disabled in the pack config. The shipped native integration resources
supply Thaumaturge aspects and Industrial Foregoing protections. The
current pack rules and recipe manager determine which entries are usable.
The shipped Spinning Wheel recipe uses the wooden rods tag. One
archived Auram replay used Bundled Sticks as an explicit replacement.
The current checked-in KubeJS and Paxi files contain no matching
replacement. Use the active recipe shown in JEI for that slot and
check the loaded recipe in the current pack fixture.

## Guide volumes and data

The ten native volumes have their own item registry keys. They open through
`GuideBookItem.read` and its server book packet with the held inventory slot.
That class also identifies converted legacy book stacks by their saved
ingredient metadata. The renderer uses localized topic text and builds
recipe pages from the active recipe manager and the player's known spells.
The JAR contains 323 localized guide entries and no Tips resources.
[Native volumes and open interaction](https://github.com/AuramMods/Witchery/blob/v1.0.0/src/main/java/art/arcane/witchery/item/GuideBookItem.java) ·
[Guide page assembly](https://github.com/AuramMods/Witchery/blob/v1.0.0/src/main/java/art/arcane/witchery/item/GuideBookPages.java)

| Volume item path | Observed contents |
| --- | --- |
| `book_collecting_fumes` | Making and using fired clay jars, working with saplings, and collecting the Oven's fume output. |
| `book_herbology` | Crop and plant plates, witchwood varieties, mutated plants and guardian plants. |
| `book_distilling` | Executable Distillery recipes, separate material inputs and jar imports. |
| `book_circle_magic` | Circle Magic with actual rings, power costs, offerings, time, weather and multi-rite requirements. |
| `book_brews_and_infusions` | Kettle recipes and infusion-related brews. |
| `cauldronbook` | Delivery modes, fixed ritual recipes, effect ingredients and modifiers. |
| `book_symbology` | Mystic Branch symbols and their gestures, filtered against the player's learned set. |
| `book_conjuration_and_fetishes` | Brazier offerings and bindings, plus the working fetish effects. |
| `book_of_biomes` | Climate foci and their seasonal or biome effects. |
| `bookbiomes2` | Registry-derived Atlas pages and biome notes. |

The JAR contains 431 recipe definitions, including 96 item rites,
39 Kettle recipes, 27 fixed Cauldron rituals, nine Distillery recipes,
and four Spinning Wheel recipes. Environmental and transformation
mechanics also live in Java. The 168 advancement JSONs are recipe
advancements. Native successful operations and durable player state
provide the direct evidence for a gameplay chapter. Relevant sources
include the workstation block entities, `RiteActivation`, the brew
effect code, and `WitcheryPlayerData`.

## Verified starting facts

- The installed grass loot modifier introduces Witchery seeds. The
  Herbology book's grid uses a Book, black dye or Ink Sac, Feather,
  Poppy and Dandelion. The Collecting Fumes book adds Belladonna Flower
  and Charcoal in its recipe and uses the early distinct native title.
  The Cauldron volume is another inexpensive book using Dirt.
- Craft the Witch's Oven with five Iron Ingots and two Iron Bars, then
  fire soft clay jars before collecting fumes. A successful sapling batch
  produces Wood Ash. With fired jars, the Oven can also produce a
  species-specific fume through the real fume roll. Native work for the
  ordinary batch uses 180 cook ticks. The port reran its ash and fume
  collection on the release JAR in survival.
- The Altar recipe yields three blocks using the two named fumes,
  a Water Bottle, Stone Bricks and Rowan Witchwood. Source distinguishes
  Rowan from Alder and Hawthorn using the Witchwood stack state. A complete
  Altar and its placed surroundings determine accessible power for the
  native workshop. The port's exact powered Kettle example brewed Raising
  with a native 500-power debit and produced three servings.
- Dream, Mirror and Torment are actual registered dimensions. The release
  replay entered Dream with Brew of Sleeping and returned with an Icy
  Needle, mounted and traversed a working Mirror, and used a Contract of
  Torment to begin the Lord of Torment fight. Death and Leonard are
  summonable encounters. Witchery's native vampire and werewolf ranks
  are separately persisted and were exercised through rank ten during
  the port work. These routes need their own prerequisites and combat
  evidence in the chapter research.

## Research through the native branches

### Garden and workshop

Short grass rolls seeds through the installed loot modifier. Belladonna and
Mandrake grow on farmland, Snowbells give Icy Needles, and Globe Artichokes
grow in source water. The four starter seeds make Anointing Paste. Use the
paste on an ordinary cauldron, set a fire beneath it, and fill it with three
buckets. Brew Mutandis from Mandrake Root and Exhale of the Horned One, with
the Egg as the trigger. A successful unpowered batch yields six doses.
Mutate common plants until a Rowan, Alder or Hawthorn sapling takes hold.
Mutandis Extremis unlocks a different plant pool. A grown Witchwood can
rouse an Ent for an Ent Branch. A Boline cuts selected plants and preserves
their variants. An Arthana improves the special harvests from bats, wolves
and undead. Grow Snowbells and save Icy Needles before visiting Dream.

The Oven's Oak, Birch, Spruce, Rowan, Alder and Hawthorn sources yield
Exhale of the Horned One, Breath of the Goddess, Hint of Rebirth, Whiff of
Magic, Reek of Misfortune and Odour of Purity respectively. Use Clay Jars
in the dedicated slot. Fumes are a roll after a successful cook. An attached
Fume Funnel affects both the cook and the fume roll. Draw power from a
six-block 2×3 Altar in a varied grove, with the sixth block becoming the
core. Read the current and maximum power at any member. A mounted skull
raises capacity, a torch improves recovery, and an Arthana increases the
inclusive reach from 16 to 32 blocks. Existing altar members, mounted
items and charge survive restart. The altar loses its links and power if
the structure breaks.

Distil the Birch fume with Lapis Lazuli and fired jars to get Tear of the
Goddess, Whiff of Magic, Foul Fume and a Slimeball. Distil Foul Fume and
Quicklime for Gypsum and Oil of Vitriol. Oil and a Diamond yield Diamond
Vapour. A further batch with a Ghast Tear makes Refined Evil. The
Distillery advances through 800 powered ticks. Attuned Stone uses Whiff of
Magic, a Diamond and a Lava Bucket. Make white Ritual Chalk from Wood Ash,
Gypsum and Tear of the Goddess. Brew Golden Chalk in the Cauldron at
2,000 altar power using Mandrake Root, a Gold Nugget and a white Chalk
trigger. Offer an Attuned Stone, Wood Ash, Quicklime, Redstone and
Glowstone Dust inside small and medium white rings and activate the golden
Heart Glyph at 2,000 power to obtain the Charged Attuned Stone.
[Workshop replay and resource costs](https://github.com/AuramMods/Witchery/blob/v1.0.0/PORTING.md#continuous-auram-survival-2026-11-22) ·
[Altar core and reach](https://github.com/AuramMods/Witchery/blob/v1.0.0/PORTING.md#altar-core-and-artifacts-2026-11-22)

### Two brewing systems

Heat the Kettle and fill it with water. Its fixed recipe match accepts the
ingredients in any order and a paid batch can be drawn into actual Glass
Bottles. Brew of Vines is an unpowered six-item example. Brew of Raising
draws 500 power for three standard servings and Brew of Ice takes 1,000.
Redstone Soup uses a Drop of Luck, Redstone, Bat Wool, Tongue of Dog,
Belladonna and Mandrake at 1,000 power. Distillery reagents belong in the
Drop of Luck Cauldron batch. The native recipe calls for a small white
ring, 1,800 base power, Mandrake Root, Nether Wart, Tear of the Goddess,
Refined Evil and a Mutandis Extremis trigger.

The heated, three-bucket Cauldron has a separate ordered effect system.
The native Cauldron guide shows the capacity ingredients, delivery modes
and modifier order. An ordinary effect brew can be bottled. Gunpowder is
used for splash delivery. Bat Wool, Wormwood and the trigger recipes
provide gas, liquid and triggered routes, each with its own restrictions.
Power is checked at the actual action and a rejected placement or
unready mixture is not a successful serving. Fixed recipes share the
vessel but use specific trigger, circle and power requirements. Native
outcomes include the special Chalks, Mutating Sprig, the Player Compass,
Brew of Endless Water, infused fuels and Leonard. Record fixed completion
at a paid success, custom brew milestone on a real serving.
[Continuous alchemy replay](https://github.com/AuramMods/Witchery/blob/v1.0.0/PORTING.md#auram-survival-from-charging-to-alchemy-2026-11-22) ·
[Cauldron result and bottling code](https://github.com/AuramMods/Witchery/blob/v1.0.0/src/main/java/art/arcane/witchery/block/entity/WitchesCauldronBlockEntity.java)

### Circles, Waystones and fieldwork

Native item rite definitions encode small, medium and large circles,
white Ritual, purple Otherwhere and red Infernal glyphs, charged portable
variants, times, power, living offerings and selected optional Waystone
destinations. The Heart Glyph takes offerings in steps, can continue
through a save, and returns designated offerings on failure. The
persisted initiator identifies a manual cast. A redstone cast has no
confirmed personal operator. Completion is separate from starting,
offering items or waiting for a storm. The guide provides each glyph
pattern. Teach charging first, then bounded transport, protection,
weather and terrain examples. Climate Change uses a large white circle
and specific creature parts and stones. The Biomes volume identifies
its focus. For a practical ward, teach a focused Barrier and offer the
portable version for a location beyond altar reach. For a terrain rite,
teach planting or cooking before the potentially disruptive options.
Rite of Prior Incarnation obeys its own server setting.

Bind a blank Waystone with Ender Dew and Glowstone Dust in a small white
circle for 500 power. Travel to the result using a small Otherwhere
circle. Creature Waystones track the named target. A copied location stone
retains its coordinates and name. A named bound stone enables Owl parcel
routes once the carrier is tamed. Craft Happenstance Oil in the Kettle,
then use it with a Quartz Sphere in the midnight Seer Stone or Crystal
Ball recipes. Seer Stone calls saved coven members. Actual Crystal Ball
readings reveal a prediction, and subsequent player actions can fulfill it.
[Circle selection and refusal](https://github.com/AuramMods/Witchery/blob/v1.0.0/src/main/java/art/arcane/witchery/ritual/RiteActivation.java) ·
[Waystone and Owl routes](https://github.com/AuramMods/Witchery/blob/v1.0.0/PORTING.md#waystone-rites-2026-11-20) ·
[Crystal Ball replays](https://github.com/AuramMods/Witchery/blob/v1.0.0/PORTING.md#crystal-ball-readings-2026-11-20)

### Taglocks, infusions and allies

Collect a personal Taglock from one's bed. Craft it into the actual
protection Poppet to bind it. A Poppet Shelf can hold protections and
support targeting. Death Protection is a prerequisite consumable for the
four infusion rites. A tagged curse and its cure have different native
state transitions, with coven and familiar requirements for stronger
rites. Someone else's existing bound Poppet or Taglock does not establish
who made or used it. Teach self-binding first, then ward defense and a
dedicated curse/cure exercise. Keep the Death Protection quest visible
before telling players to spend their ward.

From Redstone Soup, brew Soul of the World and invoke the white rings for
4,000 power. The saved Overworld infusion is type 2 and starts with 200
charge. The Witch's Hand's basic push costs two. Ghost of the Light uses
different Kettle reagents and 2,000 white-rite power. Spirit of Otherwhere
uses the purple pair and 4,000 power. Infernal Animus uses a Demon Heart
and Refined Evil and takes the red pair and 4,000 power. Each establishes
its own infusion type and replaces the active infusion. Keep distinct
receipts so a later replacement cannot erase Journal proof.
Infusion Recharging is a separate rite. With Mystic Unguent and an Ent
Branch, a night cast in both white rings for 3,000 yields a Mystic Branch.
Read Symbology for learned gestures and use the branch's power on a valid
target. Holding either implement is different from a successful cast.

Mutating Sprig, Grasspers, and Critter Snares are the setup for controlled
mutations. Owl uses two captured bats with a wolf. Toad uses two captured
tiny slimes with an ocelot. The release compared the resulting creatures,
their taming and transport. The white medium Familiar binding rite needs
three listed fumes, a Diamond, Infernal Blood and 8,000 power. It binds
the caster's eligible tamed pet, and that choice affects capabilities
such as cat mastery, Owl riding and Toad brewing. Find coven witches at
native structures and earn relationships through their actual requests.
Use Seer Stone to assemble the coven. Six active members and the correct
familiar matter to curses and cures. A Broom made with Hawthorn needs
Flying Ointment and its midnight two-ring rite, with 3,000 power. Mount
and steer the Enchanted Broom before following the Soaring branch.
[Infusion debit and native checks](https://github.com/AuramMods/Witchery/blob/v1.0.0/src/main/java/art/arcane/witchery/infusion/InfusionEnergy.java) ·
[Allies and covens](https://github.com/AuramMods/Witchery/blob/v1.0.0/PORTING.md#familiars-and-covens-2026-11-19) ·
[Broom and Soaring](https://github.com/AuramMods/Witchery/blob/v1.0.0/PORTING.md#flying-broom-and-soaring-2026-11-20)

### Dream, spectres, Mirror and Torment

Use Brew of Sleeping after reserving an Icy Needle. Keep the Overworld
body safe. Dream and nightmare variants produce Wispy and Disturbed
Cotton, respectively. A deployed Dreamweave changes the odds. Use an Icy
Needle to wake and check the cotton and restored inventory. Dream has
its own crafting and terrain and stores carried Dream supplies separately.
The Spinning Wheel takes 300 powered ticks to make Fanciful Thread from
Wispy Cotton and a Hawthorn fume or Tormented Twine from Disturbed Cotton
and an Alder fume. Flowing Spirit is a Kettle recipe restricted to Dream.
Draw it there, then distil it with Oil of Vitriol for Focused Will,
Condensed Fear and Hollow Tears. Gather five Subdued Spirits by hunting
Dream Spirits and brew Congealed Spirit from them with Hollow Tears.

Grow Wormwood from the native wheat mutation using Dream cotton and a
Mutating Sprig. Acquire Spectral Dust from an Arthana hunt and make a
Necromantic Stone using the night rite. That Stone, Congealed Spirit,
Condensed Fear, Spectral Dust, and a Boline in the small night ring at
6,000 power create the blank Spectral Stone. Build the Brazier from
Necromantic Stone and vanilla supplies. Ignite it with Wood Ash, using
Gunpowder, Quicklime, and Glowstone Dust for Graveyard Mist. Follow
Conjuration for the three different spectral offerings. On a successful
medium white 5,000-power binding rite, the blank Stone holds up to three
of the same spectral creature. A medium white 6,000-power fetish rite
uses a Scarecrow, Trent, or Witch's Ladder and consumes the combination
of spirits for the chosen effect. The hidden combination of five each of
Spectres, Banshees and Poltergeists can summon Death. Winning the native
encounter opens the Death equipment and Binky route. Leonard is a separate
10,000-power Cauldron summon with a Witch's Hat trigger, its own fight and
a reusable Urn with four native gesture slots at its final upgrade.

The Mirror uses Hollow Tears, Gold and Glass in the medium white rite
with a Demon living offering and 2,000 power. Mount and enter the actual
mirror property, then meet its Reflection. In the Infernal route, an Imp
contract is signed with a Taglock. Contract of Torment is a separate
summon requiring standing stones and paid infusion charge. The Lord of
Torment's first hit starts its maze, then proceed through its stages,
defeat it and drink the Brew of Soul Torment to unlock Tormentum. Its
actual dimension visits, persisted spell and boss victory are separate
evidence. Native companion, summon and boss receipts give late gameplay
XP without rewarding a generic ingredient drop.
[Dream and spectres](https://github.com/AuramMods/Witchery/blob/v1.0.0/PORTING.md#dream-spirits-and-the-spectral-stone-2026-11-20) ·
[Endgame conjurations](https://github.com/AuramMods/Witchery/blob/v1.0.0/PORTING.md#death-and-binky-2026-11-20) ·
[Mirror](https://github.com/AuramMods/Witchery/blob/v1.0.0/PORTING.md#mirror-milestone-2026-11-19) ·
[Torment](https://github.com/AuramMods/Witchery/blob/v1.0.0/PORTING.md#torment-milestone-2026-11-19)

### Settlements and transformations

Locate village shops for garlic and native equipment. A Hobgoblin
workshop has its own trades, Koboldite, mining followers and worship.
The corresponding rites bind worship at an existing statue or summon Mog
and Gulg through the ordinary route. The disabled Goddess Statue recipe
should not be a mandatory starter. Witch Hunter equipment uses the
Silver Vat chain. The vat observes neighboring gold furnace output to
produce Silver Dust. Silver, garlic, crossbow and armor support a
human hunter branch even when the player never transforms. Avoid silver,
daylight and fire when playing a vampire. Protection and cures are valid
endpoints.

Fill a Glass Goblet with a Boline and chicken, offer it at a properly
prepared skull at night, let Elle reach lava, and defeat the resulting
Lilith. Take her blood in the Goblet and drink to become rank one.
Feeding three suitable villagers can advance to rank two at 750 blood.
Six careful bites advance to rank three. Observations of an Immortal
takes the Nether Star and Garlic. Add actual Torn Pages from Wither
kills and read the book to raise the rank cap. At rank three the nighttime
trial needs 300 saved intervals. Rank four to five uses ten native Sun
Grenade hits. Rank five to six needs twenty Blaze kills. Rank six to
seven needs a poppy accepted by a defeated Lilith. Visit four distinct
villages to reach eight. Make six accepted bites on correctly caged
villagers to reach nine. Read enough pages for the tenth rank, then
convert a drained, mesmerized villager near a coffin using a Goblet
filled with 125 of the player's own blood. Check the native rank and
actual converted villager. The Blood Crucible and its charged powers are
a distinct rank-ten project. Silver, garlic, a bound target, the proper
cat and six coven members figure into removing vampirism.

The Wolf Curse is an independent route from the familiar and coven
work. Use the full moon, a medium Infernal circle, 10,000 altar power,
a bound Taglock, a Hellhound Head, Wolfsbane, Brew of Grotesque, a Diamond
and the Oak fume. Use an Overworld Hellhound hunt for reliable native
drops. The Wolf Altar requires three heads, a Wolfsbane Flower and three
Stone. The first three rank advances need three Gold Ingots, 30 Raw
Mutton and ten Tongues of Dog. Hold the Horn of the Hunt and earn the
Horned Huntsman trial defeat to reach five and unlock Wolfman form.
Then turn in ten credited airborne unarmed kills, sixteen distinct
nighttime howl chunks, six wolves tamed in wolf form, thirty Zombified
Piglins in Wolfman form, and a shifted villager hunt. The altar's
accepted turn-ins set the persisted ranks six through ten. The vampire
and werewolf states are stored separately and can coexist under the
shipped hybrid setting. Their curses, cures and optional equipment
have distinct native paths.
[Complete vampire replay](https://github.com/AuramMods/Witchery/blob/v1.0.0/PORTING.md#auram-vampire-progression-2026-11-23) ·
[Wolf Altar replay](https://github.com/AuramMods/Witchery/blob/v1.0.0/PORTING.md#auram-wolf-altar-2026-11-23) ·
[Higher werewolf ranks](https://github.com/AuramMods/Witchery/blob/v1.0.0/PORTING.md#auram-werewolf-ranks-six-through-ten-2026-11-23)

### Scope and historical evidence

Keep the native Thaumaturge aspects and Industrial Foregoing capture
protections optional. The Astral, Ars Magica, Botania and Blood Magic
integration points do not have to be present for the core Witchery
chapters to work. The Goddess Statue and Void Bramble recipes are
disabled in Auram. A stock guide page describing one of them does not
establish a currently obtainable crafting step. The archive's tests
belong to the Witchery release. AuramCore's new receipts, XP, native
shortcuts and FTB presentation will need their own fixture.

Existing Witchery saves can establish current transformations, cap,
infusion, spell and genuine crafted workshop items. The parent mod does
not persist every potion, ritual, guide read or past boss victory with
a retrievable player ID. New native receipts will cover such actions.
Place any catch-up through specific durable witnesses and never infer
all operations from a shared machine or broad item-namespace match.

## Journal design

Register `auram:witchery` as **Witchery**, with Witchcraft: Herbology and
an ember-purple line color. The welcome recognizes reading a native guide,
crafting or placing an exact starter apparatus, an accepted workshop
operation, or a saved transformation or infusion. A player can skip
the book entirely. Ambient pickups and an unread guide do not reveal
the chapter. Existing crafted starter statistics are valid historical
evidence. The Journal recognizes presented gear where possession itself
is the lesson. A recipe payout, boss fight, trip or spoken rite requires
its own work, result or durable native proof. Adapt assignment and XP
belong to each player, including people on a team which has already
finished its shared FTB tasks.

| Cluster | Entry dependencies | Examples and terminal milestone |
| --- | --- | --- |
| Field notes | Welcome | Seed garden, Boline cutting, preserved plant variants, Witchwood from Mutandis. |
| Fumes and altar craft | Welcome, garden for cauldron inputs | Real Oven extraction, distinct harvest jars, six Altar members, mounted upgrades, first Distillery batch and advanced reagents. |
| Circle practice | Reagents for white and golden chalk | Charging, portable work, wards, landscape and weather. Preserve exact rituals and safe private demonstration sites. |
| Apothecary | Working light and heat, later regular altar access | Kettle bottling, fixed Cauldron operations, Drop of Luck, Redstone Soup, custom bottled and splash effects. |
| Taglocks and protections | Garden, then the appropriate reagent path | Learn binding at a bed, prove own Poppet, protect a real target, and use a directed curse or cure. |
| Four infusions | Soup and protection, specific colored circles when required | First infusion and paid ability, repeatable recharging, then the specialty Light, Otherwhere and Infernal branches. Each has its own receipt. |
| Mutations and allies | Garden and charged stone | Sprig, Wormwood, native tame/companion workflow, Familiar binding, Seer Stone and a coven. |
| Journeys and signs | Circle practice, Happenstance Oil for divination | Bound Waystone then travel; take a Crystal Ball reading; native broom ride and the Soaring extension; optional climate project. |
| Witchwood settlements | Garden and apprenticeship | Native apothecary trades and Garlic, Hobgoblin gear and worship, silver tools and a Witch Hunter route. |
| Dreamwork | Actual Sleeping batch | Enter Dream, bring cotton back, spin multiple kinds of thread, and make Flowing Spirit inside Dream. |
| Spectral work | Dream reagents and the Necromantic Stone | Brazier result, bind an actual Spectral Stone, bind a fetish, then a separate Death capstone. |
| Mirror and Torment | Hollow Tears for Mirror and Infernal work for Torment | Visit the native rooms, beat Reflection and the Lord, and learn Tormentum. |
| Leonard | Endgame Cauldron | Summon and defeat Leonard, then extend his Urn. |
| Observations of an Immortal | Lilith rite and the book's own progress | Vampire ranks one through ten tracked in distinct milestones, complete with accepted endgame conversion and optional feeding equipment, ultimates and cure. |
| Moon trials | Cat and six-member coven, werewolf offerings and full moon | Wolf curse, Altar, successive trials through rank ten, cleanse the curse as an optional destination. |

Lay out outward branches around the workshop with room for forks and
cross-branch milestones. Put the longer vampire and werewolf tracks in
separate outer wings. Use visible dependency lines and hide future nodes
until their dependencies are complete. Chapter interactions remain
flexible for people who explore branches out of book order.

### Gameplay receipt and XP rules

First reads and personal signs of study pay 8 raw XP. Qualifying crafts
and placed starter work pay 8–10 once each. Retain canonical recipe path
and adequate specificity for the products in the Journal. Manual Oven,
Distillery and Wheel collection pay for actual outputs. Kettle serving,
bottled Cauldron effects, successful paid rituals and confirmed
companion work use narrow native success hooks. Actual Witchery
destination visits, crop harvests, native kills, and advancing native
ranks add distinct receipts. Ordinary first operations pay 7–13 raw XP.
A new transformation rank pays 10 and real victories pay 20–32.
Repeatable work pays 1 raw XP after a per-activity 20-tick cooldown,
bounded by 18–25 logged awards per day. Unique recipe receipts and
native equipment crafts pay only once. These are gameplay amounts.
Journal rewards follow the current tripled balance and remain automatic
for XP, Knowledge and Power.

Use the saved Heart Glyph initiator, the server player who handles a
workstation or casts the spell, the actual killer, or the traveler or
transformed player. A nearby player who did not do the work earns no
personal receipt. A player who directly collects an Oven, Distillery
or Wheel output earns credit for that action. Track a Cauldron or
Brazier trigger only from the accepted manual interaction or the
identifiable thrown item. Paid operations need their real outcome.
A cancelled operation or anonymous automation produces no reward.
Creative, spectator and fake players are ineligible. Save proofs in
persistent player data so they survive a cure, a later infusion or
reconnect. Keep first XP pending until the individual Adapt profile is
available. Assign the line before an automatic Journal reward pays.

### Ranked adaptations

All six use 20%, 40% and 60% at ranks I–III, with a genuine receipt as
the unlock and the mod's normal checks still applicable. Every upgrade
costs its listed amount in Witchery Knowledge and equips using one Power.

| ID | Proof | Knowledge I / II / III | Effect |
| --- | --- | --- | --- |
| `auram:witchery/hedge_harvester` | Successful Boline cutting | 2 / 4 / 6 | Chance to save the full durability cost on a successful plant or web operation that would normally wear the Boline. Stock wear-free operations cost nothing. |
| `auram:witchery/kettle_craft` | Personally bottle a Kettle recipe | 3 / 5 / 8 | Chance to add one extra serving per successful manual draw of a recipe with a native bottling bonus. Preserve native bonus rolls and inventory failure behavior. |
| `auram:witchery/measured_cauldron` | Personally bottle a custom brew | 3 / 6 / 9 | Save altar power on the real custom-brew bottling debit. Keep the native readiness threshold, paid positive minimum, and fixed rituals. |
| `auram:witchery/reservoir_hand` | Complete a paid infusion or cast a qualified power | 4 / 7 / 10 | Save infusion charge on actual successful supported debits, rounded to a positive minimum. Preserve stock eligibility and upfront charge checks, failures and creature-defense spending. |
| `auram:witchery/thrifty_night` | Vampire rank four | 4 / 7 / 10 | Save blood on Mesmerize and Speed where Witchery pays for those active abilities. Preserve trial thresholds, sunlight drain, the Blood Crucible and the 125-blood offering. |
| `auram:witchery/moonkeeper` | Werewolf rank two and Moon Charm | 4 / 7 / 10 | Chance to save one durability on an accepted Moon Charm shift. Cancelled or rejected attempts retain Witchery's native item handling. |

Common rewards can provide jars, ash, ordinary seeds and early
workshop consumables. Rare draws need established power and alchemy
and may include available fumes, chalk and utility reagents after
their knowledge gates. Put Epic rolls on genuinely cleared capstones.
Keep unique boss drops, rank items, bound equipment, blood and trigger
items out of cross-branch tables. Record exact entries and the per-quest
budget with the authored chapter and exercise all three tiers.
