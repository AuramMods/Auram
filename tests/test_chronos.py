import csv
import json
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from chronos_compare import compare, export_csv, overlaps, summary, table, verify
from chronos_report import render


def sample(worker, chunk, start, end, reason='accepted', mode='APPLY'):
    return dict(tick=21, mode=mode, dimension='minecraft:overworld', chunkX=chunk, chunkZ=0,
                start=1000, end=1010, reason=reason, site='ITEMS', lifetime=chunk, slot=2,
                prediction=dict(worker=worker, submitted=1, deadline=21, start=start, end=end, queued=2))


class ChronosTest(unittest.TestCase):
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
