import argparse
import csv
import hashlib
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import tempfile
import time
from zipfile import ZipFile
from report import report


ROOT = Path(__file__).resolve().parent
MAC = sys.platform == 'darwin'
WINDOWS = sys.platform == 'win32'
SUITES = ('shared', 'fence', 'streams', 'transfer', 'uniforms', 'indexed', 'dispatch', 'alias')
SHARED_ARMS = ['refillcold', 'refillwarm', 'cold', 'warm']


def digest(file):
    with file.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def parse():
    parser = argparse.ArgumentParser(
        description='Replay ordered GL work in hidden GLFW contexts. No game or downloads.'
    )
    parser.add_argument('output', type=Path)
    parser.add_argument(
        '--jdk', type=Path, default=os.getenv('JAVA_HOME'), required=not os.getenv('JAVA_HOME')
    )
    parser.add_argument('--java', type=Path)
    parser.add_argument(
        '--classpath',
        required=True,
        help='LWJGL, GLFW, OpenGL and native jars joined with the platform separator',
    )
    parser.add_argument('--gla', type=Path, action='append', required=MAC)
    parser.add_argument(
        '--background', type=Path, required=MAC, help='BackgroundApplication.m from AuramBliss QA'
    )
    parser.add_argument('--suite', nargs='+', choices=(*SUITES, 'volume', 'flow', 'depth'), default=SUITES)
    parser.add_argument('--repeat', type=int, default=3)
    parser.add_argument('--build-only', action='store_true')
    args = parser.parse_args()
    if args.repeat < 1 or (args.gla and not MAC):
        parser.error('Use a positive repeat count and supply GLA only on macOS.')
    if len(set(args.suite)) != len(args.suite):
        parser.error('Select each suite once; use --repeat for fresh launches.')
    args.output = args.output.resolve()
    args.jdk = args.jdk.resolve()
    args.java = (args.java or args.jdk / 'bin' / ('java.exe' if WINDOWS else 'java')).absolute()
    args.dependencies = [Path(name).resolve() for name in args.classpath.split(os.pathsep)]
    args.versions = [jar.resolve() for jar in args.gla] if MAC else [None]
    if MAC and len({jar.stem for jar in args.versions}) != len(args.versions):
        parser.error('Different translator jars need distinct filenames.')
    return args


def launches(args):
    for suite in args.suite:
        for iteration in range(args.repeat):
            offset = iteration % len(args.versions)
            for version in args.versions[offset:] + args.versions[:offset]:
                label = version.stem if version else 'native'
                arms = SHARED_ARMS if suite == 'shared' else ['']
                if suite == 'volume':
                    arms = [*SHARED_ARMS, 'subdatacold', 'subdatawarm']
                elif suite == 'flow':
                    arms = ['refillcold', 'refillwarm']
                elif suite == 'depth':
                    arms = ['small', 'smallsample', 'full', 'fullsample']
                for arm in arms[::-1] if iteration % 2 else arms:
                    name = '-'.join(filter(None, [suite, label, arm, str(iteration)]))
                    yield name, suite, arm, version


def build(args):
    classes = args.output / 'classes'
    classes.mkdir(parents=True)
    sources = sorted(ROOT.glob('*.java'))
    commands = [
        [
            args.jdk / 'bin' / ('javac.exe' if WINDOWS else 'javac'),
            '--release',
            '17',
            '-cp',
            os.pathsep.join(map(str, args.dependencies)),
            '-d',
            classes,
            *sources,
        ]
    ]
    library = classes / (
        'submission.dll' if WINDOWS else 'libsubmission.dylib' if MAC else 'libsubmission.so'
    )
    if 'indexed' in args.suite or 'dispatch' in args.suite:
        include = args.jdk / 'include'
        sources.append(ROOT / 'dispatch.c')
        if WINDOWS:
            commands.append(
                [
                    'cl',
                    '/nologo',
                    '/LD',
                    '/O2',
                    f'/I{include}',
                    f'/I{include / "win32"}',
                    ROOT / 'dispatch.c',
                    f'/Fe:{library}',
                ]
            )
        else:
            commands.append(
                [
                    'cc',
                    '-O3',
                    '-fPIC',
                    '-dynamiclib' if MAC else '-shared',
                    f'-I{include}',
                    f'-I{include / ("darwin" if MAC else "linux")}',
                    ROOT / 'dispatch.c',
                    '-o',
                    library,
                ]
            )
    if MAC:
        sources.append(args.background.resolve())
        commands.append(
            [
                'xcrun',
                'clang',
                '-dynamiclib',
                '-fobjc-arc',
                '-framework',
                'AppKit',
                '-o',
                classes / 'background.dylib',
                sources[-1],
            ]
        )
    versions = [jar for jar in args.versions if jar]
    sources.append(ROOT / 'report.py')
    manifest = dict(
        system=platform.platform(),
        recipe=sys.argv,
        commands=commands,
        started=time.time(),
        trials=[(name, suite, arm) for name, suite, arm, _ in launches(args)],
        java=subprocess.check_output([args.java, '-version'], stderr=subprocess.STDOUT, text=True),
        files={
            str(source): digest(source)
            for source in [Path(__file__), args.java, *sources, *versions, *args.dependencies]
        },
    )
    for command in commands:
        subprocess.run(command, cwd=classes, check=True)
    manifest['built'] = {path.name: digest(path) for path in classes.iterdir() if path.is_file()}
    (args.output / 'replay.json').write_text(json.dumps(manifest, indent=2, default=str))
    return classes, library


def capture_timeout(child, folder, environment, args):
    commands = [
        ('threads', [args.jdk / 'bin' / ('jcmd.exe' if WINDOWS else 'jcmd'), str(child.pid), 'Thread.print'])
    ]
    if MAC:
        commands.append(
            ('native', ['/usr/bin/sample', str(child.pid), '1', '5', '-file', folder / 'stuck.sample'])
        )
    for name, command in commands:
        try:
            with (folder / ('stuck.' + name)).open('w') as out:
                subprocess.run(command, env=environment, stdout=out, stderr=subprocess.STDOUT, timeout=8)
        except (OSError, subprocess.TimeoutExpired) as error:
            print(error, file=sys.stderr)


def trial(args, classes, library, name, suite, arm, version):
    folder = args.output / name
    folder.mkdir()
    entries = [classes, *args.dependencies]
    command = [
        args.java,
        f'-Djava.io.tmpdir={folder}',
        f'-Dorg.lwjgl.system.SharedLibraryExtractPath={folder / "natives"}',
    ]
    if version:
        entries.append(version)
        command.extend(
            [
                '-XstartOnFirstThread',
                '-Dapple.awt.UIElement=true',
                f'-agentpath:{classes / "background.dylib"}',
            ]
        )
    command.extend(['-cp', os.pathsep.join(map(str, entries)), 'Replay', suite, arm or library])
    (folder / 'command.json').write_text(json.dumps(command, default=str))
    environment = dict(os.environ, TMPDIR=str(folder), TEMP=str(folder), TMP=str(folder))
    timeout = False
    started = time.time()
    with (folder / 'out.csv').open('w') as out, (folder / 'err.log').open('w') as err:
        with subprocess.Popen(command, cwd=folder, env=environment, stdout=out, stderr=err) as child:
            try:
                child.wait(timeout=8 if suite in ('shared', 'volume', 'flow') else 150)
            except subprocess.TimeoutExpired:
                timeout = True
                capture_timeout(child, folder, environment, args)
            finally:
                if child.poll() is None:
                    child.kill()
                child.wait()
    (folder / 'exit.txt').write_text(str(child.returncode) + '\n')
    (folder / 'timing.json').write_text(json.dumps(dict(started=started, ended=time.time(), timeout=timeout)))
    errors = (folder / 'err.log').read_text(errors='replace')
    with (folder / 'out.csv').open() as data:
        rows = sum(1 for row in csv.DictReader(data))
    reason = 'timeout' if timeout else 'exit ' + str(child.returncode) if child.returncode else None
    if not reason and version:
        with ZipFile(version) as archive:
            if hashlib.sha256(archive.read('libgla.dylib')).hexdigest() not in errors:
                reason = 'loaded library hash mismatch'
    if not reason and not rows:
        reason = 'empty output'
    if not reason:
        (folder / 'done').touch()
    print(name, reason or 'ok', rows, 'rows', errors.strip().split('\n')[-1][:140], flush=True)


def main():
    args = parse()
    classes, library = build(args)
    if args.build_only:
        return
    lock_name = Path(tempfile.gettempdir() if WINDOWS else '/tmp') / 'auram-fps-qa.lock'
    inherited = os.getenv('AURAM_GRAPHICS_LOCK_FD')
    with os.fdopen(os.dup(int(inherited)), 'a+') if inherited else lock_name.open('a+') as lock:
        if WINDOWS:
            import msvcrt

            lock.seek(0)
            msvcrt.locking(lock.fileno(), msvcrt.LK_LOCK, 1)
        else:
            import fcntl

            fcntl.flock(lock, fcntl.LOCK_EX)
        for launch in launches(args):
            trial(args, classes, library, *launch)
    if report(args.output):
        raise SystemExit('At least one replay failed. Inspect err.log, exit.txt and any timeout stacks.')


if __name__ == '__main__':
    main()
