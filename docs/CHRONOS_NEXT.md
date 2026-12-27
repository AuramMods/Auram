# Chronos: what is next

Wave 3 is Chronos 1.0.9, AuramAdapt 3.0.16, Witchery 1.0.8 and a fix to the pack's
Incendium override. The releases say what changed. This is what is left.

## What wave 3 taught

A profile of the loaded world picked the targets. The plan before it was the small
listeners that about 60 mods run for every mob, every turn. In pens of idle mobs they took
22% of all mob time. In the loaded world the ones a mob's kind rules out came to 0.4%
of the server thread, and that idea was dropped. The profile showed our own Adapt
instead, with 18%.

Share of the server thread in the loaded world, from one run each on a busy Mac:

| What | 1.0.8 | Wave 3 |
| --- | --- | --- |
| Adapt | 18.2% | 10.8% |
| ... when somebody is hit | 5.7% | 1.2% |
| ... when a block is dug | 9.7% | 6.5% |
| Dreamtinker looking for a golden face | 3.9% | 0.2% |
| Incendium rolling armour and swords for every dropped item | 2.0% | 0.1% |
| Witchery looking up a scrying camera | 1.1% | 0% |
| Bosses' Rises looking around every player | 0.8% | 0.1% |

Tried and dropped: a shortcut for Pehkui's sizes in area searches. It was right and
saved nothing.

## Ideas, not started

Take a new profile first, with `lab.load` and a flight recording, and let it decide.

| Idea | Why it might pay | What to know first |
| --- | --- | --- |
| Adapt, what is left of digging | 3.5% is skills giving experience, the rest is dropped items entering the world | Mostly real work |
| Pehkui in area searches, 3 to 5% | Every entity in every searched section is asked for its scaled box | Pehkui forgets its answer every turn, so remembering its answer does not help. Asking only for entities near the edge of the box might. |
| Incendium's main clock, about 1% | It runs a command as every mob, every turn, before it asks whether the mob has a number | Needs another marker for mobs that have one |
| Listeners with a rule about gear, effects or blocks, 4% | Astral Dimension, Draconic Evolution, Malum, Aether Redux and Curios lead | `Idle.java` on AuramChronos branch `work/idle-listeners` proves from bytecode which kinds of mob a listener ignores. It agreed with 84 listeners read by hand, but only knows kinds. |
| Primal's snakes, crocodiles and lions, 0.25 to 0.6 ms each | Snakes look for eggs block by block and every part of the body pushes for itself | Rare outside their biomes |
| Hullabaloo's vacuum hopper, 0.6 ms | Searches its whole range for items every turn | Ask less often, or only after an item moved |
| Clibano, vanilla shulker boxes, block activators and ender watchers, 0.2 to 0.5 ms | From the census only | Profile them first |
| Movement and collision, melee hooks, block breaking hooks | The largest shares left | They have to see the live world in order, so look for wasted work inside them first |
| Witchery: finding the connected part of an occupied home, and the door of a shelter | A real search that a worker could do | The other scouted worker jobs became cheap enough on the server thread |

Looked at and left alone: Nyf's Spiders. Of its 4.9%, at most 0.5% is wasted.

## Open questions

* Response times under load are still not confirmed on a quiet machine. The last run took
  64 ms a tick with Chronos and 138 without. The slowest 1% of digging confirmations
  took 137 ms with factories running and 77 without, while other programs used 39 to
  48% of the Mac. With 1.0.8 it was 263 against 165.

`AstralChecks` used to fail now and then on a swamped Mac. TT20 lets effects run by
the clock when the server lags, so a five second effect is gone after four slow turns.
A scene that waits for an effect has to look every turn.

## More machines

Each run needs a computer to itself, because only one game may run at a time on
each. These do not depend on each other, so they can go to different machines:

* the full pack census, 13 minutes
* the full pack with every patched call checked
* the loaded world, which gives useful times only on a quiet machine
* Witchery's 731 game tests, 11 minutes here with the Mac busy
* AuramAdapt's core and content tests, more than 40 minutes with the Mac busy

`scripts/chronos.py` builds a whole server folder. Another machine needs Java 17,
this repository with its jars, and `server/libraries`. Compare Chronos on and off
on the same machine, never across two. When other programs use more than half of
the Mac, only the shares of a profile mean something, not the times.

## Where things are

Scripts, jars, logs and the scouting reports are on the laptop in
`~/development/chronos-evidence`. `wave2-build/run.sh` starts any test run,
`wave2-build/closing.sh` the checks before a release and `wave2-build/costs.py`
ranks a census. `tools/shares.sh` says what the server thread did in part of a flight
recording and `tools/Versus.java` compares two. `wave3/jobs` has a report for
every job, `wave3/adapt` the verdict on each of Adapt's 1,861 busiest handlers.
How to write a patch is in
[CHRONOS_PORTING.md](CHRONOS_PORTING.md#patch-a-search-in-another-mod).
