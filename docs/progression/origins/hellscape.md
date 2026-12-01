# Hellscape origin progression

The [Hellscape chapter](../../../minecraft/config/ftbquests/quests/chapters/origin_hellscape.snbt)
appears in Origin for players who chose Hell. The existing
[Nether realm chapter](../../../minecraft/config/ftbquests/quests/chapters/dimension_hellscape.snbt)
still starts on arrival in the Nether. Its fortress and bartering quests help
players provision the two origin branches.

## Installed encounters and recipes

- Blood Magic **3.3.5-47**, Forge 1.20.1. Sanguine Scientiem's
  `altar/blood_altar` entry shows the eight-rune Tier II and 28-rune Tier III
  shapes. The native `altar/reinforcedslate` recipe spends 2,000 LP on a Blank
  Slate. `altar/imbuedslate` spends 5,000 LP on a Reinforced Slate at Tier III.
  See the [Blood Magic chapter notes](../bloodmagic.md).
- The two [blackstone recipes](../../../minecraft/kubejs/data/auram/recipes/origin/hellscape)
  accept Polished Blackstone for Blank Slates and Blank Runes. They use the
  native 1,000 LP slate cost and the native rune recipe's seven stone blocks,
  one slate and reusable blood orb. Glowstone for the Tier III caps generates
  in the Nether.
- Terramity **0.9.8**, Forge 1.20.1. The guide's `bosses/shadow_wizards` entry
  identifies the Chthonic Dungeon below Nether lava, the Chthonic Cathedral on
  the Nether roof and the Offering Pedestal. The Chthonic Dungeon's Conjurlings
  and Gatmancers drop Occult Fabric. The pedestal accepts the fabric and
  summons Merlin and Circe. Circe's phase transition brings in Archmage
  Gundalf. Gundalf's native drop table supplies Antiprisms. See the
  [Terramity chapter notes](../terramity.md).
- The Perish Staff's native right-click procedure converts ordinary Bedrock to
  mineable Decayed Bedrock. The Hellscape reward gives the staff after the
  player reaches the Chthonic Dungeon route. The existing staff route via the
  ocean Trial Spire remains available through Terramity's own chapter.

## Quest path

```mermaid
flowchart TD
  Start[A Foothold in the Ash] --> Altar[Eight Runes in Blackstone]
  Start --> Fabric[Cloth Beneath the Lava]
  Altar --> Slate[A Working Blood Altar]
  Fabric --> Gundalf[The Last Shadow Wizard]
  Slate --> Travel[Beyond the Ash]
  Gundalf --> Travel
```

| Quest | Personal evidence | Reward |
| --- | --- | --- |
| A Foothold in the Ash | Select Hell | |
| Eight Runes in Blackstone | Use a Tier II or higher altar | Iron Sword for the Dagger of Sacrifice recipe, manual claim |
| A Working Blood Altar | Supply the slate input yourself and finish it at Tier III or higher | |
| Cloth Beneath the Lava | Hold Occult Fabric, or have the recorded Gundalf victory | Perish Staff for reaching the cathedral, manual claim |
| The Last Shadow Wizard | Earn Terramity's Gundalf kill or recent personal damage credit | |
| Beyond the Ash | Earn both the Imbued Slate and Gundalf receipts | Permanent personal travel unlock, automatic claim |

A successful altar output persists in AuramCore's Blood Magic receipts for
the player who supplied the input. The boss receipt covers the credited
killer and living players in the same dimension who dealt damage in the
preceding 60 seconds. Existing receipts qualify after a pack update, including
when the item has been spent or stored. Owning an Imbued Slate or an
Antiprism does not satisfy the capstone. The periodic personal claim check
allows an FTB teammate to earn the reward after the party completes the
chapter. A character who picks another origin has their own origin path.

This chapter uses the three existing guides and their Adapt advancement and
reward tracks. A fresh solo run's pacing depends on locating the structures,
building the altar and winning the fight.

## Verification

An isolated Forge server used the installed Blood Magic and Terramity jars,
the production AuramCore jar and all five linked quests. The fixture crafted a
Blank Slate from Polished Blackstone and finished native Imbued Slates with
real Tier III multiblocks. Terramity boss deaths granted credit, and an
Antiprism alone did not. The fixture checked both missing-proof cases,
out-of-order party catch-up, automatic personal claims, portal travel checks,
actual FTB Essentials teleports and saved unlocks after reconnect.

The Journal layout and the length of a fresh survival expedition need an
in-game QA pass.
