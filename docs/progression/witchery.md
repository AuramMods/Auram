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
Research the replacement seen in the port's archived Auram
Spinning Wheel replay before writing the crafting directions for the
current pack.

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

## Research still in progress

Trace the current beginner-to-endgame flows through the guides, recipes,
state and native success branches before fixing the Journal routes.
The source inventory includes the garden, settlements, power workshops,
Circle Magic, both brew systems, four infusions, Poppets and Taglocks,
symbology, companions, fetishes, travel dimensions, bosses and both
transformation tracks. Use the installed data and each native result to
identify their usable milestones.
