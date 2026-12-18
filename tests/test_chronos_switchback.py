import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from chronos_switchback import ROWS, schedule, score


class WorkshopSwitchbackTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.modes = 'off prior apply0 switch0 switch1 switch2 switch3 switch3 switch2 switch1 switch0'.split()
        options = 'site=workshop areas=2 machines=0 villagers=0 drops=0 capture=0 stagger=true settled=true warmup=100 ticks=380'
        self.command = ['-Dlab.' + option for option in options.split()] + ['-Dlab.modes=' + ','.join(self.modes)]
        self.write('chronos-loaded', dict(auram=dict(sha256='core'), auram_patch_smoke=dict(sha256='smoke')))

    def write(self, filename, value):
        (self.root / f'{filename}.json').write_text(json.dumps(value))

    def fixture(self, copies, player=False):
        if player:
            self.command.append('-Dlab.stationary=true')
        self.write('lab', dict(minimal=False, seed=104729, jars={'Auram.jar': 'core', 'chronos-lab.jar': 'smoke'},
                               command=self.command + [f'-Dlab.workshop={copies}']))
        arms = ['off', 'prior', 'apply0', 'control']
        order = [0, 1, 3, 2, 1, 2, 0, 3, 2, 3, 1, 0, 3, 0, 2, 1, 0, 1, 3, 2]
        for index, mode in enumerate(self.modes):
            prefix = f'{index}-{mode}'
            ticks, blocks = [], []
            initial = dict.fromkeys(ROWS, 0) if copies else {}
            for block, position in enumerate(order):
                arm = arms[(position + int(mode[-1])) % 4] if index >= 3 else mode
                for offset in range(19):
                    step = 19 * block + offset
                    owner = {'off': 6, 'prior': 5, 'apply0': 4, 'control': 6.1}[arm]
                    ticks.append(dict(step=step + 100, serverTick=index * 480 + step + 141, generation=False,
                                      travel=False, nearbyPlayers=int(player), ownerCpu=(owner + (offset == 0)) * 1e6,
                                      nanos=8e6, intervalCpu=8e6, ownerBytes=100, usedHeap=200, gcMillis=0,
                                      vanillaTickNanos=9e6, wallNanos=5e7, interactionNanos=30))
                completed = dict.fromkeys(ROWS, block + 1) if copies else {}
                blocks.append(dict(lastStep=step, arm=arm, serverTick=ticks[-1]['serverTick'], completed=completed))
            self.write(prefix + '-ticks', ticks)
            self.write(prefix + '-work', dict(areas=2, processors=16, requestedGc=False, sensorCalls=0,
                                              smelts=0, journeys=0, combats=0, stationary=player))
            if index < 3:
                continue
            self.write(prefix + '-arms', blocks)
            if copies:
                self.write(prefix + '-workshop', dict(stations=copies * 18, initial=initial, completed=completed,
                                                      costs={}, events=[]))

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
