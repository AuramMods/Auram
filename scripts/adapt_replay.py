"""Build the shared Adapt fixtures once per owner. Replay in separate, disposable worlds."""

import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import xml.etree.ElementTree as ET

from adapt_coverage import OWNERS, PLAYTESTS, ROOT, run_server, sha


RELEASES = {'AuramAdapt': 'adapt', 'AuramAtmos': 'auramatmos', 'AuramAtlas': 'auramatlas',
            **{owner: owner.lower() for owner in OWNERS.values()}}


def verify_loaded(lab, jars):
    loaded = [line.split('\t') for line in (lab / 'adapt-loaded.tsv').read_text().splitlines()]
    unexpected = {entry[0] for entry in loaded} & set(RELEASES.values()) - jars.keys()
    if unexpected:
        raise ValueError(f'{lab}: unexpected providers: {sorted(unexpected)}')
    for mod, path in jars.items():
        matches = [entry[1:] for entry in loaded if entry[0] == mod]
        if matches != [[path.name, sha(path)]]:
            raise ValueError(f'{lab}: Forge did not load exactly one copy of {path.name}: {matches}')


def report(folder, case):
    suite = ET.Element('testsuite', name='AdaptStartup', tests='1', failures='0', errors='0')
    ET.SubElement(suite, 'testcase', classname='AdaptStartup', name=case)
    ET.ElementTree(suite).write(folder / f'TEST-AdaptStartup-{case}.xml')


def startup(mods, java, optional):
    jars = {}
    for owner, mod in RELEASES.items():
        jar, = mods.glob(f'{owner}-*.jar')
        jars[mod] = jar
    if optional:
        interface, = (ROOT / 'minecraft/mods').glob('AuramInterface-*.jar')
        jars['auraminterface'] = interface
        for mode in ('with-adapt', 'without-adapt', 'with-witchery'):
            expected = jars.copy()
            if mode == 'with-witchery':
                expected['witchery'], = (ROOT / 'minecraft/mods').glob('witchery-*.jar')
            lab = run_server(expected.values(), java, optional=mode)
            if mode == 'without-adapt':
                del expected['adapt']
                if (lab / 'adapt-registry.tsv').exists():
                    raise ValueError(f'{lab}: unexpected Adapt registrations')
            verify_loaded(lab, expected)
            if 'adapt' in expected and not (lab / 'adapt-registry.tsv').exists():
                raise ValueError(f'{lab}: no Adapt registry')
            print(f'{mode} passed: {lab}', flush=True)
        report(lab, 'optional')
    else:
        registry = run_server([], java)
        verify_loaded(registry.parent, jars)
        for jar in jars.values():
            committed = subprocess.check_output(['git', 'show', f'HEAD:minecraft/mods/{jar.name}'], cwd=ROOT)
            if committed != jar.read_bytes():
                raise ValueError(f'{jar.name} differs from the pack commit')
        report(registry.parent, 'installed')
        print(f'Installed jars passed: {registry}', flush=True)


def sources(projects):
    shared = ROOT / 'tests/adapt'
    fixtures = {}
    for owner in ('D', 'M', 'T'):
        project = projects / OWNERS[owner]
        roots = list((project / 'src').glob('*/java'))
        if owner == 'D':
            roots.extend([shared / 'upgrade/java', shared / 'economy/java'])
        if owner == 'T':
            roots.append(shared / 'gameplay/java')
        for folder in roots:
            for source in (folder / 'art/arcane/auram/playtest').glob('*Integration.java'):
                if source.stem in PLAYTESTS.values():
                    fixtures[source.stem] = (project, folder)
    return {key: fixtures[name] for key, name in PLAYTESTS.items()}


def build(projects, output, mods, offline):
    fixtures = sources(projects)
    adapt, = mods.glob('AuramAdapt-*.jar')
    options = ['--max-workers=3', '-I', ROOT / 'tests/adapt/gameplay.gradle', f'-PauramAdaptJar={adapt}']
    if offline:
        options.append('--offline')
    for peer in ('Progression', 'Atmos'):
        classes = projects / f'Auram{peer}/build/classes/java/main'
        if classes.is_dir():
            options.append(f'-Pauram{peer}Classes={classes}')
    for project in dict.fromkeys(project for project, _ in fixtures.values()):
        folders = sorted({folder for owner, folder in fixtures.values() if owner == project})
        selected = os.pathsep.join(map(str, folders))
        subprocess.run(['./gradlew', *options, f'-PauramGameplaySources={selected}', 'reobfAdaptGameplayJar'],
                       cwd=project, check=True)
        shutil.copy2(project / 'build/playtest/adapt-gameplay-lab.jar', output / f'{project.name}.jar')
    mapping = {key: f'{project.name}.jar' for key, (project, _) in fixtures.items()}
    (output / 'fixtures.json').write_text(json.dumps(mapping, indent=2) + '\n')


def replay(key, output, mods, java):
    fixture = output / json.loads((output / 'fixtures.json').read_text())[key]
    jars = sorted(mods.glob('*.jar')) if mods else []
    lab = run_server(jars, java, key, fixture)
    manifest = json.loads((lab / 'lab.json').read_text())
    for jar in jars:
        if manifest['jars'].get(jar.name) != sha(jar):
            raise ValueError(f'{key}: staged bytes differ for {jar.name}')
    print(f'{key} passed: {lab}', flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path, help='Separate directory for the three test jars')
    parser.add_argument('--build', type=Path, help='Directory containing the Progression source checkouts')
    parser.add_argument('--mods', type=Path, help='Optional directory of Auram candidate jars only')
    parser.add_argument('--offline', action='store_true')
    parser.add_argument('--java', default='java')
    parser.add_argument('--case', choices=PLAYTESTS, action='append', default=[])
    parser.add_argument('--optional', action='store_true', help='Boot just the providers and dependencies, with and without Adapt')
    parser.add_argument('--installed', action='store_true', help='Boot the pack and compare all seven loaded jars to HEAD')
    args = parser.parse_args()
    if not any((args.build, args.case, args.optional, args.installed)):
        parser.error('Specify --build, --case, --optional or --installed')
    if args.installed and args.mods:
        parser.error('--installed uses the pack without overrides')
    output = args.output.resolve()
    mods = args.mods.resolve() if args.mods else None
    if args.build:
        output.mkdir(parents=True, exist_ok=True)
        build(args.build.resolve(), output, mods or ROOT / 'minecraft/mods', args.offline)
    if args.optional:
        startup(mods or ROOT / 'minecraft/mods', args.java, True)
    if args.installed:
        startup(ROOT / 'minecraft/mods', args.java, False)
    for key in args.case:
        replay(key, output, mods, args.java)


if __name__ == '__main__':
    main()
