#!/usr/bin/env python3
"""The project passport: shared file, locks, colours handed to the engines, comparison of a piece with it."""
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from unittest import mock
from pathlib import Path

FOLDER = Path(__file__).resolve().parents[1] / 'skills/pipeline-core/assets/passport'
SCRIPT = FOLDER / 'passport.py'
spec = importlib.util.spec_from_file_location('passport', SCRIPT)
passport = importlib.util.module_from_spec(spec)
spec.loader.exec_module(passport)


class PassportTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.dir = Path(self.temp.name)

    def run_it(self, *args, cwd=None, code=0):
        done = subprocess.run([sys.executable, str(SCRIPT), *args], cwd=cwd or self.dir, capture_output=True, text=True)
        self.assertEqual(done.returncode, code, done.stdout + done.stderr)
        return done.stdout + done.stderr

    def doc(self):
        return json.loads((self.dir / passport.NAME).read_text(encoding='utf-8'))

    def start(self):
        self.run_it('init', '--title', 'Światła portu', '--language', 'pl')
        self.run_it('set', 'look.colors', '{"ground": "#0b1420", "ink": "#f2ead8", "accent": "#e8a13a"}')
        self.run_it('set', 'idea.sentence', 'Latarnik gasi światło na jedną piosenkę.')

    def test_authorized_edit_still_needs_one_answer_per_copy_id(self):
        self.start()
        opening = {'id': 'open', 'text': 'Last Ferry Home', 'locked': True}
        end = {'id': 'end', 'text': 'See you tomorrow', 'locked': True}
        self.run_it('set', 'copy', json.dumps([opening, end]))
        before = self.doc()
        new = dict(end, text='Until tomorrow')
        draft = {'id': 'end', 'text': 'Old draft'}
        request = ['--user-said', 'Change the closing title to Until tomorrow']
        for rows in ([opening, new, draft], [new, draft], [opening, new, new]):
            self.assertIn('duplicate', self.run_it('set', 'copy', json.dumps(rows), *request, code=2))
            self.assertEqual(self.doc(), before)
        self.run_it('set', 'copy', json.dumps([opening, new]), *request)
        self.assertEqual(self.doc()['copy'], [opening, new])
        self.assertEqual(self.doc()['decisions'][-1]['choice'], request[-1])

    def test_duplicate_ids_in_an_imported_passport_are_reported_and_repairable(self):
        self.start()
        line = {'id': 'title', 'text': 'One'}
        rows = [line, dict(line, text='Two')]
        path = self.dir / passport.NAME
        path.write_text(json.dumps(dict(self.doc(), copy=rows)), encoding='utf-8')
        self.assertIn('duplicate copy id: title', self.run_it('check', code=1))
        self.run_it('set', 'copy', json.dumps([line]))
        self.run_it('add', 'copy', json.dumps(rows[1]), code=2)
        zero = dict(line, id=0)
        self.run_it('set', 'copy', json.dumps([zero, dict(zero, text='Other')]), code=2)
        self.run_it('check')

    def test_one_printed_id_cannot_name_two_different_lines(self):
        self.start()
        a, b = {'id': 0, 'text': 'July'}, {'id': '0', 'text': 'August'}
        self.run_it('add', 'copy', json.dumps(a))
        before = self.doc()
        for action, value in [('add', b), ('set', [a, b])]:
            with self.subTest(action=action):
                self.assertIn('duplicate copy id: 0', self.run_it(action, 'copy', json.dumps(value), code=2))
        self.assertEqual(self.doc(), before)
        errors, _ = passport.check(dict(before, copy=[a, b]), self.dir)
        self.assertIn('duplicate copy id: 0', errors)

    def test_example_is_valid(self):
        doc = passport.load(FOLDER / 'example.json')
        self.assertEqual(passport.check(doc, FOLDER)[0], [])
        self.assertIn('Harbour lights', passport.show(doc))

    def test_found_from_a_subfolder_and_never_doubled(self):
        self.start()
        deep = self.dir / 'film/scenes'
        deep.mkdir(parents=True)
        self.assertIn('Światła portu', self.run_it('show', cwd=deep))
        self.assertIn('already has a passport', self.run_it('init', '--title', 'Second', cwd=deep, code=2))

    def test_stale_handoff_cannot_undo_a_later_choice(self):
        self.start()
        path = self.dir / passport.NAME
        editor = passport.load(path)
        self.run_it('decide', 'Keep the lighthouse', '--lock', 'idea')
        before = path.read_bytes()
        editor['assets'] = [{'path': 'cue.wav'}]
        with self.assertRaisesRegex(passport.PassportError, 'revision'):
            passport.save(path, editor)
        self.assertEqual(editor['revision'], 3)
        for operation in [('set', 'sound.direction', 'dry'), ('add', 'assets', '{"path":"cue.wav"}'),
                          ('decide', 'Use dry sound')]:
            self.assertIn('revision', self.run_it('--expect-revision', '3', *operation, code=2))
        self.assertEqual(path.read_bytes(), before)
        self.run_it('--file', str(path), '--expect-revision', '4', 'add', 'assets', '{"path":"cue.wav"}')
        self.assertEqual(self.doc()['locked'], ['idea'])
        self.assertEqual(self.doc()['revision'], 5)

    def test_only_one_writer_can_pass_the_revision_check(self):
        self.start()
        path = self.dir / passport.NAME
        a, b = passport.load(path), passport.load(path)
        a['sound'] = {'direction': 'quiet'}
        b['sound'] = {'direction': 'loud'}
        replace = passport.os.replace

        def interleave(src, dest):
            with self.assertRaisesRegex(passport.PassportError, 'busy'):
                passport.save(path, b)
            replace(src, dest)

        with mock.patch.object(passport.os, 'replace', interleave):
            passport.save(path, a)
        self.assertEqual(self.doc()['sound'], a['sound'])
        self.assertEqual(list(self.dir.iterdir()), [path])

    def test_failed_save_leaves_original_revision_and_releases_writer(self):
        self.start()
        path = self.dir / passport.NAME
        doc = passport.load(path)
        with mock.patch.object(passport.os, 'replace', side_effect=OSError('disk full')):
            with self.assertRaises(OSError):
                passport.save(path, doc)
        self.assertEqual(doc, self.doc())
        passport.save(path, doc)
        self.assertEqual(self.doc()['revision'], 4)
        self.assertEqual(list(self.dir.iterdir()), [path])

    def test_shown_appends_every_round_once_without_changing_choices(self):
        self.start()
        self.run_it('decide', 'Keep the lighthouse', '--lock', 'idea')
        self.run_it('set', 'project.shown_ideas', '["Two ships exchange signals"]')
        before = self.doc()
        first, second = 'Światło wraca z morza', 'A storm interrupts the count'
        self.run_it('shown', first, second, first)
        self.run_it('shown', '  ' + first, second)
        deep = self.dir / 'boards'
        deep.mkdir()
        self.run_it('shown', 'A bell replaces the beam', cwd=deep)
        after = self.doc()
        self.assertEqual(after['revision'], before['revision'] + 2)
        self.assertEqual(after['project']['shown_ideas'],
                         ['Two ships exchange signals', first, second, 'A bell replaces the beam'])
        for part in ('idea', 'decisions', 'locked'):
            self.assertEqual(after[part], before[part])
        self.assertIn(first, self.run_it('show'))

    def test_shown_does_not_create_overwrite_or_bypass_a_lock(self):
        self.run_it('shown', 'Sketch', code=2)
        self.assertFalse((self.dir / passport.NAME).exists())
        self.start()
        self.run_it('shown', 'Sketch', '  ', code=2)
        self.assertNotIn('shown_ideas', self.doc()['project'])
        for bad in ('"older idea"', '[1]'):
            self.run_it('set', 'project.shown_ideas', bad)
            before = self.doc()
            self.run_it('shown', 'Sketch', code=2)
            self.assertEqual(self.doc(), before)
        self.run_it('set', 'project.shown_ideas', '["Older idea"]')
        for lock in ('project.shown_ideas', 'project'):
            self.run_it('decide', 'Keep this list', '--lock', lock)
            before = self.doc()
            self.assertIn('locked', self.run_it('shown', 'Sketch', code=2))
            self.assertEqual(self.doc(), before)

    def test_locked_words_survive_list_edits_and_cannot_be_shadowed(self):
        self.start()
        title = {'id': 't', 'text': 'Harbour', 'locked': True}
        self.run_it('add', 'copy', json.dumps(title))
        before = self.doc()
        for rows in ([], [dict(title, text='Port')], [dict(title, locked=False)],
                     [dict(title, id='x')], [title, {'id': 't', 'text': 'Other'}]):
            self.run_it('set', 'copy', json.dumps(rows), code=2)
        self.run_it('add', 'copy', '{"id":"t","text":"Other"}', code=2)
        self.run_it('set', 'copy', '[]', '--user-said', '   ', code=2)
        self.assertEqual(self.doc(), before)
        self.run_it('add', 'copy', '{"id":"end","text":"Draft"}')
        self.run_it('set', 'copy', json.dumps([{'id': 'end', 'text': 'New'}, title]))
        self.assertEqual(self.doc()['copy'][1], title)
        self.run_it('set', 'copy', '[]', '--user-said', 'Remove both lines')
        self.assertEqual(self.doc()['copy'], [])
        self.assertEqual(self.doc()['decisions'][-1]['choice'], 'Remove both lines')

    def test_locked_words_without_an_id_remain_protected(self):
        self.start()
        self.run_it('add', 'copy', '{"text":"Stay","locked":true}')
        self.run_it('set', 'copy', '[]', code=2)
        self.run_it('add', 'copy', '{"text":"More"}')

    def test_show_identifies_an_inherited_passport_without_leaking_the_local_root(self):
        self.start()
        child = self.dir / 'next-client'
        child.mkdir()
        out = self.run_it('show', cwd=child)
        self.assertIn('../' + passport.NAME, out)
        self.assertNotIn(str(self.dir), out)
        self.run_it('--file', passport.NAME, 'init', '--title', 'New job', cwd=child)
        out = self.run_it('show', cwd=child)
        self.assertIn('New job', out)
        self.assertNotIn('../', out)
        self.assertEqual(self.doc()['revision'], 3)

    def test_user_lock_holds_in_both_directions(self):
        self.start()
        self.run_it('decide', 'Kierunek 2', '--about', 'idea', '--lock', 'idea', '--lock', 'look.colors')
        for where, value in (('idea.sentence', 'x'), ('look', '{}'), ('look.colors.accent', '#ffffff')):
            self.assertIn('locked by the user', self.run_it('set', where, value, code=2))
        self.run_it('set', 'look.movement', 'slow')
        self.run_it('set', 'look.colors.accent', '#d7262b', '--user-said', 'daj czerwony')
        self.assertEqual(self.doc()['look']['colors']['accent'], '#d7262b')
        self.assertEqual(self.doc()['decisions'][-1]['choice'], 'daj czerwony')

    def test_plugin_cannot_lock_and_empty_field_cannot_be_locked(self):
        self.start()
        self.assertIn('only a decision of the user', self.run_it('decide', 'x', '--by', 'framemotion', '--lock', 'idea', code=2))
        self.assertIn('locked field is empty', self.run_it('decide', 'x', '--lock', 'sound', code=2))
        self.assertNotIn('decisions', self.doc())

    def test_look_matches_the_film_plan(self):
        self.start()
        out = json.loads(self.run_it('look'))
        self.assertEqual(out['arg'], '#0b1420,#f2ead8,#e8a13a')
        self.assertEqual(set(out['look']), {'ground', 'ink', 'accent'})

    def test_change_one_approved_line_by_id_preserves_every_other_field(self):
        self.start()
        a = {'id': 'open', 'text': 'Harbour', 'locked': True}
        b = {'id': 'end.en', 'text': 'See you tomorrow', 'locked': True, 'start': 27}
        self.run_it('set', 'copy', json.dumps([a, b]))
        before = self.doc()
        self.run_it('set', 'copy.end.en.text', 'Until tomorrow', code=2)
        self.run_it('set', 'copy.1.text', 'Until tomorrow', '--user-said', 'End title', code=2)
        self.assertEqual(self.doc(), before)
        self.run_it('set', 'copy.end.en.text', 'Until tomorrow', '--user-said', 'Just the closing line')
        doc = self.doc()
        self.assertEqual(doc['copy'], [a, dict(b, text='Until tomorrow')])
        self.assertEqual(doc['decisions'][-1]['choice'], 'Just the closing line')
        self.assertEqual(doc['revision'], before['revision'] + 1)

    def test_named_line_never_coerces_copy_or_guesses_between_ids(self):
        self.start()
        a = {'id': 0, 'text': 'April'}
        self.run_it('add', 'copy', json.dumps(a))
        self.run_it('set', 'copy.0.text', '2028')
        self.assertEqual(self.doc()['copy'], [dict(a, text='2028')])
        self.run_it('decide', 'Keep wording', '--lock', 'copy')
        self.run_it('set', 'copy.0.text', '2029', code=2)
        path = self.dir / passport.NAME
        path.write_text(json.dumps(dict(self.doc(), copy=[a, dict(a, id='0')])), encoding='utf-8')
        self.run_it('set', 'copy.0.text', '2029', '--user-said', 'Change April', code=2)

    def test_compare_names_foreign_colours_and_missing_words(self):
        self.start()
        self.run_it('add', 'copy', '{"id": "t", "text": "Światła portu", "locked": true}')
        good = self.dir / 'plan.json'
        good.write_text(json.dumps({'look': {'ground': '#0B1420', 'accent': '#e8a13a'}, 'words': 'Światła portu'}), encoding='utf-8')
        self.assertIn('follows the passport', self.run_it('compare', 'plan.json'))
        (self.dir / 'page.html').write_text('<style>body{background:#0b1420;color:#f00}</style><h1>Światła <b>miasta</b></h1>', encoding='utf-8')
        out = self.run_it('compare', 'page.html', code=1)
        for part in ('#ff0000', 'accent #e8a13a is not used', 'locked words not found'):
            self.assertIn(part, out)

    def test_compare_reads_escaped_words_and_rgb_colours(self):
        self.start()
        self.run_it('add', 'copy', '{"id": "t", "text": "Kawa & ciasto", "locked": true}')
        page = self.dir / 'page.html'
        page.write_text('<style>body{background:rgb(11, 20, 32);color:rgb(232 161 58)}</style><h1>Kawa &amp; ciasto</h1>', encoding='utf-8')
        self.assertIn('follows the passport', self.run_it('compare', 'page.html'))
        page.write_text('<style>body{background:#0b1420;color:#e8a13a;border-color:rgb(255,0,0);fill:hsl(10 50% 50%)}</style>Kawa &amp; ciasto', encoding='utf-8')
        out = self.run_it('compare', 'page.html', code=1)
        self.assertIn('#ff0000', out)
        self.assertIn('compare them by eye', out)

    def test_hand_edited_file_gets_a_plain_message(self):
        self.start()
        good = self.doc()
        for change, words in (({'revision': 'two'}, 'whole number'), ({'locked': [{'a': 1}]}, 'list of field names')):
            (self.dir / passport.NAME).write_text(json.dumps({**good, **change}), encoding='utf-8')
            self.assertIn(words, self.run_it('show', code=2))
        (self.dir / passport.NAME).write_text(json.dumps({**good, 'copy': [{'id': 't', 'locked': True}]}), encoding='utf-8')
        (self.dir / 'page.html').write_text('<p style="background:#0b1420;color:#e8a13a">x</p>', encoding='utf-8')
        self.assertNotIn('Traceback', self.run_it('compare', 'page.html'))

    def test_check_reports_errors_and_warnings(self):
        self.start()
        self.run_it('set', 'look.colors.ink', '#10202f')
        self.run_it('add', 'assets', '{"path": "missing.jpg"}')
        out = self.run_it('check')
        for part in ('contrast', 'not on disk', 'no licence'):
            self.assertIn(part, out)
        self.run_it('set', 'look.colors.ink', 'cream')
        self.assertIn('ERROR look.colors.ink', self.run_it('check', code=1))

    def test_unknown_fields_survive_and_broken_file_is_not_replaced(self):
        self.start()
        doc = self.doc()
        doc['later_field'] = {'a': 1}
        (self.dir / passport.NAME).write_text(json.dumps(doc), encoding='utf-8')
        self.run_it('set', 'sound.direction', 'dry')
        self.assertEqual(self.doc()['later_field'], {'a': 1})
        (self.dir / passport.NAME).write_text('{', encoding='utf-8')
        self.run_it('set', 'sound.direction', 'wet', code=2)
        self.assertEqual((self.dir / passport.NAME).read_text(encoding='utf-8'), '{')


if __name__ == '__main__':
    unittest.main()
