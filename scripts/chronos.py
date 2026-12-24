#!/usr/bin/env python3
"""Stage a private, loopback-only Chronos lab. Requires Python 3.11+."""
import argparse
from contextlib import contextmanager
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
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
        if args.minimal:
            return name.startswith(('projecte-1.', 'ftb-essentials-', 'ftb-library-', 'architectury-'))
        return not name.startswith((*clients, *DIST_FAILURES)) or name.startswith((*keep, 'guideme-'))

    stage_mods(MC / 'mods', mods, args.jar, args.smoke, include=include_mod, standalone=args.minimal)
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
    (root / 'server.properties').write_text(
        'server-ip=127.0.0.1\nserver-port=0\nonline-mode=false\n'
        f'enable-command-block={"true" if command_fixture else "false"}\n'
        f'level-type=minecraft:{generator}\n{settings}level-seed=104729\nview-distance=4\nsimulation-distance=4\n'
        'max-tick-time=-1\nspawn-protection=0\n')
    command = [args.java, '-Xms2G', '-Xmx12G', '-Djava.awt.headless=true', *args.jvm]
    if args.smoke:
        command.append('-Dauram.smoke=chronos')
        # Historical site replays need the original ticker hooks and diagnostic commands.
        if '-Dlab.engine=true' not in args.jvm and not any(flag.startswith('-Dauramchronos.engine=') for flag in args.jvm):
            command.append('-Dauramchronos.engine=false')
        if args.minimal:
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
            verify_loaded(root, runtime, manifest['jars'], STANDALONE if args.minimal else ARTIFACTS)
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
    parser.add_argument('--jvm', action='append', default=[])
    parser.add_argument('--timeout', type=int, default=1800)
    options = parser.parse_args()
    if options.demo:
        demo(options)
    else:
        stage(options)
