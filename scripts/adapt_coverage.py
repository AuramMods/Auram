"""Compare the approved Adapt redesign with a pack and its gameplay test reports."""

import argparse
import csv
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tomllib
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter
from functools import cache
from pathlib import Path

from chronos import sha

ROOT = Path(__file__).resolve().parents[1]
BASELINE = 'd6cd1420a75fd84d31a5ce38528997e18dcf175f'
LEDGER = ROOT / 'docs/adapt-coverage.tsv'
OWNERS = dict(A='AuramAdventureProgression', M='AuramMagicProgression',
              T='AuramTechProgression', D='AuramProgression')
LINK = re.compile(r'\[(.+)\]\(adapt-skills.txt#L(\d+) "(auram:[\w/]+)"\)')
FIELDS = ['id', 'line', 'spec', 'power', 'final_id', 'owner', 'unlock', 'I', 'II', 'III',
          'change', 'reviewed_text', 'checks', 'migration', 'source_commit', 'artifact', 'pack_commit']


def baseline(name):
    return subprocess.check_output(['git', 'show', f'{BASELINE}:docs/{name}'], cwd=ROOT, text=True).splitlines()


def approved():
    inventory = baseline('adapt-skills.txt')
    prior = {line.split()[-1]: number for number, line in enumerate(inventory, 1)
             if re.search(r'\|  auram:\w+/\w+$', line)}
    rows = {}
    scenarios = {'Origins': 'origin', 'Crossovers': 'pair', 'First playtest': 'scene'}
    section = line = ''
    for number, text in enumerate(baseline('adapt-redesign-proposal.md'), 1):
        if text.startswith('## '):
            section = text[3:]
        if text.startswith('### '):
            line = text.split()[1]
        if not text.startswith('| '):
            continue
        cells = [entry.strip() for entry in text.strip('|').split('|')]
        link = LINK.fullmatch(cells[0])
        if link:
            name, original_line, identity = link.groups()
            if prior.pop(identity, None) != int(original_line) or not inventory[int(original_line) - 1].strip().startswith(name + '  |'):
                raise ValueError(f'Broken or duplicate mapping on line {number}: {identity}')
            label = cells[1].replace('**', '').removesuffix(' *Rework*').removesuffix(' *Keep*')
            change = 'keep' if cells[1].endswith('*Keep*') else 'rework' if cells[1].endswith('*Rework*') else 'replace'
            rows[identity] = [identity, line, number, label, identity, OWNERS[line[0]], *cells[2:], change]
        elif section in scenarios and cells[0] not in ('---', 'Start', 'Pair', 'Try'):
            label = re.sub(r'\[([^]]+)\]\([^)]+\)', r'\1', cells[0])
            identity = f'{scenarios[section]}:{number}'
            rows[identity] = [identity, section, number, label, '', '', *cells[1:]]
    if prior:
        raise ValueError(f'Unmapped IDs: {sorted(prior)}')
    for key, label in [('upgrade', 'Upgrade, keep or refund twice, restart and reconnect'),
                       ('economy', 'Knowledge, Power, Masterwork, Mastery and Mutation gates'),
                       ('server', 'Dedicated server, optional mods and multiplayer isolation'),
                       ('pack', 'Start isolated copy of the exact deployed pack')]:
        rows[key] = [key, 'Integration', '', label]
    return {key: dict(zip(FIELDS, map(str, values))) for key, values in rows.items()}


def run_server(overrides, java):
    chronos, = (ROOT / 'minecraft/mods').glob('AuramChronos-*.jar')
    output = subprocess.check_output([sys.executable, ROOT / 'scripts/chronos.py', chronos, '--java', java], text=True)
    lab = Path(output.strip())
    print(f'Disposable server: {lab}', flush=True)
    mods = lab / 'mods'
    for jar in overrides:
        name = jar.name.split('-')[0]
        if not name.startswith('Auram') or not jar.name.endswith('.jar'):
            raise ValueError(f'Expected an Auram runtime jar: {jar}')
        for previous in mods.glob(name + '-*.jar'):
            previous.unlink()
        shutil.copy2(jar, mods / jar.name)
    classes = lab / 'classes'
    classes.mkdir()
    classpath = os.pathsep.join(map(str, [*mods.glob('AuramAdapt-*.jar'), *(lab / 'libraries').rglob('*.jar')]))
    subprocess.run(['javac', '--release', '17', '-proc:none', '-cp', classpath, '-d', classes,
                    ROOT / 'tests/adapt/AdaptRegistry.java'], check=True)
    with zipfile.ZipFile(mods / 'adapt-audit.jar', 'w') as jar:
        jar.write(ROOT / 'tests/adapt/mods.toml', 'META-INF/mods.toml')
        for compiled in classes.rglob('*.class'):
            jar.write(compiled, compiled.relative_to(classes))
    metadata = lab / 'lab.json'
    manifest = json.loads(metadata.read_text())
    manifest['jars'] = {jar.name: sha(jar) for jar in sorted(mods.glob('*.jar'))}
    command = manifest['command']
    command.insert(1, '-Dauram.audit=true')
    metadata.write_text(json.dumps(manifest, indent=2))
    with (lab / 'console.log').open('w') as log:
        subprocess.run(command, cwd=lab, stdout=log, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL,
                       check=True, timeout=1800)
    loaded = (lab / 'adapt-loaded.tsv').read_text().splitlines()
    for line in loaded:
        mod, filename, digest = line.split('\t')
        if manifest['jars'].get(filename) != digest:
            raise ValueError(f'{mod} loaded different bytes from {filename}')
    return lab / 'adapt-registry.tsv'


def passed_tests(reports):
    passed, failed = set(), set()
    for folder in reports:
        for report in folder.rglob('TEST-*.xml'):
            for case in ET.parse(report).iter('testcase'):
                key = f"{case.attrib['classname']}#{case.attrib['name']}"
                (failed if any(case.find(tag) is not None for tag in ('failure', 'error', 'skipped')) else passed).add(key)
    return passed - failed


def read_ledger(spec, ledger=LEDGER):
    with ledger.open(newline='') as source:
        entries = list(csv.DictReader(source, delimiter='\t'))
    rows = {row['id']: row for row in entries}
    if len(entries) != len(rows) or spec.keys() != rows.keys():
        raise ValueError('Ledger identities differ from the approved set')
    for identity, values in spec.items():
        if any(rows[identity][field] != value for field, value in values.items()):
            raise ValueError(f'{identity} differs from the approved mapping')
    return rows


def text_digest(registration):
    return hashlib.sha256('\t'.join(registration).encode()).hexdigest()


@cache
def delivered(owner, artifact, pack_commit):
    filename, _, digest = artifact.partition('@')
    if not (re.fullmatch(r'[a-f0-9]{40}', pack_commit) and re.fullmatch(r'[a-f0-9]{64}', digest)
            and re.fullmatch(re.escape(owner) + r'-[\w.+-]+\.jar', filename)):
        return False
    mods = ROOT / 'minecraft/mods'
    if list(mods.glob(f'{owner}-*.jar')) != [mods / filename] or sha(mods / filename) != digest:
        return False
    packed = subprocess.run(['git', 'show', f'{pack_commit}:minecraft/mods/{filename}'], cwd=ROOT, capture_output=True)
    return packed.returncode == 0 and hashlib.sha256(packed.stdout).hexdigest() == digest


def audit(rows, registrations, configs, passed, loaded):
    ids = Counter(row[0] for row in registrations)
    runtime = {row[0]: row[1:] for row in registrations}
    expected = {row['final_id'] for row in rows.values() if row['final_id']}
    for extra in ids.keys() - expected:
        yield extra, 'unexpected registration'
    for identity, row in rows.items():
        checks = json.loads(row['checks'] or '{}')
        if not identity.startswith('auram:'):
            if not checks.get('scenario') or checks['scenario'] not in passed:
                yield identity, 'scenario unverified'
            continue
        final = row['final_id']
        ranks = ['I', 'II'] if row['III'] == 'N/A' else ['I', 'II', 'III']
        if ids[final] != 1:
            yield identity, f'{ids[final]} registrations'
        else:
            name, description, enabled, *effects = runtime[final]
            if enabled != 'true':
                yield identity, 'disabled at runtime'
            if name != row['power'] or not description or len(effects) != len(ranks) or not all(effects):
                yield identity, 'name, description or ranks differ'
            if row['reviewed_text'] != text_digest(runtime[final]):
                yield identity, 'unreviewed or changed runtime text'
        config = configs / (final.replace(':', '/') + '.toml')
        settings = tomllib.loads(config.read_text()) if config.exists() else {}
        if not settings.get('enabled') or settings.get('maxLevel') != len(ranks):
            yield identity, 'missing, disabled or wrong rank cap'
        for case in ('unlock', 'purchase', 'off', *ranks):
            if not checks.get(case) or checks[case] not in passed:
                yield identity, f'{case} unverified'
        if not row['migration'] or row['migration'] not in passed:
            yield identity, 'migration unverified'
        if not all(row[field] and row[field] != '-' for field in ('source_commit', 'artifact', 'pack_commit')):
            yield identity, 'delivery unrecorded'
        elif (not re.fullmatch('[a-f0-9]{40}', row['source_commit'])
              or row['artifact'] != loaded.get(row['owner'].lower())
              or not delivered(row['owner'], row['artifact'], row['pack_commit'])):
            yield identity, 'delivery mismatch'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--template', action='store_true', help='Print the original ledger to stdout')
    parser.add_argument('--registry', type=Path, help='Reuse a prior server dump rather than launching Forge')
    parser.add_argument('--jar', type=Path, action='append', default=[], help='Replace a mod only on the disposable server')
    parser.add_argument('--java', default='java')
    parser.add_argument('--reports', type=Path, nargs='*', default=[])
    parser.add_argument('--details', action='store_true')
    parser.add_argument('--review', metavar='ID', help='Print the runtime text and digest for one ID')
    args = parser.parse_args()
    spec = approved()
    if args.template:
        writer = csv.DictWriter(sys.stdout, fieldnames=FIELDS, delimiter='\t', lineterminator='\n')
        writer.writeheader()
        writer.writerows(dict(row, pack_commit='-') for row in spec.values())
        return 0
    rows = read_ledger(spec)
    if args.registry and args.jar:
        parser.error('--jar needs a fresh server run')
    dump = args.registry or run_server(args.jar, args.java)
    registrations = [row.split('\t') for row in dump.read_text().splitlines()]
    if args.review:
        registration, = [row[1:] for row in registrations if row[0] == args.review]
        print(*registration, text_digest(registration), sep='\n')
        return 0
    loaded = {}
    for line in dump.with_name('adapt-loaded.tsv').read_text().splitlines():
        mod, filename, digest = line.split('\t')
        loaded[mod] = f'{filename}@{digest}'
    issues = list(audit(rows, registrations, ROOT / 'minecraft/config/adapt/adaptations', passed_tests(args.reports), loaded))
    print(f'{len(registrations)} registrations, {len(spec)} ledger entries')
    if args.details:
        for identity, reason in issues:
            print(identity, reason, sep='\t')
    for reason, count in Counter(reason for _, reason in issues).items():
        print(f'{reason}: {count}')
    return int(bool(issues))


if __name__ == '__main__':
    sys.exit(main())
