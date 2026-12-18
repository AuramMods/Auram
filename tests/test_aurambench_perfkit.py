import json
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'performance/tools'))
from perfkit import query, store
from perfkit.readers.aurambench import Trace


class BenchmarkSources(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.db = store.connect(self.root / 'index.sqlite')
        self.addCleanup(self.db.close)
        (self.root / 'window.json').write_text(json.dumps(dict(startNs=100, endNs=200)))

    def trace(self, number, name, rows):
        target = self.root / name
        target.write_text(Trace.headers[name].decode() + '\n' + rows)
        self.db.execute("INSERT INTO sources(id,path,reader,status) VALUES(?,?,'aurambench','ok')",
                        (number, str(target)))
        Trace().ingest(SimpleNamespace(con=self.db), number, target)

    def profile(self, side, end=200):
        store.clear_source(self.db, 7)
        store.put_meta(self.db, 7, dict(creator='AuramBench', ticks=999, platform=side,
                                        comment=f'factory.megabase {side} 100..{end}'))
        return query.Src(self.db, dict(id=7, reader='spark', capture='take-1', unit='ms',
                                       kind='cpu', rel='profile', path=str(self.root / 'profile')))

    def test_requires_matching_side_and_half_open_window(self):
        self.trace(1, 'frames.csv', '101,106\n130,150\n199,205\n')
        self.assertEqual(query.factor(self.profile('client'), 'auto'), (1 / 3, '/frame'))
        with self.assertRaises(SystemExit):
            query.factor(self.profile('server'), 'tick')
        self.trace(2, 'ticks.csv', '100,120\n125,150\n')
        self.assertEqual(query.factor(self.profile('server'), 'auto'), (1 / 2, '/tick'))
        for side, unit in [('client', 'frame'), ('server', 'tick')]:
            with self.assertRaises(SystemExit):
                query.factor(self.profile(side, 201), unit)

    def test_rejects_unknown_events_and_exclusive_end(self):
        with self.assertRaisesRegex(ValueError, 'unknown'):
            self.trace(1, 'flow.csv', '110,-1,0,0,0,0,120,120,0\n')
        with self.assertRaisesRegex(ValueError, 'outside'):
            self.trace(2, 'ticks.csv', '200,210\n')
