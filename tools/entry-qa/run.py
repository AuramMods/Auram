"""Run an isolated Auram world-entry test on macOS with Prism's local libraries."""
import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tomllib

HERE = Path(__file__).resolve().parent
PACK = HERE.parents[1]
PRISM = Path.home() / 'Library/Application Support/PrismLauncher'
sys.path.insert(0, str(PACK / 'tools/aurambliss-qa'))
from run import launch_command


def clone(source, target):
    subprocess.run(['cp', '-cR', source, target], check=True)


def install(game, jars):
    for jar in jars:
        name = jar.name.split('-')[0]
        for prior in (game / 'mods').glob(name + '-*.jar'):
            prior.unlink()
        shutil.copy2(jar, game / 'mods')


def server(args):
    root = args.output
    config = tomllib.loads((PACK / 'server_config.conf').read_text())
    for entry in config['inclusions']:
        source = PACK / 'minecraft' / entry['source']
        if source.is_dir():
            clone(source, root / source.name)
    skip = tuple(token.lower() for token in config['clientMods']) + (
        'holdmyitems-', 'softimprints-', 'portalix-', 'mc2_interactivefoliage-', 'touch_n_motion')
    keep = tuple(token.lower() for token in config['whitelist']) + ('guideme-',)
    for jar in (root / 'mods').glob('*.jar'):
        if jar.name.lower().startswith(skip) and not jar.name.lower().startswith(keep):
            jar.unlink()
    install(root, args.jar)
    doors = root / 'config/dimdoors-config.json5'
    options = json.loads(doors.read_text())
    registered = {row.split('Registering: ')[1].strip() for row in args.server_log.read_text().splitlines()
                  if 'DimensionalDoorBlockRegistrar:handleEntry' in row and 'Registering: ' in row}
    options['doors']['doorList'] = dict(mode='ENABLE', doors=sorted(registered))
    doors.write_text(json.dumps(options))
    (root / 'libraries').symlink_to(PACK / 'server/libraries', target_is_directory=True)
    (root / 'eula.txt').write_text('eula=true\n')
    (root / 'server.properties').write_text(
        f'server-ip=127.0.0.1\nserver-port={args.port}\nonline-mode=false\nenforce-secure-profile=false\n'
        'level-type=minecraft:flat\nlevel-seed=104729\nview-distance=5\nsimulation-distance=4\nmax-tick-time=300000\n'
        'generator-settings={"layers":[{"block":"minecraft:bedrock","height":1},'
        '{"block":"minecraft:stone","height":71},{"block":"minecraft:grass_block","height":1}],'
        '"biome":"minecraft:plains"}\n')
    shutil.copy2(PRISM / 'libraries/com/mojang/text2speech/1.17.9/text2speech-1.17.9.jar', root / 'narrator.jar')
    arguments = (root / 'libraries/net/minecraftforge/forge/1.20.1-47.4.10/unix_args.txt').read_text()
    (root / 'lab.args').write_text(arguments.replace('-DlegacyClassPath=', '-DlegacyClassPath=narrator.jar:'))
    return root, [args.java, '-Xmx16G', '-Djava.awt.headless=true', '@lab.args', 'nogui']


def client(args):
    game = args.output / 'minecraft'
    clone(args.pack / 'minecraft', game)
    if args.cache:
        cache = game / 'config/auram/emc/cache/economy.json.gz'
        cache.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(args.cache, cache)
    if args.world:
        (game / 'saves').mkdir(exist_ok=True)
        clone(args.world, game / 'saves/ShaderLab')
    if set(args.steps.split(',')) & {'join', 'rejoin', 'cancel', 'fail'}:
        for pattern in ('Portalix-*', 'touch_n_motion*'):
            for jar in (game / 'mods').glob(pattern):
                jar.unlink()
    install(game, args.jar)
    options = game / 'options.txt'
    text = options.read_text()
    for key, value in dict(fullscreen='false', pauseOnLostFocus='false', soundCategory_master='0.0',
                           narrator=0, onboardAccessibility='false').items():
        text = re.sub(f'^{key}:.*', f'{key}:{value}', text, flags=re.MULTILINE)
    options.write_text(text)
    jars = HERE / 'build/libs'
    shutil.copy2(jars / 'EntryProbe.jar', game / 'mods')
    args.java_option = [f'-javaagent:{jars}/EntryProbe-agent.jar', f'-Dentry.steps={args.steps}',
                        f'-Dentry.port={args.port}', '-Xlog:gc,safepoint:file=../gc.log:timemillis,uptime,level,tags']
    if args.native:
        args.java_option.append('-Dauramflow.disable=true')
    args.prism, args.instance, args.forge, args.installer = PRISM, args.pack, '47.4.10', None
    args.server, args.heap, args.size = None, '20g', '960x600'
    return game, launch_command(args, args.output, game)[:-2]


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    parser.add_argument('--world', type=Path)
    parser.add_argument('--pack', type=Path, default=PACK, help='Client pack snapshot to clone')
    parser.add_argument('--cache', type=Path, help='Seed the client with an unmodified mapping from a matching run')
    parser.add_argument('--jar', type=Path, action='append', default=[])
    parser.add_argument('--steps', default='open,warm,create')
    parser.add_argument('--native', action='store_true')
    parser.add_argument('--server-log', type=Path, help='Start the dedicated server using doors registered in this client log')
    parser.add_argument('--accept-eula', action='store_true')
    parser.add_argument('--port', type=int, default=25497)
    args = parser.parse_args()
    if args.server_log and not args.accept_eula:
        parser.error('Pass --accept-eula to agree to the Minecraft EULA when starting the server')
    args.java = Path(os.environ['JAVA_HOME']) / 'bin/java'
    args.output = args.output.resolve()
    args.output.mkdir()
    folder, command = server(args) if args.server_log else client(args)
    with (args.output / 'console.log').open('w') as console:
        proc = subprocess.Popen(command, cwd=folder, stdout=console, stderr=subprocess.STDOUT)
        (args.output / 'pid').write_text(str(proc.pid))
        sys.exit(proc.wait())
