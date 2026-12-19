# World startup performance

## JEI at client launch

AuramIndex loads `config/auram/jei/manifest.json` and its numbered parts before
the title screen or Quick Play. The extra time belongs to game startup. The
client runs JEI registration once against the shipped recipe, tag, registry and
mod display data, including the item variants from the pack's creative tabs.
It keeps the resulting runtime across worlds. Login binds personal bookmarks
and history. Transfers use the current player and menu. The server still
decides what can be crafted.

The pack puts bookmarked recipes first and draws only the visible page.
You can still enable JEI's Craftable sort. That option asks transfer handlers
to check the live inventory against results before displaying them, which
can make large usage lists slow to open.

This assumes one matching Auram configuration. Server sync and `/reload` still
update gameplay but never replace the JEI catalog. Search terms use the client
language and settings at launch. Restart after changing language or search
index settings. If the catalog cannot be read, repair the installation and
restart. Joining a world will not regenerate it.

### Regenerate after content changes

1. Stage the intended production jars, scripts, datapacks and config in a
   disposable copy of the full client. Use an unmodified, fresh singleplayer
   save with default pack settings and no personal data or extra datapacks.
   Don't use a server, a development mod set, or a player's existing save.
2. Create a temporary output directory outside the pack. Launch once with
   `-Dauram.jei.export=/absolute/path/to/catalog.gz` and open the save. Only
   this explicit maintainer mode starts JEI in the world. Wait for `Exported
   Auram JEI catalog` in the log, review plugin errors, then quit and remove the
   JVM option. Never ship the option or the save.
3. From the pack root run
   `python3 scripts/install_jei_catalog.py /absolute/path/to/catalog.gz`.
   This replaces the complete set under `minecraft/config/auram/jei/`, including
   deletions. Commit the manifest and every numbered part together. Do not
   concatenate parts manually or include the temporary gzip. The installer
   splits the compressed stream every 4 MiB. Reinstalling the same export
   produces the same bytes and paths.
4. Test a clean client without the export flag. Check `Auram JEI catalog ready`
   before connection, first inventory search and transfer, then reconnect. Compare
   categories and variants against the authoring client offline, especially after
   updating plugins or serializers. The gameplay join snapshot below is separate.
5. On a normal pack release, review changes since the last catalog export.
   Regenerate it for any content changes, or explicitly reuse it for unchanged
   content. Pass `--confirm-jei` to `scripts/release.py` after review. The release
   commit stamps the planned `auram.json` version into the config manifest and
   lists it in the changelist. The launcher doesn't install root `auram.json`.
   Never set a future build number by hand. The manifest version is the only
   catalog identity; no player, modlist or server fingerprint is involved.

### AuramIndex 1.0.2 verification (build 2133)

The clean launcher projection contained one production jar, a 36-byte manifest
and three parts (4,194,304, 4,194,304 and 128,502 bytes). No root `auram.json`
or previous player cache was needed. The export included 64,958 synced recipes,
not just the shared join snapshot. Signed test builds 4 and 5 installed the
same parts with only the manifest changing between builds. A fresh client
using the upgraded files read build 5 and finished JEI in 48.87 s before the
title screen, without entering a world.

The full singleplayer client finished preload in **52.9 s**, including 43.4 s
inside JEI, before Quick Play. The first playable render callback opened the
creative inventory, searched for `iron ingot` (17 matches, 49 ms), and opened
recipes and uses (20 and 8 ms). The inventory screen itself still took 4.38 s
to open. A JEI transfer placed four planks and the player crafted a table.
The old client had no runtime on that callback and first exposed it 490 s
after play began. That interval includes idle time between scheduled batches.

One hidden run each, Java 17, Forge 47.4.10, JEI 15.20.0.129, 20 GiB heap,
854×480, render/simulation 6/5, no shaders or vsync, focus active, Dynamic FPS
installed with a 120 FPS target. Times are successive render callbacks,
including the inventory request. Settled windows start at least 120 s after
play began and at least 5 s after the first runtime observation.

| Client and 120 s window | FPS | Median ms | p95 ms | p99 ms | Worst ms |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1.0.0 first | 18.91 | 26.15 | 55.00 | 267.06 | 9294.64 |
| 1.0.0 settled | 63.69 | 12.88 | 26.15 | 40.59 | 699.97 |
| 1.0.2 first | 27.85 | 21.67 | 42.63 | 125.12 | 7351.86 |
| 1.0.2 settled | 59.03 | 14.50 | 25.62 | 37.11 | 621.18 |

Concurrent JVMs put the machine under heavy, varying load. First Quick Play
screen / playable player were at 288 / 642 s and 736 / 1309 s of JVM uptime
respectively. Those totals include unrelated work such as integrated-server
EMC calculation. They do not isolate a launch or join time delta. The preload
timer measures the work moved to launch. Post-GC heap after the first windows
was 10,626 vs 10,587 MiB for the whole client and integrated server.

For the first save, after the initial loading overlay, perfkit reported 2,001
inclusive `JeiStartWork.afterFrame` samples and 743 `IngredientFilter.addIngredient`
samples in the control and neither in the new run. These are Render thread
JFR execution samples, not durations or disjoint counts (lab sources #3
`baseline3/client.jfr`, 12,104 samples, and #4 `production/client.jfr`, 6,845;
`performance/perf info`, `report` and `sql` on `frames.total`). In #4 all 34
samples in `CreativeModeInventoryScreen.<init>` were under vanilla creative tab
construction (`performance/perf tree 4 --focus 'CreativeModeInventoryScreen.<init>'`).
This is not a measurement of the whole delay. Other mods' stalls remain.

The offline comparison found all 557 ingredient-type and category rows from
the live export, including 57,495 item stacks, 1,331 fluids, 31,469 crafting
recipes, 3,965 Create spout recipes and all 29 Industrial Foregoing StoneWork
routes. Item registry IDs and catalyst sets matched. Generated lists are not
byte-identical: Tinkers casting and Thermal disenchantment repeat IDs different
numbers of times, anvil variants and Thermal generated names differ, and
Slice & Dice supplied extra rows. Create automatic brewing varied between 886
and 1,000 even across live runs. The same two layout errors (Apotheosis
socketing and JER villager) occurred in the old, live and preloaded runs.

Two saves used the same JEI runtime and identical catalog records. Attaching
took 4.35 and 5.62 ms, detaching 1.20 and 0.89 ms. The first login still
received 28,164 live recipes and seven live tag registries in addition to
36,795 reused recipes and 24 reused tag registries.

**Dedicated test limitation:** Portalix 1.3.5 loads `ClientLevel` on the
dedicated server at `GunNetwork.register:24`, preventing startup. As in
`tools/entry-qa`, the loopback pair omitted Portalix and Touch N Motion and
used matching DimDoors keys. Only that test used a separately exported
catalog. The full pack and shipped data ran in singleplayer.

The loopback client finished preload in 54.72 s before connecting. It kept
one runtime through `/reload`, resource reload, a canceled join, reconnect,
respawn and a switch to another server. Three attaches took 0.38–2.01 ms.
First-frame search worked before the server opened Curios. The first transfer
produced output before reload; the player picked up the crafted table on
reconnect and on the second server. Bookmarks followed the server.

Both multi-session runs recorded one JEI start, zero audited bulk operations
after startup, identical records across sessions and unchanged catalog files.
No startup or ingredient indexing appeared in the Render thread samples in
#5 `production-all/client.jfr` (7,443, includes #4) or #6 `remote2/client.jfr`
(12,265), using the same perfkit commands. A diagnostic heap dump after the
last transfer paused the client long enough to time out. A six-hop reference
check found old worlds or players held by other mods, including a shared
Ars Nouveau armor renderer reachable through JEI items. It found no session
root owned by AuramIndex. This does not establish leak-free play for the pack.

## Historical measurements

The November 22 singleplayer capture covers the Create World screen, integrated server startup, login, and the first rendered frame. The initial datapack load took 13.82 seconds. The first request for a full Overworld spawn chunk took 28.66 seconds, then the initial player spawn waited another 4.83 seconds for a neighboring chunk. Forge's in-process config sync took about 12 seconds. JEI took 36.03 seconds after login, including 23.20 seconds registering recipes and 8.99 seconds building the search filter.

## Changes

- AuramCore skips Forge's server config payloads when the transport is the integrated server's in-process connection. Forge still negotiates the mod list and sends configs on remote transports.
- AuramCore defers the biome search around each concentric ring candidate until a placement query reaches that candidate's seven-chunk range. Full-list lookups, including structure location, start any remaining searches and keep vanilla ordering and candidate random sources. The original eager calculation is available with `-Dauram.worldgen.eagerStructureRings=true` for comparisons.
- Cyclic's JEI integration retains the Packager and machine categories and drops its duplicate registration of the standard crafting list. Psychedelicraft's fluid layouts use the installed JEI method for linking recipe slots.
- AuramCore fixes WorldEdit's property cache, JERM's missing repair ingredients, Mekanism More Machines' unavailable replicator map, JER's cartographer preview, Verdant's missing wood variants, and Upgradable Tools' smithing entries for absent output items.
- The AuramCore bundled sticks recipe uses the registered item ID. The pack fixes the Olympic Citadel's potion loot, Starbunclemania's optional crucible drop, Verdant's growth predicate names, optional Cyclic blood slime recipes, Evolved Mekanism's Ender IO alloying data, Nameless Trinkets' icons, and Terramity's advancement parent. Satiscraftory 1.1.3 removes the two retired conveyor loot tables. ProjectE still maps EMC and skips the per-recipe warning spam.

## Verification

The Forge 47.4.10 headless fixture used the reobfuscated AuramCore 1.0.26 artifact, ModernFix, Blueprint, TerraBlender, Thaumaturge, Atmospheric, Autumnity, Environmental, and the shipped 219-placement DnT datapack. All **876 ordered positions** matched the eager implementation across four ring seeds. The eager ring calculation took **4.17 to 6.12 seconds** per seed in that fixture. Each near-spawn membership check completed in under one millisecond. These are timings for the ring calculation and placement check.

The full Auram pack matched all 876 positions as well. The eager calculations took 10.2 to 13.0 seconds per seed in that run. The near-spawn checks again completed in under one millisecond. The full pack reached its first frame in 139 seconds on a fresh world and 91 seconds on reopen. The original capture used a different pack snapshot and world seed, so those two figures describe the validation run.

Forge's in-process handshake took 0.35 seconds in the full pack and sent zero config packets. The headless fixture verified that Forge still builds remote config payloads, and a loopback dedicated server sent the expected packets. End-to-end LAN and dedicated client login remain unverified.

Cyclic's JEI registration took 0.98 seconds on the first login and 0.55 seconds on reopen. The full client no longer emitted the targeted Cyclic, Psychedelicraft, WorldEdit, JERM, Mekanism More Machines, Verdant, or Upgradable Tools errors. ProjectE mapped 19,585 EMC values with exploit diagnostic logging disabled.

A separate fixture ran the final release jar with JEI, Just Enough Resources, Supplementaries, and Moonlight. JER registered its categories during both world loads without a cartographer error.

## Follow-ups

- The first full spawn chunk waited 14.1 seconds in the patched full pack, and the neighboring login chunk waited another 7.2 seconds. Ksyxis already skips bulk spawn preparation. Test prefetch of the actual spawn candidates with fixed seeds and the same pack build. Loading speculative candidates can put more work on the startup path.
- JEI still took 40.23 seconds on first login and 37.60 seconds on reopen. Flight Recorder found tooltip extraction in 305 of 358 samples that contained JEI index insertion during initial filter construction. Suffix-tree work appeared in 32 samples. These are sampled stacks across both logins. A change that preserves tooltip search should focus on extraction first and account for world switches, resource reloads, and searches made during indexing.
- Thaumaturge rebuilt its aspect index on both logins, with 0.53 and 0.86 seconds between its cache-miss and cache-write messages. The same-save reopen reported different recipe fingerprints in 14 groups, including Auram, Create, and Draconic Evolution. Trace which recipes change between the two loads before modifying cache invalidation.
- Distant Horizons initializes data stores and generator queues for all loaded server dimensions. Benchmark with distant generation disabled in the fixture to distinguish queue activity from database work. Lazy database initialization needs to preserve chunk hooks, a player's first visit to a dimension, and shutdown ordering. DH 3.3.3 also moved `WorldGenerationQueue`, so the older AuramCore queue-priority mixin no longer reaches that target. Verify the new queue's scheduling before porting it.
- The remaining datapack warnings include Malum's incomplete generated recipe unlock definitions, unresolved optional tag entries, Apotheotic Additions' loot rules, missing Curios slots, and Tinkers' recipe edge cases. Each needs a source-specific correction or a balance decision about the intended outcome.
- Redirected and ModernFix intercept the same block-state cache allocation. The observed run used ModernFix's implementation. Flywheel's fallback and DH's OpenGL and custom-generator warnings require their own graphics or dimension tests. TT20's singleplayer warning needs a separate A/B test of its tick acceleration behavior.

## Shared recipe and tag data

AuramCore prepares fingerprints for shared crafting recipes and static tags at
dedicated-server startup and after a datapack reload. Compatible clients compare
them with the snapshot they prepared at launch. Matching sections are referenced
by index. Forge sends unmatched recipes, mod-generated recipes, and dynamic
registry tags in their normal order. The client restores each complete packet
before the existing Minecraft and Forge handlers apply it. The Forge registry
handshake and player and mod data sync continue to run.

The snapshot stores item and tag member names, so a server and client can share
data even when their local numeric registry IDs differ. The client binds names to
the active registries and copies recipe stacks before publishing a new recipe
manager. Integrated sessions use their existing in-process sync. The older
join measurements below include deferred JEI work that no longer runs on login.

To refresh the bundled snapshot after pack recipe, tag, or registry changes,
install the target pack in a disposable dedicated Forge server directory. Use
Java 17 and run the generator from the pack checkout.

```sh
python3 scripts/generate_join_snapshot.py /absolute/path/to/disposable-server --java /absolute/path/to/java17
```

The tool boots that server, exports its effective data, waits for a clean
shutdown, and installs the snapshot under `minecraft/config/auram`. Commit the
generated file with the pack update. An older, missing, or incompatible snapshot
automatically falls back to the normal join packets for affected sections.

For paired captures, run the same mod builds and world with
`-Dauram.join.disableSnapshot=true` and `-Dauram.join.disableJeiScheduling=true`
as the control. Compare first playable frames and confirmed JEI searches
separately. The join packet probe reports payload bytes before compression.

### Join validation

The paired 1,510-recipe Forge fixture ran on loopback. These are single runs per
configuration. The payload figures exclude compression and the separate cache
layout and negotiation packets.

| Measurement | Normal sync | Snapshot and deferred JEI |
| --- | ---: | ---: |
| Cold join to first playable frame | 3.416 s | 2.950 s |
| Cold join to usable JEI search | 3.420 s | 3.952 s |
| Reconnect to first playable frame | 2.170 s | 1.946 s |
| Reconnect to usable JEI search | 2.170 s | 2.383 s |
| Recipe payload | 200,954 B | 74,077 B |
| Tag payload | 33,893 B | 21,625 B |
| Recipe decode, cold | 38.3 ms | 15.4 ms |
| Recipe decode, reconnect | 6.0 ms | 3.2 ms |

The fixture also verified a newly added recipe and item tag after `/reload`,
vanilla recipe and usage lookup, JEI transfer handler registration, and tooltip
search. The full pack leaves Immersive Engineering's generated recipes in live
sync because their serializer depends on join-time preparation.

The full-pack paired captures used the same 63,000-recipe loopback fixture.
First movement went from 58.7 s to 26.4 s on cold join and from 51.2 s to 17.2 s
on reconnect. Treat elapsed times as individual runs affected by parallel
work on the host. The packet readings were consistent across both joins.

A later production-build run reached first movement at 18.8 s on cold join
and 13.4 s on reconnect. JEI search was usable at 63.1 s and 50.0 s. Inventory
opened during both joins before JEI finished. The live `/reload` changed the
server fingerprint. The client received the new item tag and recipe in normal
order and completed one JEI rebuild.

| Full-pack payload | Normal sync | Snapshot |
| --- | ---: | ---: |
| Recipes | 18.45 MB | 11.78 MB |
| Tags | 1.28 MB | 0.49 MB |
| Cache recipe and tag layouts | — | 0.10 MB |
| Recipe decode, cold | 5.38 s | 5.12 s |
| Recipe decode, reconnect | 4.06 s | 4.39 s |

The snapshot login offer adds about 8.4 KB before compression. The client also
spent 195 ms on the cold join and 152 ms on reconnect binding 27,047 cached
recipes. Forge's registry handshake and the 1.94 MB FTB Quests definition
packet still ran.

The singleplayer smoke switched between two distinct saves and verified that
the second save's new recipe and item tag were present only there. Movement
was ready at 77.9 s and 50.6 s. JEI search was ready at 174.2 s and 109.2 s.
