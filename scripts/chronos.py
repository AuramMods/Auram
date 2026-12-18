#!/usr/bin/env python3
"""Stage a private, loopback-only Chronos lab. Requires Python 3.11+."""
import argparse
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


def sha(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def core(jar):
    with zipfile.ZipFile(jar) as archive:
        try:
            metadata = tomllib.loads(archive.read('META-INF/mods.toml').decode())
        except (KeyError, tomllib.TOMLDecodeError):
            return False
        return any(mod['modId'] == 'auram' for mod in metadata.get('mods', []))


def stage(args):
    root = Path(tempfile.mkdtemp(prefix='chronos-', dir=args.parent)).resolve()
    print(root, flush=True)
    mods = root / 'mods'
    mods.mkdir()
    config = tomllib.loads((PACK / 'server_config.conf').read_text())
    clients, keep = (tuple(entry.lower() for entry in config[key]) for key in ('clientMods', 'whitelist'))
    if not args.minimal:
        for include in config['inclusions']:
            source = MC / include['source']
            if source.name != 'mods' and source.is_dir():
                shutil.copytree(source, root / source.name)
    for jar in sorted((MC / 'mods').glob('*.jar')):
        name = jar.name.lower()
        if args.minimal:
            if not name.startswith(('projecte-1.', 'ftb-essentials-', 'ftb-library-', 'architectury-')):
                continue
        elif name.startswith((*clients, *DIST_FAILURES)) and not name.startswith((*keep, 'guideme-')):
            continue
        if not core(jar):
            shutil.copy2(jar, mods / jar.name)
    shutil.copy2(args.jar, mods / 'Auram.jar')
    if args.smoke:
        shutil.copy2(args.smoke, mods / 'chronos-lab.jar')
    if args.world:
        shutil.copytree(args.world, root / 'world')
    (root / 'libraries').symlink_to(PACK / 'server/libraries', target_is_directory=True)
    (root / 'eula.txt').write_text('eula=true\n')
    generator = 'normal' if args.terrain else 'flat'
    settings = '' if args.terrain else (
        'generator-settings={"layers":[{"block":"minecraft:bedrock","height":1},'
        '{"block":"minecraft:stone","height":71},{"block":"minecraft:grass_block","height":1}],'
        '"biome":"minecraft:plains"}\n')
    (root / 'server.properties').write_text(
        'server-ip=127.0.0.1\nserver-port=0\nonline-mode=false\n'
        f'level-type=minecraft:{generator}\n{settings}level-seed=104729\nview-distance=4\nsimulation-distance=4\n'
        'max-tick-time=-1\nspawn-protection=0\n')
    command = [args.java, '-Xms2G', '-Xmx12G', '-Djava.awt.headless=true', *args.jvm]
    if args.smoke:
        command.append('-Dauram.smoke=chronos')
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
        with (root / 'console.log').open('w') as log:
            subprocess.run(command, cwd=root, stdout=log, stderr=subprocess.STDOUT,
                           stdin=subprocess.DEVNULL, check=True, timeout=args.timeout)
        if args.smoke and not (root / 'chronos-pass.txt').exists():
            raise SystemExit(f'Fixture did not finish. Inspect {root}/console.log')
        loaded = root / 'chronos-loaded.json'
        if loaded.exists():
            manifest['runtime'] = runtime = json.loads(loaded.read_text())
            (root / 'lab.json').write_text(json.dumps(manifest, indent=2))
            for mod, jar in [('auram', 'Auram.jar'), ('auram_patch_smoke', 'chronos-lab.jar')]:
                if runtime[mod]['sha256'] != manifest['jars'][jar]:
                    raise SystemExit(f'Loaded {mod} differs from staged {jar}. Inspect {root}/lab.json')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('jar', type=Path)
    parser.add_argument('--smoke', type=Path)
    parser.add_argument('--minimal', action='store_true')
    parser.add_argument('--narrator', type=Path, default=Path.home() / 'Library/Application Support/PrismLauncher/libraries/com/mojang/text2speech/1.17.9/text2speech-1.17.9.jar')
    parser.add_argument('--run', action='store_true')
    parser.add_argument('--java', default='java')
    parser.add_argument('--parent', type=Path)
    world = parser.add_mutually_exclusive_group()
    world.add_argument('--world', type=Path, help='Stopped disposable world to copy')
    world.add_argument('--terrain', action='store_true', help='Generate normal terrain instead of the flat fixture')
    parser.add_argument('--jvm', action='append', default=[])
    parser.add_argument('--timeout', type=int, default=1800)
    stage(parser.parse_args())
