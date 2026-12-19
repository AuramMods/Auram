# Natural save attribution

**Disposable copies only.** This Java 17 agent edits the first quest chapter
twice and writes transformed classes and timing data under `tail-observer/`.
It is not a mod. Never put it in a player instance or a timed confirmation.
It requires the Chronos smoke property and the real path of its own working
directory. Use a fresh copy for every process.

Start at the pack root in Bash with `java17`, `jar`, `smoke` and a stopped
`shop/world` from the [workshop replay](../../docs/CHRONOS_LAB.md#mixed-workshop-replay).
Use matched builds and pin the mods. Do not use a live save as `shop`.

```bash
bin=$(dirname "$java17")
lab=$(mktemp -d); lab=$(cd "$lab" && pwd -P)
export_asm=--add-exports=java.base/jdk.internal.org.objectweb.asm=ALL-UNNAMED
"$bin/javac" "$export_asm" -d "$lab/classes" scripts/chronos_tails/*.java
printf 'Premain-Class: tails.TailAgent\nBoot-Class-Path: clock.jar\n\n' > "$lab/manifest"
(cd "$lab/classes" && "$bin/jar" cf ../clock.jar tails/TailClock*.class &&
  "$bin/jar" cfm ../observer.jar ../manifest tails/TailAgent*.class)
settings=(lab.areas=2 lab.site=workshop lab.stagger=true
  lab.rows=OPEN,LOCKED,BLOCKED,FEEDING,BOTTLES,BREW,SMOKE,CAMPFIRE,RACK
  lab.machines=0 lab.villagers=0 lab.drops=0 lab.capture=0 lab.warmup=100
  lab.ticks=900 lab.modes="$(python3 -c "print(','.join(['off'] * 30))")")
dedicated=(--jvm=-Dlab.workshop=0); integrated=(--property lab.workshop=8)
for setting in "${settings[@]}"; do
  dedicated+=("--jvm=-D$setting")
  integrated+=(--property "$setting")
done
server=$(python3 scripts/chronos.py "$jar" --smoke "$smoke" --java "$java17" \
  --parent "$lab" --world "$shop/world" "${dedicated[@]}")
python3 scripts/chronos_client.py --jar "$jar" --smoke-jar "$smoke" --java "$java17" \
  --output "$lab/client" --world "$shop/world" --property lab.stationary=true "${integrated[@]}"
```

Run the hosts **serially**. Use the [client lab](../../docs/CHRONOS_LAB.md)
offline arguments on macOS, with `-XstartOnFirstThread` and the four native
paths (`java.library.path`, `jna.tmpdir`, `org.lwjgl.system.SharedLibraryExtractPath`,
`io.netty.native.workdir`) pointing at a private copy of the launcher natives.
Keep the hidden window, 5/5 distances, 60 fps cap and shaders off.

```bash
game="$lab/client/minecraft"
(cd "$game" && "$java17" "$export_asm" "-javaagent:$lab/observer.jar=$game" \
  "@$lab/client/client.args" > ../console.log 2>&1)
python3 scripts/chronos_tails/score.py "$lab/client"
```

For the **sparse** dedicated control, set `view-distance=5` and
`simulation-distance=10` in the staged `server.properties`. Keep the
loopback address, port 0 and normal chunk limits. No players or stations:
this measures the same save operations, not dedicated player performance.

```bash
(cd "$server" && "$java17" -Xms2G -Xmx12G -Djava.awt.headless=true \
  "$export_asm" "-javaagent:$lab/observer.jar=$server" -Dauram.smoke=chronos \
  -Dlab.workshop=0 "${settings[@]/#/-D}" @lab.args nogui > console.log 2>&1)
python3 scripts/chronos_tails/score.py "$server"
```

On each host, verify `Chronos tail fixture 23800` in
the actual chapter under `config/ftbquests/` after tick 24000 and before
29800, then `Chronos tail fixture 29800` after 30000. Check normal exit and
the console for errors. Never force a save. Record competing load and hashes.

`events.csv` measures the server thread inside `MinecraftServer.tickServer`.
The `tick` row covers method entry to normal return, including Forge callbacks
and the two lab edits, before observer output. Only save ticks, every 1000th
tick and ticks over 50 ms have a row. Stages aggregate calls per tick. `save`
contains `players` and `worlds`. `worlds` includes `level` (including `quests`
→ `full` → `snbt`) and `metadata` (including `forge` → `snapshot`, `encode`,
then a separate `handoff`). Never sum parents and children. `snbt` includes
file writes, `handoff` does not measure background IO. Quest flags record
`shouldSave` on entry and return in call order. The scorer joins by server
tick to the [Chronos trial clock](../chronos_trials.py); `spikes` values are
native tick ns, sampled owner ns, GC ms and window step. `additionalOuterSpikes`
are on the broader clock only, including ticks outside the recorded windows.
