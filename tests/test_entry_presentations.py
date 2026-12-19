import importlib.util
from pathlib import Path
import unittest


spec = importlib.util.spec_from_file_location('entry_report', Path(__file__).resolve().parents[1] / 'tools/entry-qa/report.py')
report = importlib.util.module_from_spec(spec)
spec.loader.exec_module(report)


class EntryReportTest(unittest.TestCase):
    def test_tail_survives_fast_frames(self):
        gaps = [100] * 999 + [30000]
        self.assertEqual(report.percentile(gaps, .99), 100)
        self.assertEqual(report.age99(gaps), 28701)
        self.assertEqual(report.age99([1000, 1000]), 990)
        self.assertEqual(report.age99([0]), 0)

    def test_both_edges_and_update_coalescing(self):
        result = report.summarize([(0, 'start', 'open'), (10_000_000, 'publish', '0.1'),
                                   (20_000_000, 'publish', '0.2'), (1_500_000_000, 'frame', '8 0.2'),
                                   (1_600_000_000, 'publish', '0.3'), (4_000_000_000, 'play', '10 1')])
        self.assertEqual(result['intervals'], 2)
        self.assertEqual(result['over_1s'], 2)
        self.assertEqual(result['stale_ms'], 2000)
        self.assertEqual(result['latency_max_ms'], 1490)
        self.assertEqual(result['updates_presented'], 2)
        self.assertEqual(result['unpresented_at_exit'], 1)
        self.assertEqual(result['max_step_pp'], 20)
        self.assertEqual(result['longest_no_publish_ms'], 2400)

    def test_quiet_source_is_not_a_missing_frame(self):
        result = report.summarize([(0, 'start', 'prepare'), (500_000_000, 'frame', '1 0'),
                                   (1_000_000_000, 'frame', '2 0'), (1_500_000_000, 'prepared', 'ready')])
        self.assertEqual(result['max_ms'], 500)
        self.assertEqual(result['longest_no_publish_ms'], 1500)
        self.assertEqual(result['max_step_pp'], 0)
        empty = report.summarize([(0, 'start', 'prepare'), (2_000_000_000, 'prepared', 'ready')])
        self.assertIsNone(empty['max_step_pp'])
        self.assertEqual(empty['longest_no_publish_ms'], 2000)

    def test_newer_value_in_flight_does_not_reset_current_age(self):
        result = report.summarize([(0, 'start', 'open'), (100_000_000, 'frame', '1 0'),
                                   (200_000_000, 'publish', '0.2'), (900_000_000, 'frame', '2 0.1'),
                                   (1_500_000_000, 'frame', '3 0.2'), (1_600_000_000, 'frame', '4 0.2'),
                                   (1_700_000_000, 'publish', '0.3'), (2_000_000_000, 'frame', '5 0.2'),
                                   (2_800_000_000, 'play', '6 1')])
        self.assertEqual(result['max_ms'], 800)
        current = result['current_at_swap']
        self.assertEqual(current['frames'], 3)
        self.assertEqual(current['gaps_over_1s_ms'], [1400, 1200])
        self.assertEqual(current['stale_ms'], 600)
        self.assertEqual(result['unpresented_at_exit'], 1)

    def test_returning_true_is_not_a_confirmed_swap(self):
        result = report.summarize([(0, 'start', 'join'), (100, 'heartbeat', 'false 10'),
                                   (200, 'frame', '1 0'), (205, 'heartbeat', 'true 10'),
                                   (300, 'heartbeat', 'true 10'), (400, 'play', '3 1')])
        self.assertEqual(result['heartbeat_misses'], 1)
        self.assertEqual(result['heartbeat_unconfirmed'], 1)
        self.assertEqual(result['frames'], 1)

    def test_missing_and_duplicate_frames(self):
        start = [(0, 'start', 'join')]
        self.assertEqual(report.summarize(start)['status'], 'incomplete')
        self.assertEqual(report.summarize(start + [(2_000_000_000, 'play', '1 1')])['max_ms'], 2000)
        with self.assertRaises(ValueError):
            report.summarize(start + [(1, 'frame', '7 0'), (2, 'frame', '7 0')])

    def test_watchdog_handles_native_frames(self):
        stack = 'TIMED_WAITING java.base@17/jdk.internal.misc.Unsafe.park(Native Method) TRANSFORMER/mod@1/net.minecraft.Loop.wait(Loop.java:2)'
        self.assertEqual(report.stack_owner(stack), 'net.minecraft.Loop.wait')

    def test_disconnect_before_cleanup_preserves_play_timing_not_success(self):
        result = report.summarize([(0, 'start', 'join'), (100_000_000, 'frame', '1 0.6'),
                                   (200_000_000, 'play', '2 1'), (4_300_000_000, 'lost', 'level closed')])
        self.assertEqual(result['status'], 'lost_after_play')
        self.assertEqual(result['duration_ms'], 200)
        self.assertEqual(result['intervals'], 2)

    def test_pixel_checks_only_count_matching_presentations(self):
        result = report.summarize([(0, 'start', 'join'), (1, 'pixels', '4 60 40 100'),
                                   (2, 'frame', '4 0.6'), (3, 'pixels', '5 0 100 100'),
                                   (4, 'frame', '5 0.4'), (5, 'pixels', '6 50 50 100'),
                                   (6, 'play', '7 1')])
        self.assertEqual(result['pixel_samples'], 2)
        self.assertEqual(result['pixel_mismatches'], 1)
        self.assertEqual(result['bar_widths'], 1)
        self.assertEqual(result['regressions'], 1)
