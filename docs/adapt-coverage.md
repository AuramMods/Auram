# Check the Adapt redesign

`adapt-coverage.tsv` maps the original save IDs to the approved design. The `spec` column is the line in `adapt-redesign-proposal.md` at `d6cd1420`. The audit reads that commit and checks each link against `adapt-skills.txt`. A blank result means unverified. Keep the historical inventory intact.

Run `python3 scripts/adapt_coverage.py --java /path/to/java --details` with Python 3.11+, a JDK 17 compiler or newer, and the pack's Forge server libraries. It prints the disposable directory, starts a fresh loopback server, captures the registered powers after Adapt starts and shuts down. `--jar /path/to/AuramExample-1.2.3.jar` replaces a jar in that copy only. Repeat it for coordinated builds. The fixture never belongs in the pack.

Use `--registry /path/to/adapt-registry.tsv` to inspect the same run with its neighboring `adapt-loaded.tsv`. The latter records the files Forge loaded and their SHA-256 hashes. `--review auram:nuclear/shield_fit` shows the player-facing text, enabled state, ranks and digest for that ID. Check the wording against actual behavior before entering the digest in `reviewed_text`.

Pass fresh JUnit XML directories with `--reports dir1 dir2`. Set `checks` to a JSON object mapping `unlock`, `purchase`, `off`, `I`, `II` and, where applicable, `III` to `fully.qualified.Class#test name` from the reports. A test can exercise several steps. Record the migration test in `migration`. For origins, pairs, playtests and shared checks, use `scenario` instead. Skipped, failed and missing tests give no credit. Use reports from the same build as the probe. Inspect the assertions and keep the gameplay evidence. The audit cannot judge whether a test proves what its name claims.

Record the owning source commit and the pack commit that installed the jar as full Git SHAs. `artifact` is `filename.jar@sha256` with the full hex digest. The audit compares the loaded mod with the checkout and that pack commit. Verify release provenance, remote merge and installation in Prism separately. Exit 1 means outstanding work. `--template` prints a blank ledger, not an update to the existing one.

## Run the gameplay checks

For the player controls and upgrade choices, see [Using Auram adaptations](progression/adapt.md).

To build the shared fixtures together, point `projects` at the directory containing the four Progression checkouts. Use Java 17. A candidate `mods` directory must contain only the seven production jars. Omit `--mods` to use the installed pack. Use fresh output directories, not a live instance.

```sh
python3 scripts/adapt_replay.py "$fixtures" --build "$projects" --mods "$mods"
python3 scripts/adapt_replay.py "$fixtures" --mods "$mods" --case economy --case upgrade
python3 scripts/adapt_replay.py "$fixtures" --mods "$mods" --case dimensions --case origins --case sandsight
python3 scripts/adapt_replay.py "$fixtures" --mods "$mods" --optional
python3 scripts/adapt_replay.py "$fixtures" --installed
```

`--case` boots a separate world per scenario. `--help` lists the names. The optional check starts Interface and the seven mods without Core. It repeats without Adapt, then with Adapt and Witchery. Each run checks a falling pig's collision after Forge closes network registration. The installed check runs the full dedicated distribution with no jar overrides. It compares the seven files Forge actually opened against the checkout and its Git commit. Neither startup test substitutes for the gameplay assertions. For the other fixtures, see Adventure's `gameplay/README.md` and Tech's `src/techLab/README.md` and `src/integrationTest/T02-T12-T20.md`.

From the AuramTechProgression checkout, run `./gradlew -I /path/to/Auram/tests/adapt/gameplay.gradle reobfAdaptGameplayJar`. Use the same dependency overrides as the candidate Tech build. The task writes a separate test mod to `build/playtest/adapt-gameplay-lab.jar`. Never install it in Prism. It creates players and changes blocks in its test world.

From the pack checkout, run `python3 scripts/adapt_coverage.py --java /path/to/java --playtest fallout --fixture /path/to/adapt-gameplay-lab.jar`. Add the same `--jar` overrides as for the registry run. Repeat with `fieldmedic`, `hotbrick`, `blueprint`, `cleanroom` and `surveyline`. Each run creates a new world, connects server players and writes a JUnit report in the printed directory on success. A missing report means the test did not finish. Check `console.log` for `PLAYTEST FAIL` or a startup error.

For `dimensions`, build the fixture in AuramProgression instead. Add `-PauramGameplaySources="$PWD/src/gameplay/java"` to the Gradle command. This replaces the bundled scenarios but keeps the shared player and report code.

For `arcane`, build in AuramMagicProgression with `-PauramGameplaySources="$PWD/src/arcaneTest/java"`. The server needs Forbidden & Arcanus and its dependencies. In full-pack tests the fixture supplies a safe Kitchen Sink landing and expires new-player protection so damage tests run immediately. The `dimensions` and `origins` scenarios supply their own landing sites. These are disposable worlds, not tests of terrain generation.

For `wicken`, use `src/wickenTest/java` in the same mod. The Hexerei scenario brews a batch, dries herbs, grinds chalk, dips candles, rides a broom and burns sage. It checks the powers at each rank and with them turned off. Crow taming can award XP. The check for unattended herb collection starts after taming.

Use `src/malykTest/java` for `malyk` and `src/witcheryTest/java` for `witchery`. Both run in Magic. Malum checks the scythe's return, paid altar links, projectile capture, paired runes and single-use spell echoes. Witchery checks hedge collision, shared meals, bottle traps, mirrored spells, private heartbeat signals and a consenting pack.

For `naturist`, use Magic's `src/naturistTest/java`. The fixture grafts a tree, completes a Forest ritual, runs an altar, plants and removes caches, summons an animal and generates FE. It checks both adjacent batteries and a Botania mana pool.

In Magic, build `demonic`, `occult` and `druid` with `src/demonicTest/java`, `src/occultTest/java` and `src/druidTest/java` respectively. For the two-player crossovers use `fluxlens` with Magic's `src/fluxLensTest/java` and `jetrescue` with Tech's `src/jetRescueTest/java`.

### Upgrade an old save

Build the fixture in AuramProgression with `-PauramGameplaySources="/path/to/Auram/tests/adapt/upgrade/java"`. Run it with `--playtest upgrade`. Keep the baseline commit available locally. The runner uses a disposable world and boots Forge four times:

1. Load the original seven jars from `d6cd1420`. Have the old serializer write two synthetic profiles with mixed ranks across all 295 powers. Put those snapshots in the test database after shutdown so the old server's Power cap cannot trim the test purchases. Two other players test earned milestones without purchases and a guest with no credit.
2. Load the candidates. Check all 294 changed IDs against the personal unlock records. Keep or refund half the purchases, then disconnect.
3. Check the saved decisions and resolve the other half. Try each resolved choice again. Check the refund against the actual Knowledge spent and one Power per purchase.
4. Reload and replay the choices. Check XP, Knowledge, Power, the disabled pan setting, retained ranks and both unchanged ranks of Thaumic Sense. Inspect `upgrade-0.log` through `upgrade-3.log` and the four XML reports.

## Installed releases

Forge loaded the seven releases together from a disposable copy of Auram `1cde3d881a`. The registry contained 295 distinct powers on 55 lines: 55 Adventure, 101 Magic, 115 Technology and 24 dimension powers. The 884 cumulative rank descriptions matched the reviewed text.

The downloaded jars passed the economy, origins and fallout scenarios. After installation, two fresh servers repeated origins and fallout with the same pack files as the startup check. The [origin test](https://github.com/AuramMods/AuramProgression/commit/80ebbd3e3c32161e0557fe3b8cf261fd75755acb) now selects blocks on the Aristocrat’s personal core, not the wand. That change only affects the test. The ghost plan cost 0.2 Roh and placed no blocks.

Each row links to the published jar. The source commit, release tag, downloaded file, installed file and pack commit were checked together. The last column counts passing tests from the production Gradle build, not the separate gameplay runs.

| Release | Replaced | Source | Pack | SHA-256 | Build tests |
| --- | --- | --- | --- | --- | ---: |
| [AuramAdapt-3.0.15.jar](https://github.com/AuramMods/AuramAdapt/releases/tag/v3.0.15) | `AuramAdapt-3.0.14.jar` | [445779ee6b](https://github.com/AuramMods/AuramAdapt/commit/445779ee6bc3b5a3ed2db63bc1940f611b97c4ef) | [7767aba3a8](https://github.com/AuramMods/Auram/commit/7767aba3a8cb273afc8ab12031e9cd2b027d50e2) | `fcc1eef6a0338005d4690c9d095794d60daf8e3f853f2e6fafbb3b3e416690d9` | 1542/1542 |
| [AuramAtmos-1.0.1.jar](https://github.com/AuramMods/AuramAtmos/releases/tag/v1.0.1) | `AuramAtmos-1.0.0.jar` | [cb23833dbe](https://github.com/AuramMods/AuramAtmos/commit/cb23833dbe03993155c2408f7a82d2bb99b9077d) | [22810080c1](https://github.com/AuramMods/Auram/commit/22810080c1fb4b9d77510d1e0d4379dfc6b97e5a) | `821ac6551f63fa7bebc9a27f11e26c3cecb0d221cf22713effd23302fac66cfa` | 143/143 |
| [AuramAtlas-1.0.2.jar](https://github.com/AuramMods/AuramAtlas/releases/tag/v1.0.2) | `AuramAtlas-1.0.1.jar` | [ca055c08b4](https://github.com/AuramMods/AuramAtlas/commit/ca055c08b4373d151be0d188296bb4545e98a7e9) | [89fcf5cdc7](https://github.com/AuramMods/Auram/commit/89fcf5cdc7a7caee4583f6958b14b1b7c23e5307) | `4a8405767f9537b09e1a5e0222d6452299352decd7c452d428a41325d5a720da` | 42/42 |
| [AuramProgression-1.0.1.jar](https://github.com/AuramMods/AuramProgression/releases/tag/v1.0.1) | `AuramProgression-1.0.0.jar` | [60b10aa372](https://github.com/AuramMods/AuramProgression/commit/60b10aa3723880cc00111afa2dce866a5fa5a992) | [fb971c8c22](https://github.com/AuramMods/Auram/commit/fb971c8c225365254706196a258cad0fcab5a432) | `5ed7d5213234b7feea5cc954f065249d9868204aa22d8f5caa189ce6eb73f5fa` | 76/76 |
| [AuramAdventureProgression-1.0.1.jar](https://github.com/AuramMods/AuramAdventureProgression/releases/tag/v1.0.1) | `AuramAdventureProgression-1.0.0.jar` | [dc307806e7](https://github.com/AuramMods/AuramAdventureProgression/commit/dc307806e71488bd7d82b9033d5b7adddd236a63) | [5528689005](https://github.com/AuramMods/Auram/commit/55286890052933bca049f78ffef66f91a8f0f9ee) | `d676f5461895058b3b0ae3c6a0663b006b7f9bf18a804d889b36a7524e8716f8` | 32/32 |
| [AuramMagicProgression-1.0.1.jar](https://github.com/AuramMods/AuramMagicProgression/releases/tag/v1.0.1) | `AuramMagicProgression-1.0.0.jar` | [6352ee188b](https://github.com/AuramMods/AuramMagicProgression/commit/6352ee188b918e321b97190085b043edab8a5695) | [1cde3d881a](https://github.com/AuramMods/Auram/commit/1cde3d881a314821ed3ee95f0fe4c4ac3227a386) | `e32ce61971b9aa9ac7b207e9a182eeb328d7121dd76593969344fb9db134284f` | 46/46 |
| [AuramTechProgression-1.0.1.jar](https://github.com/AuramMods/AuramTechProgression/releases/tag/v1.0.1) | `AuramTechProgression-1.0.0.jar` | [3f2c6879b6](https://github.com/AuramMods/AuramTechProgression/commit/3f2c6879b6009348cb28b6566063b4b721ba61de) | [0454aa1998](https://github.com/AuramMods/Auram/commit/0454aa19988cfc995ac47ea0d54fabcd1f5f9558) | `938bc220411573233a38dff3c334414786e7de6b278e848f7a025e9b84252575` | 13/13 |

The gameplay reports below cover individual changes as they landed. The installed registry check is separate. It verifies the files Forge actually loaded, not whether a particular ability works.

## Candidate runs

- Smoke Screen and Compressed Vent passed 95 consecutive server ticks with two connected players. Both husks pursued the mage, lost sight of both players, saw them through the vent and lost sight again on release. Two off-axis rays stayed blocked. Both clients saw the same wall-clipped jet through renewal. The center's mean pixel difference from the clear wall fell from 27.81 to 2.91 with AuramBliss and from 33.73 to 0.79 without shaders. It rose to 22.12 and 13.14 on release. Duplicate starts did not repeat the 25 Ember or 50 mL charge. The one renewal cost 10 mL. See `src/scene877Test/README.md` in AuramMagicProgression for the paired replay.
- `NouveauIntegration` passed at tick 2638 in a full pack. The five purchases covered mana and health costs, a willing healing target, a familiar swap, a directional burn and a moving light. Pedestal Chorus rejected partial payment and a blocked chest, then waited for Source before finishing the second recipe. The test also switched each power off.
- A coordinated Forge run loaded all seven versioned jars, one copy each. The registry matched the reviewed names, descriptions, enabled states and cumulative rank text for all 295 powers. The audit checks these separately from gameplay.
- Three minimal servers started without Core or FTB Essentials: with Adapt, without Adapt and with Adapt plus Witchery. A pig fell through open air on the first tick. That test catches channel registration during collision, even when nobody has joined. The servers shut down without loading the missing teleport manager. These setups test startup, not a playable pack.
- The full-pack `SandsightIntegration` replay passed the 32 guide and follower packet stages at tick 1225. `ThaumaturgeIntegration` passed at tick 114 and `WitcheryIntegration` at tick 652.
- Adventure passed 477 checks across the 55 powers, including 165 paid rank checks. In the Pan Parry run, a timed block returned the projectile. The Adventure repository has the server runner in `gameplay/` and a per-power list in `docs/adventure-coverage.md`.
- Crossover 855 passed on a full server. One player drew heat from a ProjectE condenser and dropped the charged reservoir for the next player. Heat Exchange II could not launch the cart. III launched it once. A full reservoir left the burn intact. Neither returning the heat nor drawing twice from that burn worked, and the condenser kept its inventory and EMC.
- Two clients each completed 32 Sandsight stages in Atum and on Mars. The run recorded 592 frames and 112 shader readings. The guide saw cover 12 blocks west, then shelter 11 blocks west in an east wind. With shaders off in Atum, the guest's near fog distance changed from 3 to 10 blocks on joining the wake, back to 3 on leaving, then 10 on returning and 3 when disabled. Mars has no native sand fog without shaders. The test checked packets and directions there, not a change in vanilla fog.

- Adapt `23ee1f4f9` passed 1,542 Forge tests. The registry probe reads the control and cumulative stats at each rank. Progression `0820fa87` passed 74 tests. Atmos `292e60a2` passed 143, including the Vapor pulse and vent rules. Atlas `eea4ccd` pins the matching Atmos API. Its build passed 42 tests.
- `ArchivalIntegration`, `ArchmageIntegration`, `WickedIntegration` and `ElvenIntegration` passed on separate full servers at ticks 246, 874, 1263 and 1240. The four runs exercise 24 powers, including the personal unlocks, rank prices and disabled behavior.
- `ThaumaturgeIntegration` passed at tick 114. A player earned First Steps, learned Thaumic Sense and caught up on six of nine discoveries. The other three stayed pending. The player completed the native vis amulet infusion. The pack's backpack filter used to drop all 65 infusion recipes during iteration. With the filter fixed at `2e90c675`, all 65 survived and the same 16 backpack recipes were removed.

- M04: `AstralIntegration` passed at tick 2891. Build `src/astralTest/java` in AuramMagicProgression. It checks the six powers through purchase, ranks and disable, including a blocked altar, a broken beam and a lens turned from the altar. The player must trace a star, not just find its paper. An actual attunement, Infuser craft and Gateway trip supply the later proofs. The test checks the dropped gem, chalice refill, mounted trip and consenting passenger.

- The coordinated server loaded 295 distinct approved IDs. All 55 lines matched their names, enabled flags and rank counts, including the two ranks of Thaumic Sense. This checks registration, not behavior.
- `EconomyIntegration` passed at tick 76 with AuramAdapt `ed53cb9ee` (4,449 core tests) and at tick 102 with all seven versioned candidates. The server checked all 884 prices, one Power per purchase, the level 14/15 Masterwork gate, every effective rank and the absence of mutation kits and bundles on these 55 lines. A stock Swords bundle cost 20 Knowledge and one Power. Removing its Masterwork returned the cost.
- `FalloutIntegration` passed at tick 449. It reversed the wind over a radioactive road, checked both directions against live readings, then crossed into the Wasteland. The client route solver read real server packets. Dropping a row of samples left a gap. Expired readings also showed as unknown.
- `EmbersIntegration`, `PneumaticsIntegration` and `TheurgyIntegration` passed at ticks 156, 197 and 561. The three full-pack runs used the same 583 runtime jars. They checked 17 powers, 51 rank effects, disabling and refunds. Build each fixture with its mod's `src/<name>Test/java` directory, then run `--playtest embers`, `pneumatics` or `theurgy`.
- `UpgradeIntegration` passed all four full-pack boots at ticks 78, 312, 311 and 312. The old profiles exercised keep and refund for every changed purchase, including a restart halfway through. The unpurchased examples covered Chef, Naturist, Nuclear and Earthling.
- AuramAtmos `cb23a73c5864b8079c164bfa3385a05210463c09` passed 140 tests. The field and wind changes are in the production jar used for candidate testing.
- `DemonicIntegration` passed at tick 1095 and `OccultIntegration` at tick 1627. Both covered all 18 ranks and disabled effects. One datura healed a spirit from 16 to 19 HP under the pack's healing rules. The same test rotated eight workers without losing a handoff.
- `DruidIntegration` passed at tick 220. `FluxLensIntegration` passed at tick 288 with a paid burst, a full jar, an empty wand and a broken prism. `JetRescueIntegration` passed at tick 146. The pilot paid 5 mL for one lift and the drone spent 100 mL to deliver one 500 mL canister.
- `NaturistIntegration` passed at tick 1632 on a full-pack server. It checked the six personal unlocks, prices, all 18 rank effects and the disabled cases.
- Two hidden clients shared a reduced Forge server with real Atmos and Atlas fields. Both showed yellow fallout over purple Flux on the map and minimap. The player without Survey saw no fallout. Turning off each layer separately removed just that layer. After a Sense refund the first player saw only fallout. These captures used the rendering API, not physical mouse clicks.

- AuramAdapt `b7b39a4cafefd1c870ea55b16a07a70327599372`: 4,448 core tests and 21 Forge `LearnActionsTest` cases passed. `AURAM-REDESIGN.txt` in that checkout describes the JSON and SQLite replay tests. These cover the choice and saved purchases, not the external providers' unlock evidence.
- Disposable full-pack servers passed `ArcaneIntegration` at tick 914 and `WickenIntegration` at tick 1176. The candidates include the changed Magic families, not the final combined release.
- `MalykIntegration` passed at tick 623 and `WitcheryIntegration` at tick 642. Both ran all 18 rank steps and disabled cases per family. Witchery wrote its passing XML and saved all dimensions before the idle test JVM needed termination. These tests check server effects and packets, not client rendering.
- `DimensionIntegration` passed at tick 2633 across all 24 powers, including each disabled effect. With Twilight progression enforced, the Highlands refused a dash and the forest then allowed it. Atum and Mars both tested Sandsight. On Mars both players started in full dust. The follower received cover only inside the moving wake after opting in. These checks read server state and packets, not rendered pixels.
- Run `origins` from the Progression gameplay source set. `OriginIntegration` passed at tick 261 with nine survival players, including Random into Dune. Cloud could not buy a forecast with a constellation paper alone. Discovering Armara unlocked the forecast and ritual pin. The run checked 1,000 work for One Thousand, 8,000 work and 25,000 placements or removals for travel. Dune placed stone from a loaded freight car. Aristocrat spent 0.2 Roh on a ghost plan without changing any blocks. Hell took 1,000 damage and survived at 2 HP. Blood Debt spent all 25,000 LP and locked out other rescues for 600 ticks. The fixture supplies the sites, equipment, track graph and progress receipts.
- T01 and T03–09 passed 274 checks: six per power for 45 powers, three crossovers and Circuit Survey. A test input corrected the expression without changing the live redstone reading. The wind farm lifted a villager and delivered a crate. Two scrubbers spent energy and removed radiation upwind. The ME order put three blocks through a real train, leaving no extra cargo. Obelisk Front and Ore Passport use a clock because WorldEdit takes compass clicks.
- T02 and T12–20 passed ten dedicated scenarios covering 58 unlocks and 174 paid ranks. The Railhead run also checked the docked and missing train, reload, track supply and permissions. The fixture code and replay command live in AuramTechProgression under `src/integrationTest`.

`hotbrick` checks burn transfer, smelting and thawing. `blueprint` scans a reactor shell and compares dry runs. `cleanroom` follows paid Scrubber work and checks the radiation field. `surveyline` checks a private return route and a rescue with a third player who was not invited.

The fallout check uses handheld and placed meters, buys each rank and reads the actual Atmos packets in the Overworld and Wasteland. The Atmos unit tests exercise drift, warnings, routes and unknown cells. Neither test proves the map is legible on a client. The Field Medic check covers consent, swapping a dose before acceptance, the injector threshold, treatment from a barrel, disabled powers and XP from personal treatment only.
