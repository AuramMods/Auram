# Aristocrat

The player starts in Adventure at Trek's Wooden Manor with an equipped Portable
Roh Core. Open manor storage to earn the supplies for a first ambient tap
and a peyote crop. The workshop and garden branches can run in parallel.

In new terrain, each 32 by 32 chunk region has a 50% chance to try one
manor site. The site must be in a forest, taiga, plain, savanna or one of
Trek's original spruce biomes. Trek's six-chunk village buffer still applies.
Existing chunks and saved starting positions do not change.

AuramOrigins searches the first random-spread placement for the manor.
The KubeJS overrides move it out of Trek's shared rare set so the search
always uses `auram:wooden_manors`. When updating Trek, run
`python3 -m unittest discover -s tests -p test_wooden_manor.py` to check
the overrides against the bundled ZIP.

| Milestone | What the Journal checks |
| --- | --- |
| Search the Estate | Personally interact with a storage block inside a Wooden Manor. |
| Charge the Pocket Core | Credit the worn core with actual Vis or ambient starlight. |
| One Thousand | Change 1,000 blocks with Imperium. Claim a Mekanism solar generator, cube, cable, Energy Tablet, and a Roh Energy Tap. |
| Sunlight on the Wire | Make a portable Roh job draw FE from a rechargeable item. The Energy Tablet can go in a functional Curio slot. |
| A Garden on Sand | Place a peyote plant with Imperium and harvest a fully grown one. |
| Paper and a Drying Table | Craft a wooden Drying Table, collect dried peyote by hand, and craft a peyote joint. |
| Take Flight | Take off while PeyoteFlight grants flight and consumes saturation. |
| Work by Hand | Finish both branches and reach 8,000 Imperium block changes. Unlock survival controls with proper-tool mining. Jade displays the matching tool. |
| The Gates of the Estate | Place 25,000 blocks or remove 25,000 blocks. Your personal ledger counts the two separately. Unlock normal survival and cross-dimension travel. |

A successful replacement can add one to each directional tally and only one
to total Imperium work. State-only writes, previews and skipped writes do
not earn credit. Hand placements and removals start counting when the player
unlocks survival controls. Quest dependencies are shared by the party.
The rewards also check each player's own evidence. Earlier Imperium versions
did not keep separate directional totals, so prior edits have no backfill.

The quest links lead to the existing Imperium and Psychedelicraft Materia
chapters. The player's two starter branches use Imperium 1.0.14's portable
tap and paid edit paths, Mekanism 10.4.16.80's solar and battery equipment,
and Psychedelicraft 1.20.1-port.6's Peyote, Drying Tables and Peyote Flight
guide entries.

The reobfuscated build was verified on an isolated Forge server with the
installed mod versions. The smoke test used the native portable starlight
and FE paths, ran successful Imperium edits, grew and harvested peyote in
Adventure, and checked the thresholds, teammate isolation and reconnect.
A hidden client confirmed the Journal layout and the Jade shovel hint.
The fixture seeded high counters to exercise the boundaries. A full-length
survival run is still needed to measure pacing.
