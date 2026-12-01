# Arcane origin in Auram

The Origin chapter connects the installed Twilight Forest 4.3.2508, Botania
450, and Thaumaturge 1.1.21 on Minecraft 1.20.1 and Forge. The player starts
in Twilight Forest's Mushroom Forest. Their existing Lexica Botania and
Thaumonomicon are available through Books. This chapter reuses **Nightowl**,
**Elven**, and **Thaumaturge** through the linked chapters and their existing
gameplay XP, adaptations, and reward tables.

## Research before authoring

- Botania's installed Lexica entries `basics/pure_daisy` and
  `basics/rune_altar` show the conversion and wand-finish steps. The pack
  replaces normal Livingwood, Livingrock and Manasteel inputs with Aether
  lumber, Mossy Holystone and Thermal Steel. The local counterparts for
  this route are Twilight Oak Logs, Mossy Mazestone and Ironwood Ingots.
  Mossy Mazestone comes from the Labyrinth and Ironwood smelts from raw
  Ironwood. Twilight's Lich Tower library and room chests carry Ender Pearls.
  A Diluted Mana Pool handles the 6,000-mana pearl infusion and the 10,000-mana
  Manasteel recipe separately. The Earth Rune costs 5,200 mana, one Manasteel,
  mana powder, stone, a coal block and a red or brown mushroom. Finish it with
  Livingrock and the Wand of the Forest.
- The shipped Thaumonomicon's `first_steps`, `unlock_infusion` and
  `infusion` entries cover the Workbench, Thaumometer, alchemy research,
  recognition of Auram and Praecantatio, and the Matrix. The installed
  `dimensional_crystals` and `twilight_ore_quartz` placed features make all
  six primal crystal types and quartz available in Twilight Forest. The
  Matrix uses arcane stone bricks, Nitor, the six crystals, and 150 vis.
  The Cloud Ring is a low-instability example. The native infusion recipe
  uses a Mundane Ring, one Aer crystal, one feather, and 50 Aer essentia.
- The Twilight Forest Journal already guides Naga → Lich → three branches.
  Its late encounters are the Hydra after the Minoshroom, the Ur-Ghast after
  the Knight Phantoms, and the Snow Queen after the Alpha Yeti. Two of the
  three branches provide a goal near the end of the realm without requiring
  the troll caves, Lamp of Cinders, or Final Plateau. The Auram encounter
  advancements use actual player kills in Twilight Forest. Separate trophy
  collection criteria allow teammates or returning players with trophies
  to register their evidence without spending the trophy. The native
  Twilight Forest advancement unlocks can also be shared by the realm's
  existing quest bridge, so those are unsuitable on their own as personal
  boss proof.

## Journal progression

| Quest ID suffix | Quest | Proof or prerequisite |
| --- | --- | --- |
| `0100` | Under the Mushroom Canopy | The player has selected Arcane. |
| `0200` | The Runic Garden | The player's successful Botania wand finish at a Runic Altar. |
| `0300` | The Working Matrix | The installed Thaumaturge infusion completion event credited the player. |
| `0400` | One Art Mastered | The Runic Garden or The Working Matrix. The underlying evidence is checked per player. |
| `0500` | Two Crowns of Twilight | Two distinct Hydra, Ur-Ghast, or Snow Queen proofs. Personal kills and inventory trophy criteria can be mixed. |
| `0600` | Beyond the Canopy | One magic route and two boss proofs. Automatic, personal dimension travel reward. |

The chapter ID is `7AD2010000000000` in **Origin**, before **Realms**
and **Materia**. The cross-chapter links open Botania's welcome,
Thaumcraft's First Instruments, and Twilight Forest's Under Perpetual Dusk.
The magic routes and boss expedition open together. This lets a player
claim material from a boss branch while building their workshop.

An existing successful rune or infusion and the player's existing kill
advancements count. The trophy criteria record inventory changes that
include the three specific trophies inside Twilight Forest. A trophy never
needs to be consumed. Existing trophies can register on pickup. A shared
party can complete the Journal nodes together. The final reward verifies
each claimant's own magic and boss evidence, and late qualifiers receive
the automatic reward even if their party previously finished the chapter.

The travel reward persists with the player. It opens outbound portals,
cross-dimension teleports and the other realms, including the End. Access
to portable Nomadic Tents is available during the expedition. The origin
respawn continues to apply. Kitchen Sink has free travel from selection
and has no Origin quest.

The existing Realm and Materia quests supply XP, Knowledge, adaptations
and items. This chapter pays the travel unlock as its capstone. The
one-to-three-hour target is a pacing goal for the route. It has no
fixed time requirement.

## Verification

A Forge 47.4.10 fixture loaded the four relevant chapters, the three new
local recipes, and the personal advancement data. It exercised the rune
completion hook, the infusion completion event, a boss kill criterion,
and trophy pickup criteria. A shared FTB party finished the chapter using
one magic branch. The other player was denied the reward and an FTB
Essentials teleport until their own branch and bosses qualified. Both
players could teleport after their personal reward, and the unlock
survived reconnecting. Kitchen Sink had immediate realm access.

A full survival run is still needed to time the one-to-three-hour target
and inspect the Journal at playing zoom.
