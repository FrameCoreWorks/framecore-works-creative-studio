#!/usr/bin/env python3
"""Taste memory: consent first, scopes kept apart, no pattern from one choice, nothing private or shared."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1] / 'skills/studio-workstyle-profile'
SCRIPT = SKILL / 'assets/taste/taste.py'


class TasteTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dir = Path(self.tmp.name)
        self.file = self.dir / 'home/taste.json'

    def run_it(self, *args, code=0, file=None):
        env = {k: v for k, v in os.environ.items() if k != 'CLAUDE_CODE_REMOTE'}
        env['FRAMECORE_TASTE'] = str(file or self.file)
        done = subprocess.run([sys.executable, str(SCRIPT), *args], capture_output=True, text=True, env=env, cwd=self.dir)
        self.assertEqual(done.returncode, code, done.stdout + done.stderr)
        return done.stdout + done.stderr

    def agree(self):
        self.run_it('on', '--user-said', 'yes')

    def test_nothing_is_kept_before_the_user_agrees(self):
        self.assertIn('has not been asked', self.run_it('card'))
        self.run_it('add', 'liked', 'blue', code=2)
        self.assertFalse(self.file.exists())
        self.agree()
        self.run_it('add', 'liked', 'blue')
        self.assertEqual(self.file.stat().st_mode & 0o077, 0)

    def test_off_stops_reading_and_writing_and_is_remembered(self):
        self.agree()
        self.run_it('add', 'rule', 'no neon')
        self.run_it('off')
        text = self.run_it('card')
        self.assertIn('do not ask again', text)
        self.assertNotIn('neon', text)
        self.run_it('add', 'liked', 'x', code=2)
        self.run_it('on', '--user-said', 'back on')
        self.assertIn('no neon', self.run_it('card'))

    def test_saying_no_first_is_remembered_too(self):
        self.run_it('off')
        self.assertIn('do not ask again', self.run_it('card'))

    def test_a_brand_note_never_reaches_other_work(self):
        self.agree()
        self.run_it('add', 'rejected', 'playful mascot', '--why', 'too childish', '--brand', 'Lipa')
        for args in ((), ('--brand', 'Dąb')):
            text = self.run_it('card', *args)
            self.assertNotIn('mascot', text)
            self.assertNotIn('Lipa', text)
            self.assertIn('1 notes belong to a brand not named', text)
        self.assertIn('mascot', self.run_it('card', '--brand', 'lipa'))

    def test_medium_filters(self):
        self.agree()
        self.run_it('add', 'liked', 'slow push-in', '--medium', 'film')
        self.run_it('add', 'rule', 'short sentences')
        text = self.run_it('card', '--medium', 'graphic')
        self.assertNotIn('push-in', text)
        self.assertIn('short sentences', text)

    def test_one_choice_is_not_a_pattern_and_one_project_counts_once(self):
        self.agree()
        self.run_it('add', 'rejected', 'version 1', '--tag', 'neon', '--project', 'a')
        self.run_it('add', 'rejected', 'version 2', '--tag', 'Neon', '--project', 'a')
        text = self.run_it('card')
        self.assertIn('no reason given', text)
        self.assertNotIn('Repeated', text)
        self.run_it('add', 'rejected', 'version 3', '--tag', 'neon', '--project', 'b')
        self.assertIn('neon: rejected in 2 separate projects', self.run_it('card'))
        self.run_it('add', 'liked', 'version 4', '--tag', 'neon', '--project', 'c')
        text = self.run_it('card')
        self.assertIn('neon: chosen in 1, rejected in 2', text)
        self.assertNotIn('Repeated', text)

    def test_a_bad_render_does_not_condemn_the_idea(self):
        self.agree()
        self.run_it('add', 'rejected', 'dancer', '--execution', '--tag', 'dance', '--project', 'a')
        self.run_it('add', 'rejected', 'dancer again', '--execution', '--tag', 'dance', '--project', 'b')
        text = self.run_it('card')
        self.assertIn('may come back well made', text)
        self.assertNotIn('Repeated', text)

    def test_the_same_note_is_kept_once(self):
        self.agree()
        self.run_it('add', 'used', 'Repair ticket.')
        self.assertIn('already kept t1', self.run_it('add', 'used', 'repair ticket'))
        self.assertIn('do not offer again', self.run_it('card'))

    def test_contacts_and_transcripts_are_refused(self):
        self.agree()
        self.run_it('add', 'liked', 'mail to anna@example.org', code=2)
        self.run_it('add', 'liked', 'x', '--why', 'call +48 600 700 800', code=2)
        self.run_it('add', 'liked', 'x' * 301, code=2)
        self.run_it('add', 'liked', 'cut at 1:20 from 2024-2025')

    def test_it_is_never_written_into_a_plugin(self):
        inside = SKILL / 'assets/taste/mine.json'
        self.run_it('on', '--user-said', 'yes', file=inside, code=2)
        self.assertFalse(inside.exists())

    def test_a_named_brand_brings_its_dna_even_before_taste_is_switched_on(self):
        root = self.dir / 'kits/lipa'
        root.mkdir(parents=True)
        (root / 'rev-0001.json').write_text(json.dumps({'name': 'Pasieka Lipa', 'dna': {'essence': 'Honey with a hive number'}}), encoding='utf-8')
        (root / 'index.json').write_text(json.dumps({'brand': 'lipa', 'name': 'Pasieka Lipa', 'revisions': [
            {'rev': 1, 'name': 'Pasieka Lipa', 'file': 'rev-0001.json'}]}), encoding='utf-8')
        (self.dir / 'kits/broken').mkdir()
        (self.dir / 'kits/broken/index.json').write_text('[]', encoding='utf-8')
        os.environ['BRAND_KIT_ROOT'] = str(self.dir / 'kits')
        self.addCleanup(os.environ.pop, 'BRAND_KIT_ROOT')
        self.assertIn('Honey with a hive number', self.run_it('card', '--brand', 'pasieka lipa'))
        other = self.run_it('card', '--brand', 'Dąb')
        self.assertIn('No brand kit for "Dąb"', other)
        self.assertNotIn('Lipa', other)

    def test_export_import_and_forget(self):
        self.agree()
        self.run_it('add', 'liked', 'warm light')
        self.run_it('add', 'liked', 'mascot', '--brand', 'Lipa')
        self.run_it('export', 'out.json', '--without-brands')
        self.assertNotIn('Lipa', (self.dir / 'out.json').read_text(encoding='utf-8'))
        self.run_it('export', 'out.json', code=2)
        other = self.dir / 'second/taste.json'
        self.run_it('on', '--user-said', 'yes', file=other)
        self.assertIn('1 new notes', self.run_it('import', 'out.json', file=other))
        self.assertIn('0 new notes', self.run_it('import', 'out.json', file=other))
        self.assertIn('t1 liked', self.run_it('list', file=other))
        self.run_it('remove', 't1', file=other)
        self.run_it('remove', 't1', file=other, code=2)
        self.run_it('forget', code=2)
        self.run_it('forget', '--yes')
        self.assertFalse(self.file.exists())

    def test_a_damaged_file_is_not_overwritten(self):
        self.agree()
        for text in ('{', '{"schema": "other", "notes": []}', json.dumps({'schema': 'framecore-taste/1', 'notes': [{'what': 'x'}]})):
            self.file.write_text(text, encoding='utf-8')
            for command in (('card',), ('add', 'liked', 'y'), ('on', '--user-said', 'y')):
                self.assertNotIn('Traceback', self.run_it(*command, code=2))
            self.assertEqual(self.file.read_text(encoding='utf-8'), text)

    def test_old_notes_do_not_flood_the_card(self):
        self.agree()
        for n in range(20):
            self.run_it('add', 'liked', f'idea {n}')
        text = self.run_it('card')
        self.assertIn('8 older ones', text)
        self.assertIn('"idea 19"', text)
        self.assertNotIn('"idea 3"', text)

    def test_the_bar_leads_the_card_and_keeps_the_users_words_apart(self):
        self.agree()
        picture = self.file.parent / 'sheet.png'
        picture.write_bytes(b'x')
        self.run_it('add', 'liked', 'a city grows inside a phone', '--about', 'work', '--medium', 'film', '--project', 'one')
        self.run_it('add', 'liked', 'a city grows inside a phone', '--bar', '--about', 'work', '--medium', 'film', '--project', 'one', '--why', 'a story with a reason',
                    '--seen', 'one unbroken move', '--picture', picture)
        self.run_it('add', 'rejected', 'six styles in a row', '--bar', '--about', 'work', '--medium', 'film', '--why', 'too simple')
        self.run_it('add', 'liked', 'blue', '--medium', 'film')
        text = self.run_it('card', '--medium', 'film')
        self.assertEqual(text.count('a city grows'), 1)
        self.assertLess(text.index('THE BAR'), text.index('This level or better'))
        self.assertLess(text.index('Below the bar'), text.index('six styles'))
        self.assertLess(text.index('six styles'), text.index('Chosen:'))
        self.assertIn('not said by the user: one unbroken move', text)
        kept = self.file.parent / 'bar/t1.png'
        self.assertIn(str(kept), text)
        self.assertTrue(kept.is_file())
        self.assertNotIn('other media', text)
        self.assertNotIn('THE BAR', self.run_it('card', '--medium', 'graphic'))
        out = self.file.parent / 'out.json'
        self.run_it('export', out)
        self.assertNotIn('png', out.read_text(encoding='utf-8'))
        self.run_it('remove', 't1')
        self.assertFalse(kept.exists())

    def test_the_bar_is_set_only_by_judged_work(self):
        self.agree()
        self.run_it('add', 'rule', 'no neon', '--bar', code=2)
        self.run_it('add', 'liked', 'x', '--seen', 'y', code=2)
        self.run_it('add', 'liked', 'x', '--bar', '--picture', 'nowhere.png', code=2)


if __name__ == '__main__':
    unittest.main()
