#!/usr/bin/env python3
"""Stage a private, loopback-only Chronos lab. Requires Python 3.11+."""
import argparse
from contextlib import contextmanager
import hashlib
import json
from pathlib import Path
import shutil
import signal
import subprocess
import sys
import tempfile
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
    def include_mod(name):
        if args.only:
            return name.startswith(tuple(args.only.split(',')))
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
        if not {'-Dlab.engine=true', '-Dlab.load=true'}.intersection(args.jvm) and not any(flag.startswith('-Dauramchronos.engine=') for flag in args.jvm):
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
            subprocess.run(command, cwd=root, stdout=log, stderr=subprocess.STDOUT,
                           stdin=subprocess.DEVNULL, check=True, timeout=args.timeout)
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
    if 'trouble' in report:
        print('\nWith jobs in flight: ' + ', '.join(report['trouble']['events']))
        # The world has to open the same way without Chronos, so nothing it was doing can have been saved.
        args.world = root / 'world'
        args.jvm = ['-Dauramchronos.engine=false', f"-Dlab.load.verify={root / 'load-machines.nbt'}"]
        print((stage(args) / 'chronos-pass.txt').read_text().strip())
    print('\n'.join(['', *(f'FAULT {fault}' for fault in faults)]) if faults else '\nEvery limit holds.')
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
    parser.add_argument('--only', help='Stage just the pack jars with these comma-separated name prefixes, for a faster start')
    parser.add_argument('--jvm', action='append', default=[])
    parser.add_argument('--timeout', type=int, default=1800)
    options = parser.parse_args()
    # Stopping the runner must stop the server it started. Exiting this way makes subprocess take it down.
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(143))
    if options.demo:
        demo(options)
    elif options.load:
        raise SystemExit(1 if load(options) else 0)
    else:
        stage(options)
