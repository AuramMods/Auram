import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from chronos_switchback import ROWS, SCHEDULED_ROWS, schedule, score


class WorkshopSwitchbackTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.modes = 'off prior apply0 switch0 switch1 switch2 switch3 switch3 switch2 switch1 switch0'.split()
        options = 'site=workshop areas=2 machines=0 villagers=0 drops=0 capture=0 stagger=true settled=true warmup=100 ticks=380'
        self.command = ['-Dlab.' + option for option in options.split()]
        self.write('chronos-loaded', dict(auram=dict(sha256='core'), auram_patch_smoke=dict(sha256='smoke')))

    def write(self, filename, value):
        (self.root / f'{filename}.json').write_text(json.dumps(value))

    def fixture(self, copies, player=False, barrel_scan=False, scheduler=False, families=False):
        scheduler = scheduler or families
        rows = SCHEDULED_ROWS if scheduler else ROWS
        if scheduler:
            self.command.extend(['-Dlab.scheduler=true', '-Dlab.rows=' + ','.join(rows)])
        if player:
            self.command.append('-Dlab.stationary=true')
        arms = ['off', 'prior', 'apply0', 'control']
        owner_ms = dict(off=6, prior=5, apply0=4, control=6.1)
        if families:
            self.command.append('-Dlab.sleepFamilies=true')
            self.modes = 'off apply0 switch0 switch1 switch2 switch3 switch4 switch4 switch3 switch2 switch1 switch0'.split()
            arms = ['bound', 'campfire', 'shulker', 'both', 'control']
            owner_ms.update(bound=4.2, control=4.1, campfire=4.05, shulker=3.8, both=3.6)
        if barrel_scan:
            arms = ['off', 'apply0', 'slots', 'control']
            owner_ms.update(slots=3.5, control=3.9)
            self.modes[:3] = arms[:3]
            self.command.append('-Dlab.barrelScan=true')
        self.write('lab', dict(minimal=False, seed=104729, jars={'Auram.jar': 'core', 'chronos-lab.jar': 'smoke'},
                               command=self.command + [f'-Dlab.workshop={copies}', '-Dlab.modes=' + ','.join(self.modes)]))
        order = [0, 1, 3, 2, 1, 2, 0, 3, 2, 3, 1, 0, 3, 0, 2, 1, 0, 1, 3, 2]
        if families:
            order = [0, 1, 4, 2, 3, 1, 2, 0, 3, 4, 2, 3, 1, 4, 0, 3, 4, 2, 0, 1]
        for index, mode in enumerate(self.modes):
            prefix = f'{index}-{mode}'
            ticks, blocks = [], []
            calls = direct = 0
            initial = dict.fromkeys(rows, 0) if copies else {}
            for block, position in enumerate(order):
                arm = arms[(position + int(mode[-1])) % len(arms)] if mode.startswith('switch') else mode
                for offset in range(19):
                    step = 19 * block + offset
                    owner = owner_ms[arm]
                    ticks.append(dict(step=step + 100, serverTick=index * 480 + step + 141, generation=False,
                                      travel=False, nearbyPlayers=int(player), ownerCpu=(owner + (offset == 0)) * 1e6,
                                      nanos=8e6, intervalCpu=8e6, ownerBytes=100, usedHeap=200, gcMillis=0,
                                      vanillaTickNanos=9e6, wallNanos=5e7, interactionNanos=30))
                completed = dict.fromkeys(rows, block + 1) if copies else {}
                blocks.append(dict(lastStep=step, arm=arm, serverTick=ticks[-1]['serverTick'], completed=completed))
                if scheduler and arm == 'apply0':
                    blocks[-1]['sleep'] = dict(parked=12, skipped=200)
                if families:
                    sites = {'campfire': ['CAMPFIRE'], 'shulker': ['SHULKER'], 'both': ['CAMPFIRE', 'SHULKER']}.get(arm, [])
                    blocks[-1]['sleepSites'] = sites
                    if sites:
                        blocks[-1]['sleep'] = dict(parked=12 * len(sites), skipped=200 * len(sites), writes=len(sites), clockParks=0)
                if barrel_scan:
                    completed['BLOCKED'] = 2 * copies * ((block >= 1) + (block >= 3))
                    checks = 2 * copies * (11 if block in (1, 3) else 19)
                    calls += checks
                    if arm == 'slots':
                        direct += checks
                    blocks[-1]['barrels'] = dict(calls=calls, full=calls, direct=direct)
            self.write(prefix + '-ticks', ticks)
            self.write(prefix + '-work', dict(areas=2, processors=16, requestedGc=False, sensorCalls=0,
                                              smelts=0, journeys=0, combats=0, stationary=player))
            if mode.startswith('switch'):
                self.write(prefix + '-arms', blocks)
            if copies:
                shop = dict(stations=copies * 18, initial=initial, completed=completed, costs={}, events=[])
                if barrel_scan:
                    shop['barrels'] = blocks[-1]['barrels']
                self.write(prefix + '-workshop', shop)

    def test_sleep_families_hold_dispatch_fixed_and_compare_to_faster_duplicate(self):
        self.fixture(8, families=True)
        report = score([self.root], sleep_families=True)
        self.assertEqual(report['launches'][0]['globalSleepByArm']['both']['skipped'], 16000)
        self.assertEqual(report['launches'][0]['actionsPerArm']['RACK'], 40)
        for key in ('allTicks', 'interior'):
            saved = report[key]['medianSaved']
            self.assertAlmostEqual(saved['campfire'], .05)
            self.assertAlmostEqual(saved['shulker'], .3)
            self.assertAlmostEqual(saved['both'], .5)
            self.assertAlmostEqual(saved['addingCampfires'], .2)
            self.assertAlmostEqual(saved['addingShulkers'], .45)
            self.assertAlmostEqual(report[key]['drift'], .1)
            self.assertFalse(report[key]['consistent']['both'])
        self.assertEqual(report['allTicks']['modes']['both']['ticks'], 760)
        with self.assertRaisesRegex(ValueError, 'mirrored'):
            score([self.root], scheduler=True)

    def test_sleep_families_reject_leakage_and_nonadditive_visit_counts(self):
        self.fixture(8, families=True)
        blocks = json.loads((self.root / '2-switch0-arms.json').read_text())
        fire = blocks[1]['sleep']
        for index, replacement in [(0, dict(sleep=fire)), (1, dict(sleepSites=['SHULKER'])),
                                   (1, dict(sleep=dict(fire, skipped=198))), (1, dict(sleep=dict(fire, clockParks=1)))]:
            changed = blocks.copy()
            changed[index] = dict(blocks[index], **replacement)
            self.write('2-switch0-arms', changed)
            with self.assertRaisesRegex(ValueError, '[Ss]leep'):
                score([self.root], sleep_families=True)
        blocks[1]['sleep']['skipped'] += 1
        blocks[5]['sleep']['skipped'] -= 1
        self.write('2-switch0-arms', blocks)
        with self.assertRaisesRegex(ValueError, 'disagree on skipped at step 37'):
            score([self.root], sleep_families=True)

    def test_scheduler_requires_real_skips_exclusively_in_apply_and_live_transfers(self):
        self.fixture(8, scheduler=True)
        report = score([self.root], scheduler=True)['launches'][0]
        self.assertEqual(report['apply0GlobalSleep'], dict(parked=480, skipped=8000))
        self.assertEqual(report['actionsPerArm']['RACK'], 40)
        with self.assertRaisesRegex(ValueError, 'wrong switchback fixture'):
            score([self.root])
        blocks = json.loads((self.root / '3-switch0-arms.json').read_text())
        for index, receipt in [(0, dict(parked=1, skipped=1)), (3, {}), (3, dict(parked=2, skipped=37))]:
            changed = blocks.copy()
            changed[index] = dict(blocks[index], sleep=receipt)
            self.write('3-switch0-arms', changed)
            with self.assertRaisesRegex(ValueError, 'sleep'):
                score([self.root], scheduler=True)
        self.write('3-switch0-arms', blocks)
        shop = json.loads((self.root / '3-switch0-workshop.json').read_text())
        shop['completed']['RACK'] = 0
        self.write('3-switch0-workshop', shop)
        with self.assertRaisesRegex(ValueError, 'wrong workshop'):
            score([self.root], scheduler=True)

    def test_barrel_scan_uses_duplicate_apply0_not_off_as_the_control(self):
        self.fixture(8, barrel_scan=True)
        report = score([self.root], barrel_scan=True)
        self.assertEqual(report['launches'][0]['barrelChecksPerArm'], 11648)
        self.assertEqual(report['launches'][0]['actionsPerArm']['BLOCKED'], 64)
        for key in ('allTicks', 'interior'):
            self.assertAlmostEqual(report[key]['medianVsApply0'], .5)
            self.assertAlmostEqual(report[key]['medianVsFasterBaseline'], .4)
            self.assertAlmostEqual(report[key]['medianVsOff'], 2.5)
            self.assertAlmostEqual(report[key]['drift'], .1)
            self.assertFalse(report[key]['consistent'])
        with self.assertRaisesRegex(ValueError, 'mirrored'):
            score([self.root])
        with self.assertRaisesRegex(ValueError, 'require a workshop'):
            score([self.root], barrel_scan=True, sparse_control=True)
        manifest = json.loads((self.root / 'lab.json').read_text())
        manifest['command'].remove('-Dlab.barrelScan=true')
        self.write('lab', manifest)
        with self.assertRaisesRegex(ValueError, 'wrong switchback fixture'):
            score([self.root], barrel_scan=True)

    def test_barrel_scan_requires_matching_calls_and_only_direct_in_slots(self):
        self.fixture(8, barrel_scan=True)
        blocks = json.loads((self.root / '3-switch0-arms.json').read_text())
        for index, key, value in [(0, 'direct', 1), (0, 'calls', 0), (1, 'full', 0), (3, 'direct', 0)]:
            changed = blocks.copy()
            changed[index] = dict(blocks[index], barrels={**blocks[index]['barrels'], key: value})
            self.write('3-switch0-arms', changed)
            with self.assertRaisesRegex(ValueError, 'barrel'):
                score([self.root], barrel_scan=True)
        self.write('3-switch0-arms', blocks)
        for prefix, key in [('2-slots', 'direct'), ('3-switch0', 'calls'), ('3-switch0', 'direct')]:
            shop = json.loads((self.root / f'{prefix}-workshop.json').read_text())
            self.write(prefix + '-workshop', dict(shop, barrels={**shop['barrels'], key: 0}))
            with self.assertRaisesRegex(ValueError, '[Bb]arrel'):
                score([self.root], barrel_scan=True)
            self.write(prefix + '-workshop', shop)
        shop['completed']['BLOCKED'] -= 1
        self.write('3-switch0-workshop', shop)
        with self.assertRaisesRegex(ValueError, 'two successful transfers'):
            score([self.root], barrel_scan=True)

    def test_interleaved_arms_match_steps_and_keep_boundary_costs(self):
        self.fixture(8)
        report = score([self.root])
        self.assertEqual(report['launches'][0]['actionsPerArm']['OPEN'], 40)
        self.assertAlmostEqual(report['allTicks']['medianVsBest'], 1)
        self.assertAlmostEqual(report['allTicks']['medianVsFasterControlOrPrior'], 1)
        self.assertAlmostEqual(report['allTicks']['medianVsMeanControlOrPrior'], 1)
        self.assertAlmostEqual(report['allTicks']['drift'], .1)
        self.assertFalse(report['allTicks']['consistent'])
        for arm in report['allTicks']['modes'].values():
            self.assertEqual(arm['ticks'], 760)
        self.assertAlmostEqual(report['allTicks']['modes']['apply0']['owner'], 4 + 1 / 19)
        self.assertEqual(report['interior']['modes']['apply0']['owner'], 4)
        self.assertEqual(report['interior']['modes']['apply0']['ticks'], 720)
        with self.assertRaisesRegex(ValueError, 'distinct launches'):
            score([self.root, self.root])
        with self.assertRaisesRegex(ValueError, 'mirrored'):
            schedule(self.modes[:-1])
        blocks = json.loads((self.root / '4-switch1-arms.json').read_text())
        for key, value in [('lastStep', 17), ('serverTick', 0), ('arm', 'off')]:
            self.write('4-switch1-arms', [dict(blocks[0], **{key: value}), *blocks[1:]])
            with self.assertRaisesRegex(ValueError, 'wrong arm or tick'):
                score([self.root])
        blocks[0]['completed']['OPEN'] = 0
        self.write('4-switch1-arms', blocks)
        with self.assertRaisesRegex(ValueError, 'block outputs differ'):
            score([self.root])

    def test_nearby_scheduler_requires_both_player_and_sleep_receipts(self):
        self.fixture(8, player=True, scheduler=True)
        report = score([self.root], nearby_player=True, scheduler=True)
        self.assertTrue(report['nearbyPlayer'])
        self.assertGreater(report['launches'][0]['apply0GlobalSleep']['skipped'], 0)
        for options in (dict(nearby_player=True), dict(scheduler=True)):
            with self.assertRaisesRegex(ValueError, 'wrong switchback fixture'):
                score([self.root], **options)

    def test_nearby_control_requires_stationary_receipt_and_continuous_presence(self):
        self.fixture(8, player=True)
        with self.assertRaisesRegex(ValueError, 'wrong switchback fixture'):
            score([self.root])
        self.assertTrue(score([self.root], nearby_player=True)['nearbyPlayer'])
        for prefix, count in [('0-off', 0), ('5-switch2', 2)]:
            ticks = json.loads((self.root / f'{prefix}-ticks.json').read_text())
            self.write(prefix + '-ticks', [*ticks[:-1], dict(ticks[-1], nearbyPlayers=count)])
            with self.assertRaisesRegex(ValueError, 'nearby player count'):
                score([self.root], nearby_player=True)
            self.write(prefix + '-ticks', ticks)
        self.write('3-switch0-work', dict(stationary=False))
        with self.assertRaisesRegex(ValueError, 'observer state'):
            score([self.root], nearby_player=True)

    def test_sparse_is_never_a_machine_win(self):
        self.fixture(0)
        with self.assertRaisesRegex(ValueError, 'wrong switchback fixture'):
            score([self.root])
        report = score([self.root], sparse_control=True)
        self.assertNotIn('medianVsBest', report['allTicks'])
        self.assertNotIn('saved', report['launches'][0]['interior'])
        self.write('4-switch1-trace', {})
        with self.assertRaisesRegex(ValueError, 'activity or trace'):
            score([self.root], sparse_control=True)
