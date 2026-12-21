import json
import sys
import tempfile
import unittest
from collections import Counter
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import adapt_coverage as coverage
import adapt_replay as replay


class CoverageTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.folder = Path(directory.name)

    def test_startup_requires_the_exact_loaded_jar_once(self):
        jar = self.folder / 'AuramAtlas-1.0.2.jar'
        jar.write_bytes(b'production')
        expected = {'auramatlas': jar}
        loaded = self.folder / 'adapt-loaded.tsv'
        entry = f'auramatlas\t{jar.name}\t{coverage.sha(jar)}\n'
        loaded.write_text(entry + 'auram_adapt_audit\tprobe.jar\tother\n')
        replay.verify_loaded(self.folder, expected)
        for invalid in ('', entry * 2, entry.replace('1.0.2', '1.0.1'),
                        entry.replace(coverage.sha(jar), 'different')):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                loaded.write_text(invalid)
                replay.verify_loaded(self.folder, expected)

    def test_optional_boot_rejects_loaded_adapt_even_without_a_registry(self):
        (self.folder / 'adapt-loaded.tsv').write_text('adapt\told.jar\tunexpected\n')
        with self.assertRaisesRegex(ValueError, 'unexpected providers'):
            replay.verify_loaded(self.folder, {})

    def test_ledger_matches_both_approved_documents(self):
        entries = coverage.read_ledger(coverage.approved())
        powers = [row for row in entries.values() if row['final_id']]
        self.assertEqual(Counter(row['change'] for row in powers), {'keep': 1, 'rework': 21, 'replace': 273})
        self.assertEqual(len({row['line'] for row in powers}), 55)
        self.assertEqual(len({row['final_id'] for row in powers}), 295)
        self.assertEqual(sum(row[rank] != 'N/A' for row in powers for rank in ('I', 'II', 'III')), 884)
        self.assertEqual(Counter(row['line'] for row in entries.values() if not row['final_id']),
                         {'Origins': 8, 'Crossovers': 6, 'First playtest': 6, 'Integration': 4})

    def test_missing_duplicate_and_edited_mapping_are_rejected(self):
        target = self.folder / 'ledger.tsv'
        original = coverage.LEDGER.read_text().splitlines(keepends=True)
        approved = coverage.approved()
        for changes in [original[:-1], original + [original[1]],
                        [line.replace('Fallout Survey', 'Shield Fit') for line in original]]:
            target.write_text(''.join(changes))
            with self.assertRaises(ValueError):
                coverage.read_ledger(approved, target)

    def test_skips_and_failures_override_old_passes(self):
        for suffix, status in enumerate(['', '<skipped/>', '<failure/>', '<error/>']):
            cases = ''.join(f'<testcase classname="Game" name="{name}">{status}</testcase>'
                            for name in range(suffix, 4))
            (self.folder / f'TEST-{suffix}.xml').write_text(f'<testsuite>{cases}</testsuite>')
        self.assertEqual(coverage.passed_tests([self.folder]), {'Game#0'})

    @patch.object(coverage, 'delivered', return_value=True)
    def test_registration_alone_never_completes_a_power(self, _delivered):
        identity = 'auram:nuclear/shield_fit'
        row = coverage.read_ledger(coverage.approved())[identity]
        runtime = [identity, row['power'], row['unlock'], 'true', row['I'], row['II'], row['III']]
        checks = {name: f'Game#{name}' for name in ('unlock', 'purchase', 'off', 'I', 'II', 'III')}
        passed = set(checks.values()) | {'Game#migrate'}
        configs = self.folder / 'auram/nuclear'
        configs.mkdir(parents=True)
        (configs / 'shield_fit.toml').write_text('enabled = true\nmaxLevel = 3\n')
        loaded = {'auramtechprogression': 'test.jar@sha'}

        def errors(registrations):
            return {reason for _, reason in coverage.audit({identity: row}, registrations, self.folder, passed, loaded)}

        self.assertIn('I unverified', errors([runtime]))
        row.update(checks=json.dumps(checks), migration='Game#migrate', source_commit='a' * 40,
                   pack_commit='b' * 40, artifact='test.jar@sha', reviewed_text=coverage.text_digest(runtime[1:]))
        self.assertFalse(errors([runtime]))
        self.assertIn('0 registrations', errors([]))
        self.assertIn('2 registrations', errors([runtime, runtime]))
        self.assertIn('name, description or ranks differ', errors([runtime[:-1]]))
        self.assertIn('III adds no rank text', errors([runtime[:-1] + [runtime[-2]]]))
        runtime[-1] = 'Retired rank'
        self.assertIn('unreviewed or changed runtime text', errors([runtime]))
        runtime[3] = 'false'
        self.assertIn('disabled at runtime', errors([runtime]))
        passed.remove('Game#II')
        self.assertIn('II unverified', errors([runtime]))
        loaded.clear()
        self.assertIn('delivery mismatch', errors([runtime]))

    def test_pilot_needs_its_own_scenario(self):
        scene = {'scene:876': {'checks': '{"scenario":"Road#turnWind"}', 'final_id': ''}}
        self.assertTrue(list(coverage.audit(scene, [], self.folder, {'Road#purchase'}, {})))
        self.assertFalse(list(coverage.audit(scene, [], self.folder, {'Road#turnWind'}, {})))

    def test_playtest_requires_the_requested_gameplay_report(self):
        (self.folder / 'TEST-Fallout.xml').write_text('<testsuite><testcase '
            'classname="art.arcane.auram.playtest.FalloutIntegration" name="gameplay"/></testsuite>')
        coverage.verify_playtest(self.folder, 'fallout')
        with self.assertRaisesRegex(RuntimeError, 'fieldmedic'):
            coverage.verify_playtest(self.folder, 'fieldmedic')


if __name__ == '__main__':
    unittest.main()
