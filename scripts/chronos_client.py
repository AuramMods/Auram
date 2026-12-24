#!/usr/bin/env python3
"""Stage or run the Chronos integrated replay in a private game directory on macOS."""
import argparse
import ctypes
import json
import os
from pathlib import Path
import shlex
import shutil
import subprocess
import sys
import time

from chronos import MC, PACK, launch_slot, sha, stage_mods, verify_loaded

RUNTIME = Path.home() / 'Library/Application Support/AuramLauncherDev'


def copy_private(source, target):
    if sys.platform == 'darwin' and ctypes.CDLL(None).clonefile(os.fsencode(source), os.fsencode(target), 0) == 0:
        return str(target)
    return shutil.copy2(source, target)


def set_options(path, separator, overrides):
    lines = path.read_text().splitlines() if path.exists() else []
    lines = [line for line in lines if line.split(separator, 1)[0].strip() not in overrides]
    lines.extend(key + separator + value for key, value in overrides.items())
    path.write_text('\n'.join(lines) + '\n')


def prepare(args, game):
    game.mkdir(parents=True)
    if args.world:
        shutil.copytree(args.world, game / 'saves/auram-world-startup-smoke', copy_function=copy_private,
                        ignore=shutil.ignore_patterns('session.lock'))
    for name in ('config', 'defaultconfigs', 'kubejs', 'scripts', 'resourcepacks', 'globalresources',
                 'moonlight-global-datapacks', 'patchouli_books', 'modernfix', 'quests_structures', 'shaderpacks'):
        if (MC / name).is_dir():
            shutil.copytree(MC / name, game / name, copy_function=copy_private,
                            ignore=shutil.ignore_patterns('spark', 'crash-reports'))
    stage_mods(MC / 'mods', game / 'mods', args.jar, args.smoke_jar, copy=copy_private)
    copy_private(MC / 'options.txt', game / 'options.txt')
    set_options(game / 'options.txt', ':', {
        'soundCategory_master': '0.0', 'pauseOnLostFocus': 'false', 'enableVsync': 'false',
        'maxFps': '60', 'renderDistance': '5', 'simulationDistance': '5', 'fullscreen': 'false',
    })
    set_options(game / 'config/fml.toml', ' = ', {'earlyWindowControl': 'false', 'versionCheck': 'false'})
    set_options(game / 'config/oculus.properties', '=', {'shaderPack': 'BSL_v10.1.zip', 'enableShaders': 'false'})


def launch_args(args, game):
    base = shlex.split((args.runtime / 'state/launch-jvm.args').read_text())
    base = [value for value in base if not value.startswith(('-Xm', '-XX:', '-javaagent:', '-Dauram.branding.'))]
    flags = [f'-Xms{args.xms}', f'-Xmx{args.xmx}', '-XX:+UseG1GC', '-XX:NativeMemoryTracking=summary',
             '-Xlog:gc*:file=gc.log:uptimemillis,tags', '-Dauram.smoke.hiddenWindow=true',
             '-Dauram.smoke=chronos', *['-D' + pair for pair in args.property]]
    if 'lab.engineSwitch=true' not in args.property and not any(pair.startswith('auramchronos.engine=') for pair in args.property):
        flags.append('-Dauramchronos.engine=false')
    if args.world:
        flags.append('-Dauram.smoke.worldTemplate=true')
    if args.processors:
        flags.append(f'-XX:ActiveProcessorCount={args.processors}')
    game_args = ['--username', 'AuramQA', '--uuid', 'c7dad607797a4dd7b7f41d6d187aa2bc', '--accessToken', '0',
                 '--userType', 'mojang', '--version', '1.20.1-forge-47.4.10', '--versionType', 'release',
                 '--gameDir', str(game), '--assetsDir', str(args.runtime / 'cache/minecraft/assets'),
                 '--assetIndex', '5', '--launchTarget', 'forgeclient', '--fml.forgeVersion', '47.4.10',
                 '--fml.mcVersion', '1.20.1', '--fml.forgeGroup', 'net.minecraftforge', '--fml.mcpVersion',
                 '20230612.114412', '--width', '854', '--height', '480']
    return base[:-1] + flags + base[-1:] + game_args


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--runtime', type=Path, default=RUNTIME)
    parser.add_argument('--java', default='java')
    parser.add_argument('--jar', type=Path, required=True)
    parser.add_argument('--smoke-jar', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--world', type=Path, help='Stopped disposable save to clone')
    parser.add_argument('--processors', type=int)
    parser.add_argument('--xmx', default='12G')
    parser.add_argument('--xms', default='2G')
    parser.add_argument('--property', action='append', default=[])
    parser.add_argument('--timeout', type=int, default=720)
    parser.add_argument('--qa-lock', type=Path, help='Hold the shared QA lock only while running the client')
    parser.add_argument('--run', action='store_true')
    args = parser.parse_args()
    output = args.output.resolve()
    game = output / 'minecraft'
    prepare(args, game)
    argfile = output / 'client.args'
    argfile.write_text('\n'.join(json.dumps(value) for value in launch_args(args, game)) + '\n')
    summary = dict(pack=subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=PACK, text=True).strip(),
                   jars={jar.name: sha(jar) for jar in sorted((game / 'mods').glob('*.jar'))})
    report = output / 'run.json'
    report.write_text(json.dumps(summary, indent=2) + '\n')
    print(output, flush=True)
    if not args.run:
        return
    with launch_slot(args.qa_lock), (output / 'console.log').open('w') as log:
        start = time.monotonic()
        result = subprocess.run([args.java, '@' + str(argfile)], cwd=game, stdout=log, stderr=subprocess.STDOUT,
                                stdin=subprocess.DEVNULL, timeout=args.timeout)
    summary.update(exit_code=result.returncode, elapsed_seconds=time.monotonic() - start, passed=False)
    try:
        if result.returncode or not (game / 'chronos-pass.txt').is_file():
            raise SystemExit(f'Client replay failed. Inspect {output}/console.log')
        summary['runtime'] = json.loads((game / 'chronos-loaded.json').read_text())
        verify_loaded(game, summary['runtime'], summary['jars'])
        summary['passed'] = True
    finally:
        report.write_text(json.dumps(summary, indent=2) + '\n')


if __name__ == '__main__':
    main()
