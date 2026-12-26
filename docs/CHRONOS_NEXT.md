# Chronos: what is next

Paused on December 26, 2026 to move the laptop. Nothing below is released. The
pack still has Chronos 1.0.6, AuramCore 1.0.444 and Witchery 1.0.6.

## Finished code waiting for tests

| What | Branch | State |
| --- | --- | --- |
| Chronos 1.0.7: cheaper searches in Occultism, Astral Dimension, Ars Nouveau, Terramity and Twilight Forest | [AuramChronos `work/wave-2`](https://github.com/AuramMods/AuramChronos/tree/work/wave-2) | 135 unit tests passed. 11 of 12 scenes passed on a small server with no wrong answers. The twelfth had a mistake in the scene. A review found one bug, fairy jars on a Sable ship. Both are fixed since, but not tested again. |
| AuramCore 1.0.445: mods can no longer crash startup by registering at the same time | [AuramCore `fix/registry-setup-race`](https://github.com/AuramMods/AuramCore/tree/fix/registry-setup-race) | Unit tests passed. No game has started with it yet. |
| Witchery 1.0.7: an altar is checked once per search, not once per block | [Witchery `perf/altar-single-check`](https://github.com/AuramMods/Witchery/tree/perf/altar-single-check) | 730 of 731 game tests passed. The other is about banshees. |
| Test script: prints what each mob and machine costs, and stops when mods fail to load | [Auram `work/chronos-wave-2`](https://github.com/AuramMods/Auram/tree/work/chronos-wave-2) | Script tests passed. It lands together with Chronos 1.0.7. |

The startup crash is real for players too. Deep Aether registers its placement
modifiers while other mods may be writing to the same registry. It stopped one
full pack start today. It has nothing to do with Chronos.

## Do these first

1. Run the scenes on the small server with the current 1.0.7 jar.
2. Run the banshee test on Witchery's main. If it fails there too, the altar
   change is not to blame.
3. Find out why the Naga hung the server. In the full pack census, Twilight
   Forest's Naga stayed in its block breaking loop (`Naga.m_8024_`) for over half
   an hour, in a pen with other mobs. The loop goes through every block inside the
   Naga's own hitbox, so the hitbox was probably enormous. Nobody looked at its
   size. If a potion, a size mod or another mob can do that in a normal world, it
   freezes a real server.
4. Fix three scenes for the full pack. `BossPedestal` and `AstralChecks` had no
   player in their first pass, and `ArsHelpers` counted two source jars where it
   expects one. All three failed with Chronos off, so the scenes are the likely
   cause.
5. Get the census of what every mob and machine costs. The first try died in the
   startup crash and the second in the Naga, so there are no numbers yet. Leave
   the Naga out if step 3 takes long.
6. Start the full pack with all three new jars: scenes, every mob, and each
   patched call checked against the original. Then the loaded world, the minimal
   demo and two worlds in a hidden client.
7. Merge, release and install the three mods, then land the script.

## Ideas, not started

Let the census decide the order. Picking targets from a measured world has beaten
going through mods one by one: 718 scouted places gave about 30 worth touching.

| Idea | Why it might pay | What to know first |
| --- | --- | --- |
| Environmental: deer look for threats among everything alive nearby | Runs on every start and continuation of the goal | Reading the code, it looked cheaper than reported. Wait for its number. |
| Naturalist: every snake looks for players, and only then asks whether it is a rattlesnake | Cheap question last | Not checked by hand |
| Mowzie's Mobs: the Sculptor reads a 26 by 26 layer every idle turn. Frostmaw, Baby Foliaath and flying boulders search before asking whether it matters. | Five small fixes | Rare mobs, so probably little gain |
| Ice and Fire: sirens test sight to every water block near them. Three smaller ones. | One siren does up to 1,000 cells a time | Only while swimming |
| Our own mods: `QuantumControls` reads both platforms before the cheap checks, and `TrainWorkMixin` scans for soil before testing for water | Easy, our source | Only runs with the unlock active |
| Dreamtinker's list of who wears the trait | Costs about what it saves | Make it cheaper or drop the patch |
| Witchery: finding the connected part of an occupied home, and the door of a shelter | A real search that a worker could do | The other scouted worker jobs became cheap enough on the server thread |
| Movement and collision, 13% of a loaded tick. Melee hooks from Adapt and Bewitchment, 12%. Block breaking hooks, 7%. | The largest shares left | They have to see the live world in order, so look for wasted work inside them first |

## More machines

Each run needs a computer to itself, because only one game may run at a time on
each. These do not depend on each other, so they can go to different machines:

* scenes on the small server
* the full pack census
* the full pack with every patched call checked
* the loaded world, which gives useful times only on a quiet machine
* Witchery's 731 game tests, 11 minutes here with the Mac busy

`scripts/chronos.py` builds a whole server folder. Another machine needs Java 17,
this repository with its jars, and `server/libraries`. Compare Chronos on and off
on the same machine, never across two. The Mac was 76 to 88% busy with other
programs during the last timed runs, and strict response times could not be
confirmed. A quiet machine would settle that.

## Where things are

Scripts, jars, logs and the scouting reports are on the laptop in
`~/development/chronos-evidence`. Start with `wave2-build/run.sh` for test runs,
`wave2-build/costs.py` to rank a census and `wave2-build/base-banshee.sh` for
step 2. The hang is in `wave2-build/logs/stack1.txt`, the startup crash in
`zoo-crash/deep-aether-startup-race.txt`. How to write a patch is in
[CHRONOS_PORTING.md](CHRONOS_PORTING.md#patch-a-search-in-another-mod).
