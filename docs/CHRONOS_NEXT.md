# Chronos: what is next

Wave 2 is done: Chronos 1.0.8, AuramCore 1.0.445 and Witchery 1.0.7. The
releases say what changed. This is what is left.

## Ideas, not started

Let the census decide the order. Picking targets from a measured world has beaten
going through mods one by one: 718 scouted places gave about 30 worth touching,
and one profile of 34 kinds gave three fixes for the whole pack.

These come from the census and the profiles of December 26, 2026.

| Idea | Why it might pay | What to know first |
| --- | --- | --- |
| Titanium's `RecipeUtil`, used by six Industrial Foregoing machines. The stonework factory takes 0.3 ms a turn, the resourceful furnace shows up in the loaded world too. | It copies every recipe of a type on each call, and goes through the copy for a smelting result | Small and safe. `Shelf` already has the short list. |
| Listeners for "a living thing ticked" | 22% of the time all mobs take goes to about 60 mods that each ask a small question about every mob, every turn. No single one is above 2%. | Many only want players and leave at once. Something could read that from their code and not call them for a cow. Every listener has to be proven, not guessed. |
| Spiders, 0.2 ms each | Half of it is the climbing mod, which works out the collision boxes around a spider twice a turn | Real work, so look for what can be kept from one half to the other |
| Primal's snakes, crocodiles and lions, 0.25 to 0.6 ms each | Snakes look for eggs block by block and every part of the body pushes for itself | Rare outside their biomes |
| Hullabaloo's vacuum hopper, 0.6 ms | Searches its whole range for items every turn | Ask less often, or only after an item moved |
| Clibano, vanilla shulker boxes, block activators and ender watchers, 0.2 to 0.5 ms | From the census only | Profile them first |

These come from reading code. The census put only the Sculptor near the top, and most
of its time went to pushing and collisions.

| Idea | Why it might pay | What to know first |
| --- | --- | --- |
| Naturalist: every snake looks for players, and only then asks whether it is a rattlesnake | Cheap question last | Not checked by hand |
| Mowzie's Mobs: the Sculptor reads a 26 by 26 layer every idle turn. Frostmaw, Baby Foliaath and flying boulders search before asking whether it matters. | Five small fixes | Rare mobs, so probably little gain |
| Ice and Fire: sirens test sight to every water block near them. Three smaller ones. | One siren does up to 1,000 cells a time | Only while swimming |
| Our own mods: `QuantumControls` reads both platforms before the cheap checks, and `TrainWorkMixin` scans for soil before testing for water | Easy, our source | Only runs with the unlock active |
| Witchery: finding the connected part of an occupied home, and the door of a shelter | A real search that a worker could do | The other scouted worker jobs became cheap enough on the server thread |
| Movement and collision, 13% of a loaded tick. Melee hooks, 12% before Bewitchment's share was fixed. Block breaking hooks, 7%. | The largest shares left | They have to see the live world in order, so look for wasted work inside them first |

## Open questions

* `AstralChecks` failed twice in the full pack with Chronos off, while the Mac was
  swamped, and passed every other time. The scene now says what the player and the
  husk had on them when it fails.

## More machines

Each run needs a computer to itself, because only one game may run at a time on
each. These do not depend on each other, so they can go to different machines:

* the full pack census, 13 minutes
* the full pack with every patched call checked
* the loaded world, which gives useful times only on a quiet machine
* Witchery's 731 game tests, 11 minutes here with the Mac busy

`scripts/chronos.py` builds a whole server folder. Another machine needs Java 17,
this repository with its jars, and `server/libraries`. Compare Chronos on and off
on the same machine, never across two. Other programs used 42 to 85% of
the Mac during the last timed runs, and strict response times could not be
confirmed. In the slowest moment they held 15.4 of 16 cores. A quiet machine
would settle that.

## Where things are

Scripts, jars, logs and the scouting reports are on the laptop in
`~/development/chronos-evidence`. `wave2-build/run.sh` starts any test run,
`wave2-build/closing.sh` the checks before a release and `wave2-build/costs.py`
ranks a census. The startup crash is in `zoo-crash/deep-aether-startup-race.txt`.
How to write a patch is in
[CHRONOS_PORTING.md](CHRONOS_PORTING.md#patch-a-search-in-another-mod).
