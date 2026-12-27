#!/usr/bin/env python3
"""Taste memory: consent first, scopes kept apart, no pattern from one choice, nothing private or shared."""
import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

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
        env.update(HOME=str(self.dir), USERPROFILE=str(self.dir))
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

    def test_general_work_does_not_push_this_brand_out_of_the_short_lists(self):
        self.agree()
        scope = ('--brand', 'Skate', '--medium', 'graphic')
        self.run_it('add', 'used', 'a blade instead of wheels', *scope)
        self.run_it('add', 'liked', 'a cut through the ice', '--bar', *scope)
        self.run_it('add', 'rejected', 'a flying boot', '--bar', *scope)
        self.run_it('add', 'rule', 'no lettering', *scope)
        for i in range(12):
            self.run_it('add', 'used', f'general idea {i}')
            if i < 5:
                for verdict in ('liked', 'rejected'):
                    self.run_it('add', verdict, f'{verdict} example {i}', '--bar')
        text = self.run_it('card', '--brand', 'skate', '--medium', 'graphic')
        general = self.run_it('card', '--medium', 'graphic')
        film = self.run_it('card', '--brand', 'Skate', '--medium', 'film')
        for word in ('a blade instead', 'through the ice', 'a flying boot', 'no lettering'):
            self.assertIn(word, text)
            self.assertNotIn(word, general)
            self.assertNotIn(word, film)
        self.assertEqual(text.count('general idea'), 11)
        self.assertEqual(text.count('example '), 8)
        self.assertIn('general idea 11', text)
        self.assertNotIn('general idea 0', text)
        self.assertIn('general idea 0', general)

    def test_medium_filters(self):
        self.agree()
        self.run_it('add', 'liked', 'slow push-in', '--medium', 'film')
        self.run_it('add', 'rule', 'short sentences')
        text = self.run_it('card', '--medium', 'graphic')
        self.assertNotIn('push-in', text)
        self.assertIn('short sentences', text)

    def test_punctuation_in_a_brand_is_part_of_its_name(self):
        self.agree()
        self.run_it('add', 'rejected', 'the plus edition', '--brand', 'A+', '--medium', 'text')
        self.run_it('add', 'used', 'a private idea', '--brand', '!')
        self.run_it('add', 'used', 'one shared line', '--brand', 'A+')
        self.run_it('add', 'used', 'one shared line', '--brand', 'A')
        self.run_it('add', 'used', 'coffee cup', '--brand', 'My  Cafe')
        self.assertNotIn('private idea', self.run_it('card'))
        self.assertIn('private idea', self.run_it('card', '--brand', '!'))
        self.assertIn('coffee cup', self.run_it('card', '--brand', 'my cafe'))
        self.assertIn('the plus edition', self.run_it('card', '--brand', 'a+'))
        plain = self.run_it('card', '--brand', 'A')
        self.assertIn('one shared line', plain)
        self.assertNotIn('the plus edition', plain)

    def test_same_visible_example_in_two_scopes_uses_one_slot(self):
        self.agree()
        for i in range(11):
            self.run_it('add', 'used', f'first {i}', '--medium', 'graphic')
        for medium in ('any', 'graphic'):
            self.run_it('add', 'used', 'Last', '--medium', medium)
            self.run_it('add', 'liked', 'the wheel', '--bar', '--medium', medium)
            self.run_it('add', 'liked', 'the road', '--bar', '--medium', medium, '--seen', medium)
        text = self.run_it('card', '--medium', 'graphic')
        self.assertIn('"first 0"', text)
        self.assertEqual(text.count('"Last"'), 1)
        self.assertEqual(text.count('"the wheel"'), 1)
        self.assertEqual(text.count('"the road"'), 2)
        self.assertEqual(len(json.loads(self.file.read_text())['notes']), 17)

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

    def test_reusing_an_idea_in_two_media_keeps_both_exclusions(self):
        self.agree()
        for medium in ('film', 'graphic'):
            self.run_it('add', 'used', 'Fold the map', '--medium', medium)
            self.assertIn('already kept', self.run_it('add', 'used', 'fold the map.', '--medium', medium))
        for medium in ('film', 'graphic'):
            self.assertEqual(self.run_it('card', '--medium', medium).count('Fold the map'), 1)
        self.assertNotIn('Fold the map', self.run_it('card', '--medium', 'text'))

    def test_upgrading_one_medium_to_a_bar_leaves_the_other_alone(self):
        self.agree()
        self.run_it('add', 'liked', 'The seam is a river', '--medium', 'film')
        self.run_it('add', 'liked', 'The seam is a river', '--medium', 'graphic', '--bar', '--why', 'a single fold')
        text = self.run_it('card', '--medium', 'film')
        self.assertIn('The seam is a river', text)
        self.assertNotIn('THE BAR', text)
        self.assertNotIn('a single fold', text)
        text = self.run_it('card', '--medium', 'graphic')
        self.assertIn('THE BAR', text)
        self.assertIn('a single fold', text)

    def test_import_keeps_specific_media_and_treats_missing_medium_as_any(self):
        self.agree()
        self.run_it('add', 'used', 'Flooded stage')
        payload = json.loads(self.file.read_text(encoding='utf-8'))
        note = payload['notes'][0]
        del note['medium']
        payload['notes'].append(dict(note, id='t2', medium='motion'))
        source = self.dir / 'prior.json'
        source.write_text(json.dumps(payload), encoding='utf-8')
        self.assertIn('1 new notes, 2 in all', self.run_it('import', source))
        self.assertIn('0 new notes, 2 in all', self.run_it('import', source))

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

    def test_a_kit_slug_is_not_evidence_of_the_same_name(self):
        root = self.dir / 'kits/a'
        root.mkdir(parents=True)
        (root / 'index.json').write_text(json.dumps({'brand': 'a', 'name': 'A+', 'revisions': [
            {'rev': 1, 'name': 'A+', 'file': 'rev-0001.json'}]}), encoding='utf-8')
        with mock.patch.dict(os.environ, BRAND_KIT_ROOT=str(root.parent)):
            self.assertIn('Brand kit of A+', self.run_it('card', '--brand', 'a+'))
            self.assertNotIn('Brand kit of A+', self.run_it('card', '--brand', 'A'))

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

    def test_slogan_command_loads_used_lines_and_a_text_bar(self):
        owner = SKILL.parent / 'copy-voice'
        instructions = (owner / 'SKILL.md').read_text(encoding='utf-8')
        command = next(c for c in instructions.split("`") if 'taste.py card' in c)
        tool, *args = command.removeprefix("python3 <this skill's folder>/").split()
        self.assertEqual((owner / tool).resolve(), SCRIPT)
        self.agree()
        self.run_it('add', 'liked', 'Change the seat', '--medium', 'text', '--bar', '--why', 'easy to say')
        self.run_it('add', 'used', 'Take a seat', '--medium', 'text')
        self.run_it('add', 'liked', 'Tracking shot', '--medium', 'film', '--bar')
        text = self.run_it(*args)
        self.assertIn('easy to say', text)
        self.assertIn('Take a seat', text)
        self.assertIn('aloud', text)
        self.assertNotIn('Tracking shot', text)
        self.assertNotIn('trial frame', text)
        self.assertIn('trial frame', self.run_it('card', '--medium', 'film'))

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
        name = json.loads(self.file.read_text(encoding='utf-8'))['notes'][0]['picture']
        kept = self.file.parent / 'bar' / name
        self.assertIn(str(kept), text)
        self.assertTrue(kept.is_file())
        self.assertNotIn('other media', text)
        self.assertNotIn('THE BAR', self.run_it('card', '--medium', 'graphic'))
        out = self.file.parent / 'out.json'
        self.run_it('export', out)
        self.assertNotIn('png', out.read_text(encoding='utf-8'))
        self.run_it('remove', 't1')
        self.assertFalse(kept.exists())

    def add_picture(self):
        self.agree()
        source = self.dir / 'original.png'
        source.write_bytes(b'fake still')
        self.run_it('add', 'liked', 'scene', '--bar', '--picture', source)
        doc = json.loads(self.file.read_text(encoding='utf-8'))
        return doc, self.file.parent / 'bar' / doc['notes'][0]['picture']

    def test_only_the_last_reference_releases_a_picture(self):
        doc, picture = self.add_picture()
        doc['notes'].append(dict(doc['notes'][0], id='t2', what='other'))
        self.file.write_text(json.dumps(doc), encoding='utf-8')
        self.run_it('remove', 't1')
        self.assertIn(str(picture), self.run_it('card'))
        self.run_it('remove', 't2')
        self.assertFalse(picture.exists())
        self.assertNotIn(picture.name, self.file.read_text(encoding='utf-8'))
        self.assertEqual((self.dir / 'original.png').read_bytes(), b'fake still')

    def test_a_copy_or_raw_import_cannot_claim_another_profiles_picture(self):
        doc, picture = self.add_picture()
        other = self.file.with_name('other.json')
        other.write_text(json.dumps(doc), encoding='utf-8')
        self.assertNotIn(str(picture), self.run_it('card', file=other))
        self.assertIn('unverified', self.run_it('forget', '--yes', file=other))
        self.run_it('on', '--user-said', 'yes', file=other)
        self.run_it('import', self.file, file=other)
        imported = json.loads(other.read_text(encoding='utf-8'))
        self.assertTrue(imported['notes'][0]['bar'])
        self.assertNotIn('picture', imported['notes'][0])
        self.assertNotIn('_pictures', imported)
        self.run_it('forget', '--yes', file=other)
        self.assertTrue(picture.exists())

    def test_legacy_and_unsafe_references_never_authorize_delete(self):
        self.agree()
        bar = self.file.parent / 'bar'
        bar.mkdir()
        old = bar / 't1.png'
        old.write_bytes(b'old')
        neighbour = bar / 'other.png'
        neighbour.write_bytes(b'not a picture')
        doc = json.loads(self.file.read_text(encoding='utf-8'))
        for index, name in enumerate(('t1.png', '../other.png', str(neighbour), 'other.png'), 1):
            doc['notes'].append(dict(id=f't{index}', verdict='liked', what='old', bar=True, picture=name))
        self.file.write_text(json.dumps(doc), encoding='utf-8')
        self.assertNotIn('open it:', self.run_it('card'))
        self.assertIn('unverified', self.run_it('remove', 't1'))
        self.assertIn('unverified', self.run_it('forget', '--yes'))
        self.assertEqual(old.read_bytes(), b'old')
        self.assertEqual(neighbour.read_bytes(), b'not a picture')

    def test_broken_or_unrelated_profiles_survive_forget(self):
        self.agree()
        for text in ('{', '{}', '{"schema":"other","notes":[]}',
                     '{"schema":"framecore-taste/1","notes":[{"what":"x","verdict":"liked","picture":true}]}'):
            self.file.write_text(text, encoding='utf-8')
            self.run_it('forget', '--yes', code=2)
            self.assertEqual(self.file.read_text(encoding='utf-8'), text)

    def test_replaced_picture_is_left_alone(self):
        _, picture = self.add_picture()
        replacement = self.dir / 'other'
        replacement.write_bytes(picture.read_bytes())
        replacement.replace(picture)
        self.assertIn('unverified', self.run_it('forget', '--yes'))
        self.assertEqual(picture.read_bytes(), b'fake still')

    def test_export_cannot_replace_a_file_through_a_path_alias(self):
        self.agree()
        before = self.file.read_bytes()
        self.run_it('export', self.file.parent / 'absent' / '..' / self.file.name, code=2)
        self.assertEqual(self.file.read_bytes(), before)

    def test_forget_preserves_hard_links_and_rejects_ambiguous_profiles(self):
        _, picture = self.add_picture()
        alias = self.dir / 'alias'
        os.link(self.file, alias)
        self.run_it('forget', '--yes', code=2)
        self.assertTrue(self.file.exists())
        alias.unlink()
        os.link(picture, alias)
        self.assertIn('unverified', self.run_it('forget', '--yes'))
        self.assertEqual(picture.read_bytes(), alias.read_bytes())

    def test_one_forget_handles_multiple_pictures_and_a_missing_copy(self):
        _, missing = self.add_picture()
        missing.unlink()
        for name in ('next', 'last'):
            self.run_it('add', 'liked', name, '--bar', '--picture', self.dir / 'original.png')
        self.assertEqual(len(list(missing.parent.iterdir())), 2)
        self.run_it('off')
        self.assertIn('missing', self.run_it('forget', '--yes'))
        self.assertFalse(self.file.exists())
        self.assertEqual(list(missing.parent.iterdir()), [])

    @unittest.skipIf(os.name == 'nt', 'requires permission to create symlinks')
    def test_linked_files_and_folders_are_not_followed(self):
        doc, picture = self.add_picture()
        alias = self.file.with_name('alias.json')
        alias.symlink_to(self.file)
        self.run_it('forget', '--yes', file=alias, code=2)
        self.assertTrue(alias.is_symlink())
        dangling = self.dir / 'out'
        dangling.symlink_to(self.dir / 'missing')
        self.run_it('export', dangling, code=2)
        self.assertFalse(dangling.exists())
        other = self.dir / 'other.png'
        picture.rename(other)
        picture.symlink_to(other)
        self.assertIn('unverified', self.run_it('remove', 't1'))
        self.assertTrue(picture.is_symlink())
        self.assertTrue(other.exists())
        bar = picture.parent
        moved = self.dir / 'moved'
        bar.rename(moved)
        bar.symlink_to(moved, target_is_directory=True)
        self.run_it('add', 'liked', 'new', '--bar', '--picture', other, code=2)
        self.assertEqual(list(moved.iterdir()), [moved / picture.name])
        self.file.write_text(json.dumps(doc), encoding='utf-8')
        self.assertIn('unverified', self.run_it('forget', '--yes'))
        self.assertTrue(bar.is_symlink())
        self.assertTrue(other.exists())

    def test_a_failed_save_does_not_drop_a_picture_or_leave_a_new_copy(self):
        _, picture = self.add_picture()
        before = self.file.read_bytes()
        spec = importlib.util.spec_from_file_location('taste', SCRIPT)
        taste = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(taste)
        with mock.patch.object(taste, 'save', side_effect=OSError('save failed')):
            with self.assertRaisesRegex(OSError, 'save failed'):
                taste.discard(self.file, taste.load(self.file), [])
            with self.assertRaisesRegex(OSError, 'save failed'):
                taste.save_with_picture(self.file, taste.load(self.file), {}, self.dir / 'original.png')
        self.assertEqual(self.file.read_bytes(), before)
        self.assertEqual(list(picture.parent.iterdir()), [picture])

    def test_the_bar_is_set_only_by_judged_work(self):
        self.agree()
        self.run_it('add', 'rule', 'no neon', '--bar', code=2)
        self.run_it('add', 'liked', 'x', '--seen', 'y', code=2)
        self.run_it('add', 'liked', 'x', '--bar', '--picture', 'nowhere.png', code=2)

    def test_two_profiles_can_keep_the_same_picture_and_forget_one(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            first, second = root / 'one.json', root / 'two.json'
            env = {**os.environ, 'HOME': folder, 'USERPROFILE': folder, 'FRAMECORE_TASTE': str(first)}

            def run(*args, code=0):
                result = subprocess.run([sys.executable, '-B', str(SCRIPT), *args], capture_output=True,
                                        text=True, cwd=folder, env=env)
                self.assertEqual(result.returncode, code, result.stdout + result.stderr)
                return result.stdout

            source = root / 'still.png'
            source.write_bytes(b'original')
            bar = root / 'bar'
            bar.mkdir()
            neighbour = bar / 't1.png'
            neighbour.write_bytes(b'neighbour')
            copies = []
            for profile in (first, second):
                run('--file', profile, 'on', '--user-said', 'yes')
                run('--file', profile, 'add', 'liked', 'scene', '--bar', '--picture', source)
                note = json.loads(profile.read_text(encoding='utf-8'))['notes'][0]
                copies.append(bar / note['picture'])
            self.assertNotEqual(*copies)
            exported = root / 'out.json'
            run('export', exported)
            text = exported.read_text(encoding='utf-8')
            self.assertNotIn(copies[0].name, text)
            self.assertNotIn('_pictures', json.loads(text))
            self.assertNotIn('picture', json.loads(text)['notes'][0])
            run('forget', code=2)
            run('forget', '--y', code=2)
            self.assertTrue(first.exists() and copies[0].exists())
            run('forget', '--yes')
            self.assertFalse(first.exists())
            self.assertFalse(copies[0].exists())
            self.assertEqual(copies[1].read_bytes(), b'original')
            self.assertIn(str(copies[1]), run('--file', second, 'card'))
            run('--file', second, 'remove', 't1')
            self.assertFalse(copies[1].exists())
            self.assertEqual(neighbour.read_bytes(), b'neighbour')
            self.assertEqual(source.read_bytes(), b'original')


if __name__ == '__main__':
    unittest.main()
