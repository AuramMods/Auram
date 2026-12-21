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
check the loaded recipe in the current pack fixture. The isolated Forge
recipe manager accepted a regular Stick at that slot with the current
Witchery config.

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
bounded by 18–25 logged awards per five-minute window. Unique recipe receipts and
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

Earn each unlock yourself. The Journal can stay closed. Ranks cost 3, 3
and 4 Witchery Knowledge before modifiers. Each equipped power takes one
Power at any rank. The six save IDs stay the same. The new abilities replace
the old discounts and extra servings. Witchery still charges normal wear,
altar power, infusion charge and blood.

Bind **Adapt action** in Controls. If more than one action appears, use
Alt + action to choose, then press action. Ctrl + action mutes hints.
Ordinary item use still works.

| Power and save ID | Personal unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- |
| Witch's Hedge `auram:witchery/hedge_harvester` | Harvest with a Boline. | Hold the Boline with leaves in your other hand. Aim at the ground and press action. One leaf block grows a private gate three blocks wide and two high for 60 seconds. | Your teammates, coven witches and pets can pass. | Aim at a monster chasing you within 12 blocks and press action. One leaf block closes a cage around it for 10 seconds, replacing your gate. |
| Coven Supper `auram:witchery/kettle_craft` | Bottle a Kettle recipe. | Hold a drinkable Kettle brew with a bowl in your other hand. Use action on a solid surface. One brew serves up to six guests for 60 seconds. Within three blocks, crouch with a bowl in your main hand and press action for one dose. | Set the table at a linked Mirror. Teammates can take their dose at the other end. | As host, crouch with a bowl and choose the toast. Everyone crouching with a bowl at the table gets their dose together. Nobody gets seconds. |
| Bottle Trap `auram:witchery/measured_cauldron` | Bottle a custom Cauldron brew. | Aim a custom status brew at the floor and press action. One bottle arms one tile for two minutes. A hostile mob triggers a single splash. Place up to three tiles. | Crouch and press action to cycle between any step, a sprint and a drawn bow. Stand to lay the tile. | Place three matching bottles with the same trigger in a triangle on level ground. Keep each pair within eight blocks and the circle radius at most eight. When a matching mob crosses the ring, the brew hits hostile mobs inside once. |
| Mirror Reserve `auram:witchery/reservoir_hand` | Spend charge on an infusion power. | Use action with a Witch's Hand at a linked Mirror to bank one strike for 1 to 5 charge. Repeat at a linked Mirror with room in the same infusion to reclaim it. | Stand within four blocks of the other Mirror. Aim at a nearby monster and press action to cast with the stored charge. | After a paid Hand strike, crouch when banking. The reflection stays at this end. Aim at a monster within 12 blocks and press action to repeat the saved strike and stance. |
| Heartbeat `auram:witchery/thrifty_night` | Reach vampire rank four. | As a vampire of rank four or higher, face prey within 12 blocks out of direct sun. Press action with an empty main hand. A high beat means wounded, a low beat means healthy. | Listen through one block for 10 blood. Only you see the outline for five seconds. | Crouch and press action to slip through a low gap toward the pulse for 20 blood. Leave room to stand on dry ground. A solid wall stops you. Cooldown: five seconds. |
| Moon Hunt `auram:witchery/moonkeeper` | Shift with a Moon Charm. | Wound a creature. In wolf or wolfman form, follow its scent for up to 60 seconds within 32 blocks. | Press action on the ground to pounce toward the prey's path, up to 10 blocks. Cooldown: three seconds. | Crouch and press action to howl. Up to eight idle wolves and willing teammates within 16 blocks join for 15 seconds. Teammates crouch with a Moon Charm in hand to join and stand to leave. Cooldown: 15 seconds. |

Use a custom brew with mob effects for a trap. Rituals and brews that
change terrain stay in the bottle. A Mirror strike still needs a suitable
target, such as a monster carrying metal for an Overworld push. Otherwhere
recall is not a Mirror strike. A broken link prevents casting but you can
recover the banked charge at another working pair. The reserve survives a
reconnect and switching the power off. Temporary gates, meals, traps,
outlines and hunts end on logout, death or a dimension change. Switching off
ends temporary effects and prevents new actions. It does not undo a dose
someone already drank.

Common rewards can provide jars, ash, ordinary seeds and early
workshop consumables. Rare draws need established power and alchemy
and may include available fumes, chalk and utility reagents after
their knowledge gates. Put Epic rolls on genuinely cleared capstones.
Keep unique boss drops, rank items, bound equipment, blood and trigger
items out of cross-branch tables. Record exact entries and the per-quest
budget with the authored chapter and exercise all three tiers.

## Authored Journal and rewards

Fixed items and random rolls remain manual. Every skill XP, Knowledge
and Power award pays automatically to the eligible player without a toast.
The current threefold Journal scale is written directly into each payout.

| Region and quest | Native evidence | XP / Knowledge / Power | Fixed item | Draw |
| --- | --- | --- | --- | --- |
| First contact · Open the Witchcraft Books | `discovery` · GuideBookItem.read / starter crafting and placing | 24 / 1 / 0 | 4 `minecraft:glass_bottle` | — |
| Herbology · Four Crops, Two Kinds of Water | `harvest/mandrake`, `harvest/artichoke` · WitchCropBlock and grass loot modifier | 42 / 1 / 0 | 4 `witchery:seedssnowbell` | — |
| Herbology · A Curved Harvest Blade | `field/boline_cut` · BolineItem.cutBlock | 45 / 2 / 0 | 1 `minecraft:emerald` | — |
| Herbology · The Apothecary’s Blade | `gear/arthana` · arthana recipe and port Continuous Auram Survival | 36 / 1 / 0 | 6 `minecraft:gold_nugget` | — |
| Workshop · Light the Witch’s Oven | `oven/wood_ash` · WitchesOvenBlockEntity successful smoke and ash cook | 42 / 1 / 0 | 6 `witchery:clay_jar` | — |
| Workshop · Oak Breath and Birch Breath | `oven/exhale_of_the_horned_one`, `oven/breath_of_the_goddess` · native Oven fume results | 51 / 2 / 0 | 8 `witchery:clay_jar` | Common |
| Apothecary · Anoint the Cauldron | `place/cauldron` · anointing_paste | 36 / 1 / 0 | 6 `minecraft:glass_bottle` | — |
| Apothecary · A Measure of Mutandis | `cauldron/mutandis` · witchery:mutandis fixed Cauldron | 51 / 2 / 0 | 4 `minecraft:egg` | — |
| Herbology · Wake the Witchwoods | `field/witchwood` · MutandisItem.mutate → native Witchwood sapling | 57 / 2 / 0 | 12 `minecraft:bone_meal` | — |
| Herbology · When a Grove Answers | `defeat/ent` · Ent and native Witchwood logging | 63 / 2 / 0 | 16 `minecraft:bone_meal` | — |
| Workshop · Six Stones and a Living Grove | `field/formed_altar` · altar recipe, AltarBlock native inspection | 57 / 2 / 0 | 16 `minecraft:stone_bricks` | — |
| Workshop · Bring the Altar Within Reach | `gear/chalice` · AltarBlockEntity capacity and range | 57 / 2 / 0 | 12 `minecraft:torch` | — |
| Workshop · Four Outputs from Two Ingredients | `distillery/tear_of_the_goddess` · distilling/tear_of_the_goddess | 57 / 2 / 0 | 8 `witchery:clay_jar` | — |
| Workshop · Gypsum and Oil | `distillery/gypsum`, `distillery/oil_of_vitriol` · distilling/gypsum | 54 / 2 / 0 | 10 `witchery:wood_ash` | — |
| Workshop · From Diamond to Refined Evil | `distillery/diamond_vapour`, `distillery/refined_evil` · distilling/diamond_vapour and refined_evil | 69 / 3 / 0 | 8 `witchery:clay_jar` | Rare |
| Circle Magic · Between Chalk and Gold | `cauldron/golden_chalk` · golden_chalk and chalkritual | 57 / 2 / 0 | 8 `minecraft:gold_nugget` | — |
| Circle Magic · Charge the Attuned Stone | `rite/rite_of_charging` · rite_of_charging | 75 / 3 / 0 | 1 `witchery:chalkritual` | — |
| Circle Magic · A Portable Barrier | `rite/rite_of_the_barrier_portable` · rite_of_the_barrier_portable | 66 / 2 / 0 | 6 `minecraft:glowstone_dust` | — |
| Circle Magic · A Whole Stack for Supper | `rite/rite_of_cooking` · rite_of_cooking | 57 / 2 / 0 | 8 `minecraft:coal` | — |
| Circle Magic · Plant the Circle | `rite/rite_of_natures_power` · rite_of_natures_power | 69 / 2 / 0 | 16 `minecraft:bone_meal` | — |
| Apothecary · The Kettle Has Its Own Rules | `workshop/kettle` · KettleBlockEntity.bottleBrew | 51 / 2 / 0 | 8 `minecraft:glass_bottle` | — |
| Apothecary · Stir Up the Grave | `kettle/brew_of_raising` · kettle/brew_of_raising | 57 / 2 / 0 | 8 `minecraft:bone` | — |
| Apothecary · Brew by Capacity and Order | `workshop/custom_brew` · WitchesCauldronBlockEntity.bottle / BrewMixture | 57 / 2 / 0 | 12 `minecraft:glass_bottle` | — |
| Apothecary · A Drop of Luck | `cauldron/drop_of_luck` · drop_of_luck | 69 / 3 / 0 | 5 `minecraft:nether_wart` | — |
| Apothecary · Stir the Redstone Soup | `kettle/redstone_soup` · kettle/redstone_soup | 66 / 3 / 0 | 12 `minecraft:redstone` | — |
| Poppets · Take Your Own Taglock | `field/self_taglock` · TaglockItem.bind at a bed | 42 / 2 / 0 | 5 `minecraft:bone` | — |
| Poppets · Bind the Death Protection Poppet | `field/self_poppet` · bound death-protection recipe and TaglockItem.isBoundTo | 57 / 2 / 0 | 8 `minecraft:string` | — |
| Poppets · Put a Ward on the Shelf | `gear/poppetshelf` · Poppet Shelf native block and protection lookup | 48 / 2 / 0 | 2 `minecraft:hay_block` | — |
| Poppets · A Curse and Its Cure | `rite/curse_of_misfortune`, `rite/cure_of_misfortune` · curse_of_misfortune and cure_of_misfortune | 78 / 3 / 0 | 16 `minecraft:string` | — |
| Infusions · Infuse the Soul of the World | `infusion/2` · kettle/soul_of_the_world and infusion_of_the_overworld | 81 / 4 / 0 | 10 `minecraft:glowstone_dust` | — |
| Infusions · Pay for a Hand Gesture | `field/infusion_cast` · InfusionEnergy paid Hand or power | 60 / 3 / 0 | 8 `minecraft:bread` | — |
| Infusions · Infuse the Ghost of the Light | `infusion/1` · kettle/ghost_of_the_light and infusion_of_the_light | 72 / 3 / 0 | 16 `minecraft:torch` | — |
| Infusions · Infuse the Spirit of Otherwhere | `infusion/3` · kettle/spirit_of_otherwhere and infusion_of_otherwhere | 75 / 3 / 0 | 2 `minecraft:ender_pearl` | — |
| Infusions · Infuse the Infernal Animus | `infusion/4` · kettle/infernal_animus and infusion_of_the_infernal | 81 / 4 / 0 | 6 `minecraft:blaze_powder` | — |
| Infusions · Cut a Mystic Branch | `rite/rite_of_the_mystic_branch` · rite_of_the_mystic_branch | 75 / 3 / 0 | 8 `minecraft:glowstone_dust` | — |
| Allies · Prepare the Mutating Sprig | `cauldron/mutating_sprig` · mutating_sprig fixed Cauldron | 60 / 2 / 0 | 10 `minecraft:bone_meal` | — |
| Allies · A Place for Owls and Toads | `field/tamed_pet` · MutatingSprigItem controlled creature mutations | 54 / 2 / 0 | 10 `minecraft:string` | — |
| Allies · Make the Seer Stone | `rite/rite_of_the_seer_stone` · rite_of_the_seer_stone | 63 / 3 / 0 | 4 `minecraft:obsidian` | — |
| Allies · Bind a Real Familiar | `rite/rite_of_binding_a_familiar` · rite_of_binding_a_familiar | 72 / 3 / 0 | 6 `minecraft:cod` | — |
| Allies · One Witch, One Request | `field/coven` · CovenWitch.members saved on the player | 66 / 3 / 0 | 4 `minecraft:book` | — |
| Allies · Gather All Six | `field/full_coven` · CovenWitch.covenSize | 81 / 4 / 0 | 12 `minecraft:glowstone_dust` | — |
| Journeys · Bind a Real Place | `rite/rite_of_binding_a_waystone` · rite_of_binding_a_waystone | 54 / 2 / 0 | 8 `minecraft:flint` | — |
| Journeys · Go Somewhere You Bound | `rite/rite_of_traveling_to_a_waystone` · rite_of_traveling_to_a_waystone | 60 / 2 / 0 | 8 `minecraft:glowstone_dust` | — |
| Journeys · Read the Crystal Ball | `field/prediction` · rite_of_the_crystal_ball / Predictions.read | 66 / 3 / 0 | 2 `minecraft:gold_ingot` | — |
| Journeys · Take the Broom Out | `field/broom_ride` · rite_of_infusing_the_broom / WitchBroom riding | 69 / 3 / 0 | 12 `minecraft:feather` | — |
| Journeys · Infuse a Longer Flight | `rite/rite_of_infusing_soaring` · rite_of_infusing_soaring | 75 / 3 / 0 | 16 `minecraft:feather` | — |
| Journeys · Offer a Biome to the Ring | `rite/rite_of_climate_change` · rite_of_climate_change | 81 / 3 / 0 | 10 `minecraft:glass_bottle` | — |
| Settlements · Find the Village Apothecary | `gear/garlic` · native Apothecary village trades | 45 / 1 / 0 | 2 `minecraft:emerald` | — |
| Settlements · Deal in Koboldite | `gear/koboldite_nugget` · Hobgoblin workshop, trades and mining | 48 / 2 / 0 | 1 `minecraft:lead` | — |
| Settlements · Make a Koboldite Implement | `gear/kobolditepickaxe` · kobolditepickaxe recipe | 63 / 2 / 0 | 6 `minecraft:iron_ingot` | — |
| Settlements · Collect Silver from the Vat | `gear/silver_dust` · SilverVatBlockEntity observed furnace results | 54 / 2 / 0 | 3 `minecraft:gold_ingot` | — |
| Settlements · A Hunter’s Silver | `gear/silversword` · silversword and native vampire mortality | 66 / 2 / 0 | 8 `minecraft:flint` | — |
| Dreamwork · Bottle a Journey into Dream | `kettle/brew_of_sleeping` · kettle/brew_of_love and brew_of_sleeping | 57 / 2 / 0 | 3 `witchery:icy_needle` | — |
| Dreamwork · Leave the Sleeping Body | `visit/dream` · DreamTravel and witchery:dream | 75 / 3 / 0 | 16 `minecraft:torch` | — |
| Dreamwork · Return with Somnian Cotton | `gear/somniancotton` · Somnian Cotton in normal Dream | 60 / 2 / 0 | 8 `minecraft:string` | — |
| Dreamwork · Bring Back the Rougher Cotton | `gear/disturbed_cotton` · Somnian Cotton in nightmares | 60 / 2 / 0 | 8 `minecraft:string` | — |
| Dreamwork · Spin Fanciful Thread | `wheel/fanciful_thread` · spinning/fanciful_thread | 66 / 3 / 0 | 12 `minecraft:string` | — |
| Dreamwork · Spin Tormented Twine | `wheel/tormented_twine` · spinning/tormented_twine | 66 / 3 / 0 | 12 `minecraft:string` | — |
| Dreamwork · Brew Flowing Spirit inside Dream | `kettle/brew_of_flowing_spirit` · kettle/brew_of_flowing_spirit restricted to Dream | 81 / 4 / 0 | 8 `witchery:clay_jar` | — |
| Dreamwork · Distil Fear and Will | `distillery/condensed_fear`, `distillery/focused_will` · distilling/spirit_brews | 72 / 3 / 0 | 10 `witchery:clay_jar` | — |
| Dreamwork · Gather Five Subdued Spirits | `defeat/spirit`, `gear/subdued_spirit` · native Dream Spirit spawns and drop | 66 / 3 / 0 | 8 `minecraft:bread` | — |
| Dreamwork · Congeal the Spirit | `kettle/congealed_spirit` · kettle/congealed_spirit | 75 / 3 / 0 | 8 `minecraft:glass_bottle` | — |
| Spectral work · Turn Wheat into Wormwood | `field/wormwood_mutation` · MutatingSprigItem.canMutateWormwood | 63 / 3 / 0 | 12 `minecraft:bone_meal` | — |
| Spectral work · Raise the Necromantic Stone | `rite/rite_of_necromantic_stone` · rite_of_necromantic_stone | 75 / 3 / 0 | 12 `minecraft:bone` | — |
| Spectral work · Burn the Graveyard Mist | `brazier/mist` · BrazierRecipe.MIST | 69 / 3 / 0 | 5 `witchery:quicklime` | — |
| Spectral work · Call a Banshee | `brazier/banshee` · BrazierRecipe.BANSHEE / SpectralUndead.summonNear | 75 / 3 / 0 | 12 `minecraft:bone` | — |
| Spectral work · Shape a Blank Spectral Stone | `rite/rite_of_necromancy_spectral_stone` · rite_of_necromancy_spectral_stone | 78 / 3 / 0 | 8 `minecraft:bone` | — |
| Spectral work · Bind What You Summoned | `rite/rite_of_necromancy_bind_spectral_stone` · rite_of_necromancy_bind_spectral_stone | 81 / 4 / 0 | 12 `minecraft:flint` | — |
| Spectral work · Give a Fetish Its Work | `rite/rite_of_binding_scarecrow` · rite_of_binding_scarecrow / FetishBinding | 81 / 4 / 0 | 4 `minecraft:hay_block` | — |
| Spectral work · Meet Death in the Circle | `defeat/death` · FetishBinding hidden result and DeathBoss | 135 / 5 / 1 | 12 `minecraft:gold_ingot` | Epic |
| Other realms · Make the Mirror’s Door | `rite/rite_of_the_mirror` · rite_of_the_mirror | 78 / 3 / 0 | 12 `minecraft:glass_pane` | — |
| Other realms · Visit the Reflection | `visit/mirror` · MirrorTravel / witchery:mirror | 81 / 4 / 0 | 12 `minecraft:gold_nugget` | — |
| Other realms · Read the Small Print | `rite/rite_of_imp_summoning` · rite_of_imp_summoning | 75 / 3 / 0 | 12 `minecraft:paper` | — |
| Other realms · Find the Lord’s Maze | `visit/torment` · Contract of Torment and witchery:torment | 84 / 4 / 0 | 24 `minecraft:torch` | — |
| Other realms · Learn Tormentum | `defeat/lordoftorment`, `spell/tormentum` · LordOfTorment and SpellKnowledge.TORMENTUM | 123 / 5 / 1 | 8 `minecraft:book` | Epic |
| Other realms · Face Leonard | `defeat/leonard` · summon_leonard and Leonard encounter | 108 / 5 / 1 | 12 `minecraft:blaze_powder` | Epic |
| Other realms · Make Room for More Brews | `gear/leonardsurn` · Leonard’s Urn and four Mystic Branch gestures | 72 / 3 / 0 | 16 `minecraft:glass_bottle` | — |
| Vampire trials · A Goblet from Lilith | `vampire/1` · native Lilith summon and blood transition | 84 / 4 / 0 | 6 `minecraft:glass_bottle` | — |
| Vampire trials · First Reserve of Blood | `vampire/2` · Vampirism feed to rank two | 63 / 2 / 0 | 6 `minecraft:leather` | — |
| Vampire trials · Six Careful Bites | `vampire/3` · Vampirism careful feed trial | 69 / 3 / 0 | 12 `minecraft:glass_bottle` | — |
| Vampire trials · Read Observations of an Immortal | `field/vampire_book` · vampirebook and native Wither Torn Pages | 69 / 3 / 0 | 2 `minecraft:book` | — |
| Vampire trials · Wait Out the Night | `vampire/4` · Vampirism rank-four night intervals | 72 / 3 / 0 | 8 `minecraft:glass` | — |
| Vampire trials · Take Ten Sun Grenades | `vampire/5` · Vampirism.onSunBurst | 75 / 3 / 0 | 8 `minecraft:quartz` | — |
| Vampire trials · Hunt Twenty Blazes | `vampire/6` · Vampirism.onKilled Blaze trial | 75 / 3 / 0 | 7 `minecraft:blaze_powder` | — |
| Vampire trials · A Poppy for Lilith | `vampire/7` · Vampirism.acceptPoppy | 78 / 3 / 0 | 8 `minecraft:gold_ingot` | — |
| Vampire trials · Four Separate Villages | `vampire/8` · VampireVillages distinct village tracking | 78 / 3 / 0 | 16 `minecraft:bread` | — |
| Vampire trials · The Covered Cage Trial | `vampire/9` · Vampirism feed and VampireVillages.isCaged | 81 / 3 / 0 | 18 `minecraft:iron_bars` | — |
| Vampire trials · Turn a Villager | `vampire/10` · Vampirism.madeVampireWithOwnBlood | 120 / 5 / 1 | 10 `minecraft:gold_ingot` | Epic |
| Vampire trials · Give the Blood Crucible a Charge | `gear/bloodcrucible` · VampireAbilities.chargeUltimate and Blood Crucible | 78 / 3 / 0 | 6 `witchery:globe_artichoke` | — |
| Vampire trials · Lay Vampirism Aside | `rite/remove_vampirism` · remove_vampirism | 81 / 3 / 0 | 16 `minecraft:bread` | — |
| Moon trials · Call the Wolf at Full Moon | `wolf/1` · curse_of_the_wolf / Lycanthropy.infect | 87 / 4 / 0 | 3 `minecraft:gold_ingot` | — |
| Moon trials · An Altar for the Wolf | `gear/wolfaltar` · wolfaltar recipe | 60 / 2 / 0 | 8 `minecraft:cooked_mutton` | — |
| Moon trials · Earn the Moon Charm | `wolf/2` · Wolf Altar gold offering | 66 / 3 / 0 | 8 `minecraft:bread` | — |
| Moon trials · Thirty Raw Mutton | `wolf/3` · Wolf Altar mutton offering | 57 / 2 / 0 | 6 `minecraft:leather` | — |
| Moon trials · Ten Tongues of Dog | `wolf/4` · Wolf Altar tongue offering | 66 / 3 / 0 | 12 `minecraft:bone` | — |
| Moon trials · Defeat the Horned Huntsman | `wolf/5` · Horned Huntsman trial and Lycanthropy rank five | 87 / 4 / 0 | 8 `minecraft:gold_ingot` | — |
| Moon trials · Ten Airborne Hunts | `wolf/6` · Werewolf trial airborne unarmed kills | 75 / 3 / 0 | 12 `minecraft:cooked_mutton` | — |
| Moon trials · Howl from Sixteen Places | `wolf/7` · Werewolf trial distinct nighttime howl chunks | 75 / 3 / 0 | 20 `minecraft:torch` | — |
| Moon trials · Tame Six Wolves | `wolf/8` · Werewolf wolf-form taming trial | 78 / 3 / 0 | 12 `minecraft:bone` | — |
| Moon trials · The Nether Hunt | `wolf/9` · Werewolf trial Zombified Piglin kills | 81 / 3 / 0 | 16 `minecraft:cooked_mutton` | — |
| Moon trials · Finish the Moon Trials | `wolf/10` · Lycanthropy rank ten and final hunt | 120 / 5 / 1 | 10 `minecraft:gold_ingot` | Epic |
| Moon trials · Brew the Wolf’s Offering | `kettle/brew_of_grotesque` · kettle/brew_of_grotesque | 60 / 3 / 0 | 8 `minecraft:glass_bottle` | — |
| Moon trials · Lift the Curse of the Wolf | `rite/cure_lycanthropy` · cure_lycanthropy | 81 / 3 / 0 | 16 `minecraft:bread` | — |

### Reusable FTB reward tables

**Witchery Common Workshop Stock** (`7B0AF00000000100`)

Earliest safe award. Oak Breath and Birch Breath. Oven fumes prove access to the supplies.
Draws appear on Oak Breath and Birch Breath.

| Entry | Count | Weight |
| --- | --- | --- |
| `witchery:clay_jar` | 8 | 23 |
| `witchery:wood_ash` | 5 | 20 |
| `witchery:seedsmandrake` | 3 | 15 |
| `witchery:seedssnowbell` | 3 | 14 |
| `witchery:seedsartichoke` | 3 | 12 |
| `minecraft:glass_bottle` | 8 | 12 |
| `witchery:quicklime` | 4 | 4 |

**Witchery Rare Alchemical Stocks** (`7B0AF00000000200`)

Earliest safe award. From Diamond to Refined Evil. The player has an operational powered Distillery and its first advanced reagent route.
Draws appear on From Diamond to Refined Evil.

| Entry | Count | Weight |
| --- | --- | --- |
| `witchery:gypsum` | 3 | 22 |
| `witchery:oil_of_vitriol` | 2 | 18 |
| `witchery:tear_of_the_goddess` | 2 | 16 |
| `witchery:odour_of_purity` | 2 | 14 |
| `witchery:whiff_of_magic` | 2 | 13 |
| `witchery:chalkritual` | 1 | 10 |
| `witchery:infernal_blood` | 1 | 7 |

**Witchery Epic Reagent Cache** (`7B0AF00000000300`)

Earliest safe award. Any marked Death, Tormentum, Leonard, vampire-ten or werewolf-ten capstone. All entries are reusable reagents or vanilla materials without unique boss gear.
Draws appear on Meet Death in the Circle, Learn Tormentum, Face Leonard, Turn a Villager, Finish the Moon Trials.

| Entry | Count | Weight |
| --- | --- | --- |
| `witchery:clay_jar` | 24 | 20 |
| `witchery:chalkritual` | 2 | 20 |
| `witchery:oil_of_vitriol` | 5 | 18 |
| `witchery:gypsum` | 6 | 14 |
| `witchery:odour_of_purity` | 5 | 13 |
| `minecraft:gold_block` | 2 | 10 |
| `minecraft:diamond` | 3 | 5 |

### Tips

Thirty-four tips live under
`minecraft/kubejs/assets/auram/tips/witchery`. Their examples cover
horticulture, Altar capacity, brewing, travel, companions, Dream, and
the transformation trials. Six explain the ranked powers.

## Forge verification

Run `--playtest witchery` with a reobfuscated gameplay fixture built from
`AuramMagicProgression/src/witcheryTest/java` and the matching Magic jar in
an isolated server. The scenario uses three players. It stages finished
brews, paired frames and transformation ranks, then uses the real cutting,
bottling, infusion, shift and Adapt action paths. Check the server log for
each power and the final `PLAYTEST PASS`. This does not test crafting every
ingredient, earning every native rank or rendering on a client.

For a client check, walk a second player into the hedge before and after
joining the team. Listen to the two heartbeat pitches, compare the vampire's
outline to a bystander's view, and stand up during a howl to check that
your scent trail stops. Check the action picker with both toast and bowl
available. Repeat with the relevant adaptation disabled.

### Earlier Journal and field guide checks

These results and screenshots predate the six replacement powers.
AuramCore 1.0.213 passed 156 automated tests. A Forge 47.4.10 dedicated
server on Java 17 verified native Witchery operations, including guide and
Akashic Tome entry, paid rites and brewing, ownership on saved batches, and
rank-dependent perk effects. The Journal reward sweep staged progression
receipts for all 103 quests and verified 211 automatic rewards per eligible
teammate, seven manual rolls across all three tiers, and no duplicate
payments. A second server boot checked saved quest progress, perk ranks, and
reward receipts. A separate server also booted with Witchery absent.

The isolated Forge client ran with a hidden window, muted audio, and the
narrator prompt disabled. It loaded all 28 authored tips and rendered the
actual Journal and Witchery field guide. The overview shows the full layout
with completed dependencies revealed for review.

[Journal overview](witchery/overview.png) ·
[Chapter entry](witchery/welcome.png) ·
[Quest detail](witchery/detail.png) ·
[Circle and infusion branches](witchery/circle-and-infusion-cluster.png) ·
[Witchery field guide](witchery/native-field-guide.png)
