import csv
import hashlib
from base64 import b64encode
import json
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from chronos import ARTIFACTS, closure, demo, launch_slot, load_costs, load_faults, load_table, sha, stage, stage_mods, verify_loaded
from chronos_engine import operation_ledger, vanilla_ledger
from chronos_compare import (SINK, WALK, admission_proof, compare, export_csv, forage_proof, ground_proof, overlaps, paired_closures, summary, table, verify,
                             cadence_window, contact_screen, inlet_screen, lab_options, machine_proof, measured_work, mixed_sleep, outer_visits, paired_owner, poi_proof, save_screen, section_screen,
                             shared_control, sleep_activity, trapped_schedule, trapped_wake, verify_goals, verify_ground, verify_routes, verify_visits, verify_workshop)
from chronos_report import burst_data, last_slot, load, paired_data, render
from chronos_distance import range_costs, range_window, screen as distance_screen
from chronos_idle import decisions, order_wakes, sleep_proof
from chronos_rack import check_event, check_turns, menu_window
from chronos_search import deadline_report, floor_report, multi_target_report, route_report, screen as search_screen, stage_report
from chronos_trials import environment, mirrored, owner_savings, trials
from chronos_maps import band_costs, bands, forecast_pressure, mirror, pixels, route_pressure, scheduled_workshop, score as map_score, timing_csv


def sample(worker, chunk, start, end, reason='accepted', mode='APPLY'):
    return dict(tick=21, mode=mode, dimension='minecraft:overworld', chunkX=chunk, chunkZ=0,
                start=1000, end=1010, reason=reason, site='ITEMS', lifetime=chunk, slot=2,
                prediction=dict(worker=worker, submitted=1, deadline=21, start=start, end=end, queued=2))


class EngineReportTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / 'engine-trace.json'
        self.engine = dict(schema=1, generation=1, changes=[], bindings=[], edges=[], coverage=[], dropped=0)
        self.trace = dict(engine=self.engine, modes={}, lane=dict(workers=4), dropped=0, spans=[])

    def report(self, excerpt=False):
        self.path.write_text(json.dumps(self.trace))
        return load(self.path, excerpt)

    def test_counts_one_job_per_accepted_batch_and_used_terrain_table(self):
        first = dict(sample('one', 1, 10, 40), site='PRODUCTION')
        self.trace['spans'] = [first, dict(first, slot=3), sample('two', 2, 15, 25, 'stale'),
                               sample('three', 3, 18, 29, mode='SHADOW'), sample('four', 4, 50, 50)]
        terrain = sample('two', 2, 20, 45)
        self.trace['terrain'] = dict(jobs=[dict(uses=11, tile=dict(area=terrain), timing=terrain['prediction'])])
        self.assertEqual(0, self.report()['pairs'])
        self.trace['modes']['GROUND'] = 'APPLY'
        report = self.report()
        self.assertEqual([2, 11], [job['units'] for job in report['jobs']])
        self.assertEqual(1, report['pairs'])
        self.assertEqual(5, len(report['owners']))
        self.trace['lane']['workers'] = 0
        self.assertEqual([], self.report()['jobs'])

    def test_arrival_mask_receipts_do_not_invent_machine_transitions(self):
        arrival = sample('Chronos-2', 21, 20, 65)
        self.engine['arrivals'] = [dict(area=arrival, timing=arrival['prediction'], bounds=80)]
        self.trace['spans'] = [dict(sample('Chronos-1', 20, 10, 25), site='PRODUCTION')]
        report = self.report()
        self.assertEqual([('PRODUCTION', 1), ('ARRIVALS', 80)], [(job['site'], job['units']) for job in report['jobs']])
        self.assertEqual(1, report['pairs'])
        self.assertEqual(1, len(report['owners']))
        self.assertEqual({}, report['sameSitePairs'])
        other = sample('Chronos-3', 22, 35, 50)
        self.engine['arrivals'].append(dict(area=other, timing=other['prediction'], bounds=64))
        self.assertEqual({'ARRIVALS': 1}, self.report()['sameSitePairs'])
        self.trace['lane']['workers'] = 0
        self.assertEqual([], self.report()['jobs'])

    def test_only_consumed_single_mod_batches_prove_parallelism(self):
        first = dict(sample('one', 20, 10, 40), site='PRODUCTION', input='thermal:machine_centrifuge')
        second = dict(sample('two', 21, 18, 30), site='PRODUCTION', input=first['input'])
        self.trace['spans'] = [first, second, dict(first, slot=4), dict(second, input='minecraft:furnace')]
        self.assertEqual({}, self.report()['parallel'])
        self.trace['spans'][-1]['reason'] = 'stale'
        report = self.report()
        self.assertEqual({first['input']: 3}, report['consumed'])
        self.assertEqual(1, report['parallel']['thermal']['pairs'])
        self.assertEqual(12, report['parallel']['thermal']['overlapNanos'])
        self.trace['lane']['workers'] = 0
        self.assertEqual({}, self.report()['consumed'])

    def test_service_proof_requires_matching_part_and_variant_without_copying_totals(self):
        root = self.path.parent
        target = 'ae2:import_bus'
        self.engine['coverage'] = [dict(key=dict(kind='SERVICE', target=target, operation='filter-types'),
                                        source='ADAPTED', family='grid-automation', applied=15, fallback=0)]
        (root / 'engine-inventory.json').write_text('[]')
        source = root / 'engine-witness.json'
        source.write_text(json.dumps([dict(key=dict(type=owner, target=target, operation='filter-types:' + variant),
                                           mode='SERVICE', engine=dict(effects=dict(worked=2))) for owner, variant in
                                      [('appeng.parts.automation.ImportBusPart', 'fluid'), ('other.Bus', 'item')]]))
        self.report()
        manifest = dict(pack='factory', evidence={item.name: sha(item) for item in root.glob('engine-*.json')})
        (root / 'lab.json').write_text(json.dumps(manifest))
        ledger = operation_ledger(root)
        rows = {row['variant']: row for row in ledger['operations']}
        self.assertEqual('integration', rows['fluid']['proof'])
        self.assertNotIn('applied', rows['fluid'])
        self.assertEqual('unobserved', rows['item']['proof'])
        self.assertEqual(15, rows['aggregate']['applied'])
        self.assertEqual({'hybrid': 2}, ledger['mods']['ae2']['ownership'])
        self.assertEqual({'integration': 1, 'unobserved': 1}, ledger['mods']['ae2']['proof'])
        self.engine['coverage'][0].update(source='REJECTED', applied=0, reason='incompatible parent')
        self.report()
        manifest['evidence'][self.path.name] = sha(self.path)
        (root / 'lab.json').write_text(json.dumps(manifest))
        rejected = operation_ledger(root)
        self.assertEqual({'native': 2}, rejected['mods']['ae2']['ownership'])
        self.assertEqual({'unobserved': 2}, rejected['mods']['ae2']['proof'])
        self.assertTrue(all('incompatible parent' in row['note'] for row in rejected['operations']))
        source.unlink()
        ledger = operation_ledger(root)
        self.assertEqual('stale', ledger['evidence'])
        self.assertEqual({'unknown': 2}, ledger['mods']['ae2']['proof'])

    def test_loaded_mod_builds_must_match_staging_and_witness_manifest(self):
        root = self.path.parent
        runtime = {'ae2': {'sha256': 'grid'}, 'thermal_expansion': {'sha256': 'processor'}}
        jars = {'installed-ae2.jar': 'grid', 'installed-thermal.jar': 'processor'}
        verify_loaded(root, runtime, jars, {})
        with self.assertRaisesRegex(ValueError, 'thermal_expansion'):
            verify_loaded(root, runtime, {'installed-ae2.jar': 'grid'}, {})
        self.report()
        loaded = root / 'chronos-loaded.json'
        loaded.write_text(json.dumps(runtime))
        inventory = root / 'engine-inventory.json'
        inventory.write_text('[]')
        run = dict(pack='factory', runtime=runtime, evidence={item.name: sha(item) for item in (self.path, loaded, inventory)})
        (root / 'lab.json').write_text(json.dumps(run))
        self.assertEqual('matched', operation_ledger(root)['evidence'])
        runtime['ae2']['sha256'] = 'different'
        (root / 'lab.json').write_text(json.dumps(run))
        self.assertEqual([loaded.name], operation_ledger(root)['changed'])

    def test_paired_evidence_and_registration_are_optional_not_zero(self):
        report = self.report()
        self.assertIsNone(report['coverage']['registrations'])
        self.assertEqual([], report['visits'])
        self.path.with_name('engine-visits.txt').write_text(
            'engine=false bound=404 cooking=[404, 404] thermal=[404]\nengine=true bound=0 cooking=[3, 4]\n')
        self.path.with_name('engine-inventory.json').write_text(json.dumps([
            dict(target='a:box', type='a:box', block='Box', base='Storage', ticker='server ticker')]))
        self.engine['coverage'] = [dict(key=dict(kind='MACHINE', target='a:' + family, operation='run'),
                                        family=family, source='ADAPTED', applied=count, fallback=0)
                                   for family, count in [('fixture', 6), ('lid', 1), ('smelting', 2), ('brewing', 0)]]
        report = self.report()
        self.assertEqual([['Brewing', 404, 0], ['Cooking', 808, 7]], report['visits'])
        self.assertEqual(1, report['coverage']['registrations'])
        self.assertEqual({'Hybrid': 1, 'Legacy': 1, 'Engine': 1, 'Unobserved': 1}, report['coverage']['counts'])

    def test_local_refusal_counts_stay_on_the_rejected_operation(self):
        self.engine['coverage'] = [dict(key=dict(kind='MACHINE', target='minecraft:brewing_stand', operation='server'),
                                        family='brewing', source='ADAPTED', applied=1, fallback=3,
                                        reasons={'external fuel': 2, 'external heat': 1})]
        row, = self.report()['coverage']['rows']
        self.assertEqual('Hybrid', row['status'])
        self.assertEqual(row['fallback'], sum(row['reasons'].values()))
        self.assertIn('external fuel: 2, external heat: 1', row['note'])

    def test_owner_work_uses_verified_enabled_counters_not_witness_counts(self):
        root = self.path.parent
        self.trace['terrain'] = dict(droppedUses=4587)
        self.report()
        (root / 'engine-inventory.json').write_text('[]')
        visits = root / 'engine-visits.txt'
        visits.write_text('engine=false bound=404 {services=0}\n'
                          'engine=true bound=4 {services=127, area.tests=65, event.page-pulse=2}\n')
        evidence = {item.name: sha(item) for item in root.glob('engine-*')}
        (root / 'lab.json').write_text(json.dumps(dict(pack='demo', evidence=evidence)))
        ledger = vanilla_ledger(root)
        self.assertEqual(4587, ledger['dropped'])
        self.assertEqual(4587, ledger['droppedBySource']['terrainUses'])
        self.assertEqual(0, ledger['droppedBySource']['engine'])
        self.assertEqual({'services': 127, 'area.tests': 65, 'event.page-pulse': 2}, ledger['workload']['owner'])
        self.assertEqual([['Brewing', 404, 4]], ledger['visits'])
        self.assertIsNone(ledger['summary']['recurringCounts'])
        visits.write_text(visits.read_text().replace('127', '0'))
        stale = vanilla_ledger(root)
        self.assertIsNone(stale['workload']['owner'])
        self.assertEqual([], stale['visits'])

    def test_conditional_ticker_shared_block_and_fixture_are_not_hidden(self):
        target = 'minecraft:jukebox'
        pot = 'minecraft:decorated_pot'
        sample_entry = dict(target=target, type=target, block='Deck', base='Block', ticker='none on default state',
                            states=2, tickingStates=1, tickingExample='occupied')
        self.path.with_name('engine-inventory.json').write_text(json.dumps([
            sample_entry, dict(sample_entry, type='example:extension'),
            dict(sample_entry, target=pot, type=pot, tickingStates=0)]))
        self.engine['coverage'] = [dict(key=dict(kind='MACHINE', target=block, operation='server'),
                                        family=family, source='ADAPTED', applied=3, fallback=0)
                                   for block, family in [(target, 'playback'), (pot, 'fixture')]]
        self.engine['bindings'] = [dict(target=block, type=block, registration='AUTHORED') for block in (target, pot)]
        rows = {row['type']: row for row in self.report()['coverage']['rows']}
        self.assertEqual('Engine', rows[target]['status'])
        self.assertIn('occupied', rows[target]['note'])
        self.assertEqual('Legacy', rows['example:extension']['status'])
        self.assertEqual('Unobserved', rows[pot]['status'])
        self.assertNotIn('AUTHORED', rows[pot]['note'])
        directory = self.path.parent
        evidence = {item.name: sha(item) for item in directory.glob('engine-*.json')}
        (directory / 'lab.json').write_text(json.dumps(dict(pack='abc', evidence=evidence)))
        ledger = vanilla_ledger(directory, directory)
        self.assertEqual('matched', ledger['evidence'])
        self.assertEqual(2, ledger['types'])
        self.assertEqual(1, ledger['tickingTypes'])
        self.assertEqual(4, ledger['stateMappings'])
        self.assertEqual('unknown', ledger['comparison']['artifacts']['auramchronos'])
        self.assertEqual(2, len(ledger['summary']['unresolved']))
        self.assertEqual([], ledger['comparison']['modified'])
        self.path.write_text(self.path.read_text() + '\n')
        self.assertEqual('stale', vanilla_ledger(directory)['evidence'])

    def test_witness_requires_matching_files_type_variant_and_operation(self):
        target = 'minecraft:bell'
        directory = self.path.parent
        inventory = [dict(target=target, type=kind, ticker='server ticker', block='Bell', base='Block')
                     for kind in (target, 'other:bell')]
        (directory / 'engine-inventory.json').write_text(json.dumps(inventory))
        self.engine['bindings'] = [dict(target=target, type=target, registration='host ticker')]
        self.engine['coverage'] = [dict(key=dict(kind='MACHINE', target=target, operation=operation),
                                        family='bell', source='ADAPTED', applied=3, fallback=0)
                                   for operation in ('server', 'other')]
        source = directory / 'engine-witness.json'
        source.write_text(json.dumps([dict(key=dict(type=target, target=target, operation='server'),
                                          mode='MODEL', fixture='BellReplay', cases=['idle', 'ring'],
                                          original=dict(bound=40, bodies=40, effects={'search': 5}),
                                          engine=dict(bound=2, bodies=0, effects={'search': 1}))]))
        self.report()
        evidence = {item.name: sha(item) for item in directory.glob('engine-*.json') if item != source}
        manifest = directory / 'lab.json'
        manifest.write_text(json.dumps(dict(pack='abc', evidence=evidence)))
        self.assertEqual('unverified', vanilla_ledger(directory)['evidence'])
        evidence[source.name] = sha(source)
        manifest.write_text(json.dumps(dict(pack='abc', evidence=evidence)))
        ledger = vanilla_ledger(directory)
        self.assertEqual(1, ledger['summary']['recurringWitnesses'])
        self.assertEqual({'original': {'bound': 40, 'bodies': 40}, 'engine': {'bound': 2, 'bodies': 0}},
                         ledger['summary']['recurringCounts'])
        rows = ledger['operations']
        self.assertCountEqual(['paired', 'decision', 'unobserved'], [row['exercise'] for row in rows])
        paired, = [row for row in rows if 'witness' in row]
        self.assertEqual((target, 'server', 1), (paired['type'], paired['operation'], paired['witness']['engine']['effects']['search']))
        source.write_text('broken')
        stale = vanilla_ledger(directory)
        self.assertEqual([source.name], stale['changed'])
        self.assertIsNone(stale['summary']['recurringCounts'])
        self.assertTrue(all(row['exercise'] == 'unknown' and 'witness' not in row for row in stale['operations']))

    def test_scheduled_operation_keeps_its_own_witness_and_does_not_cover_the_server_slot(self):
        directory = self.path.parent
        target = 'minecraft:sculk_sensor'
        entry = dict(target=target, type=target, block='Sensor', base='Block', ticker='server ticker', tickingStates=96)
        (directory / 'engine-inventory.json').write_text(json.dumps([entry]))
        self.engine['coverage'] = [dict(key=dict(kind='BLOCK', target=target, operation='sculk-pulse'),
                                        family='sculk-pulse', source='ADAPTED', applied=2, fallback=0)]
        (directory / 'engine-witness.json').write_text(json.dumps([dict(key=dict(type=target, target=target, operation='sculk-pulse'),
            mode='SCHEDULED', fixture='Pulse', cases=['rearm'], original=dict(bound=2, bodies=2), engine=dict(bound=2, bodies=0))]))
        self.report()
        evidence = {item.name: sha(item) for item in directory.glob('engine-*.json')}
        (directory / 'lab.json').write_text(json.dumps(dict(pack='abc', evidence=evidence)))
        rows = {row['operation']: row for row in vanilla_ledger(directory)['operations']}
        self.assertEqual('paired', rows['sculk-pulse']['exercise'])
        self.assertEqual('Legacy', rows['server']['status'])
        self.assertNotIn('witness', rows['server'])

    def test_shared_registration_and_menu_do_not_inflate_live_coverage(self):
        directory = self.path.parent
        target = 'minecraft:barrel'
        entries = [dict(target=target, type=type_id, block='Barrel', base='Block', states=12, tickingStates=0,
                        ticker='none on default state', factories={target: 12}) for type_id in (target, 'minecraft:beacon')]
        (directory / 'engine-inventory.json').write_text(json.dumps(entries))
        self.engine['coverage'] = [dict(key=dict(kind='BLOCK', target=target, operation='recheck'),
                                        family='viewers', source='ADAPTED', applied=1, fallback=0)]
        witnesses = [dict(key=dict(type=target, target=target, operation='recheck'), mode='SCHEDULED'),
                     dict(key=dict(type='', target='minecraft:crafting_table', operation='menu'), mode='MENU')]
        (directory / 'engine-witness.json').write_text(json.dumps(witnesses))
        self.report()
        evidence = {item.name: sha(item) for item in directory.glob('engine-*.json')}
        (directory / 'lab.json').write_text(json.dumps(dict(pack='abc', evidence=evidence)))
        ledger = vanilla_ledger(directory)
        self.assertEqual(2, ledger['mappings'])
        self.assertEqual(['minecraft:crafting_table'], [row['target'] for row in ledger['compatibility']])
        rows = {(row['type'], row['operation']): row for row in ledger['operations']}
        self.assertEqual('Registration only', rows['minecraft:beacon', 'server']['status'])
        self.assertEqual('Unobserved', rows[target, 'server']['status'])
        self.assertEqual('paired', rows[target, 'recheck']['exercise'])
        self.assertEqual([[target, target, 'server']], ledger['summary']['unresolved'])
        self.assertEqual({'SCHEDULED': 1}, ledger['summary']['paired'])
        (directory / 'engine-witness.json').unlink()
        stale = vanilla_ledger(directory)
        self.assertFalse(stale['compatibility'])
        self.assertFalse(any(row['status'] == 'Registration only' for row in stale['operations']))

    def test_inventory_comparison_reports_different_loaded_jars_and_stale_reference(self):
        root = self.path.parent
        reference = root / 'forge'
        reference.mkdir()
        target = 'minecraft:barrel'
        self.report()
        for directory in (root, reference):
            receiver = target if directory == root else 'example:old'
            entry = dict(target=target, type=target, block='Barrel', base='Block', states=1, tickingStates=0,
                         ticker='none on default state', factories={receiver: 1})
            (directory / 'engine-inventory.json').write_text(json.dumps([entry]))
            (directory / self.path.name).write_text(self.path.read_text())
            runtime = dict(auramchronos=dict(sha256='same'), auramchronos_smoke=dict(sha256=receiver))
            evidence = {item.name: sha(item) for item in directory.glob('engine-*.json')}
            (directory / 'lab.json').write_text(json.dumps(dict(pack='abc', evidence=evidence, runtime=runtime)))
        (reference / self.path.name).write_text('{}')
        ledger = vanilla_ledger(root, reference)
        self.assertEqual('matched', ledger['evidence'])
        comparison = ledger['comparison']
        self.assertEqual('stale', comparison['evidence'])
        self.assertEqual({'auramchronos': 'matched', 'auramchronos_smoke': 'different'}, comparison['artifacts'])
        self.assertEqual([(target, target)], comparison['modified'])

    def test_reverse_factories_report_missing_registrations_and_empty_types(self):
        self.report()
        root = self.path.parent
        target = 'minecraft:barrel'
        entry = dict(target=target, type=target, ticker='none on default state', block='Barrel', base='Block', states=1, tickingStates=0)
        (root / 'engine-inventory.json').write_text(json.dumps([entry]))
        source = root / 'engine-factories.json'
        source.write_text(json.dumps(dict(types=[target, 'minecraft:empty'], blocks={
            target: {'example:replacement': 1}, 'minecraft:new': {'none': 1, 'unresolved: IllegalStateException': 2}})))
        evidence = {item.name: sha(item) for item in root.glob('engine-*.json')}
        (root / 'lab.json').write_text(json.dumps(dict(pack='abc', evidence=evidence)))
        audit = vanilla_ledger(root)['factories']
        self.assertEqual(['minecraft:empty'], audit['unmappedTypes'])
        self.assertEqual([('example:replacement', target)], audit['unregistered'])
        self.assertEqual([(target, target)], audit['notCreated'])
        self.assertEqual([('minecraft:new', 'unresolved: IllegalStateException', 2)], audit['unresolved'])
        self.assertEqual({'minecraft:new': 1}, audit['noTileStates'])
        source.write_text('{}')
        self.assertIsNone(vanilla_ledger(root)['factories'])

    def test_zero_factory_count_alone_cannot_classify_storage(self):
        directory = self.path.parent
        entries = [dict(target='minecraft:' + block, type='minecraft:skull', ticker='none on default state',
                        block='Head', base='Block', states=16, tickingStates=count)
                   for block, count in [('skull', 0), ('wall', 0), ('conditional', 1)]]
        (directory / 'engine-inventory.json').write_text(json.dumps(entries))
        witnesses = [dict(key=dict(type=entry['type'], target=entry['target'], operation='server'), mode='STORAGE',
                          fixture='Skulls', cases=['power'], original=dict(observed=1, bound=0, bodies=0, effects={}),
                          engine=dict(observed=1, bound=0, bodies=0, effects={})) for entry in entries[::2]]
        (directory / 'engine-witness.json').write_text(json.dumps(witnesses))
        self.report()
        evidence = {item.name: sha(item) for item in directory.glob('engine-*.json')}
        (directory / 'lab.json').write_text(json.dumps(dict(pack='abc', evidence=evidence)))
        rows = {row['target']: row['status'] for row in vanilla_ledger(directory)['operations']}
        self.assertEqual({'minecraft:skull': 'Storage', 'minecraft:wall': 'Unobserved', 'minecraft:conditional': 'Legacy'}, rows)

    def test_excerpt_keeps_productive_lifetime_and_escapes_inline_script(self):
        self.engine['changes'] = [dict(location=dict(dimension='overworld', lifetime=index), start=10, end=11,
                                       target='</script>', family='smelting', state=state, cause=cause)
                                  for index, state, cause in [(1, 'idle', 'transition'), (2, 'idle', 'transition'),
                                                              (3, 'running', 'worker')]]
        report = self.report(True)
        self.assertEqual(['worker', 'transition'], [row['cause'] for row in report['changes']])
        output = self.path.with_suffix('.html')
        render(self.path, None, output, True)
        html = output.read_text()
        self.assertIn('Simulation inspector', html)
        self.assertNotIn('CHRONOS_TRACE_PAYLOAD', html)
        self.assertEqual(1, html.count('</script>'))
        self.assertIn('\\u003c/script>', html)

    def test_a_few_mods_bring_along_what_they_need(self):
        def jar(name, mod, needs=(), inside=None):
            with zipfile.ZipFile(folder / name, 'w') as archive:
                archive.writestr('META-INF/mods.toml', f'[[mods]]\nmodId="{mod}"\n' + ''.join(
                    f'[[dependencies.{mod}]]\nmodId="{need}"\nmandatory={str(must).lower()}\nside="{side}"\n' for need, must, side in needs))
                if inside:
                    archive.write(folder / inside, f'META-INF/jarjar/{inside}')

        with tempfile.TemporaryDirectory() as directory:
            folder = Path(directory)
            jar('packed.jar', 'library')
            jar('Holder-1.jar', 'holder', inside='packed.jar')
            (folder / 'packed.jar').unlink()
            jar('Guards-2.jar', 'guards', [('forge', True, 'BOTH'), ('library', True, 'BOTH'), ('screens', True, 'CLIENT'), ('extras', False, 'BOTH')])
            jar('Screens-1.jar', 'screens')
            jar('Extras-1.jar', 'extras')
            self.assertEqual({'guards-2.jar', 'holder-1.jar'}, closure(folder, ['guards-']))

    def test_only_new_flat_engine_smoke_world_enables_local_command_fixture(self):
        directory = self.path.parent
        previous = directory / 'previous'
        previous.mkdir()
        options = SimpleNamespace(parent=directory, minimal=True, java='java', run=False, terrain=False, world=None,
                                  jar=directory / 'runtime.jar', smoke=directory / 'smoke.jar', jvm=['-Dlab.engine=true'])
        with patch('chronos.stage_mods'), redirect_stdout(StringIO()):
            for world, terrain, smoke, engine, enabled in [(None, False, True, True, True), (previous, False, True, True, False),
                    (None, True, True, True, False), (None, False, False, True, False), (None, False, True, False, False)]:
                options.world, options.terrain = world, terrain
                options.smoke = directory / 'smoke.jar' if smoke else None
                options.jvm = ['-Dlab.engine=true'] if engine else []
                lab = stage(options)
                command = json.loads((lab / 'lab.json').read_text())['command']
                self.assertEqual(smoke and not engine, '-Dauramchronos.engine=false' in command)
                properties = (lab / 'server.properties').read_text().splitlines()
                self.assertIn('server-ip=127.0.0.1', properties)
                self.assertIn('enable-command-block=' + str(enabled).lower(), properties)

    @unittest.skipUnless(sys.platform != 'win32', 'POSIX advisory lock')
    def test_launch_slot_releases_on_failure_before_next_server(self):
        import fcntl
        path = self.path.parent / 'shared.lock'
        with path.open('a') as other:
            with self.assertRaisesRegex(RuntimeError, 'launch failed'), launch_slot(path):
                with self.assertRaises(BlockingIOError):
                    fcntl.flock(other, fcntl.LOCK_EX | fcntl.LOCK_NB)
                raise RuntimeError('launch failed')
            fcntl.flock(other, fcntl.LOCK_EX | fcntl.LOCK_NB)

    def test_demo_reopens_only_the_staged_world_with_engine_absent(self):
        root = self.path.parent
        self.report()
        (root / 'engine-inventory.json').write_text('[]')
        (root / 'lab.json').write_text(json.dumps(dict(pack='demo')))
        (root / 'chronos-pass.txt').write_text('resumed')
        options = SimpleNamespace(jar=root / 'runtime.jar', jvm=['-Xcheck:jni'], smoke=None, world=None, minimal=False)
        runs = []
        def record(args):
            runs.append((args.run, args.world, args.smoke, args.jvm, args.jar))
            return root
        with patch('chronos.stage', side_effect=record), patch('chronos_report.render') as renderer, redirect_stdout(StringIO()):
            demo(options)
        self.assertEqual(2, len(runs))
        self.assertEqual((True, None, root / 'runtime-smoke-test.jar'), runs[0][:3])
        self.assertIn('-Dlab.callbacks=true', runs[0][3])
        self.assertIn('-Dauramchronos.engine=true', runs[0][3])
        self.assertEqual(root / 'world', runs[1][1])
        self.assertEqual(root / 'mods' / ARTIFACTS['auramchronos'], runs[1][4])
        self.assertEqual(root / 'mods' / ARTIFACTS['auramchronos_smoke'], runs[1][2])
        self.assertEqual(['-Xcheck:jni', '-Dauramchronos.engine=false', f'-Dlab.verifyEngine={root / "engine-checkpoint.nbt"}'], runs[1][3])
        renderer.assert_called_once_with(self.path, None, root / 'engine.html', False)
        ledger = json.loads((root / 'vanilla.json').read_text())
        self.assertEqual('demo', ledger['pack'])
        self.assertEqual(4, ledger['workload']['workers'])
        self.assertEqual('unverified', ledger['evidence'])


class ChronosTest(unittest.TestCase):
    def test_range_checks_native_dispatch_and_hopper_clocks_at_each_transition(self):
        ticks = [dict(serverTick=step + 11) for step in range(120)]
        samples = []
        for step in range(120):
            active = 20 <= step < 50 or 80 <= step < 110
            samples.append(dict(step=step, installed=144, visits=144, runs=11, calls=144 if active else 0,
                                ticking=9 if active else 0, advanced=9 if active else 0))
        self.assertEqual(range_window(samples, ticks, 16, True),
                         dict(machines=144, visits=17280, calls=8640, maxRuns=11))
        for step, change in [(20, dict(advanced=8)), (50, dict(calls=1)), (80, dict(visits=143)),
                             (110, dict(ticking=1)), (119, dict(runs=8))]:
            with self.assertRaises(ValueError):
                range_window(samples[:step] + [samples[step] | change] + samples[step + 1:], ticks, 16, True)
        with self.assertRaises(ValueError):
            range_window(samples, ticks, 16, False)

    def test_range_timing_requires_inactive_clocks_and_measures_whole_machine_stage(self):
        samples = [dict(step=step, installed=144, visits=0, runs=0, calls=0, ticking=0, advanced=0) for step in (0, 1)]
        ticks = [dict(serverTick=step, stages={'MACHINES': dict(calls=2, cpu=step * 100_000)},
                      vanillaTickNanos=1_000_000, ownerCpu=500_000, nanos=800_000, intervalCpu=1_000_000,
                      ownerBytes=100, usedHeap=200, gcMillis=0, interactionNanos=0, wallNanos=50_000_000)
                 for step in (1, 2)]
        self.assertEqual(range_window(samples, ticks, 16, False)['machineCpuMsPerTick'], .15)
        faster = [tick | dict(ownerCpu=300_000) for tick in ticks]
        slower = [tick | dict(ownerCpu=700_000) for tick in ticks]
        comparison = range_costs({144: dict(off=[ticks, slower], apply0=[faster, ticks])})[144]
        self.assertAlmostEqual(comparison['ownerSavedMs'], .2)
        self.assertAlmostEqual(comparison['ownerControlSpreadMs'], .2)
        self.assertEqual(comparison['machineSavedMs'], 0)
        self.assertEqual(comparison['apply0']['ticks'], 4)
        with self.assertRaises(ValueError):
            range_costs({144: dict(off=[ticks, slower], apply0=[faster])})
        active = [row | dict(ticking=9, advanced=9, nativeRuns=0) for row in samples]
        self.assertEqual(range_window(active, ticks, 16, False, 'apply0', active_control=True,
                                      totals=dict(denied=0, adjacent=0, skipped=0))['machineCpuMsPerTick'], .15)
        with self.assertRaises(ValueError):
            range_window(samples, ticks, 16, False, active_control=True)
        with self.assertRaises(ValueError):
            range_window([samples[0], samples[1] | dict(advanced=1)], ticks, 16, False)
        with self.assertRaises(ValueError):
            range_window(samples, [ticks[0], ticks[1] | dict(stages={})], 16, False)

    def test_range_grouping_checks_independent_runs_and_same_tick_replacement(self):
        ticks = [dict(serverTick=step + 11) for step in range(120)]
        samples = []
        for step in range(120):
            active = 20 <= step < 50 or 80 <= step < 110
            samples.append(dict(step=step, installed=144, visits=144 if active else 11, runs=11, nativeRuns=11,
                                calls=144 if active else 0, retired=2 if step in (10, 35, 65, 90) else 0,
                                ticking=9 if active else 0, advanced=9 if active else 0))
        totals = dict(denied=660, adjacent=7980, skipped=7980)

        def score(rows, counts=totals):
            return range_window(rows, ticks, 16, True, 'apply0', changes=True, totals=counts)

        self.assertEqual(score(samples)['visits'], 9300)
        cached = totals | dict(built=24, reused=7400)
        self.assertEqual(range_window(samples, ticks, 16, True, 'apply0', changes=True, totals=cached,
                                      require_runs=True)['visits'], 9300)
        for invalid in (totals, cached | dict(built=0), cached | dict(reused=7981), cached | dict(reused=1)):
            with self.assertRaises(ValueError):
                range_window(samples, ticks, 16, True, 'apply0', changes=True, totals=invalid, require_runs=True)
        fragmented = [row | dict(visits=144, runs=144, nativeRuns=144) for row in samples]
        with self.assertRaises(ValueError):
            range_window(fragmented, ticks, 16, True, 'apply0', changes=True, totals=cached, require_runs=True)
        for step, change in [(20, dict(visits=11)), (65, dict(retired=1)), (80, dict(calls=143)),
                             (110, dict(nativeRuns=10)), (119, dict(visits=144))]:
            with self.assertRaises(ValueError):
                score(samples[:step] + [samples[step] | change] + samples[step + 1:])
        with self.assertRaises(ValueError):
            score(samples, totals | dict(skipped=7979))
        native = [row | dict(visits=144) for row in samples]
        self.assertEqual(range_window(native, ticks, 16, True, 'shadow', changes=True,
                                      totals=totals | dict(skipped=0))['visits'], 17280)

    def test_range_bypass_requires_a_full_native_pass_exactly_after_active_ticks(self):
        ticks = [dict(serverTick=step + 11) for step in range(120)]
        samples = []
        for step in range(120):
            active = 20 <= step < 50 or 80 <= step < 110
            native = 20 < step <= 50 or 80 < step <= 110
            samples.append(dict(step=step, installed=144, visits=144 if active or native else 11, runs=11,
                                nativeRuns=11, nativeVisits=144 if native else 0, calls=144 if active else 0,
                                retired=2 if step in (10, 35, 65, 90) else 0, ticking=9 if active else 0,
                                advanced=9 if active else 0))
        totals = dict(denied=638, adjacent=7714, skipped=7714, built=24, reused=7500, nativePasses=60)

        def score(rows, counts=totals):
            return range_window(rows, ticks, 16, True, 'apply0', changes=True, totals=counts, require_bypass=True)

        self.assertEqual(score(samples), dict(machines=144, visits=9566, calls=8640, maxRuns=11, nativePasses=60))
        for step, change in [(21, dict(nativeVisits=0)), (35, dict(nativeVisits=143)), (50, dict(visits=11)),
                             (51, dict(nativeVisits=144, visits=144)), (80, dict(nativeVisits=144)),
                             (110, dict(nativeVisits=0, visits=11)), (111, dict(visits=144))]:
            with self.assertRaises(ValueError):
                score(samples[:step] + [samples[step] | change] + samples[step + 1:])
        with self.assertRaises(ValueError):
            score(samples, totals | dict(nativePasses=59))
        with self.assertRaises(ValueError):
            score([{key: value for key, value in row.items() if key != 'nativeVisits'} for row in samples])

    def test_flight_distinguishes_gap_work_from_slow_tick_cost(self):
        ticks = [dict(serverTick=number, vanillaTickNanos=30_000_000, interactionNanos=0, ownerCpu=1_000_000,
                      nanos=30_000_000, intervalCpu=12_000_000, ownerBytes=100, usedHeap=110, gcMillis=0,
                      wallNanos=50_000_000) for number in (81, 82)]
        positions = [dict(tick=80, nanos=0, east=15), dict(tick=81, nanos=50_000_000, east=17)]
        wave = dict(tick=80, inside=False, changes=[dict(nanos=38_000_000)], startNanos=40_000_000,
                    wallNanos=1_100_000, cpuNanos=1_000_000, remaining=0, comparison='unobserved', writes=0)
        capture = dict(order=False, dropped=0, waves=[wave], positions=positions)
        gap = distance_screen(capture, ticks, False)
        self.assertEqual((gap['allCpuMsPerTick'], gap['insideTicksOver25'], gap['insideCpuMsPerTick']), (.5, 0, 0))
        self.assertEqual((gap['medianLeadMs'], gap['leadAtLeastCpu']), (2, 1))
        active = dict(wave, inside=True, startNanos=9_000_000, changes=[dict(nanos=8_800_000)])
        result = distance_screen(dict(capture, waves=[active]), ticks, False)
        self.assertEqual((result['insideCpuMsPerTick'], result['insideTicksOver25'], result['leadAtLeastCpu']), (.5, 1, 0))
        for bad in [dict(dropped=1), dict(waves=[]), dict(waves=[dict(wave, tick=81)]),
                    dict(waves=[dict(wave, changes=[dict(nanos=40_000_001)])]), dict(waves=[dict(wave, writes=3)]),
                    dict(positions=[positions[0], dict(positions[1], tick=82)])]:
            with self.assertRaises(ValueError):
                distance_screen(capture | bad, ticks, False)

    def test_flight_order_needs_a_real_prior_move_in_the_same_direction(self):
        ticks = [dict(serverTick=100), dict(serverTick=101)]
        positions = [dict(tick=99, nanos=0, east=-1), dict(tick=100, nanos=50, east=15)]
        remove = dict(nanos=10, adding=False, level=2147483647, chunkX=-1, chunkZ=0)
        add = dict(nanos=11, adding=True, level=0, chunkX=0, chunkZ=0)
        first = dict(tick=99, inside=True, changes=[remove, add], queued=2, remaining=0, startNanos=12,
                     wallNanos=5, cpuNanos=4, writes=3202, comparison='cold')
        repeat = dict(first, tick=100, comparison='exact', startNanos=62,
                      changes=[dict(remove, chunkX=0, nanos=60), dict(add, chunkX=1, nanos=61)])
        capture = dict(order=True, dropped=0, waves=[first, repeat], positions=positions)
        score = distance_screen(capture, ticks, True)
        self.assertEqual(score['comparisons'], {'cold': 1, 'exact': 1})
        self.assertNotIn('medianLeadMs', score)
        for bad in [dict(first, writes=0), dict(repeat, writes=10), dict(repeat, remaining=1),
                    dict(repeat, changes=[repeat['changes'][0], dict(add, chunkX=-1, nanos=61)])]:
            with self.assertRaises(ValueError):
                distance_screen(dict(capture, waves=[first, bad]), ticks, True)

    def test_route_shadow_separates_worker_matches_from_stale_and_divergent_results(self):
        outcomes = {'matched': 7, 'terrain': 3, 'mismatch-node': 1, 'cold': 4}
        routes = dict(scheduled=14, expired=0, invalidated=0, declined=0, pending=3, batches=1,
                      workers={'Chronos-1': 7}, forecastNanos=100, prepareNanos=200, matchedNativeNanos=30_000_000)
        lane = dict(workers=1, submitted=11, completed=11, highWater=4, kernelNanos=500_000, queueNanos=500,
                    kernelCpu=400_000, unusedCpu=400_000)
        trace = dict(lane=lane, routes=routes, stats={'ROUTES': dict(outcomes=outcomes, calls=15, nanos=300)},
                     modes=dict(ROUTES='SHADOW', GROUND='APPLY', POI='APPLY'), terrain=dict(lazy=True))
        report = route_report(trace, 1, 10)
        self.assertEqual(report['compared'], 8)
        self.assertEqual(report['outcomes'], outcomes)
        self.assertEqual(report['elapsedMsPerTick']['matchedNative'], 3)
        self.assertEqual(report['kernelCpuMsPerTick'], .04)
        shared = route_report(dict(trace, lane=dict(lane, arbitrationNanos=999800)), 1, 10)
        self.assertEqual(shared['elapsedMsPerTick']['prepare'], .1)
        for change in [dict(lane=dict(lane, unusedCpu=0)), dict(terrain=dict(lazy=False)),
                       dict(routes=dict(routes, workers={'Server thread': 7})), dict(lane=dict(lane, completed=6))]:
            with self.assertRaises(ValueError):
                route_report(trace | change, 1, 10)

    def test_floor_probe_distinguishes_live_edges_and_order_disagreements(self):
        floor = dict(calls=11, context=1, edge=2, conflict=1, clear=7, mismatch=1, closed=17, crossChunk=4,
                     screenNanos=200_000, clearNanos=500_000, otherNanos=100_000, compareNanos=40_000,
                     firstDifference='order at origin')
        search = dict(ground=True, targets=[1, 2, 3, 4, 5], elapsed=900_000, tick=21, subject=3, floor=floor)
        score = floor_report([search, dict(ground=False, targets=search['targets'])], 2)
        self.assertEqual((score['searches'], score['mixed'], score['expansions']['clear']), (1, 1, 7))
        self.assertEqual(score['elapsedMsPerTick'], dict(screen=.1, clear=.25, other=.05, compare=.02))
        self.assertEqual(score['firstDifference'], dict(tick=21, subject=3, reason='order at origin'))
        for change in [dict(calls=10), dict(closed=57), dict(crossChunk=8), dict(mismatch=0), dict(mismatch=8),
                       dict(screenNanos=-1), dict(clearNanos=600_000), dict(firstDifference='')]:
            with self.assertRaises(ValueError):
                floor_report([dict(search, floor=floor | change)], 2)
        for bad in [dict(search, ground=False), dict(search, targets=[4]), dict(ground=True, targets=search['targets'])]:
            with self.assertRaises(ValueError):
                floor_report([bad], 2)

    def test_poi_deadlines_count_only_prospective_matches(self):
        source = dict(tick=80, subject=1, started=100, elapsed=20, cpu=40_000, ground=True, onGround=True,
                      origin=4, nodes=[4, 5], targets=[1, 2, 3, 4, 5], range=48, tolerance=1,
                      multiplier=1, limit=768, revision=0, outcome='partial')
        notice = dict(source=0, due=100, captured=121, targets=[6, 7, 8, 9, 10])
        actual = dict(source, tick=100, started=300, targets=[10, 7, 8, 9, 6], cpu=500_000, outcome='reached')
        use = dict(notice=0, search=1)

        def score(change=None, offer=notice, uses=(use,)):
            deadlines = dict(scans=2, notices=[offer], uses=uses, overflow=0)
            return deadline_report(dict(searches=[source, actual | (change or {})], deadlines=deadlines),
                                   [dict(serverTick=server_tick) for server_tick in range(81, 106)])

        self.assertEqual(score(), dict(scans=2, overflow=0, offered=1, outcomes={'candidate': 1},
                                       medianLeadTicks=20, candidateCpuMsPerTick=.02))
        for reason, change in [('differentTick', dict(tick=101)), ('gateEdit', dict(revision=1)),
                               ('moved', dict(origin=5)), ('differentTargets', dict(targets=source['targets'])),
                               ('differentContext', dict(tolerance=0)), ('differentContext', dict(onGround=False))]:
            self.assertEqual(score(change)['outcomes'], {reason: 1})
            self.assertEqual(score(change)['candidateCpuMsPerTick'], 0)
        self.assertEqual(score(uses=[])['outcomes'], {'unused': 1})
        floor = dict(calls=1, context=0, edge=0, conflict=0, clear=1, mismatch=0, closed=2, crossChunk=0,
                     screenNanos=4, clearNanos=10, otherNanos=0, compareNanos=2)
        self.assertEqual(score(dict(floor=floor))['candidateFloor']['expansions']['clear'], 1)
        self.assertEqual(score(dict(floor=floor, revision=1))['candidateFloor']['expansions']['clear'], 0)
        self.assertEqual(score(offer=dict(notice, due=105), uses=[])['outcomes'], {'pastWindow': 1})
        for invalid in [dict(uses=[use, use]), dict(uses=[dict(use, search=-1)]), dict(change=dict(subject=2)),
                        dict(offer=dict(notice, captured=301)), dict(offer=dict(notice, captured=90)),
                        dict(offer=dict(notice, due=99)), dict(offer=dict(notice, source=-1))]:
            with self.assertRaises(ValueError):
                score(**invalid)

    def test_partial_search_repeats_ignore_target_order_but_respect_limits_and_edits(self):
        search = dict(targets=[7, 8], revision=0, origin=4, range=48, tolerance=1, multiplier=1,
                      limit=768, outcome='partial', cpu=500_000)
        searches = [search, dict(search, targets=[8, 7]), dict(search, limit=512), dict(search, revision=1),
                    dict(search, targets=[7]), dict(search, outcome='reached'), dict(search, outcome='missing')]
        self.assertEqual(multi_target_report(searches, 4),
                         {2: dict(reached=1, missing=1, partial=4, repeatedPartial=1, partialCpuMsPerTick=.5)})

    def test_slow_tick_partition_keeps_nested_brains_and_searches_separate(self):
        stages = {key: dict(calls=1, nanos=value * 2_000_000, cpu=value * 1_000_000)
                  for key, value in dict(CHUNKS=2, MACHINES=3, ENTITIES=20, VILLAGER_BRAINS=15).items()}
        row = dict(stages=stages, ownerCpu=28_000_000, nanos=56_000_000, vanillaTickNanos=57_000_000,
                   gcMillis=3, travel=False, generation=False, serverTick=22)
        ticks = [dict(row, serverTick=21, vanillaTickNanos=25_000_000), row]
        report = stage_report(ticks, [dict(poiCpu=500_000)] * 2, {21: 0, 22: 10_000_000})
        self.assertEqual(report['all']['cpuMs'], dict(chunks=2, machines=3, villagerBrains=15, otherEntities=5, outside=3))
        self.assertEqual(report['all']['searchCpuMs'], 5)
        self.assertEqual(report['over25']['ticks'], 1)
        self.assertEqual(report['over25']['searchCpuMs'], 10)
        self.assertEqual(report['slowest'][0]['serverTick'], 22)
        self.assertEqual(report['slowest'][0]['elapsedMs']['outside'], 6)
        self.assertFalse(report['slowest'][0]['reset'])
        for bad in [dict(row, stages={}), dict(row, ownerCpu=24_000_000), dict(row, nanos=0),
                    dict(row, stages=stages | dict(ENTITIES=stages['CHUNKS']))]:
            with self.assertRaises(ValueError):
                stage_report([bad], [dict(poiCpu=0)], {22: 0})

    def test_inlet_census_separates_failed_pulls_from_required_transfers(self):
        pulls = dict(moved=2, failed=3, otherHandler=0, movedNanos=500_000, failedNanos=100_000)
        cost = dict(calls=10, nanos=1_000_000, pulls=pulls)
        self.assertIsNone(inlet_screen({}, 10))
        self.assertEqual(inlet_screen({'INLET': cost}, 10), dict(failed=3, moved=2, failedMsPerTick=.01,
                                                                 movedMsPerTick=.05, hopperMsPerTick=.1))
        for invalid in [dict(otherHandler=1), dict(moved=8), dict(failed=0), dict(failedNanos=500_001),
                        dict(movedNanos=-1), dict(failed=0, moved=0)]:
            with self.assertRaises(ValueError):
                inlet_screen({'INLET': dict(cost, pulls=pulls | invalid)}, 10)

    def test_search_notice_is_not_cached_path_proof(self):
        signal = dict(origin=4, walk=7, navigation=7, captured=100, revision=0)
        search = dict(tick=80, started=2_000_100, elapsed=200, cpu=145, revision=1,
                      ground=True, onGround=True, origin=4, targets=[7], range=48, tolerance=0,
                      limit=768, multiplier=1, outcome='partial', nodes=[4, 6], previous=signal,
                      current=dict(signal, captured=1_000_100, revision=1))
        capture = dict(startSignals=2, endSignals=2, searches=[search,
                       dict(search, started=2_000_300, nodes=[4, 5], current=None),
                       dict(search, started=2_000_500, revision=2, current=dict(signal, revision=2),
                            previous=dict(signal, walk=6)),
                       dict(search, started=2_000_700, targets=[7, 8]),
                       dict(search, started=2_000_900, nodes=[5, 6]),
                       dict(search, started=2_001_100, previous=dict(signal, revision=1),
                            current=dict(signal, revision=1, captured=2_001_000), limit=512)])
        ticks = [dict(serverTick=81, closing=True), dict(serverTick=82, closing=False)]
        score = search_screen(capture, ticks, [dict(calls=7), dict(calls=0)])
        self.assertEqual(score['groups']['all']['cpuMsPerTick'], 435 / 1e6)
        self.assertEqual(score['busiestTick'], 81)
        self.assertEqual(score['closures'], [dict(serverTick=81, calls=6, cpuMs=870 / 1e6, previousWalk=1,
                                                  changedWalk=1, changedWalk1ms=1, changedCpuMs=145 / 1e6)])
        with self.assertRaisesRegex(ValueError, 'More searches'):
            search_screen(capture, ticks, [dict(calls=5), dict(calls=2)])
        first = search_screen(dict(capture, searches=[dict(search, previous=None)]), ticks,
                              [dict(calls=1), dict(calls=0)])
        self.assertEqual(first['groups']['currentWalk']['calls'], 1)
        self.assertEqual(first['groups']['changedWalk']['calls'], 0)
        self.assertEqual({group: value['calls'] for group, value in score['groups'].items()},
                         dict(all=6, partial=6, duringSetup=1, flatStart=4, previousWalk=1, previousNavigation=1,
                              invalidatedWalk=2, currentWalk=3, currentWalk1ms=2, changedWalk=1,
                              changedWalk1ms=1, repeated=1, differentRoute=1))

    def test_search_notice_rejects_future_information(self):
        for search in (dict(tick=3, started=200, elapsed=20, cpu=1, revision=0, previous=dict(captured=201, revision=0)),
                       dict(tick=3, started=200, elapsed=20, cpu=1, revision=1, current=dict(captured=100, revision=2)),
                       dict(tick=4, started=200, elapsed=20, cpu=1)):
            with self.assertRaises(ValueError):
                search_screen(dict(searches=[search]), [dict(serverTick=4, closing=False)], [dict(calls=1)])

    def test_split_artifacts_replace_by_mod_id_and_preserve_pack_core(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source = root / 'source'
            source.mkdir()

            def make_jar(path, mod):
                with zipfile.ZipFile(path, 'w') as archive:
                    archive.writestr('META-INF/mods.toml', f'[[mods]]\nmodId="{mod}"\nversion="{path.stem}"')
                return path

            for mod in [*ARTIFACTS, 'auram_patch_smoke', 'other']:
                make_jar(source / f'old-{mod}.jar', mod)
            candidate = make_jar(root / 'candidate.jar', 'auramchronos')
            smoke = make_jar(root / 'fixture.jar', 'auramchronos_smoke')
            mods = root / 'mods'
            stage_mods(source, mods, candidate, smoke)
            jars = {jar.name: sha(jar) for jar in mods.iterdir()}
            self.assertEqual(set(jars), {*ARTIFACTS.values(), 'old-other.jar'})
            self.assertEqual(jars['Auram.jar'], sha(source / 'old-auram.jar'))
            self.assertEqual(jars['AuramChronos.jar'], sha(candidate))
            self.assertEqual(jars['chronos-lab.jar'], sha(smoke))
            minimal = root / 'minimal'
            stage_mods(source, minimal, candidate, None, include=lambda name: False)
            self.assertEqual({jar.name for jar in minimal.iterdir()}, {'Auram.jar', 'AuramChronos.jar'})
            standalone = root / 'standalone'
            stage_mods(source, standalone, candidate, smoke, include=lambda name: False, standalone=True)
            self.assertEqual({jar.name for jar in standalone.iterdir()}, {'chronos-lab.jar', 'AuramChronos.jar'})

            loaded = {mod: dict(sha256=jars[name]) for mod, name in ARTIFACTS.items()}
            command = ['-Dlab.modes=off']
            (root / 'client.args').write_text(command[0])
            game = root / 'minecraft'
            game.mkdir()
            mods.rename(game / 'mods')
            receipt = game / 'chronos-loaded.json'
            receipt.write_text(json.dumps(loaded))
            self.assertEqual(environment(game, ['off'])[0], loaded)
            (game / 'lab.json').write_text(json.dumps(dict(minimal=False, seed=104729, jars=jars, command=command)))
            self.assertEqual(environment(game, ['off'])[0], loaded)
            for mod in ARTIFACTS:
                for change in (None, {'sha256': 'wrong'}):
                    altered = loaded.copy()
                    if change is None:
                        del altered[mod]
                    else:
                        altered[mod] = change
                    receipt.write_text(json.dumps(altered))
                    with self.assertRaisesRegex(ValueError, f'loaded {mod} differs'):
                        environment(game, ['off'])

    def dedicated(self, root, command):
        loaded = dict(loaded=625, auram=dict(sha256='a'), auram_patch_smoke=dict(sha256='b'))
        (root / 'chronos-loaded.json').write_text(json.dumps(loaded))
        lab = dict(minimal=False, seed=104729, jars={'Auram.jar': 'a', 'chronos-lab.jar': 'b'}, command=command)
        (root / 'lab.json').write_text(json.dumps(lab))
        return lab

    def test_timing_trials_distinguish_terrain_and_reject_save_census(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            lab = self.dedicated(root, ['-Dlab.modes=off'])
            def fixture(generator):
                (root / 'lab.json').write_text(json.dumps(dict(lab, generator=generator)))
                return environment(root, ['off'])
            self.assertNotEqual(fixture('normal'), fixture('flat'))
            self.assertNotEqual(fixture('normal'), fixture('copy'))
            lab['jars']['chronos-lab.jar'] = 'wrong'
            with self.assertRaisesRegex(ValueError, 'loaded auram_patch_smoke'):
                fixture('copy')
            lab['jars']['chronos-lab.jar'] = 'b'
            lab['command'].append('-Dlab.saveCensus=true')
            with self.assertRaisesRegex(ValueError, 'save census'):
                fixture('normal')

    def test_save_screen_separates_full_chunks_and_later_local_sections(self):
        rows = [{'serverTick': tick} for tick in range(40, 50)]
        first = dict(ordinal=3, bits=4, bytes=2048, leadNanos=3000, ownerNanos=10000)
        second = dict(first, ordinal=7, bits=5, bytes=2736, leadNanos=50000, ownerNanos=20000)
        write = dict(full=True, tick=41, calls=24, ownerNanos=80000, elapsedNanos=90000, local=[first, second])
        census = dict(writes=[write, dict(write, local=[first]), dict(write, full=False)], dropped=0)
        self.assertEqual(save_screen(census, rows), dict(writes=3, fullWrites=2, writeCpuMs=.24, blockCalls=72,
                         localSections=3, wordsBytes=6832, localCpuMsPerTick=.004, activeCounters=1, peakCounter=41,
                         peakLocalCpuMs=.04, laterSections=1, laterCpuMsPerTick=.002, medianLaterLeadUs=50))
        self.assertIsNone(save_screen(dict(writes=[], dropped=0), rows)['peakCounter'])
        for bad in [dict(census, dropped=1), dict(census, writes=[dict(write, tick=50)]),
                    dict(census, writes=[dict(write, ownerNanos=20000)]),
                    dict(census, writes=[dict(write, local=[first, first])]),
                    dict(census, writes=[dict(write, local=[dict(second, bytes=2048)])])]:
            with self.assertRaises(ValueError):
                save_screen(bad, rows)

    def test_cold_workshop_cannot_hide_changed_pixels_or_warm_work(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            options = 'site=explorer combined=true modes=off,off,off ticks=2 warmup=0 capture=0 mapInterval=2'
            self.dedicated(root, ['-Dlab.' + option for option in options.split()])
            tick = dict(generation=False, travel=False, ownerCpu=1000, nanos=1500, intervalCpu=8000, ownerBytes=120,
                        usedHeap=150, gcMillis=0, vanillaTickNanos=1500, wallNanos=5e7, interactionNanos=50)
            work = dict(sensorCalls=0, requestedGc=False, processors=16, areas=1)
            action = dict(step=0, centerX=192, centerZ=192, manager='vanilla', pixels=b64encode(bytes(16384)).decode(),
                          ownerCpu=100, nanos=200, ownerBytes=120)
            for index, initial in enumerate([0, 1, 1]):
                shop = dict(stations=1, costs={}, events=[], initial={'OPEN': initial}, completed={'OPEN': initial + 2})
                ticks = [dict(tick, step=step, serverTick=step) for step in range(2)]
                for kind, value in [('ticks', ticks), ('work', work), ('maps', [action]), ('workshop', shop)]:
                    (root / f'{index}-off-{kind}.json').write_text(json.dumps(value))
            with self.assertRaisesRegex(ValueError, 'changed fixture or work'):
                map_score([root], False)
            result = map_score([root], False, cold_first=True)
            self.assertEqual(result['summary']['off']['actions'], 2)
            self.assertEqual(result['launches'][0]['windows'][0]['cold']['ticks'], 2)
            (root / '2-off-workshop.json').write_text(json.dumps(dict(shop, completed={'OPEN': 4})))
            with self.assertRaisesRegex(ValueError, 'changed fixture or work'):
                map_score([root], False, cold_first=True)
            (root / '2-off-workshop.json').write_text(json.dumps(shop))
            action['pixels'] = b64encode(bytes([1]) * 16384).decode()
            (root / '0-off-maps.json').write_text(json.dumps([action]))
            with self.assertRaisesRegex(ValueError, 'changed map'):
                map_score([root], False, cold_first=True)

    def test_preview_timing_separates_action_tick_and_drift_and_retains_cold_spikes(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            modes = ['off', 'apply0', 'apply1', 'apply2', 'apply4']
            order = modes[:3] + modes + ['apply0', 'apply0'] + modes[::-1]
            options = 'site=explorer ticks=2 warmup=1 capture=0 mapInterval=2 modes=' + ','.join(order)
            self.dedicated(root, ['-Dlab.' + option for option in options.split()])
            work = dict(sensorCalls=0, requestedGc=False, processors=16, areas=1, smelts=0, combats=0, journeys=0)
            raster = b64encode(bytes(16384)).decode()
            for index, mode in enumerate(order):
                action_ms = {8: 10, 9: 12}.get(index, 2 if mode == 'apply1' else 3)
                tick_ms = {8: 18, 9: 13}.get(index, 7 if mode == 'apply1' else 6)
                action = dict(step=0, centerX=192, centerZ=192, manager='vanilla', pixels=raster,
                              ownerCpu=action_ms * 1000000, nanos=4000000, ownerBytes=1024)
                ticks = [dict(step=step, serverTick=index * 3 + step, generation=False, travel=False, nearbyPlayers=0,
                              ownerCpu=(tick_ms + (1 if step == 1 else -1)) * 1000000, nanos=8000000,
                              intervalCpu=9000000, ownerBytes=2048,
                              usedHeap=5000, gcMillis=0, vanillaTickNanos=120000000 if index == 0 else 8000000,
                              wallNanos=50000000, interactionNanos=0) for step in (1, 2)]
                files = dict(work=work, ticks=ticks, maps=[action])
                if mode != 'off':
                    workers = int(mode[-1])
                    jobs = 7 if workers else 0
                    lane = dict(workers=workers, submitted=jobs, completed=jobs, held=0, queue=0, bytes=0, running=0)
                    outcomes = dict(inline=1, accepted=7) if workers else dict(inline=8)
                    stats = dict(EXPLORER=dict(calls=8, units=16384, nanos=80, outcomes=outcomes))
                    files['trace'] = dict(modes=dict(EXPLORER='APPLY'), lane=lane, dropped=0, spans=[], stats=stats)
                for kind, value in files.items():
                    (root / f'{index}-{mode}-{kind}.json').write_text(json.dumps(value))
            result = map_score([root], True)
            self.assertEqual(result['driftMs'], 2)
            self.assertEqual(result['tickDriftMs'], 5)
            self.assertEqual(result['p95DriftMs'], 0)
            self.assertEqual(result['launches'][0]['full']['apply0']['ticks'], 4)
            self.assertEqual(result['summary']['apply1']['medianSavedMs'], 1)
            self.assertEqual(result['summary']['apply1']['medianTickOwnerSavedMs'], -1)
            self.assertEqual(result['summary']['apply1']['demand'], dict(demandOwnerMs=8, demandP95Ms=8, otherOwnerMs=6))
            self.assertEqual(result['summary']['apply0']['actions'], 2)
            self.assertEqual(result['summary']['off']['full']['over100'], 0)
            output = StringIO()
            timing_csv(result, output)
            rows = list(csv.DictReader(output.getvalue().splitlines()))
            self.assertEqual([row['role'] for row in rows], ['warm'] * 3 + ['scored'] * 5 + ['drift'] * 2 + ['scored'] * 5)
            self.assertEqual(rows[0]['over100'], '2')
            self.assertEqual(rows[5]['accepted'], '7')
            last = root / '14-off-ticks.json'
            ticks[1]['nearbyPlayers'] = 1
            last.write_text(json.dumps(ticks))
            with self.assertRaisesRegex(ValueError, 'unexpected gameplay'):
                map_score([root], True)
            ticks[1]['nearbyPlayers'] = 0
            for tick in ticks:
                tick['serverTick'] += 1
            last.write_text(json.dumps(ticks))
            with self.assertRaisesRegex(ValueError, 'discontinuous'):
                map_score([root], True)

    def test_preview_costs_are_per_action_and_include_unused_kernel_cpu(self):
        first = dict(outcomes=dict(accepted=6, inline=1, late=1), selectionMs=2,
                     lane=dict(kernelCpu=1000000, unusedCpu=200000, queueNanos=3000000, copiedNanos=2000))
        second = dict(outcomes=dict(accepted=7, inline=1), selectionMs=1,
                      lane=dict(kernelCpu=800000, unusedCpu=0, queueNanos=1000000, copiedNanos=4000))
        self.assertEqual(band_costs([first, second], 2),
                         dict(outcomes=dict(accepted=13, inline=2, late=1), selectionMs=1.5, kernelCpuMs=.9,
                              unusedCpuMs=.1, queueMs=2, copiedMs=.003))
        del second['lane']['kernelCpu']
        self.assertIsNone(band_costs([first, second], 2)['kernelCpuMs'])

    def test_preview_requires_complete_changed_coast_and_balanced_controls(self):
        modes = ['off', 'apply0', 'apply1', 'apply2', 'apply4']
        order = modes[:3] + modes + ['apply0', 'apply0'] + modes[::-1]
        mirror(order)
        with self.assertRaises(ValueError):
            mirror(order[:-1])
        rows = [dict(step=index, centerX=192, centerZ=192, manager='vanilla',
                     pixels=b64encode(bytes([index]) * 16384)) for index in range(4)]
        self.assertEqual(len(pixels(rows, range(4), True)), 4)
        rows[1]['pixels'] = rows[0]['pixels']
        with self.assertRaises(ValueError):
            pixels(rows, range(4), True)
        with self.assertRaises(ValueError):
            pixels(rows[:-1], range(4), False)

    def test_preview_proof_rejects_wrong_slot_late_result_and_backlog(self):
        spans = [dict(site='EXPLORER', tick=4, mode='APPLY', lifetime=1, slot=slot, size=2048,
                      dimension='minecraft:overworld', chunkX=0, chunkZ=(slot - 1) * 4,
                      reason='inline' if slot == 1 else 'accepted', start=slot * 4, end=100 + slot,
                      prediction=None if slot == 1 else dict(worker='Chronos-1', queued=1, start=slot * 2,
                                                            end=slot * 2 + 1, submitted=4, deadline=4))
                 for slot in range(1, 9)]
        trace = dict(modes=dict(EXPLORER='APPLY'), lane=dict(workers=1, completed=7, held=0, queue=0, bytes=0, running=0),
                     dropped=0, spans=spans, stats=dict(EXPLORER=dict(calls=8, units=16384, nanos=80,
                                                                    outcomes=dict(inline=1, accepted=7))))
        args = trace, 'apply1', [dict(serverTick=5)], [dict(step=0, centerX=256, centerZ=256)], False, 100
        self.assertEqual(bands(*args)['pairs'], 0)
        self.assertEqual(bands(*args)['concurrent'], 7)
        for target, key, value in [(spans[2], 'slot', 1), (spans[1]['prediction'], 'end', 103),
                                   (trace['lane'], 'held', 1), (spans[2]['prediction'], 'deadline', 5)]:
            original = target[key]
            target[key] = value
            with self.assertRaises(ValueError):
                bands(*args)
            target[key] = original

    def test_preview_scheduler_requires_real_skips_wakes_and_the_same_machine_modes(self):
        sites = 'EXPLORER PICKUP BOTTLES CAMPFIRE SHULKER STANDBY DISPATCH SLEEP'.split()
        stats = {site: dict(calls=0) for site in sites}
        stats['EXPLORER'] = dict(calls=8, units=16384, nanos=80, outcomes=dict(inline=1, accepted=7))
        lane = dict(workers=1, submitted=7, completed=7, held=0, queue=0, bytes=0, running=0)
        sleep = dict(parked=2, skipped=3, writes=1)
        trace = dict(modes=dict.fromkeys(sites, 'APPLY'), stats=stats, dropped=0, spans=[], lane=lane, sleep=sleep)
        args = trace, 'apply1', [{}, {}, {}], [{}], False, 0
        self.assertEqual(bands(*args, combined=True, scheduler=True)['globalSleep'], sleep)
        with self.assertRaises(ValueError):
            bands(*args, combined=True)
        for target, key, value in [(sleep, 'parked', 0), (sleep, 'writes', 0), (sleep, 'skipped', 0),
                                   (sleep, 'skipped', 5), (stats['SHULKER'], 'calls', 1), (trace['modes'], 'SLEEP', 'OFF')]:
            with self.subTest(key=key), patch.dict(target, {key: value}), self.assertRaises(ValueError):
                bands(*args, combined=True, scheduler=True)

    def test_live_preview_must_take_slots_from_real_competing_forecasts(self):
        group = [dict(deadline=41, area=dict(chunkX=chunk), queued=21,
                      source=dict(site='COOKING', purpose='SHADOW')) for chunk in (1, 2)]
        trace = dict(admissions=dict(groups=[group], dropped=0),
                     forecasts=dict(batches=2, submitted=16, verified=8, declined=0),
                     lane=dict(workers=1, jobLimit=2, highWater=2, held=0, bytes=0, queue=0, running=0,
                               forecastHeld=0, forecastBytes=0, forecastYields=2, submitted=4, declined=dict(jobs=5)))
        spans = [dict(tick=40, start=30, slot=slot, reason='accepted' if slot <= 3 else 'declined') for slot in range(2, 9)]
        self.assertEqual(forecast_pressure(trace, spans, 'apply1', 42),
                         dict(batches=2, contested=7, yielded=2, accepted=2))
        for target, patch_values in [(group[0], dict(queued=31)), (group[0], dict(area=group[1]['area'])),
                                     (group[1], dict(source=dict(site='FORAGE', purpose='LIVE'))),
                                     (trace['admissions'], dict(dropped=1)), (trace['forecasts'], dict(verified=0)),
                                     (trace['lane'], dict(forecastYields=1)), (trace['lane'], dict(forecastBytes=4096)),
                                     (trace['lane'], dict(held=1)), (trace['lane'], dict(running=1))]:
            with self.subTest(change=patch_values), patch.dict(target, patch_values), self.assertRaises(ValueError):
                forecast_pressure(trace, spans, 'apply1', 42)
        with self.assertRaises(ValueError):
            forecast_pressure(trace, spans, 'shadow1', 42)
        for span in spans:
            span['reason'] = 'declined'
        trace['lane'].update(submitted=2, forecastYields=0, declined=dict(jobs=7))
        self.assertEqual(forecast_pressure(trace, spans, 'shadow1', 42)['yielded'], 0)
        self.assertEqual(forecast_pressure(trace, spans, 'apply1', 42, baseline=True)['accepted'], 0)
        with self.assertRaises(ValueError):
            forecast_pressure(trace, spans, 'apply1', 42)

    def test_route_pressure_credits_only_the_extra_slot_and_its_actual_answer(self):
        group = [dict(deadline=41, queued=21, source=dict(site='ROUTES', purpose='SHADOW'))]
        prior = [dict(deadline=40, queued=11, source=dict(site='ROUTES', purpose='SHADOW'))]
        match = dict(site='ROUTES', tick=40, start=35, end=37, mode='SHADOW', reason='matched',
                     prediction=dict(deadline=40, queued=11, end=20))
        yielded = dict(site='ROUTES', tick=41, mode='SHADOW', reason='yielded')
        trace = dict(admissions=dict(groups=[prior, group], dropped=0), terrain=dict(lazy=True), routes=dict(invalidated=0),
                     spans=[match, yielded], stats=dict(ROUTES=dict(outcomes=dict(matched=1, yielded=1))),
                     lane=dict(workers=1, jobLimit=2, highWater=2, held=0, bytes=0, queue=0, running=0, expired=0,
                               cancelled=0, forecastHeld=0, forecastBytes=0, forecastYields=1, submitted=4, completed=4,
                               declined=dict(jobs=5)))
        spans = [dict(tick=40, start=30, slot=slot, reason='accepted' if slot <= 3 else 'declined') for slot in range(2, 9)]
        self.assertEqual(route_pressure(trace, spans, 'apply1', 42),
                         dict(routes=2, contested=1, starved=0, yielded=1, accepted=1, compared=1, observedYields=1))
        with patch.dict(spans[0], reason='late'), patch.dict(trace['lane'], cancelled=1):
            self.assertEqual(route_pressure(trace, spans, 'apply1', 42)['accepted'], 1)
        for target, values in [(group[0], dict(queued=31)), (match['prediction'], dict(queued=21)), (yielded, dict(tick=42)),
                               (trace['lane'], dict(cancelled=1)), (trace['lane'], dict(completed=3)), (match['prediction'], dict(end=38)),
                               (trace['lane'], dict(forecastYields=2)), (trace['lane'], dict(held=1)),
                               (spans[1], dict(reason='late')), (trace['admissions'], dict(dropped=1))]:
            with self.subTest(change=values), patch.dict(target, values), self.assertRaises(ValueError):
                route_pressure(trace, spans, 'apply1', 42)
        with self.assertRaises(ValueError):
            route_pressure(trace, spans, 'shadow1', 42)
        with self.assertRaises(ValueError):
            route_pressure(trace, spans, 'apply1', 42, baseline=True)

    def test_preview_scheduler_rejects_inactive_rows_and_instrumented_timings(self):
        rows = 'OPEN,LOCKED,BLOCKED,FEEDING,BOTTLES,BREW,SMOKE,CAMPFIRE,RACK'
        options = dict(rows=rows, workshop='8', stagger='true', settled='false')
        work = dict(areas=2, smelts=0, combats=0, journeys=0)
        initial = dict.fromkeys(rows.split(','), 0)
        completed = dict(initial, OPEN=32, LOCKED=64, BLOCKED=32, FEEDING=448, SMOKE=32, RACK=56)
        shop = dict(stations=144, costs={}, events=[], initial=initial, completed=completed)
        ticks = [dict(nearbyPlayers=0)] * 220
        scheduled_workshop(options, shop, work, ticks, False)
        for target, key, value in [(shop, 'stations', 143), (completed, 'RACK', 0), (completed, 'SMOKE', 0),
                                   (options, 'census', 'true'), (ticks[0], 'nearbyPlayers', 1), (shop, 'events', ['event'])]:
            with self.subTest(key=key), patch.dict(target, {key: value}), self.assertRaises(ValueError):
                scheduled_workshop(options, shop, work, ticks, False)
        with self.assertRaises(ValueError):
            scheduled_workshop(options, shop, work, ticks * 2, False)
        options.update(boxMenu='true', stationary='true')
        work['stationary'] = True
        ticks = [dict(nearbyPlayers=1)] * 220
        with self.assertRaises(ValueError):
            scheduled_workshop(options, shop, work, ticks, False)
        options.update(census='true', workshopReplay='true', dispatch='true', orderReplay='true')
        shop.update(events=['event'], costs={'RACK': {}})
        scheduled_workshop(options, shop, work, ticks, True)
        for target, key, value in [(options, 'stationary', 'false'), (work, 'stationary', False),
                                   (options, 'boxMenu', 'false'), (ticks[0], 'nearbyPlayers', 0)]:
            with self.subTest(key=key), patch.dict(target, {key: value}), self.assertRaises(ValueError):
                scheduled_workshop(options, shop, work, ticks, True)

    def test_section_screen_scales_only_sampled_empty_stripes(self):
        probe = dict(stripes=200, wide=30, samples=10, misses=5, empty=150, nativeNanos=200, directNanos=300)
        costs = dict(OPEN=dict(sections=probe), BREW=dict(calls=10))
        self.assertEqual(section_screen(costs, 10), dict(OPEN=dict(narrow=170, empty=150, sampledEmpty=5,
                         scanNs=40, probeNs=60, emptyOnlyMsPerTick=-0.0003)))
        probe.update(misses=0, empty=0, nativeNanos=0, directNanos=0)
        self.assertNotIn('emptyOnlyMsPerTick', section_screen(costs, 10)['OPEN'])
        probe.update(empty=165)
        with self.assertRaisesRegex(ValueError, 'OPEN'):
            section_screen(costs, 10)

    def test_machine_savings_use_the_faster_existing_path_per_launch(self):
        self.assertEqual(owner_savings(dict(off=5, prior=3, apply0=4), 'off'),
                         dict(prior=2, apply0=1, apply0VsPrior=-1, apply0VsBest=-1))
        self.assertEqual(owner_savings(dict(off=3, prior=5, apply0=2), 'off')['apply0VsBest'], 1)
        self.assertEqual(owner_savings(dict(apply0=3, apply1=4), 'apply0'), dict(apply1=-1))

    def test_mirrored_trials_separate_control_noise_from_warmed_savings(self):
        modes = 'off off pickup bottles apply0 off off apply0 bottles pickup off'.split()
        self.assertEqual(mirrored(modes), ('off', range(1, 5), 6))
        warmed = 'off prior apply0 off apply0 prior off off prior apply0 off'.split()
        self.assertEqual(mirrored(warmed), ('off', range(3, 6), 7))
        arms = 'apply0 apply1 apply2 apply4 legacy0'.split()
        self.assertEqual(mirrored(['off', *arms, 'off', 'apply0', 'apply0', *reversed(arms)]),
                         ('apply0', range(1, 6), 8))
        for invalid in (modes[:-1], modes[:7] + modes[7:][::-1], modes[:6] + ['pickup'] + modes[7:]):
            with self.assertRaises(ValueError):
                mirrored(invalid)
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            command = ['-Dlab.ticks=2', '-Dlab.warmup=100', '-Dlab.modes=' + ','.join(modes)]
            self.dedicated(root, command)
            for index, mode in enumerate(modes):
                prefix = f'{index}-{mode}'
                cpu = {0: 900, 5: 10, 6: 11}.get(index, 4 if mode == 'off' else 3)
                tick = dict(generation=False, travel=False, nearbyPlayers=0, step=100, ownerCpu=cpu * 1e6, nanos=5e6, intervalCpu=8e6,
                            ownerBytes=120, usedHeap=150, gcMillis=0, vanillaTickNanos=6e6, wallNanos=5e7, interactionNanos=50)
                if index == 0:
                    tick.update(vanillaTickNanos=150e6, gcMillis=12, generation=True)
                if index == 5:
                    tick.update(vanillaTickNanos=100e6)
                (root / f'{prefix}-ticks.json').write_text(json.dumps([dict(tick, serverTick=1), dict(tick, step=101, serverTick=2)]))
                (root / f'{prefix}-work.json').write_text(json.dumps(dict(sensorCalls=0, requestedGc=False, processors=16, areas=2)))
                shop = dict(stations=2, costs={}, events=[], completed={'OPEN': 4})
                (root / f'{prefix}-workshop.json').write_text(json.dumps(shop))
                if mode != 'off':
                    sites = {site: 'APPLY' if mode in ('apply0', site.lower()) else 'OFF' for site in ('PICKUP', 'BOTTLES')}
                    sites['HOPPER'] = 'OFF'
                    (root / f'{prefix}-trace.json').write_text(json.dumps(dict(spans=[], dropped=0, modes=sites, lane={'workers': 0})))
            score = trials([root])
            self.assertEqual(score['saved']['pickup'], 1)
            self.assertFalse(score['consistent']['pickup'])
            self.assertEqual(score['drift'], 1)
            self.assertEqual(score['modes']['off']['ticks'], 4)
            self.assertEqual(score['modes']['off']['owner'], 4)
            self.assertEqual(score['modes']['off']['over50'], 0)
            windows = score['launches'][0]['windows']
            self.assertEqual(windows['0-off'], dict(p95=150, maximum=150, over50=2, over100=2, withGC=2, withGeneration=2))
            self.assertEqual(windows['5-off']['over50'], 2)
            self.assertEqual(windows['5-off']['over100'], 0)
            with self.assertRaisesRegex(ValueError, 'Repeated launch'):
                trials([root, root])
            (root / '3-bottles-workshop.json').write_text(json.dumps(dict(shop, completed={'OPEN': 3})))
            with self.assertRaisesRegex(ValueError, 'completed work differ'):
                trials([root])
            command.extend('-Dlab.' + option for option in ('site=workshop', 'workshop=2', 'machines=0', 'drops=0', 'villagers=0'))
            self.dedicated(root, command)
            with self.assertRaisesRegex(ValueError, 'wrong station count'):
                trials([root])
            command[command.index('-Dlab.workshop=2')] = '-Dlab.workshop=0'
            self.dedicated(root, command)
            with self.assertRaisesRegex(ValueError, 'sparse workshop control'):
                trials([root], sparse_control=True)
            for path in root.glob('*-workshop.json'):
                path.unlink()
            for path in root.glob('*-work.json'):
                path.write_text(json.dumps(dict(json.loads(path.read_text()), smelts=0, combats=0, journeys=0)))
            with self.assertRaises(FileNotFoundError):
                trials([root])
            control = trials([root], sparse_control=True)
            self.assertEqual(control['control'], 'sparse')
            self.assertNotIn('consistent', control)
            self.assertNotIn('saved', control)
            self.assertNotIn('saved', control['launches'][0])
            self.assertEqual(control['modes'], score['modes'])
            path = root / '3-bottles-work.json'
            path.write_text(json.dumps(dict(json.loads(path.read_text()), smelts=2)))
            with self.assertRaisesRegex(ValueError, 'sparse control activity'):
                trials([root], sparse_control=True)

    def test_moving_trials_pool_requests_not_window_percentiles(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            modes = 'off prior apply0 off apply0 prior off off prior apply0 off'.split()
            options = ('site=workshop interact=true areas=2 machines=2 villagers=0 drops=0 warmup=100 '
                       'ticks=420 capture=0 stagger=true settled=true workshop=8 modes=' + ','.join(modes))
            command = ['-Dlab.' + option for option in options.split()]
            self.dedicated(root, command)
            output = dict(OPEN=32, LOCKED=64, BLOCKED=32, FEEDING=1024, BREW=16, SMOKE=80,
                          EMPTY_STAND=0, BOTTLES=0, CAMPFIRE=0)
            initial = dict(dict.fromkeys(output, 0), FEEDING=208, SMOKE=16)
            shop = dict(stations=144, events=[], costs={}, initial=initial, completed=output)
            work = dict(processors=16, areas=2, stationary=False, smelts=12, combats=0, journeys=0,
                        sensorCalls=0, requestedGc=False)
            requests = []
            for index, mode in enumerate(modes):
                prefix = f'{index}-{mode}'
                ticks = [dict(step=step + 100, serverTick=index * 520 + step + 141, nearbyPlayers=1,
                              generation=False, travel=step in (0, 200, 400), ownerCpu=index * 1e6, nanos=8e6,
                              intervalCpu=8e6, ownerBytes=100, usedHeap=200, gcMillis=0,
                              vanillaTickNanos=9e6, wallNanos=5e7, interactionNanos=30) for step in range(420)]
                (root / f'{prefix}-ticks.json').write_text(json.dumps(ticks))
                (root / f'{prefix}-work.json').write_text(json.dumps(work))
                (root / f'{prefix}-workshop.json').write_text(json.dumps(shop))
                if mode != 'off':
                    sites = ['HOPPER'] if mode == 'prior' else ['PICKUP', 'BOTTLES']
                    trace = dict(spans=[], dropped=0, modes=dict.fromkeys(sites, 'APPLY'), lane=dict(workers=0))
                    (root / f'{prefix}-trace.json').write_text(json.dumps(trace))
                requests.extend(dict(phase=index, mode=mode, elapsed=step, result='opened',
                                     nanos=(index * 100 + step) * 1_000_000)
                                for step in (40, 80, 120, 160, 240, 280, 320, 360))
            (root / 'interactions.json').write_text(json.dumps(requests))
            with self.assertRaisesRegex(ValueError, 'travel'):
                trials([root])
            result = trials([root], moving_player=True)
            self.assertEqual(result['modes']['apply0']['menus'], dict(opened=16, medianMs=850, p95Ms=1260, maxMs=1260))
            self.assertEqual(result['modes']['off']['menus']['maxMs'], 1360)
            self.assertEqual(result['modes']['control']['menus']['maxMs'], 1060)
            self.assertEqual(result['modes']['control']['ticks'], 840)
            self.assertEqual(result['launches'][0]['windows']['0-off']['menus']['maxMs'], 360)
            self.assertEqual(result['launches'][0]['actionsPerWindow'],
                             dict(output, FEEDING=816, SMOKE=64, baseSmelts=12, travel=3, menus=8))
            warm = root / '1-prior-trace.json'
            original = warm.read_text()
            warm.write_text((root / '2-apply0-trace.json').read_text())
            with self.assertRaisesRegex(ValueError, '1-prior: wrong machine site'):
                trials([root], moving_player=True)
            warm.write_text(original)
            interrupted = root / '10-off-ticks.json'
            interrupted.write_text(json.dumps([dict(row, serverTick=row['serverTick'] + 1) for row in ticks]))
            with self.assertRaisesRegex(ValueError, 'discontinuous'):
                trials([root], moving_player=True)
            interrupted.write_text(json.dumps(ticks))
            blocked = root / '4-apply0-workshop.json'
            blocked.write_text(json.dumps(dict(shop, initial=dict(shop['initial'], BLOCKED=32))))
            with self.assertRaisesRegex(ValueError, 'missing moving'):
                trials([root], moving_player=True)
            blocked.write_text(json.dumps(shop))
            receipt = root / '6-off-work.json'
            for smelts, message in [(0, 'missing moving'), (5, 'completed work differ')]:
                receipt.write_text(json.dumps(dict(work, smelts=smelts)))
                with self.assertRaisesRegex(ValueError, message):
                    trials([root], moving_player=True)
            receipt.write_text(json.dumps(work))
            self.dedicated(root, [*command, '-Dlab.local=true'])
            with self.assertRaisesRegex(ValueError, 'two bases'):
                trials([root], moving_player=True)
            self.dedicated(root, command)
            (root / 'interactions.json').write_text(json.dumps(requests[1:]))
            with self.assertRaisesRegex(ValueError, 'opened menu'):
                trials([root], moving_player=True)

    def test_sensor_trials_keep_real_demand_and_reject_wrong_workers(self):
        arms = 'apply0 apply1 apply2 apply4 legacy0'.split()
        modes = ['off', *arms, 'off', 'apply0', 'apply0', *reversed(arms)]
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / 'minecraft'
            root.mkdir()
            (root / 'mods').mkdir()
            loaded = {'loaded': 712}
            for mod, jar in [('auram', 'AuramCore-memory-fixture.jar'), ('auram_patch_smoke', 'auram-memory-smoke.jar')]:
                (root / 'mods' / jar).write_bytes(mod.encode())
                loaded[mod] = dict(sha256=hashlib.sha256(mod.encode()).hexdigest())
            (root / 'chronos-loaded.json').write_text(json.dumps(loaded))
            (root.parent / 'client.args').write_text('"-Dlab.ticks=2"\n"-Dlab.warmup=0"\n"-Dlab.modes=' + ','.join(modes) + '"')
            for index, mode in enumerate(modes):
                prefix = f'{index}-{mode}'
                tick = dict(generation=False, travel=False, nearbyPlayers=1, ownerCpu=1000, nanos=1500, intervalCpu=8000,
                            ownerBytes=120, usedHeap=150, gcMillis=0, vanillaTickNanos=1500, wallNanos=5e7, interactionNanos=50)
                (root / f'{prefix}-ticks.json').write_text(json.dumps([dict(tick, step=step, serverTick=step) for step in range(2)]))
                work = dict(sensorCalls=0, requestedGc=False, processors=16, areas=1, stationary=True)
                (root / f'{prefix}-work.json').write_text(json.dumps(work))
                village = dict(walkers=1, ticks=2, assigned=1, edits=0, arrivals=index)
                (root / f'{prefix}-village.json').write_text(json.dumps([village]))
                if mode != 'off':
                    site = 'ITEMS' if mode == 'legacy0' else 'FORAGE'
                    lane = dict(workers=int(mode[-1]), completed=0, kernelCpu=0, unusedCpu=0, queueNanos=0, copiedNanos=0)
                    stats = dict(calls=index, units=index * 512, nanos=10, outcomes={'cold': index})
                    trace = dict(spans=[], dropped=0, modes={site: 'APPLY'}, lane=lane, stats={site: stats})
                    (root / f'{prefix}-trace.json').write_text(json.dumps(trace))
            result = trials([root])
            self.assertEqual(result['activity']['apply1']['calls'], 14)
            self.assertEqual(result['activity']['apply0']['arrivals'], 14)
            self.assertEqual(result['modes']['off']['ticks'], 2)
            path = root / '2-apply1-trace.json'
            trace = json.loads(path.read_text())
            trace['lane']['workers'] = 0
            path.write_text(json.dumps(trace))
            with self.assertRaisesRegex(ValueError, 'wrong sensor mode'):
                trials([root])

    def test_forage_requires_actual_use_after_the_prior_scan(self):
        use = dict(sample('Chronos-1', 1, 100, 200), site='FORAGE', size=512, input='ordered')
        use['prediction'].update(submitted=20, queued=80)
        initial = dict(use, tick=1, slot=1, reason='cold', start=1, end=50, prediction=None)
        trace = dict(modes={'FORAGE': 'APPLY'}, lane=dict(workers=1, completed=1, kernelCpu=100),
                     stats={'FORAGE': dict(calls=2, units=1024, outcomes={'cold': 1, 'accepted': 1})},
                     spans=[initial, use], dropped=0)
        self.assertEqual(forage_proof(trace, {1, 21}), dict(orders=1, pairs=0))
        for change in (dict(slot=3), dict(input='changed'), dict(lifetime=2), dict(start=199),
                       dict(prediction=dict(use['prediction'], worker='Server thread')),
                       dict(prediction=dict(use['prediction'], submitted=1))):
            with self.assertRaises(ValueError):
                forage_proof(dict(trace, spans=[initial, dict(use, **change)]), {1, 21})

    def test_one_slot_checks_capture_order_and_links_the_winning_use(self):
        use = dict(sample('Chronos-1', 1, 100, 200), site='FORAGE')
        near = dict(arrival=1, area=dict(dimension=use['dimension'], chunkX=1, chunkZ=0), deadline=21,
                    round=0, inherited=0, distance=16, queued=2)
        far = dict(near, arrival=0, area=dict(near['area'], chunkX=9), distance=144, queued=None)
        trace = dict(modes={'FORAGE': 'APPLY'}, lane=dict(jobLimit=1, highWater=1, declined={'jobs': 1}),
                     stats={'FORAGE': dict(outcomes={'accepted': 1, 'budget': 1})}, spans=[use],
                     admissions=dict(groups=[[near, far]], dropped=0))
        self.assertEqual(admission_proof(trace), dict(contested=1, reordered=1, linked=1, overtookOtherChunkAndLinked=1,
                                                      declined=1, budgetFallbacks=1))
        self.assertIsNone(last_slot(dict(trace, lane=None)))
        self.assertIs(last_slot(trace), use)
        self.assertEqual(use['admission'], dict(arrived=2, eligible=2, distance=16, first=far['area'], firstDistance=144))
        self.assertIsNone(last_slot(dict(trace, spans=[dict(use, reason='worker-matched')])))
        self.assertIsNone(last_slot(dict(trace, spans=[dict(use, tick=22)])))
        self.assertIsNone(last_slot(dict(trace, spans=[dict(use, chunkX=9)])))
        for group in ([dict(far, queued=2), dict(near, queued=None)], [near, dict(far, queued=4)],
                      [near, dict(far, distance=16)], [near, dict(far, distance=None)],
                      [near, dict(far, deadline=22)], [dict(near, queued=4), far]):
            with self.assertRaises(ValueError):
                admission_proof(dict(trace, admissions=dict(groups=[group], dropped=0)))
        for change in (dict(spans=[dict(use, chunkX=9)]), dict(admissions=dict(groups=[[near, far]], dropped=2)),
                       dict(lane=dict(trace['lane'], declined={})), dict(stats={'FORAGE': dict(outcomes={})})):
            with self.assertRaises(ValueError):
                admission_proof(trace | change)

    def test_one_slot_replays_losses_instead_of_trusting_priority_claims(self):
        use = dict(sample('Chronos-1', 9, 100, 200), site='FORAGE')
        sensor = dict(site='FORAGE', purpose='LIVE')
        near = dict(area=dict(dimension=use['dimension'], chunkX=1, chunkZ=0), distance=1, arrival=0,
                    inherited=0, round=0, source=sensor, misses=0)
        far = dict(near, area=dict(near['area'], chunkX=9), distance=10, arrival=1)
        groups = [[dict(near, deadline=tick, queued=tick), dict(far, deadline=tick, misses=tick - 18),
                   dict(far, deadline=tick, misses=tick - 18, round=1, arrival=2)] for tick in range(18, 21)]
        groups.append([dict(far, deadline=21, misses=3, queued=2), dict(near, deadline=21)])
        groups.append([dict(near, deadline=22, queued=22, misses=1)])
        groups.append([dict(near, deadline=23, queued=23), dict(far, deadline=23)])
        groups.append([dict(near, deadline=44, queued=44), dict(far, deadline=44)])
        trace = dict(modes={'FORAGE': 'APPLY'}, lane=dict(jobLimit=1, highWater=1, submitted=7, declined={'jobs': 9}),
                     stats={'FORAGE': dict(outcomes={'budget': 9})}, spans=[use],
                     admissions=dict(groups=groups, dropped=0, promoteAfter=3))
        proof = admission_proof(trace)
        self.assertEqual((6, 1, 1, 3), tuple(proof[key] for key in ('contested', 'promoted', 'promotedUses', 'maxLosses')))
        self.assertEqual(5, proof['distanceOnlyMaxLosses'])
        for index, job, changes in [(1, 1, dict(misses=2)), (1, 2, dict(round=0)), (2, 2, dict(misses=-1)),
                                    (3, 0, dict(misses=4)), (3, 0, dict(source=dict(sensor, purpose='SHADOW'))),
                                    (4, 0, dict(misses=0)), (5, 0, dict(misses=1)), (6, 1, dict(misses=1))]:
            broken = [list(group) for group in groups]
            broken[index][job] = dict(broken[index][job], **changes)
            with self.assertRaises(ValueError):
                admission_proof(dict(trace, admissions=dict(trace['admissions'], groups=broken)))
        for changes in (dict(promoteAfter=1), dict(groups=groups[:-1]), dict(groups=groups[::-1])):
            with self.assertRaises(ValueError):
                admission_proof(dict(trace, admissions=dict(trace['admissions'], **changes)))
        bad = [*groups[:3], [dict(near, deadline=21, queued=2), dict(far, deadline=21, misses=3)], *groups[4:]]
        with self.assertRaisesRegex(ValueError, 'priority'):
            admission_proof(dict(trace, admissions=dict(trace['admissions'], groups=bad)))

    def test_shared_slot_prefers_live_over_nearer_shadow_and_reconciles_both(self):
        use = dict(sample('Chronos-1', 1, 100, 200), site='FORAGE')
        live = dict(arrival=1, area=dict(dimension=use['dimension'], chunkX=1, chunkZ=0), deadline=21,
                    round=0, inherited=0, distance=16, queued=2, source=dict(site='FORAGE', purpose='LIVE'))
        probe = dict(live, source=dict(site='COOKING', purpose='SHADOW'), distance=1, arrival=0, round=1, queued=None)
        trace = dict(modes={'FORAGE': 'APPLY'}, lane=dict(jobLimit=1, highWater=1, submitted=2, declined={'jobs': 1}),
                     stats={'FORAGE': dict(outcomes={'accepted': 1, 'budget': 1})}, spans=[use],
                     forecasts=dict(batches=1, verified=4), forage=dict(prepared=1),
                     admissions=dict(groups=[[live, probe]], dropped=0))
        self.assertEqual(admission_proof(trace, shared=True)['mixedSensorUses'], 1)
        self.assertEqual(last_slot(trace)['admission']['shadow'], 'COOKING')
        for group in ([dict(probe, queued=2, round=0), dict(live, queued=None, round=1)],
                      [live, dict(probe, source=dict(site='COOKING', purpose='LIVE'))],
                      [live, dict(probe, source=live['source'])], [live, dict(probe, source=None)]):
            with self.assertRaises(ValueError):
                admission_proof(dict(trace, admissions=dict(groups=[group], dropped=0)), shared=True)
        for change in (dict(spans=[]), dict(forecasts=dict(batches=1, verified=0)), dict(forage=dict(prepared=2))):
            with self.assertRaises(ValueError):
                admission_proof(trace | change, shared=True)

    def test_shared_control_counts_only_measured_turns_and_checks_observe(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for trial in ('0-off', '1-observe'):
                (root / f'{trial}.csv').write_text('blocked,0\n100,328,true\n101,328,false\n')
                (root / f'{trial}-ticks.json').write_text('[{"step":100},{"step":101}]')
                (root / f'{trial}-work.json').write_text('{"smelts":12}')
            self.assertEqual(shared_control(root), (root / '0-off.csv', [100, 101], 12))
            (root / '1-observe-work.json').write_text('{"smelts":11}')
            with self.assertRaisesRegex(ValueError, 'incomplete cooking'):
                shared_control(root)
            for trial in ('0-off', '1-observe'):
                (root / f'{trial}.csv').write_text('blocked,0\n100,328,true\n')
            with self.assertRaisesRegex(ValueError, '0-off.csv: incomplete cooking'):
                shared_control(root)

    def test_contact_screen_separates_locked_time_from_all_contacts(self):
        cost = dict(joins=12, lockedJoins=10, lockedHits=9, lockedNanos=30000)
        self.assertEqual(contact_screen({'TRAPPED': cost, 'OPEN': {}}, 100), {
            'TRAPPED': dict(joins=12, locked=10, lockedHits=9, lockedMsPerTick=.0003, lockedNsPerJoin=3000)})
        none = dict(joins=0, lockedJoins=0, lockedHits=0, lockedNanos=0)
        self.assertIsNone(contact_screen({'TRAPPED': none}, 100)['TRAPPED']['lockedNsPerJoin'])
        for invalid in (cost | dict(joins=9), cost | dict(lockedHits=11), none | dict(lockedNanos=2)):
            with self.assertRaisesRegex(ValueError, 'inconsistent contact'):
                contact_screen({'TRAPPED': invalid}, 100)

    def test_trapped_wake_checks_drop_and_transfer_ticks(self):
        locked = '63:TRAPPED:44:Block{minecraft:hopper}[enabled=false,facing=east]:{Items:[],TransferCooldown:0}:0:drop=64'
        awake = locked.replace('false', 'true').replace('drop=64', 'drop=0').replace('Cooldown:0', 'Cooldown:8')
        awake = awake.replace('[]', '[{Count:64b,Slot:0b,id:"minecraft:carrot"}]')
        moved = awake.replace(':0:drop', ':1:drop').replace('64b', '63b')
        trapped_wake(locked, 63, 0, 64)
        trapped_wake(awake, 64, 0, 64)
        trapped_wake(awake.replace('Cooldown:8', 'Cooldown:1'), 71, 0, 64)
        trapped_wake(moved, 72, 0, 64)
        empty = locked.replace('false', 'true').replace(':0:drop=64', ':64:drop=0')
        trapped_wake(empty.replace('Cooldown:0', 'Cooldown:8'), 576, 0, 64)
        trapped_wake(empty, 584, 0, 64)
        trapped_wake(locked, 64, 2, 66)
        trapped_wake(awake, 66, 2, 66)
        for event, tick in ((awake, 63), (locked, 64), (moved, 71), (awake, 72), (locked, 73), (awake + '1', 64),
                            (awake.replace('Cooldown:8', 'Cooldown:7'), 64), (moved.replace('63b', '64b'), 72)):
            with self.assertRaisesRegex(ValueError, 'Wrong locked drop'):
                trapped_wake(event, tick, 0, 64)

    def test_trapped_schedule_requires_single_occupied_pickup_at_unlock(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / 'minecraft'
            (root.parent / 'client.args').write_text('"-Dlab.stagger=true"\n"-Dlab.modes=off,apply0"')
            options = lab_options(root, ['off', 'apply0'])
            stations = [('OPEN', '1'), ('TRAPPED', '2')]
            samples = [dict(serverTick=100 + tick) for tick in range(74)]
            hit = dict(site='PICKUP', dimension='minecraft:overworld', position=2, tick=165, reason='reused-occupied')
            capture = dict(modes={'PICKUP': 'APPLY'}, spans=[hit, dict(hit, tick=173, reason='reused-empty')])
            self.assertEqual(trapped_schedule(options, stations, samples, capture), {'2': 65})
            for invalid in ([], [hit, hit], [dict(hit, tick=164), hit], [dict(hit, reason='reused-empty')]):
                with self.assertRaisesRegex(ValueError, 'one pickup'):
                    trapped_schedule(options, stations, samples, dict(capture, spans=invalid))
            with self.assertRaisesRegex(ValueError, 'first transfer'):
                trapped_schedule(options, stations, samples[:-1], None)
            with self.assertRaisesRegex(ValueError, 'windows do not match'):
                lab_options(root, ['off'])

    def test_settled_rates_exclude_warmup(self):
        final = {'FEEDING': 64, 'SMOKE': 5}
        self.assertIsNone(measured_work(dict(completed=final)))
        self.assertEqual(measured_work(dict(completed=final, initial={'FEEDING': 13, 'SMOKE': 0})),
                         {'FEEDING': 51, 'SMOKE': 5})
        for invalid in ({}, {'FEEDING': 65, 'SMOKE': 0}):
            with self.assertRaises(ValueError):
                measured_work(dict(completed=final, initial=invalid))

    def test_clock_tickets_need_real_updates_and_same_tick_wakes(self):
        samples = [dict(serverTick=step + 140) for step in range(120)]
        rows, spans = [], []
        for step, sample_tick in enumerate(samples):
            time = 801 + step
            due = time % 20 == 0
            for position in (44, 47):
                visit = due or step == 0 or position == 44 and step in (31, 67, 104)
                power = 15 if position == 44 and 39 <= step < 67 else 0
                rows.append(dict(step=step, time=time, tick=sample_tick['serverTick'], position=position,
                                 visits=int(visit), updates=int(due), power=power, signal=power,
                                 inverted=position == 44 and 31 <= step < 67))
                if visit:
                    spans.append(dict(tick=sample_tick['serverTick'], position=position, mode='APPLY',
                                      dimension='minecraft:overworld', site='DETECTOR' if due else 'SLEEP',
                                      lifetime=55 if position == 44 and step >= 67 else position,
                                      reason='wake' if due else 'parked', input=str(time) if due else 'cadence',
                                      output=None if due else 'GAME_TIME_AT_CALL'))
        capture = dict(modes=dict.fromkeys(('SLEEP', 'DETECTOR', 'DISPATCH'), 'APPLY'), dropped=0,
                       spans=spans, sleep=dict(clockParks=5, skipped=223))
        states, counts = cadence_window(rows, samples, 2, 'APPLY', capture)
        self.assertEqual(counts, dict(visits=17, omitted=223, updates=12, parks=5))
        native = [dict(row, visits=1) for row in rows]
        self.assertEqual(cadence_window(native, samples, 2, 'OFF', None)[0], states)
        for step, change in [(19, dict(updates=0)), (19, dict(visits=0)), (31, dict(inverted=False)),
                             (67, dict(visits=0)), (104, dict(visits=0)), (50, dict(signal=0)),
                             (10, dict(time=850)), (40, dict(position=47))]:
            invalid = rows.copy()
            invalid[2 * step] = invalid[2 * step] | change
            with self.subTest(step=step, change=change), self.assertRaises(ValueError):
                cadence_window(invalid, samples, 2, 'APPLY', capture)
        for change in (dict(dropped=1), dict(spans=spans[1:]), dict(spans=spans + spans[:1]),
                       dict(spans=[dict(span, lifetime=span['position']) for span in spans]),
                       dict(sleep=dict(clockParks=4, skipped=223))):
            with self.assertRaises(ValueError):
                cadence_window(rows, samples, 2, 'APPLY', capture | change)

    def test_workshop_requires_every_due_observation_and_ticker(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp)
            replay = dict(stations=1, completed={'BLOCKED': 1}, costs={'BLOCKED': {'calls': 2}},
                          events=['0:BLOCKED:44:full', '1:BLOCKED:44:moved'])
            for name in ('0-off', '1-apply'):
                (directory / f'{name}-ticks.json').write_text('[{},{}]')
                (directory / f'{name}-workshop.json').write_text(json.dumps(replay))
            self.assertEqual(verify_workshop(directory)['observations'], 2)
            with self.assertRaisesRegex(ValueError, 'missing mixed machine proof'):
                verify_workshop(directory, require_proof=True)
            for bad in (dict(events=[]), dict(events=['0:BLOCKED:44:moved', replay['events'][1]]),
                        dict(costs={'BLOCKED': {'calls': 1}}), dict(completed={'BLOCKED': 0})):
                (directory / '1-apply-workshop.json').write_text(json.dumps(replay | bad))
                with self.assertRaises(ValueError):
                    verify_workshop(directory)

    def test_barrel_replay_does_not_accept_an_unused_shortcut(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp)
            command = ['-Dlab.modes=off,slots', '-Dlab.barrelScan=true']
            (directory / 'lab.json').write_text(json.dumps(dict(command=command)))
            events = []
            count, cooldown = 64, 0
            for step in range(120):
                if step in (24, 64):
                    count -= 1
                    cooldown = 8
                events.append(f'{step}:BLOCKED:44:hopper:{{Items:[{{Count:{count}b,Slot:0b,id:"minecraft:carrot"}}],'
                              f'TransferCooldown:{cooldown}}}:64')
                cooldown = max(0, cooldown - 1)
            replay = dict(stations=1, initial={'BLOCKED': 0}, completed={'BLOCKED': 2}, costs={}, events=events)
            for name, direct in [('0-off', 0), ('1-slots', 104)]:
                (directory / f'{name}-ticks.json').write_text(json.dumps([{}] * len(events)))
                replay['barrels'] = dict(calls=104, full=104, direct=direct)
                (directory / f'{name}-workshop.json').write_text(json.dumps(replay))
            self.assertEqual(verify_workshop(directory)['barrels']['1-slots-ticks.json']['direct'], 104)
            replay['barrels']['direct'] = 0
            (directory / '1-slots-workshop.json').write_text(json.dumps(replay))
            with self.assertRaisesRegex(ValueError, 'direct barrel checks'):
                verify_workshop(directory)
            for step, before, after in ((24, '63b', '64b'), (65, 'Cooldown:7', 'Cooldown:0'), (68, ':64', ':63')):
                delayed = events.copy()
                delayed[step] = delayed[step].replace(before, after)
                for name, direct in [('0-off', 0), ('1-slots', 104)]:
                    replay['barrels']['direct'] = direct
                    (directory / f'{name}-workshop.json').write_text(json.dumps(dict(replay, events=delayed)))
                with self.assertRaisesRegex(ValueError, f'barrel refill or cooldown at station 0, tick {step}'):
                    verify_workshop(directory)

    def test_idle_guards_require_independent_native_counts_and_each_slot(self):
        stations, ticks = {'42': 'CAMPFIRE'}, {17: 0, 18: 1}
        quiet = dict(site='CAMPFIRE', dimension='minecraft:overworld', position=42, slot=1, tick=17,
                     input='cook', output='QUIET', mode='APPLY', reason='body-avoided')
        wake = dict(quiet, slot=2, tick=18, reason='native', output='INPUT')
        trace = dict(modes=dict(CAMPFIRE='APPLY', STANDBY='APPLY'), dropped=0, spans=[quiet, wake])
        costs = dict(CAMPFIRE=dict(calls=2, bodies=1))
        calls, counts = decisions(trace, 'APPLY', stations, ticks, costs)
        self.assertEqual(calls['42', 1], ('cook', 'INPUT'))
        self.assertEqual(counts['CAMPFIRE'], {'native': 1, 'body-avoided': 1})
        for bad in ([quiet], [quiet, quiet], [quiet, dict(wake, slot=1)], [quiet, dict(wake, reason='body-avoided')],
                    [dict(quiet, dimension='minecraft:the_nether'), wake], [dict(quiet, reason='would-avoid'), wake]):
            with self.assertRaises(ValueError):
                decisions(dict(trace, spans=bad), 'APPLY', stations, ticks, costs)
        for bodies in (0, 2):
            with self.assertRaisesRegex(ValueError, 'native method entries'):
                decisions(trace, 'APPLY', stations, ticks, dict(CAMPFIRE=dict(calls=2, bodies=bodies)))
        shadow = dict(trace, modes=dict(CAMPFIRE='SHADOW', STANDBY='SHADOW'),
                      spans=[dict(quiet, mode='SHADOW', reason='would-avoid'), dict(wake, mode='SHADOW')])
        native = dict(CAMPFIRE=dict(calls=2, bodies=2))
        self.assertEqual(decisions(shadow, 'SHADOW', stations, ticks, native)[0], calls)

    def test_dispatch_reconciles_wrapper_visits_bound_calls_and_live_slots(self):
        stations, ticks = {'42': 'CAMPFIRE'}, {17: 0, 18: 1}
        quiet = dict(site='CAMPFIRE', dimension='minecraft:overworld', position=42, slot=1, tick=17,
                     input='cook', output='QUIET', mode='APPLY', reason='body-avoided')
        skip = dict(quiet, site='DISPATCH', tick=18, reason='dispatch-skipped')
        trace = dict(modes=dict(CAMPFIRE='APPLY', STANDBY='APPLY', DISPATCH='APPLY'), dropped=0, spans=[quiet, skip])
        cost = dict(visits=2, bound=1, calls=1, bodies=0)
        calls, counts = decisions(trace, 'APPLY', stations, ticks, dict(CAMPFIRE=cost), True)
        self.assertEqual(calls['42', 1], ('cook', 'QUIET'))
        self.assertEqual(counts['CAMPFIRE'], {'body-avoided': 1, 'dispatch-skipped': 1})
        for bad in (dict(cost, bound=2), dict(cost, visits=1), dict(cost, calls=2), dict(cost, bodies=1)):
            with self.assertRaises(ValueError):
                decisions(trace, 'APPLY', stations, ticks, dict(CAMPFIRE=bad), True)
        for bad in ([quiet], [quiet, skip, skip], [quiet, dict(skip, input='cooldown')],
                    [quiet, dict(skip, output='INPUT')], [quiet, dict(skip, slot=2)],
                    [quiet, skip, dict(quiet, tick=18, slot=2)]):
            with self.assertRaises(ValueError):
                decisions(dict(trace, spans=bad), 'APPLY', stations, ticks, dict(CAMPFIRE=cost), True)

    def test_sleep_requires_matching_park_outer_probe_and_unbroken_quiet_interval(self):
        stations, ticks = {'42': 'CAMPFIRE'}, {17: 0, 18: 1, 19: 2, 20: 3}
        quiet = dict(site='CAMPFIRE', dimension='minecraft:overworld', position=42, slot=1, tick=17,
                     input='cook', output='QUIET', mode='APPLY', reason='body-avoided')
        park = dict(quiet, site='SLEEP', tick=18, reason='parked')
        skip = dict(park, site='DISPATCH', reason='dispatch-skipped')
        trace = dict(modes=dict.fromkeys(('CAMPFIRE', 'STANDBY', 'DISPATCH', 'SLEEP'), 'APPLY'), dropped=0,
                     spans=[quiet, park, skip], sleep=dict(parked=1, skipped=2))
        cost = dict(visits=2, bound=1, calls=1, bodies=0, outer={'42': [17, 18]})

        def score(window=trace, counts=cost):
            return decisions(window, 'APPLY', stations, ticks, dict(CAMPFIRE=counts), True, True)

        calls, counts = score()
        self.assertEqual(calls['42', 3], ('cook', 'QUIET'))
        self.assertEqual(counts['CAMPFIRE'], {'body-avoided': 1, 'dispatch-skipped': 1, 'visits-removed': 2})
        for outer in ({}, {'43': [17, 18]}, {'42': [18, 17]}, {'42': [17, 17]}, {'42': [17, 19]}, {'42': [17, 18, 19]}):
            with self.assertRaises(ValueError):
                score(counts=dict(cost, outer=outer))
        for bad in (dict(trace, spans=[quiet, skip], sleep=dict(parked=0, skipped=2)),
                    dict(trace, sleep=dict(parked=1, skipped=1)), dict(trace, sleep=dict(parked=0, skipped=2)),
                    dict(trace, spans=[quiet, dict(park, output='INPUT'), skip]),
                    dict(trace, spans=[quiet, park, skip, dict(quiet, tick=19, slot=2)])):
            with self.assertRaises(ValueError):
                score(bad)

    def test_marker_writes_must_wake_a_real_sleeper_at_its_original_turn(self):
        parks = [dict(site='SLEEP', lifetime=1, tick=100 + step, reason='parked') for step in (1, 6, 13, 17)]
        native = [dict(site='CAMPFIRE', lifetime=1 if step < 20 else 2, tick=100 + step, reason='native',
                       output='COOLING' if step == 14 else 'INPUT') for step in (4, 10, 14, 21, 22)]
        spans = sorted(parks + native, key=lambda span: span['tick'])
        order_wakes(spans, 100)
        for bad in (spans[1:], spans[:-1], [dict(span, lifetime=1) for span in spans],
                    [dict(span, tick=109) if span['tick'] == 110 else span for span in spans],
                    [*spans[:1], dict(parks[0], tick=102, site='DISPATCH'), *spans[1:]]):
            with self.assertRaises(ValueError):
                order_wakes(bad, 100)

    def test_box_animation_and_hopper_keep_independent_clocks(self):
        opening = 'Count:4b,Slot:0b,id:"minecraft:carrot":60:lid=OPENING,0.0,0.1'
        self.assertEqual(check_event(opening, 24, True), 'MOVING')
        endpoint = 'Count:5b,Slot:0b,id:"minecraft:carrot":59:lid=OPENED,1.0,1.0'
        self.assertEqual(check_event(endpoint, 34, True), 'SETTLING')
        self.assertEqual(check_event(endpoint, 35, True), 'QUIET')
        for bad in (opening.replace('60:', '61:'), opening.replace('4b', '3b'), opening.replace('0.1', '0.0')):
            with self.assertRaises(ValueError):
                check_event(bad, 24, True)
        with self.assertRaises(ValueError):
            check_event(endpoint.replace('1.0,1.0', '0.9,1.0'), 34, True)

    def test_box_omission_must_follow_a_park_and_end_before_movement(self):
        events = []
        for step in range(25):
            count = 1 + step // 8
            lid = 'CLOSED,0.0,0.0' if step < 24 else 'OPENING,0.0,0.1'
            events.append(f'{step}:RACK:77:Count:{count}b,Slot:0b,id:"minecraft:carrot":{64 - count}:lid={lid}')
        cost = dict(outer={'77': [100, 124]}, calls=1, bodies=1)
        shop = dict(stations=1, costs={'RACK': cost}, events=events)
        timeline = {100 + step: step for step in range(25)}
        park = dict(position=77, dimension='minecraft:overworld', tick=100, input='lid', site='SLEEP', output='QUIET', reason='parked')
        skip = dict(park, site='DISPATCH', reason='dispatch-skipped')
        wake = dict(park, site='SHULKER', tick=124, output='MOVING', reason='native')
        report = check_turns(shop, timeline, 'apply0', [park, skip, wake])
        self.assertEqual(report['skipped'], 23)
        self.assertEqual(report['quietRevisits'], 0)
        cost['outer']['77'].insert(1, 121)
        repeated = [park, skip, dict(park, tick=121), dict(skip, tick=121), wake]
        self.assertEqual(check_turns(shop, timeline, 'apply0', repeated)['quietRevisits'], 1)
        cost['outer']['77'].remove(121)
        for spans in ([skip, wake], [park, skip], [park, skip, wake, wake]):
            with self.assertRaises(ValueError):
                check_turns(shop, timeline, 'apply0', spans)
        cost['outer']['77'].pop()
        with self.assertRaises(ValueError):
            check_turns(shop, timeline, 'apply0', [park, skip])

    def test_player_menu_wakes_a_sleeping_lid_without_delaying_the_feeder(self):
        box = (335 << 38) + (8 << 12) + 98
        ticks = [dict(serverTick=step + 100) for step in range(220)]
        rows, spans = [], []
        progress = stored = queued = taken = 0
        for step, tick in enumerate(ticks):
            queued += {5: 3, 91: 5}.get(step, 0)
            if queued and (step - (5 if step < 91 else 91)) % 8 == 0:
                queued -= 1
                stored += 1
            if step in (62, 162):
                taken += stored
                stored = 0
            menu = 41 <= step < 62 or 141 <= step < 162
            previous = progress
            progress = min(progress + 1, 10) if menu else max(progress - 1, 0)
            lid = 'OPENING' if menu else 'CLOSING'
            if previous == progress or progress in (0, 10):
                lid = 'OPENED' if menu else 'CLOSED'
            base = dict(position=box, dimension='minecraft:overworld', tick=tick['serverTick'], mode='APPLY', input='lid')
            parked = step in (0, 52, 73, 152, 173)
            settling = step in (51, 72, 151, 172)
            if parked:
                spans.extend([dict(base, site='SLEEP', output='QUIET', reason='parked'),
                              dict(base, site='DISPATCH', output='QUIET', reason='dispatch-skipped')])
            if previous != progress or settling:
                spans.append(dict(base, site='SHULKER', output='SETTLING' if settling else 'MOVING', reason='native'))
            rows.append(dict(step=step, tick=tick['serverTick'], box=box, hopper=336 << 38 | 8 << 12 | 98,
                             visits=int(parked or previous != progress or settling), menu=menu, stored=stored,
                             queued=queued, taken=taken, lid=lid, previous=previous / 10, progress=progress / 10))
        self.assertEqual(menu_window(rows, ticks, True, spans),
                         dict(opens=[41, 141], closes=[62, 162], taken=8, skippedOpen=18, skippedClosed=153))
        parks = [span for span in spans if span['site'] == 'SLEEP']
        activity = [(span, dict(skipped=count, end='PARKED' if span is parks[-1] else 'INPUT'))
                    for span, count in zip(parks, [40, 9, 67, 9, 46])]
        self.assertEqual(len(menu_window(rows, ticks, True, spans, activity)['intervals']), 5)
        activity[0][1]['skipped'] -= 1
        activity[1][1]['skipped'] += 1
        with self.assertRaisesRegex(ValueError, 'observed box intervals'):
            menu_window(rows, ticks, True, spans, activity)
        native = [dict(row, visits=1) for row in rows]
        self.assertEqual(menu_window(native, ticks, False, [])['skippedClosed'], 0)
        for step, change in [(5, dict(queued=3)), (13, dict(stored=1)), (41, dict(visits=0)), (42, dict(progress=.1)),
                             (51, dict(visits=0)), (62, dict(taken=6)), (91, dict(hopper=box)), (141, dict(menu=False)),
                             (162, dict(tick=261)), (195, dict(visits=1))]:
            with self.subTest(step=step), patch.dict(rows[step], change), self.assertRaises(ValueError):
                menu_window(rows, ticks, True, spans)
        for bad in (spans[1:], spans[:-1], [*spans, spans[0]]):
            with self.assertRaises(ValueError):
                menu_window(rows, ticks, True, bad)

    def test_idle_excerpt_keeps_bound_skips_separate_from_body_avoids(self):
        guard = dict(site='CAMPFIRE', tick=12, start=11, end=12, input='cook', output='QUIET', reason='body-avoided')
        skip = dict(guard, site='DISPATCH', tick=13, reason='dispatch-skipped')
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / 'fire-trace.json'
            path.write_text(json.dumps(dict(dropped=0, spans=[guard, skip, dict(skip, tick=14)])))
            report = load(path, True)
            sleep = dict(parked=1, skipped=31, lifecycle=0, writes=1, resets=0)
            path.write_text(json.dumps(dict(dropped=0, sleep=sleep, spans=[guard, dict(skip, site='SLEEP', reason='parked'), skip])))
            sleeping = load(path, True)
        self.assertTrue(sleeping['idleOnly'])
        self.assertIsNone(sleeping['activity'])
        self.assertEqual(sleeping['sleep'], sleep)
        self.assertEqual(sleeping['counts']['parked'], 1)
        self.assertIsNone(report['sleep'])
        self.assertTrue(report['idleOnly'])
        self.assertEqual([span['tick'] for span in report['spans']], [12, 13])
        self.assertEqual(report['counts'], {'body-avoided': 1, 'dispatch-skipped': 2})

    def test_sleep_detail_counts_skipped_visits_before_excerpt_and_preserves_block_identity(self):
        position = (-20000001 << 38) | ((-65 & 0x3ffffff) << 12) | (-31 & 4095)
        park = dict(site='SLEEP', tick=12, start=11, end=12, input='lid', output='QUIET', reason='parked',
                    mode='APPLY', dimension='overworld', chunkX=-1250001, chunkZ=-5, position=position, lifetime=1, slot=1)
        spans = [park, dict(park, site='DISPATCH', reason='dispatch-skipped'), dict(park, tick=15, lifetime=2),
                 dict(park, tick=20, dimension='nether'), dict(park, tick=25, input='cadence')]
        entry = dict(span=0, skipped=1, clockVisits=0, end='INPUT')
        entries = [entry, dict(entry, span=2, skipped=3), dict(entry, span=3, end='RESET'),
                   dict(entry, span=4, clockVisits=1, end='PARKED')]
        totals = dict(skipped=6, parked=4, lifecycle=0, writes=2, resets=1)
        trace = dict(sleep=totals, spans=spans, sleepActivity=entries, dropped=0)
        with tempfile.TemporaryDirectory() as temp:
            source = Path(temp) / 'sleep-trace.json'
            source.write_text(json.dumps(trace))
            report = load(source, True)
            self.assertEqual(report['activity'], load(source, False)['activity'])
            self.assertNotIn(15, [span['tick'] for span in report['spans']])
            self.assertEqual(report['spans'][0]['park']['block'], [-20000001, -31, -65])
            groups = report['activity']['groups']
            self.assertEqual([group['skipped'] for group in groups], [4, 1, 1])
            self.assertEqual(groups[0]['ends'], {'INPUT': 2})
            self.assertEqual(groups[2]['clockVisits'], 1)
            source.write_text(json.dumps(dict(trace, dropped=3, sleep=dict(totals, skipped=10, parked=5))))
            partial = load(source, True)['activity']
            self.assertEqual((partial['recorded'], partial['attributed']), (4, 6))
        for change in (dict(span=-1), dict(span=1), dict(span=2), dict(end='LIFECYCLE'), dict(end='bad'),
                       dict(skipped=-1), dict(skipped=2), dict(clockVisits=1)):
            with self.subTest(change=change), patch.dict(entry, change), self.assertRaises(ValueError):
                sleep_activity(trace)
        with self.assertRaises(ValueError):
            sleep_activity(dict(trace, sleepActivity=entries[:-1]))

    def test_sleep_detail_cannot_borrow_skips_from_another_station(self):
        base = dict(site='SLEEP', reason='parked', mode='APPLY', input='cook', dimension='minecraft:overworld')
        entries = [dict(span=index, skipped=count, clockVisits=0, end='PARKED') for index, count in enumerate([2, 1, 3])]
        trace = dict(sleep=dict(parked=3, writes=0, lifecycle=0, resets=0, skipped=6), modes=dict(SLEEP='APPLY'),
                     sleepActivity=entries, spans=[dict(base, position=pos) for pos in (11, 12, 13)], dropped=0)
        costs = dict(CAMPFIRE=dict(visits=3, outer={'11': [10], '12': [10, 11]}))
        args = costs, {'11': 'CAMPFIRE', '12': 'CAMPFIRE'}, {10: 0, 11: 1, 12: 2}, trace
        self.assertEqual(outer_visits(*args), {('11', 1), ('11', 2), ('12', 2)})
        entries[0]['skipped'], entries[1]['skipped'] = 1, 2
        with self.assertRaisesRegex(ValueError, 'per-station visits'):
            outer_visits(*args)

    def test_campfire_predictions_need_exact_wakes_even_after_a_write_is_undone(self):
        stations = dict.fromkeys('1234', 'CAMPFIRE')
        cold = ['CHECK'] * 420
        fed = ['CHECK'] + ['SLEEP'] * 23 + ['WRITE'] + ['CHECK'] * 395
        restored = ['CHECK'] + ['SLEEP'] * 63 + ['WRITE'] + (['SLEEP'] * 99 + ['DUE']) * 3 + ['SLEEP'] * 55
        predictions = dict(zip(stations, [fed, cold, restored, cold]))
        calls = {(pos, step): ('cook', 'QUIET') for pos in stations for step in range(420)}
        calls['1', 24] = ('cook', 'INPUT')
        calls['1', 64] = ('cooldown', 'COOLING')
        self.assertEqual(sleep_proof(stations, predictions, 420, calls),
                         dict(CHECK=1237, SLEEP=438, WRITE=2, DUE=3))
        for position, step in [('1', 24), ('2', 0), ('3', 64), ('3', 164)]:
            changed = predictions[position].copy()
            changed[step] = 'SLEEP'
            with self.assertRaisesRegex(ValueError, 'Wrong sleep'):
                sleep_proof(stations, predictions | {position: changed}, 420, calls)
        with self.assertRaisesRegex(ValueError, 'Missing campfire'):
            sleep_proof(stations, {}, 420)
        calls['3', 65] = ('cook', 'INPUT')
        with self.assertRaisesRegex(ValueError, 'False campfire sleep'):
            sleep_proof(stations, predictions, 420, calls)

    def test_machine_proof_requires_actual_calls_in_the_right_world_and_slot(self):
        stand = dict(site='BOTTLES', dimension='minecraft:overworld', mode='APPLY', position=1, reason='reused')
        hopper = dict(stand, site='PICKUP', position=2, reason='reused-empty')
        ticks = set(range(66))
        stations = {'1': 'BOTTLES', '2': 'OPEN'}
        spans = [dict(stand, tick=tick, reason='changed' if tick == 24 else 'reused') for tick in sorted(ticks)]
        spans.extend([dict(hopper, tick=0), dict(hopper, tick=24, reason='reused-occupied')])
        trace = dict(modes=dict(BOTTLES='APPLY', PICKUP='APPLY'), dropped=0, spans=spans,
                     stats=dict(BOTTLES=dict(calls=66), PICKUP=dict(calls=2)))
        self.assertEqual(machine_proof(trace, stations, ticks)['BOTTLES']['reused'], 65)
        for change in (dict(tick=1), dict(reason='native'), dict(mode='SHADOW'), dict(position=4),
                       dict(dimension='minecraft:the_nether'), dict(reason='mismatch')):
            with self.assertRaises(ValueError):
                machine_proof(dict(trace, spans=[spans[0] | change, *spans[1:]]), stations, ticks)
        for bad in (dict(dropped=1), dict(spans=spans[:-1]), dict(spans=spans[:-1] + [spans[-2]])):
            with self.assertRaises(ValueError):
                machine_proof(trace | bad, stations, ticks)

    def test_mixed_sleep_requires_skips_and_wakes_in_both_families(self):
        modes = dict.fromkeys(('PICKUP', 'SLEEP', 'DISPATCH', 'CAMPFIRE', 'SHULKER', 'STANDBY'), 'APPLY')
        counts = dict(CAMPFIRE=1, RACK=1)
        asleep = dict(bodies=2, calls=2, visits=3)
        costs = dict.fromkeys(counts, asleep)
        omitted = dict.fromkeys(counts, 17)
        report = mixed_sleep(dict(modes=modes), costs, omitted, 20, counts)
        self.assertEqual(report['CAMPFIRE'], dict(due=20, omitted=17, native=2))
        for row in counts:
            for change in (dict(bodies=0), dict(visits=20)):
                with self.assertRaisesRegex(ValueError, 'sleeping and active'):
                    mixed_sleep(dict(modes=modes), costs | {row: asleep | change}, omitted, 20, counts)
        with self.assertRaisesRegex(ValueError, 'modes disagree'):
            mixed_sleep(dict(modes=dict(modes, SHULKER='OFF')), costs, omitted, 20, counts)

    def test_unchanged_bottles_require_a_read_or_a_verified_standby_skip_not_both(self):
        skip = dict(site='DISPATCH', dimension='minecraft:overworld', mode='APPLY', position=1, tick=1,
                    input='standby', output='QUIET', reason='dispatch-skipped')
        read = dict(skip, site='BOTTLES', reason='reused')
        modes = dict(BOTTLES='APPLY', STANDBY='APPLY', DISPATCH='APPLY')
        trace = dict(modes=modes, dropped=0, spans=[skip], stats=dict(BOTTLES=dict(calls=0)))
        stations = {'1': 'BOTTLES'}
        self.assertEqual(machine_proof(trace, stations, {1})['BOTTLES'], {'standby-omitted': 1})
        for invalid in (dict(spans=[]), dict(spans=[skip, read], stats=dict(BOTTLES=dict(calls=1))),
                        dict(modes=dict(modes, DISPATCH='SHADOW')), dict(spans=[dict(skip, input='lid')]),
                        dict(spans=[dict(skip, output='BREWING')]), dict(spans=[dict(skip, tick=2)])):
            with self.assertRaises(ValueError):
                machine_proof(trace | invalid, stations, {1})

    def test_poi_rejects_wrong_mode_stale_missing_and_false_worker(self):
        call = dict(site='POI', dimension='minecraft:overworld', input='acquire', mode='APPLY', reason='applied',
                    size=1, start=1, end=3, output='closest-five', lifetime=1, slot=1)
        counters = dict(queries=7, columns=567, hits=7, results=8, unsafe=False, invalidations=1, nanos=14)
        spans = [dict(call, slot=slot) for slot in range(1, 8)]
        trace = dict(modes=dict(POI='APPLY'), poi=counters, spans=spans, dropped=0)
        self.assertEqual(('APPLY', counters), poi_proof(trace, replay=True))
        for invalid in [dict(trace, dropped=1), dict(trace, spans=[call] * 6), dict(trace, poi=dict(counters, unsafe=True)),
                        dict(trace, poi=dict(counters, invalidations=0)), dict(trace, modes=dict(POI='SHADOW')),
                        dict(trace, poi=dict(counters, results=36)), dict(trace, poi=dict(counters, columns=566)),
                        dict(trace, spans=[call] * 7), dict(trace, spans=[dict(call, output='wrong')] + spans[1:]),
                        dict(trace, spans=[dict(call, prediction=dict(worker=1))] + spans[1:])]:
            with self.assertRaises(ValueError):
                poi_proof(invalid, replay=True)

    def test_whole_tick_pairs_exclude_cold_and_reject_unbalanced_launches(self):
        order = ['off'] * 2 + ['off', 'ground', 'indexed', 'indexed', 'ground', 'off'] * 2
        rows = [{'Run': 'A', 'Window': f'{index}-{mode}', 'Ticks': '300', 'Nearby ticks': '300',
                 'Clock': 'vanillaTickNanos', 'Processors': '16', 'Areas': '2', 'Village walkers': '40',
                 'Village ticks': '11960', 'Village assigned': '240', 'Village edits': '10', 'Closure count': '3',
                 'Village removed': '0', 'Scheduled ticks': '0', 'Walker calls': '200', 'Village arrivals': '14',
                 'POI unsafe': 'False', 'POI queries': '1', 'POI hits': '80', 'POI columns': '81',
                 'Owner CPU': str(99 if index < 2 else 5 + (mode != 'indexed') + (index >= 8)), 'Interval owner ms': '8'}
                for index, mode in enumerate(order)]
        block, = paired_owner(reversed(rows), 'off', 'indexed')
        self.assertEqual(1, block['ownerSaved'])
        self.assertEqual(1, block['modes']['off']['drift'])
        self.assertEqual(56, block['modes']['indexed']['arrivals'])
        report = paired_data(rows, 'off', 'indexed', whole_tick=True)
        self.assertEqual((True, 1, 1, [block]), (report['wholeTick'], report['saved'], report['drift'], report['blocks']))
        long_run = [dict(row, **{'Window': f"{index}-{row['Window'].split('-')[1]}", 'Ticks': '400', 'Nearby ticks': '400',
                                 'Village ticks': '15960', 'Village assigned': '320', 'Village edits': '14', 'Closure count': '4',
                                 'Walker POI queries': '70', 'Walker POI results': '12', 'Stationary observer': 'True'})
                    for index, row in enumerate(rows[:8] + rows[2:])]
        primed, = paired_owner(long_run, 'ground', 'indexed')
        self.assertEqual((8, 280, 48), (primed['excluded'], primed['modes']['ground']['queries'], primed['modes']['indexed']['results']))
        with self.assertRaisesRegex(ValueError, 'tracked demand'):
            list(paired_owner(long_run[:-1] + [dict(long_run[-1], **{'Walker POI results': '0'})], 'off', 'indexed'))
        with self.assertRaisesRegex(ValueError, 'stationary observer'):
            list(paired_owner([dict(long_run[0], **{'Stationary observer': 'False'})] + long_run[1:], 'off', 'indexed'))
        with self.assertRaisesRegex(ValueError, 'interrupted shuttle'):
            list(paired_owner([dict(row, **{'Village ticks': '11959'}) for row in rows], 'off', 'indexed'))
        altered = [rows[:4] + [dict(rows[4], **{key: value})] + rows[5:] for key, value in
                   [('POI unsafe', 'True'), ('Nearby ticks', '0'), ('Owner CPU', 'nan'), ('Interval owner ms', 'nan'), ('POI hits', '0')]]
        for invalid in [rows[1:], rows + rows, long_run[:14], rows[:-1] + [dict(rows[-1], Window='13-ground')], *altered]:
            with self.assertRaises(ValueError):
                list(paired_owner(invalid, 'ground', 'indexed'))
            self.assertIn('error', paired_data(invalid, 'ground', 'indexed', whole_tick=True))

    def test_pair_events_within_launch_not_window_medians(self):
        def window(name, times):
            return {'Run': 'A', 'Window': name, 'Ticks': '500', 'Clock': 'native', 'Processors': '16',
                    'Areas': '2', 'Village walkers': '40', 'Village ticks': '19960', 'Village assigned': '400',
                    'Village edits': '9', 'Closure count': '3', 'Nearby ticks': '500', 'Scheduled ticks': '0',
                    'Closure calls': '3', 'Closure samples ns': json.dumps([[time * 1000000, 10, 20] for time in times])}
        rows = [window('0-off', [900] * 3), window('1-off', [1, 2, 50]), window('2-burst0', [8] * 3),
                window('3-off', [20, 80, 90])]
        result, = paired_closures(rows, 'off', 'burst0')
        self.assertEqual((27, 78), (result['ownerSaved'], result['modes']['off']['drift']))
        report = paired_data(rows + [dict(row, Run='B') for row in rows[:3]], 'off', 'burst0')
        self.assertEqual(10.5, report['saved'])
        self.assertIsNone(report['drift'])
        self.assertEqual(78, paired_data(rows, 'off', 'burst0')['drift'])
        for invalid in [rows[:-2], rows + rows, rows + [dict(rows[-1], Run='B')],
                        rows[:3] + [dict(rows[-1], **{'Nearby ticks': '0'})],
                        rows[:3] + [dict(rows[-1], **{'Closure samples ns': '[]'})]]:
            with self.assertRaises(ValueError):
                list(paired_closures(invalid, 'off', 'burst0'))
            self.assertIn('error', paired_data(invalid, 'off', 'burst0'))

    def test_bursts_join_server_tick_not_relative_step(self):
        with tempfile.TemporaryDirectory() as root:
            path = Path(root) / '1-observe-trace.json'
            ticks = path.with_name('1-observe-ticks.json')
            samples = [dict(step=3, serverTick=100), dict(step=4, serverTick=101)]
            ticks.write_text(json.dumps(samples))
            calls = [dict(elapsed=index, start=12) for index in range(16)]
            history = dict(observed=40, worst=[dict(tick=101, calls=calls, omitted=2), dict(tick=3, calls=[], omitted=0)])
            trace = dict(ground=dict(bursts=history), modes=dict(GROUND='OBSERVE'))
            first, second = burst_data(path, trace, True)['worst']
            self.assertEqual((4, 6, 15), (first['sample']['step'], first['omitted'], first['calls'][0]['elapsed']))
            self.assertIsNone(second['sample'])
            ticks.write_text(json.dumps(samples * 2))
            with self.assertRaisesRegex(ValueError, 'Ambiguous server tick'):
                burst_data(path, trace, False)

    def test_scheduled_and_nested_costs_are_not_added_to_extrema(self):
        with tempfile.TemporaryDirectory() as root:
            directory = Path(root)
            path = directory / '0-off-ticks.json'
            path.write_text(json.dumps([dict(nanos=duration, usedHeap=1, travel=False, generation=index == 1,
                                             ownerCpu=10, processCpu=20, ownerBytes=100, gcMillis=0)
                                        for index, duration in enumerate((2000000, 120000000))]))
            requests = directory / '0-off-requests.json'
            samples = [dict(calls=2, reached=1, partial=1, missing=0, nanos=20, longest=13, cpu=18,
                            poiQueries=3, poiResults=6, poiCpu=1000),
                       dict(calls=1, reached=0, partial=1, missing=0, nanos=17, longest=17, cpu=10,
                            poiQueries=1, poiResults=2, poiCpu=3000)]
            requests.write_text(json.dumps(samples))
            row = summary(path)
            self.assertEqual((17, 20, 18, 28), tuple(row['walks'][key] for key in ('longest', 'burst', 'burstCpu', 'cpu')))
            self.assertEqual((1, 1, 2), (row['over_100'], row['scheduled'], row['normal']['maximum']))
            self.assertEqual((4, 8, 4000), tuple(row['walks'][key] for key in ('poiQueries', 'poiResults', 'poiCpu')))
            samples[1]['poiResults'] = 6
            requests.write_text(json.dumps(samples))
            with self.assertRaisesRegex(ValueError, 'POI result'):
                summary(path)

    def test_closure_statistics_keep_zero_demand_and_discard_initial_interval(self):
        with tempfile.TemporaryDirectory() as root:
            path = Path(root) / '0-off-ticks.json'
            path.write_text(json.dumps([dict(nanos=duration * 1000000, ownerCpu=duration * 500000,
                                              intervalOwner=duration * 1000000, nearbyPlayers=int(index != 0),
                                              closing=index > 0, usedHeap=1, processCpu=20, ownerBytes=1, gcMillis=0)
                                        for index, duration in enumerate((600, 60, 10))]))
            path.with_name('0-off-requests.json').write_text(json.dumps([
                dict(calls=count, partial=count, missing=0, reached=0, nanos=0, cpu=count * 2000000)
                for count in (9, 3, 0)]))
            row = summary(path)
            self.assertEqual((35, 2), (row['interval_owner_ms'], row['nearby_ticks']))
            self.assertEqual(dict(count=2, calls=3, partial=3, ms=35, owner=17.5, mean=17.5,
                                  walker=3, perCall=2, over50=1), row['closures'])

    def test_equal_work_detects_delayed_and_missing_goals(self):
        with tempfile.TemporaryDirectory() as root:
            directory = Path(root)
            goals = [dict(walker=0, assigned=0, ended=2, result='arrived'),
                     dict(walker=0, assigned=4, ended=8, result='timeout'),
                     dict(walker=0, assigned=8, ended=10, result='unfinished')]
            for mode in ('0-off', '1-apply0'):
                (directory / f'{mode}-ticks.json').write_text(json.dumps([{}] * 10))
                (directory / f'{mode}-village.json').write_text(json.dumps([dict(walkers=1, assigned=3, arrivals=1)]))
                path = directory / f'{mode}-goals.json'
                path.write_text(json.dumps([goals]))
            verify_goals(directory)
            goals[0]['ended'] += 1
            path.write_text(json.dumps([goals]))
            with self.assertRaisesRegex(ValueError, 'changed'):
                verify_goals(directory)
            path.write_text(json.dumps([goals[1:]]))
            with self.assertRaisesRegex(ValueError, 'missing goal'):
                verify_goals(directory)

    def ground_trace(self):
        spans = [sample('one', 1, 10, 30), sample('two', 2, 20, 40)]
        for request in (1, 2, 3):
            spans.append(dict(site='GROUND', mode='APPLY', input=SINK + WALK, tick=request, slot=1,
                              dimension='minecraft:overworld', lifetime=request, start=request * 100, end=request * 100 + 80,
                              output=f'request={request},searches=1,hazards=2', reason='reached'))
        jobs, uses = [], []
        for identity in (1, 2):
            tile = dict(area=dict(dimension='minecraft:overworld', chunkX=identity, chunkZ=0), height=96)
            source = dict(chunk=identity, lower=3, upper=4, resources=0)
            timing = dict(worker=f'Chronos-{identity}', submitted=1, deadline=10, queued=110, start=180+identity, end=190)
            jobs.append(dict(job=identity, tile=tile, source=source, timing=timing, tick=1, request=1,
                             uses=2, requests=2, retired=-1, reason='held'))
            for request in (2, 3):
                search = dict(request=request, tick=request, caller=SINK, subject=request)
                uses.append(dict(search=search, time=request * 100 + identity, slot=identity, job=identity,
                                 calls=1, tile=tile, source=source.copy(), reason='applied'))
        terrain = dict(jobs=jobs, uses=uses, droppedUses=0, droppedJobs=0, submitted=2, outcomes=dict(applied=4))
        return dict(spans=spans, modes=dict(GROUND='APPLY'), lane=dict(workers=2), terrain=terrain, dropped=0)

    def test_ground_proof_counts_executions_not_consumer_slots(self):
        trace = self.ground_trace()
        self.assertEqual(dict(distinct=2, reused=2, searches=2, pairs=1, best=(1, 2, 8)), ground_proof(trace))
        trace['terrain']['droppedJobs'] = 1
        self.assertIsNone(ground_proof(trace))
        trace['terrain']['droppedJobs'] = 0
        trace['modes']['GROUND'] = 'SHADOW'
        self.assertIsNone(ground_proof(trace))

    def test_same_tick_proof_needs_completed_prior_request_and_explicit_strategy(self):
        trace = self.ground_trace()
        trace['spans'][3]['tick'] = 1
        for use in trace['terrain']['uses']:
            if use['search']['request'] == 2:
                use['search']['tick'] = 1
        with self.assertRaisesRegex(ValueError, 'invalid ground use'):
            ground_proof(trace)
        trace['terrain']['burst'] = True
        self.assertEqual(2, ground_proof(trace)['sameTickCalls'])
        trace['spans'][2]['end'] = 201
        with self.assertRaisesRegex(ValueError, 'invalid ground use'):
            ground_proof(trace)
        trace['terrain']['droppedUses'] = 1
        self.assertIsNone(ground_proof(trace))

    def test_failed_capture_remains_inspectable_but_never_proves_overlap(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            trace = self.ground_trace()
            trace['terrain']['mismatch'] = 'expected FIRE'
            trace['stats'] = {}
            source = root / '0-apply2-trace.json'
            source.write_text(json.dumps(trace))
            ticks = root / '0-apply2-ticks.json'
            ticks.write_text(json.dumps([dict(nanos=1, usedHeap=0, ownerCpu=0, processCpu=0, ownerBytes=0, gcMillis=0)]))
            with self.assertRaisesRegex(ValueError, 'ground shadow mismatch'):
                summary(ticks)
            report = root / 'report.html'
            render(source, None, report, False)
            self.assertIn('"proofError":"ground shadow mismatch"', report.read_text())
            self.assertIn('"proof":null', report.read_text())

    def test_other_site_unused_duplicate_or_stale_ground_job_cannot_prove_overlap(self):
        with tempfile.TemporaryDirectory() as directory, redirect_stdout(StringIO()):
            root = Path(directory)
            for case in ('items', 'unused', 'duplicate', 'same-execution', 'expired', 'edited', 'retired',
                         'wrong-slot', 'late', 'wrong-caller', 'shadow', 'truncated', 'mismatch', 'missing-time', 'reuse'):
                trace = self.ground_trace()
                terrain = trace['terrain']
                first, second = terrain['jobs']
                use = terrain['uses'][0]
                if case == 'items': trace.pop('terrain')
                if case == 'unused':
                    terrain['uses'] = terrain['uses'][:2]
                    terrain['outcomes']['applied'] = 2
                    second.update(uses=0, requests=0)
                if case == 'duplicate': second['job'] = first['job']
                if case == 'same-execution': second['timing'] = first['timing']
                if case == 'expired': first['timing']['deadline'] = 1
                if case == 'edited': use['source']['lower'] += 1
                if case == 'retired': first.update(retired=2, retiredAt=200)
                if case == 'missing-time': first.update(retired=3)
                if case == 'reuse': first.update(requests=3)
                if case == 'wrong-slot': use['slot'] = 2
                if case == 'late': first['timing']['end'] = use['time'] + 1
                if case == 'wrong-caller': use['search']['caller'] = 'other'
                if case == 'shadow': trace['modes']['GROUND'] = 'SHADOW'
                if case == 'truncated': terrain['droppedUses'] = 1
                if case == 'mismatch': terrain['mismatch'] = 'wrong cursor'
                (root / '4-apply2-trace.json').write_text(json.dumps(trace))
                with self.subTest(case=case), self.assertRaises(ValueError):
                    verify_ground(root)

    def test_route_proof_requires_live_exercise_and_exact_ordered_fields(self):
        with tempfile.TemporaryDirectory() as directory, redirect_stdout(StringIO()):
            root = Path(directory)
            rows = 'open,seed,42\nnode,walkable,1,2\n'
            (root / 'routes-off.csv').write_text(rows)
            for mode in ('shadow', 'lazy', 'memo', 'workers'):
                trace = self.ground_trace()
                trace['lane']['workers'] = 4 if mode in ('shadow', 'workers') else 0
                trace['modes']['GROUND'] = 'SHADOW' if mode == 'shadow' else 'APPLY'
                trace['terrain']['outcomes'] = dict(matched=1, applied=1, pending=1, unsupported=1, lazy=1, changed=1)
                (root / f'routes-{mode}.json').write_text(json.dumps(trace))
                (root / f'routes-{mode}.csv').write_text(rows)
            verify_routes(root)
            (root / 'routes-workers.csv').write_text(rows.replace('1,2', '2,1'))
            with self.assertRaisesRegex(ValueError, 'row 2'):
                verify_routes(root)
            (root / 'routes-workers.csv').write_text(rows)
            trace['terrain']['outcomes'].pop('changed')
            (root / 'routes-workers.json').write_text(json.dumps(trace))
            with self.assertRaisesRegex(ValueError, 'incomplete'):
                verify_routes(root)

    def test_navigation_reports_changed_routes_and_owner_microseconds(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            ticks = root / '0-off-ticks.json'
            ticks.write_text(json.dumps([dict(nanos=1, usedHeap=0, ownerCpu=0, processCpu=0, ownerBytes=0, gcMillis=0)]))
            (root / '0-off-navigation.json').write_text(json.dumps([
                dict(nodes=13, cells=1445, terrainHash=1, routeHash=route, searchCpu=route * 1000, copyCpu=500)
                for route in (2, 1, 2)]))
            costs = summary(ticks)['navigation']
            self.assertEqual([1, 2], costs['routeHash'])
            self.assertEqual(2, costs['searchCpu_us']['median'])
            self.assertEqual(0.5, costs['copyCpu_us']['mean'])

    def test_diagnostic_csv_distinguishes_absent_and_zero(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name in ('0-off', '1-apply4'):
                (root / f'{name}-ticks.json').write_text(json.dumps([dict(
                    nanos=1, sensorCpu=2300000, usedHeap=0, ownerCpu=0, processCpu=0, ownerBytes=0, gcMillis=0)]))
            (root / '1-apply4-trace.json').write_text(json.dumps(dict(dropped=0, spans=[],
                stats={'ITEMS': dict(calls=2, units=100, nanos=3000, outcomes={'accepted': 1, 'cached': 1})},
                orderValidation=dict(calls=2, nanos=1200),
                lane=dict(completed=2, queueNanos=6000000, kernelCpu=1000000, unusedCpu=0))))
            output = StringIO()
            export_csv(root, output, 'test')
            off, applied = csv.DictReader(output.getvalue().splitlines())
            self.assertEqual('', off['accepted'])
            self.assertEqual('', off['Order checks'])
            self.assertEqual('2', applied['Order checks'])
            self.assertEqual('0.0012', applied['Order checks ms/window'])
            self.assertEqual('0', applied['late'])
            self.assertEqual('3.0', applied['Mean queue ms'])
            self.assertEqual('2.3', applied['Sensor CPU ms/tick'])
            self.assertEqual('1.5', applied['Item sort µs/call'])

    def test_walker_costs_include_off_and_reject_missing_outcomes(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            ticks = root / '0-off-ticks.json'
            requests = root / '0-off-requests.json'
            sample = dict(nanos=2000000, usedHeap=0, ownerCpu=1000000, processCpu=0, ownerBytes=0, gcMillis=0)
            ticks.write_text(json.dumps([sample] * 100 + [dict(sample, nanos=3000000)]))
            completed = dict(calls=2, reached=1, partial=0, missing=1, nanos=12000)
            requests.write_text(json.dumps([completed] * 101))
            output = StringIO()
            export_csv(root, output, 'test')
            row = next(csv.DictReader(output.getvalue().splitlines()))
            self.assertEqual('6.0', row['Walker µs/call'])
            self.assertEqual('2.0099', row['Probe ms'])
            self.assertEqual('2.0', row['cold p95'])
            self.assertEqual('3.0', row['steady ms'])
            requests.write_text(json.dumps([completed]))
            with self.assertRaisesRegex(ValueError, 'misaligned'):
                summary(ticks)
            requests.write_text(json.dumps([dict(completed, reached=0)] * 101))
            with self.assertRaisesRegex(ValueError, 'missing result'):
                summary(ticks)

    def test_visits_require_each_trip_and_client_response_in_order(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / 'minecraft'
            root.mkdir()
            args = ['-Dlab.modes=off,apply0', '-Dlab.interact=true', '-Dlab.ticks=641']
            (root.parent / 'client.args').write_text('\n'.join(map(json.dumps, args)))
            responses = []
            for phase, mode in enumerate(('off', 'apply0')):
                trips = (0, 200, 400, 560, 600)
                samples = [dict(step=step + 80, serverTick=phase * 721 + step + 120, travel=step in trips,
                                nearbyPlayers=int(not 560 <= step < 600)) for step in range(641)]
                path = root / f'{phase}-{mode}-ticks.json'
                path.write_text(json.dumps(samples))
                responses.extend(dict(phase=phase, mode=mode, elapsed=step, result='opened', nanos=step * 1000000)
                                 for step in range(40, 641, 40) if step not in trips)
            receipt = root / 'interactions.json'
            receipt.write_text(json.dumps(responses))
            report = verify_visits(root)
            self.assertEqual(report['1-apply0'], dict(travel=5, opened=12, medianMs=300, p95Ms=640, maxMs=640))
            for change in [dict(result='timeout'), dict(result='not-ready'), dict(nanos=0), dict(phase=1),
                           dict(mode='apply0'), dict(elapsed=80)]:
                receipt.write_text(json.dumps([dict(responses[0], **change), *responses[1:]]))
                with self.assertRaisesRegex(ValueError, 'opened menu at 40'):
                    verify_visits(root)
            for bad in [responses[:-1], [*responses, responses[-1]]]:
                receipt.write_text(json.dumps(bad))
                with self.assertRaisesRegex(ValueError, 'menu'):
                    verify_visits(root)
            receipt.write_text(json.dumps(responses))
            for change in [dict(travel=False), dict(nearbyPlayers=1), dict(serverTick=1)]:
                path.write_text(json.dumps([*samples[:560], dict(samples[560], **change), *samples[561:]]))
                with self.assertRaisesRegex(ValueError, 'presence at 560'):
                    verify_visits(root)

    def test_local_visits_open_a_menu_instead_of_moving_at_step_200(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            args = ['-Dlab.modes=off', '-Dlab.interact=true', '-Dlab.local=true', '-Dlab.areas=1']
            (root / 'lab.json').write_text(json.dumps(dict(command=args)))
            samples = [dict(step=step + 80, serverTick=step + 120, travel=step == 0, nearbyPlayers=1)
                       for step in range(240)]
            (root / '0-off-ticks.json').write_text(json.dumps(samples))
            responses = [dict(phase=0, mode='off', elapsed=step, result='opened', nanos=54000000)
                         for step in range(40, 240, 40)]
            (root / 'interactions.json').write_text(json.dumps(responses))
            self.assertEqual(verify_visits(root)['0-off']['opened'], 5)

    def test_native_clock_and_lost_work(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            sample = dict(nanos=1, vanillaTickNanos=3000000, sensorNanos=1000000,
                          usedHeap=0, ownerCpu=0, processCpu=0, ownerBytes=0, gcMillis=0)
            for phase, count in enumerate((42, 0)):
                ticks = root / f'{phase}-apply4-ticks.json'
                ticks.write_text(json.dumps([sample]))
                (root / f'{phase}-apply4-work.json').write_text(json.dumps(dict(sensorCalls=10, smelts=count)))
            self.assertEqual(3, summary(ticks)['p95_ms'])
            self.assertEqual(1, summary(ticks)['sensors_ms'])
            (root / 'interactions.json').write_text(json.dumps([
                dict(phase=0, mode='apply4', nanos=80000000, result='opened'),
                dict(phase=1, mode='apply4', nanos=20000000, result='opened'),
                dict(phase=1, mode='apply4', nanos=2000000000, result='timeout')]))
            self.assertEqual(20, summary(ticks)['menu_p95_ms'])
            self.assertEqual({'opened': 1, 'timeout': 1}, summary(ticks)['menus'])
            with redirect_stdout(StringIO()), redirect_stderr(StringIO()) as errors:
                table(root)
            self.assertIn('smelts=0, first measured 42', errors.getvalue())
            self.assertIn('Incomplete menu probes', errors.getvalue())

    def test_applied_overlap_requires_distinct_areas_and_threads(self):
        first = sample('one', 1, 10, 30)
        for other in [sample('one', 2, 20, 40), sample('two', 1, 20, 40), sample('two', 2, 30, 40),
                      sample('two', 2, 20, 40, 'stale'), sample('two', 2, 20, 40, mode='SHADOW')]:
            self.assertEqual([], list(overlaps([first, other])))
        other = sample('two', 2, 20, 40)
        self.assertEqual([(first, other, 10)], list(overlaps([other, first])))

    def test_survey_update_totals_do_not_distort_strip_times(self):
        strip = dict(sample('Chronos-1', 7, 10, 30), site='SURVEY', tick=1, size=4096, input='surface-strip')
        update = dict(site='SURVEY', tick=1, mode='APPLY', start=0, end=0, reason='reused', size=100, input='130')
        shadow = dict(strip, mode='SHADOW', tick=2, prediction=dict(strip['prediction'], submitted=2))
        with tempfile.TemporaryDirectory() as directory:
            trace = Path(directory) / 'survey-trace.json'
            trace.write_text(json.dumps(dict(spans=[strip, update, shadow, dict(update, tick=2)], dropped=0)))
            result = load(trace, True)
            self.assertEqual(dict(updates=2, selected=200, reads=260, applied=1, shadow=1, inline=0, late=0),
                             result['survey'])
            self.assertEqual(0, result['spans'][0]['prediction']['queued'])
            self.assertIsNone(result['spans'][1]['start'])
            trace.write_text(json.dumps(dict(spans=[update], dropped=0)))
            self.assertIsNone(load(trace, False)['spans'][0]['end'])

    def test_duplicate_and_late_results_are_not_evidence(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / '0-off.csv').write_text('20,328,1\n')
            (root / '1-apply4.csv').write_text('20,328,1\n')
            trace = root / '1-apply4-trace.json'
            with self.assertRaisesRegex(ValueError, 'missing trace'):
                verify(root)
            spans = [sample('one', 1, 10, 30), sample('two', 2, 20, 40)]
            for invalid in [spans[0], sample('three', 3, 25, 1011)]:
                trace.write_text(json.dumps(dict(stats={}, spans=[*spans, invalid])))
                with self.assertRaisesRegex(ValueError, 'invalid acceptance'):
                    verify(root)
            trace.write_text(json.dumps(dict(stats={}, spans=spans, dropped=0)))
            report = root / 'report.html'
            render(trace, None, report, True)
            self.assertNotIn('CHRONOS_TRACE_PAYLOAD', report.read_text())
            self.assertEqual(2, report.read_text().count('"highlight":true'))

    def test_first_difference_including_a_missing_tail(self):
        with tempfile.TemporaryDirectory() as directory:
            reference, candidate = Path(directory) / 'reference', Path(directory) / 'candidate'
            reference.write_text('20,328,0\n21,328,1\n')
            candidate.write_text('20,328,0\n21,328,0\n')
            with self.assertRaisesRegex(ValueError, 'row 2.*column 2'):
                compare(reference, candidate)
            candidate.write_text('20,328,0\n')
            with self.assertRaisesRegex(ValueError, 'row 2: missing observation'):
                compare(reference, candidate)


class LoadReportTest(unittest.TestCase):
    @staticmethod
    def row(tick=60, dig=450, ack=60, route=90, thermal=1.0, lane=0.0, kernels=None, **other):
        spread = lambda value: dict(count=100, mean=value, p50=value, p99=value, max=value)
        return dict(tick=spread(tick), tickCpu=spread(tick), dig=spread(dig), ack=spread(ack), waits=dict(decision=spread(route)),
                    server=dict(thermal=dict(millisPerTick=thermal, calls=10)), lane={'thermal-process.lane': lane}, kernels=kernels or {},
                    notes={}, reappeared=0, blocksWalked=10, crafts=100, moved=0, sorted=0, slowestGroup=5, oldestQuestion=3, imbalance=[]) | other

    def test_a_family_pays_for_its_share_of_the_lane(self):
        self.assertEqual({'thermal': 1.5}, load_costs(self.row(lane=.5)))
        report = dict(off=self.row(), quiet=self.row(), busy=self.row(thermal=.6, lane=.5))
        self.assertEqual(['busy: thermal cost the server 1.10 ms/tick against 1.00 off'], load_faults(report))
        self.assertIn('thermal', load_table(report))

    def test_each_limit_is_compared_with_the_quiet_run(self):
        calm = dict(off=self.row(), quiet=self.row(), busy=self.row(thermal=.5))
        self.assertEqual([], load_faults(calm | dict(held=self.row(dig=499, ack=109, route=189))))
        slow = load_faults(calm | dict(held=self.row(dig=501, ack=111, route=191, reappeared=2, slowestGroup=0,
                                                      kernels={'thermal.server': 3, 'thermal.worker': 9, 'recipe-short.server': 4})))
        self.assertEqual(6, len(slow), slow)

    def test_a_world_that_never_fell_behind_proves_nothing(self):
        self.assertIn('never fell behind', load_faults(dict(off=self.row(tick=49)))[0])

    def test_more_workers_must_finish_more(self):
        few, many = self.row(moved=10), self.row(moved=11)
        self.assertEqual([], load_faults(dict(held2=few, held8=many)))
        self.assertEqual(1, len(load_faults(dict(held2=many, held8=few))))
