#!/usr/bin/env python3
"""Stage a private, loopback-only Chronos lab. Requires Python 3.11+."""
import argparse
from collections import Counter
from contextlib import contextmanager
import hashlib
import json
from pathlib import Path
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time
import tomllib
import zipfile

PACK = Path(__file__).resolve().parents[1]
MC = PACK / 'minecraft'
DIST_FAILURES = ('holdmyitems-', 'softimprints-', 'portalix-', 'mc2_interactivefoliage-')
ARTIFACTS = {'auram': 'Auram.jar', 'auramchronos': 'AuramChronos.jar', 'auramchronos_smoke': 'chronos-lab.jar'}
STANDALONE = {mod: name for mod, name in ARTIFACTS.items() if mod != 'auram'}


@contextmanager
def launch_slot(path):
    if path is None:
        yield
        return
    import fcntl
    with path.open('a') as lock:
        print(f'Waiting for QA slot: {path}', flush=True)
        fcntl.flock(lock, fcntl.LOCK_EX)
        print('Server starting', flush=True)
        yield


def run_server(command, root, log, timeout):
    """Runs the server to its end. When mods fail to load, some of their threads keep the dead process alive."""
    with subprocess.Popen(command, cwd=root, stdout=log, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL) as server:
        try:
            end, read = time.monotonic() + timeout, 0
            while True:
                try:
                    code = server.wait(5)
                    break
                except subprocess.TimeoutExpired:
                    with (root / 'console.log').open(errors='replace') as console:
                        console.seek(read)
                        if 'Failed to start the minecraft server' in console.read():
                            raise SystemExit(f'The server failed to load. Inspect {root}/crash-reports')
                        read = max(0, console.tell() - 100)
                    if time.monotonic() > end:
                        raise
        except BaseException:
            server.kill()
            raise
    if code:
        raise subprocess.CalledProcessError(code, command)


def sha(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def mod_ids(jar):
    with zipfile.ZipFile(jar) as archive:
        try:
            metadata = tomllib.loads(archive.read('META-INF/mods.toml').decode())
        except (KeyError, tomllib.TOMLDecodeError):
            return set()
        return {mod['modId'] for mod in metadata.get('mods', [])}


def requirements(jar):
    """Mods a jar holds, including those packed inside it, and the ones it refuses to start without."""
    held, needed = set(), set()
    def read(archive, outer):
        names = archive.namelist()
        if 'META-INF/mods.toml' in names:
            try:
                metadata = tomllib.loads(archive.read('META-INF/mods.toml').decode())
            except tomllib.TOMLDecodeError:
                metadata = {}
            held.update(mod['modId'] for mod in metadata.get('mods', []))
            listed = metadata.get('dependencies', {})
            groups = listed.values() if isinstance(listed, dict) else [listed]
            if outer:
                needed.update(need['modId'] for needs in groups if isinstance(needs, list) for need in needs
                              if need.get('mandatory') and str(need.get('side', 'BOTH')).upper() != 'CLIENT')
        for name in names:
            if name.startswith('META-INF/jarjar/') and name.endswith('.jar'):
                with archive.open(name) as inner, zipfile.ZipFile(inner) as nested:
                    read(nested, False)
    with zipfile.ZipFile(jar) as archive:
        read(archive, True)
    return held, needed - held - {'forge', 'minecraft', 'java'}


def closure(source, prefixes):
    """Names of the jars that start with one of the prefixes, and of every jar they need."""
    jars = {jar.name: requirements(jar) for jar in sorted(source.glob('*.jar'))}
    chosen, waiting = set(), [name for name in jars if name.lower().startswith(tuple(prefix.lower() for prefix in prefixes))]
    while waiting:
        name = waiting.pop()
        if name in chosen:
            continue
        chosen.add(name)
        waiting += [other for other, (held, _) in jars.items() if held & jars[name][1]]
    return {name.lower() for name in chosen}


def stage_mods(source, mods, candidate, smoke, *, include=None, copy=shutil.copy2, standalone=False):
    mods.mkdir()
    for jar in sorted(source.glob('*.jar')):
        ids = mod_ids(jar)
        if ids.intersection(('auramchronos', 'auramchronos_smoke', 'auram_patch_smoke')):
            continue
        if 'auram' in ids:
            if not standalone:
                copy(jar, mods / ARTIFACTS['auram'])
        elif include is None or include(jar.name.lower()):
            copy(jar, mods / jar.name)
    copy(candidate, mods / ARTIFACTS['auramchronos'])
    if smoke:
        copy(smoke, mods / ARTIFACTS['auramchronos_smoke'])


def verify_loaded(directory, loaded, jars, artifacts=ARTIFACTS):
    for mod, jar in artifacts.items():
        if not jars.get(jar) or loaded.get(mod, {}).get('sha256') != jars[jar]:
            raise ValueError(f'{directory}: loaded {mod} differs from {jar}')
    for mod in ('ae2', 'thermal_expansion'):
        if mod in loaded and loaded[mod]['sha256'] not in jars.values():
            raise ValueError(f'{directory}: loaded {mod} differs from the staged jars')


def stage(args):
    root = Path(tempfile.mkdtemp(prefix='chronos-', dir=args.parent)).resolve()
    print(root, flush=True)
    mods = root / 'mods'
    config = tomllib.loads((PACK / 'server_config.conf').read_text())
    clients, keep = (tuple(entry.lower() for entry in config[key]) for key in ('clientMods', 'whitelist'))
    if not args.minimal:
        for include in config['inclusions']:
            source = MC / include['source']
            if source.name != 'mods' and source.is_dir():
                shutil.copytree(source, root / source.name)
    only = () if args.minimal or not args.only else closure(MC / 'mods', (SCENE_MODS if args.only == 'patched' else args.only).split(','))
    def include_mod(name):
        if args.only:
            return name in only
        if args.minimal:
            return name.startswith(('projecte-1.', 'ftb-essentials-', 'ftb-library-', 'architectury-'))
        return not name.startswith((*clients, *DIST_FAILURES)) or name.startswith((*keep, 'guideme-'))

    stage_mods(MC / 'mods', mods, args.jar, args.smoke, include=include_mod, standalone=args.minimal or bool(args.only))
    if args.world:
        shutil.copytree(args.world, root / 'world')
    (root / 'libraries').symlink_to(PACK / 'server/libraries', target_is_directory=True)
    (root / 'eula.txt').write_text('eula=true\n')
    generator = 'normal' if args.terrain else 'flat'
    command_fixture = args.smoke and not args.world and not args.terrain and '-Dlab.engine=true' in args.jvm
    settings = '' if args.terrain else (
        'generator-settings={"layers":[{"block":"minecraft:bedrock","height":1},'
        '{"block":"minecraft:stone","height":71},{"block":"minecraft:grass_block","height":1}],'
        '"biome":"minecraft:plains"}\n')
    if '-Dlab.scenes=true' in args.jvm:
        # The zoo meets mobs that crash the server by themselves. Forge can remove and log them instead.
        # The pack keeps this file with the rest of its settings, and a server without the pack in the world.
        for folder in ('config/serverconfig', 'world/serverconfig'):
            rules = root / folder / 'forge-server.toml'
            rules.parent.mkdir(parents=True, exist_ok=True)
            text = rules.read_text() if rules.exists() else '[server]\n\tremoveErroringEntities = false\n\tremoveErroringBlockEntities = false\n'
            rules.write_text(re.sub(r'(removeErroring\w+) = false', r'\1 = true', text))
    loaded = '-Dlab.load=true' in args.jvm
    if loaded:
        # The same surface with three dark caves under it, one flooded, so natural spawning has somewhere to look.
        layers = [('bedrock', 1), ('stone', 14), ('air', 4), ('stone', 14), ('water', 2), ('air', 3), ('stone', 15), ('air', 4), ('stone', 15), ('grass_block', 1)]
        settings = 'generator-settings=' + json.dumps(dict(layers=[dict(block=f'minecraft:{block}', height=height) for block, height in layers],
                                                           biome='minecraft:plains'), separators=(',', ':')) + '\n'
    reach = 10 if loaded else 4
    (root / 'server.properties').write_text(
        'server-ip=127.0.0.1\nserver-port=0\nonline-mode=false\n'
        f'enable-command-block={"true" if command_fixture else "false"}\n'
        f'level-type=minecraft:{generator}\n{settings}level-seed=104729\nview-distance={reach}\nsimulation-distance={reach}\n'
        'max-tick-time=-1\nspawn-protection=0\n')
    command = [args.java, '-Xms2G', '-Xmx12G', '-Djava.awt.headless=true', *args.jvm]
    if args.smoke:
        command.append('-Dauram.smoke=chronos')
        # Historical site replays need the original ticker hooks and diagnostic commands.
        if not {'-Dlab.engine=true', '-Dlab.load=true', '-Dlab.scenes=true'}.intersection(args.jvm) and not any(flag.startswith('-Dauramchronos.engine=') for flag in args.jvm):
            command.append('-Dauramchronos.engine=false')
        if args.minimal or args.only:
            command.append('-Dlab.standalone=true')
    forge = root / 'libraries/net/minecraftforge/forge/1.20.1-47.4.10/unix_args.txt'
    arguments = forge.read_text()
    if not args.minimal:
        shutil.copy2(args.narrator, root / 'narrator.jar')
        arguments = arguments.replace('-DlegacyClassPath=', '-DlegacyClassPath=narrator.jar:')
    (root / 'lab.args').write_text(arguments)
    command.extend(['@lab.args', 'nogui'])
    manifest = dict(pack=subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=PACK, text=True).strip(),
                    jars={jar.name: sha(jar) for jar in sorted(mods.glob('*.jar'))}, seed=104729,
                    minimal=args.minimal, command=command, generator='copy' if args.world else generator)
    (root / 'lab.json').write_text(json.dumps(manifest, indent=2))
    if args.run:
        with launch_slot(args.qa_lock), (root / 'console.log').open('w') as log:
            run_server(command, root, log, args.timeout)
        if args.smoke and not (root / 'chronos-pass.txt').exists():
            raise SystemExit(f'Fixture did not finish. Inspect {root}/console.log')
        loaded = root / 'chronos-loaded.json'
        if args.smoke:
            manifest['runtime'] = runtime = json.loads(loaded.read_text())
            manifest['evidence'] = {source.name: sha(source) for source in root.glob('engine-*')
                                    if source.suffix in ('.json', '.txt')}
            manifest['evidence'][loaded.name] = sha(loaded)
            (root / 'lab.json').write_text(json.dumps(manifest, indent=2))
            verify_loaded(root, runtime, manifest['jars'], STANDALONE if args.minimal or args.only else ARTIFACTS)
    return root


def demo(args):
    args.run = True
    if not args.smoke:
        args.smoke = args.jar.with_name(args.jar.stem + '-smoke-test.jar')
    original = args.jvm
    args.jvm = [*original, '-Dauramchronos.engine=true', '-Dauramchronos.capture=32768', '-Dlab.engine=true']
    if not args.minimal:
        args.jvm.append('-Dlab.callbacks=true')
    replay = stage(args)
    args.world = replay / 'world'
    args.jar = replay / 'mods' / ARTIFACTS['auramchronos']
    args.smoke = replay / 'mods' / ARTIFACTS['auramchronos_smoke']
    args.jvm = [*original, '-Dauramchronos.engine=false', f'-Dlab.verifyEngine={replay / "engine-checkpoint.nbt"}']
    restart = stage(args)
    print((restart / 'chronos-pass.txt').read_text().strip())
    from chronos_engine import operation_ledger, vanilla_ledger
    from chronos_report import render

    ledger = replay / 'vanilla.json'
    ledger.write_text(json.dumps(vanilla_ledger(replay), indent=2) + '\n')
    print(f'Vanilla ledger: {ledger}')
    operations = replay / 'operations.json'
    operations.write_text(json.dumps(operation_ledger(replay), indent=2) + '\n')
    print(f'All operations: {operations}')
    report = replay / 'engine.html'
    render(replay / 'engine-trace.json', None, report, False)
    print(f'Inspector: {report}')


# What each converted family costs where it is used, and the lane sources that read its inputs and hand over its answers.
LOAD_FAMILIES = {
    'mob routes': (('route',), ('route', 'route-far')),
    'mob senses': (('sensor', 'target', 'retarget'), ('sight', 'sight-far')),
    'villager places': (('places',), ('places', 'places-far')),
    'thermal': (('thermal',), ('thermal-process',)),
    'ae2 buses': (('ae2-bus',), ('grid-transfer',)),
    'mekanism transport': (('mek-transport',), ('item-transport',)),
    'recipe machines': (('be.nuclearcraft:', 'be.enderio:'), ('recipe-lookup',)),
    'natural spawns': (('spawn',), ('spawn-places',)),
}


def load_costs(row):
    """Server-thread milliseconds per tick for each converted family, with its share of the lane."""
    costs = {}
    for family, (sites, sources) in LOAD_FAMILIES.items():
        spent = sum(cost['millisPerTick'] for name, cost in row['server'].items()
                    if name in sites or any(site.endswith(':') and name.startswith(site) for site in sites))
        if spent:
            costs[family] = spent + sum(row.get('lane', {}).get(f'{source}.lane', 0) for source in sources)
    return costs


def load_table(report):
    """One row per phase. Times are server-thread milliseconds unless a column says otherwise."""
    lines = [f"{'phase':8} {'tick':>7} {'p99':>7} {'cpu':>7} | {'dig p99':>8} {'ack p99':>8} {'back':>4} | {'route p99':>9} {'walked':>7} | {'crafts':>7} {'least':>5} {'oldest':>6} | {'other programs':>14}"]
    for name, row in report.items():
        route = row['waits'].get('decision', row['waits'].get('search', {}))
        lines.append(f"{name:8} {row['tick']['mean']:7.1f} {row['tick']['p99']:7.1f} {row['tickCpu']['mean']:7.1f} | {row['dig'].get('p99', 0):8.0f} {row['ack'].get('p99', 0):8.0f} "
                     f"{row['reappeared']:4} | {route.get('p99', 0):9.1f} {row['blocksWalked']:7.0f} | {row['crafts']:7} {row['slowestGroup']:5} {row['oldestQuestion']:6} | "
                     + ', '.join(f'{share:.0f}%' for share in row.get('othersCpu', [])).rjust(14))
    totals = {name: load_costs(row) for name, row in report.items()}
    lines.append(f"\n{'converted, ms/tick':40}" + ''.join(f'{name:>10}' for name in report))
    for family in LOAD_FAMILIES:
        if any(family in row for row in totals.values()):
            lines.append(f'{family:40}' + ''.join(f'{row.get(family, 0):10.3f}' for row in totals.values()))
    families = sorted({family for row in report.values() for family in row['server']})
    lines.append(f"\n{'where, ms/tick':40}" + ''.join(f'{name:>10}' for name in report))
    # Families we converted come first. The rest of the pack follows by cost, down to a hundredth of a millisecond.
    cost = lambda family: max(row['server'].get(family, {}).get('millisPerTick', 0) for row in report.values())
    families = [family for family in families if not family.startswith('be.')] + sorted(
        (family for family in families if family.startswith('be.') and cost(family) >= .01), key=cost, reverse=True)
    for family in families:
        lines.append(f'{family:40}' + ''.join(f"{row['server'].get(family, {}).get('millisPerTick', 0):10.3f}" for row in report.values()))
    kernels = sorted({kernel for row in report.values() for kernel in row['kernels']})
    lines.append(f"\n{'kernel calls':16}" + ''.join(f'{name:>10}' for name in report))
    for kernel in kernels:
        lines.append(f'{kernel:16}' + ''.join(f"{row['kernels'].get(kernel, 0):10}" for row in report.values()))
    for name, row in report.items():
        if row.get('notes'):
            lines.append(f"{name}: " + ', '.join(f'{count} {what}' for what, count in row['notes'].items()))
    return '\n'.join(lines)


def load_faults(report):
    """Compares the phases with the limits this world exists to prove."""
    faults = [f'{name}: {fault}' for name, row in report.items() for fault in row['imbalance'][:5]]
    faults += [f'{name}: the server never fell behind with Chronos off' for name, row in report.items()
               if name == 'off' and row['tick']['mean'] <= 50]
    quiet = report.get('quiet')
    for name in ('busy', 'held', 'recover'):
        row = report.get(name)
        if not row or not quiet:
            continue
        for key, limit in (('dig', 50), ('ack', 50)):
            if row[key]['p99'] > quiet[key]['p99'] + limit:
                faults.append(f"{name}: {key} p99 {row[key]['p99']:.0f} ms against {quiet[key]['p99']:.0f} ms quiet")
        if row['reappeared']:
            faults.append(f"{name}: {row['reappeared']} dug blocks came back")
        waits, calm = row['waits'].get('decision'), quiet['waits'].get('decision')
        if waits and calm and waits['p99'] > calm['p99'] + 100:
            faults.append(f"{name}: route p99 {waits['p99']:.0f} ms against {calm['p99']:.0f} ms quiet")
        if row['slowestGroup'] == 0:
            faults.append(f'{name}: a factory group made nothing')
        faults += [f'{name}: {count} {kernel} kernels ran' for kernel, count in row['kernels'].items() if kernel.endswith('.server') and count and not kernel.startswith('recipe-short')]
    faults += [f"{name}: {row['failedDigs']} digs were never answered or came back" for name, row in report.items()
               if name not in ('off', 'held', 'recover') and row.get('failedDigs')]
    faults += [f"{name}: {row['missedDigs']} digs were never answered" for name, row in report.items()
               if name in ('held', 'recover') and row.get('missedDigs')]
    off, busy = report.get('off'), report.get('busy')
    if off and busy:
        native = load_costs(off)
        faults += [f'busy: {family} cost the server {cost:.2f} ms/tick against {native.get(family, 0):.2f} off'
                   for family, cost in load_costs(busy).items() if cost >= native.get(family, 0)]
    done = lambda row: row['crafts'] + row['moved'] + row['sorted']
    if 'held2' in report and 'held8' in report and done(report['held8']) <= done(report['held2']):
        faults.append('eight workers finished no more than two')
    return faults


def hook_errors(console):
    """A hook that did not apply leaves the game running without it, which looks like a slow or missing feature."""
    return [line.strip() for line in console.splitlines() if '/ERROR]' in line and 'mixins.auramchronos' in line]


def load(args):
    args.run = True
    args.smoke = args.smoke or args.jar.with_name(args.jar.stem + '-smoke-test.jar')
    args.jvm = ['-Dlab.load=true', *args.jvm]
    root = stage(args)
    report = json.loads((root / 'load.json').read_text())
    report.pop('shop', None)
    faults = hook_errors((root / 'console.log').read_text(errors='replace')) + load_faults(report)
    print(load_table(report))
    for name, row in report.items():
        if row.get('patches'):
            print(f'\n{name}:' + patch_table(row['patches'], row['tick']['count']))
            faults += [f'{name}: {patch} disagreed with the original {what["differences"]} times' for patch, what in row['patches'].items() if what['differences']]
    if 'trouble' in report:
        print('\nWith jobs in flight: ' + ', '.join(report['trouble']['events']))
        # The world has to open the same way without Chronos, so nothing it was doing can have been saved.
        args.world = root / 'world'
        args.jvm = ['-Dauramchronos.engine=false', f"-Dlab.load.verify={root / 'load-machines.nbt'}"]
        print((stage(args) / 'chronos-pass.txt').read_text().strip())
    print('\n'.join(['', *(f'FAULT {fault}' for fault in faults)]) if faults else '\nEvery limit holds.')
    return faults


# What each patched mod is called on disk, for a server with just those mods.
SCENE_MODS = 'royal-variations,guardvillagers-,amendments-,twilightforest-,occultism-,ars_nouveau-1,terramity-,astral_dimension-,' \
    'dreamtinker-,titanium-,industrial-foregoing-,Incendium_,Paxi-,bossesrise-'


def patch_table(patches, ticks=None):
    """What each patch did to the calls it handles. With a tick count, also what that adds up to."""
    lines = [f"\n{'patch':20} {'calls':>9} {'original':>11} {'patched':>11}  wrong" + ('  saved, ms/tick' if ticks else '')]
    for name, row in patches.items():
        saved = ((row['originalNanos'] - row['patchedNanos']) * row['calls'] - row['sharedNanos']) / 1e6 / ticks if ticks else 0
        lines.append(f"{name:20} {row['calls']:9} {row['originalNanos'] / 1000:8.2f} us {row['patchedNanos'] / 1000:8.2f} us  {row['differences']:5}" + (f'  {saved:14.3f}' if ticks else ''))
    return '\n'.join(lines)


def scenes(args):
    args.run = True
    args.smoke = args.smoke or args.jar.with_name(args.jar.stem + '-smoke-test.jar')
    args.jvm = ['-Dlab.scenes=true', '-Dauramchronos.check=1', *args.jvm]
    root = stage(args)
    report = json.loads((root / 'scenes.json').read_text())
    for name in report['off']:
        print(f"{name:20} off: {report['off'][name]}\n{'':20}  on: {report['on'][name]}")
    print(patch_table(report['patches']))
    if report['zoo']['kinds']:
        print(f"\n{report['zoo']['lived']} kinds of mob lived among others. {len(report['zoo']['unmade'])} could not be made.")
        # These are for the mods concerned. A patch is only to blame when its name is in the stack.
        broken = Counter(re.findall(r'^Entity Type: (\S+)', (root / 'console.log').read_text(errors='replace'), re.M))
        for kind, count in broken.most_common():
            print(f'  {kind} failed while ticking and was removed, {count} times')
    for what in ('mobCosts', 'machineCosts'):
        rows = list(report.get(what, {}).items())
        if rows:
            print(f"\n{len(rows)} kinds in {what}, dearest first. Microseconds per turn.\n{'':44} {'mean':>9} {'median':>9} {'worst':>10} {'turns':>6}")
            for name, row in rows[:45]:
                print(f"{name[:44]:44} {row['mean']:9.1f} {row['median']:9.1f} {row['worst']:10.0f} {row['turns']:6.0f}")
    faults = hook_errors((root / 'console.log').read_text(errors='replace')) + report['faults']
    faults += [f'{name} ended another way with Chronos on' for name in report['off'] if report['off'][name] != report['on'][name]]
    faults += [f'{name} disagreed with the original {row["differences"]} times' for name, row in report['patches'].items() if row['differences']]
    print('\n'.join(['', *(f'FAULT {fault}' for fault in faults)]) if faults else '\nEvery patch agrees with the original.')
    return faults


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('jar', type=Path, help='Reobfuscated AuramChronos runtime jar')
    parser.add_argument('--smoke', type=Path)
    parser.add_argument('--minimal', action='store_true')
    parser.add_argument('--narrator', type=Path, default=Path.home() / 'Library/Application Support/PrismLauncher/libraries/com/mojang/text2speech/1.17.9/text2speech-1.17.9.jar')
    parser.add_argument('--run', action='store_true')
    parser.add_argument('--java', default='java')
    parser.add_argument('--qa-lock', type=Path, help='Share a POSIX lock for each server process, releasing it before restart')
    parser.add_argument('--parent', type=Path)
    world = parser.add_mutually_exclusive_group()
    world.add_argument('--world', type=Path, help='Stopped disposable world to copy')
    world.add_argument('--terrain', action='store_true', help='Generate normal terrain instead of the flat fixture')
    world.add_argument('--demo', action='store_true', help='Run the paired engine replay, verify a disabled restart and render the inspector')
    world.add_argument('--load', action='store_true', help='Run the loaded world: machines, networks, mobs and players digging under saturation')
    world.add_argument('--scenes', action='store_true', help='Check every patch for another mod against the original. Add --jvm=-Dlab.zoo=true for every mob in the pack')
    parser.add_argument('--only', help='Stage just the pack jars with these comma-separated name prefixes and whatever they need, for a faster start. "patched" means the mods with scenes')
    parser.add_argument('--jvm', action='append', default=[])
    parser.add_argument('--timeout', type=int, default=1800)
    options = parser.parse_args()
    # Stopping the runner must stop the server it started. Exiting this way makes subprocess take it down.
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(143))
    if options.demo:
        demo(options)
    elif options.load:
        raise SystemExit(1 if load(options) else 0)
    elif options.scenes:
        raise SystemExit(1 if scenes(options) else 0)
    else:
        stage(options)
