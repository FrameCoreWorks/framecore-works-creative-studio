"""Idea seeds: the lists stay varied and the draw stays random, repeatable and read-only."""
import importlib.util
import json
import subprocess
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parents[1] / 'skills/pipeline-core/assets/idea-seeds'
spec = importlib.util.spec_from_file_location('idea_seeds_draw', HERE / 'draw.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
SEEDS = json.loads((HERE / 'seeds.json').read_text(encoding='utf-8'))


def run(*args):
    return subprocess.run([sys.executable, str(HERE / 'draw.py'), *args], capture_output=True, text=True)


class IdeaSeeds(unittest.TestCase):
    def test_lists_have_no_duplicates_and_enough_entries(self):
        for kind, least in {'viewpoint': 40, 'world': 40, 'turn': 24, 'limit': 16}.items():
            entries = [entry.strip().lower() for entry in SEEDS[kind]]
            self.assertGreaterEqual(len(entries), least, kind)
            self.assertEqual(len(entries), len(set(entries)), kind)
            self.assertTrue(all(entries), kind)

    def test_a_seed_repeats_the_draw_and_no_entry_repeats_inside_it(self):
        first = json.loads(run('--directions', '8', '--seed', '7', '--json').stdout)
        self.assertEqual(first, json.loads(run('--directions', '8', '--seed', '7', '--json').stdout))
        self.assertEqual(len(first['sets']), 8)
        for kind in ('viewpoint', 'world', 'turn', 'limit'):
            self.assertEqual(len({item[kind] for item in first['sets']}), 8, kind)

    def test_unseeded_draws_differ(self):
        draws = {run('--json').stdout for _ in range(4)}
        self.assertGreater(len(draws), 1)

    def test_out_of_range_is_refused(self):
        for value in ('0', '9'):
            self.assertEqual(run('--directions', value).returncode, 2)


if __name__ == '__main__':
    unittest.main()
