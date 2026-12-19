import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from chronos_tails.score import OUTPUTS, check_save, check_workshop, control


def sample(pending):
    stages = {label: dict(calls=1) for label in ('tick', 'save', 'players', 'worlds', 'metadata', 'forge', 'snapshot', 'handoff')}
    stages.update(level=dict(calls=2), quests=dict(calls=2, flags='1000' if pending else '0000'),
                  encode=dict(calls=117), full=dict(calls=int(pending)), snbt=dict(calls=246 if pending else 0))
    return stages


class TailTest(unittest.TestCase):
    def test_partial_station_loss_is_not_a_valid_window(self):
        shop = dict(initial=dict.fromkeys(OUTPUTS, 0), completed=OUTPUTS.copy(), stations=144, costs={}, events=[])
        check_workshop(shop)
        shop['completed']['SMOKE'] = 128
        with self.assertRaises(ValueError):
            check_workshop(shop)

    def test_pause_save_can_clean_first_but_not_flip_controls(self):
        for pending in (True, False):
            check_save(6000, sample(pending))
            check_save(24000 if pending else 12000, sample(pending))
            with self.assertRaises(ValueError):
                check_save(18000 if pending else 30000, sample(pending))

    def test_dirty_control_requires_write_and_clear(self):
        for stage, change in [('full', dict(calls=0)), ('snbt', dict(calls=0)), ('quests', dict(flags='1100')),
                              ('level', dict(calls=1)), ('snapshot', dict(calls=2))]:
            with self.subTest(stage=stage), self.assertRaises(ValueError):
                stages = sample(True)
                stages[stage].update(change)
                check_save(24000, stages)

    def test_drift_uses_inclusive_event_wall_once(self):
        def event(millis):
            return dict(save=dict(wallNs=millis * 1_000_000), snapshot=dict(wallNs=20_000_000))

        self.assertEqual(control(event(85), event(75)), dict(meanSaveMs=80, driftMs=10, minimumWinMs=16))
        self.assertEqual(control(event(35), event(45))['minimumWinMs'], 10)
