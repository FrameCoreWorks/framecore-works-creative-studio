"""Trial frames: a sheet appears only when every direction has a concrete wow moment and its own picture."""
import contextlib
import importlib.util
import io
import json
import pathlib
import tempfile
import unittest

TOOL = pathlib.Path(__file__).resolve().parents[1] / 'skills/pipeline-core/assets/trial-frames/frames.py'
spec = importlib.util.spec_from_file_location('trial_frames', TOOL)
frames = importlib.util.module_from_spec(spec)
spec.loader.exec_module(frames)


def run(*args):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = frames.main([str(a) for a in args])
    return code, out.getvalue() + err.getvalue()


class TrialFrames(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = pathlib.Path(tmp.name) / 'próba 1'

    def fill(self, frame='9:16', count=3):
        self.assertEqual(run('init', self.folder, '--frame', frame, '--count', count)[0], 0)
        data = json.loads((self.folder / 'frames.json').read_text(encoding='utf-8'))
        for number, item in enumerate(data['directions'], 1):
            item.update(name=f'Kierunek {number}', wow=f'Drzwi numer {number} otwierają się na morze', at=f'0:0{number}', swap=f'Drzwi {number} są tylko tu', breaks='Zawsze widać produkt' if number == 2 else '')
            (self.folder / item['file']).write_text(f'<body style="background:hsl({number * 90} 80% 40%)"><h1>{number}</h1>', encoding='utf-8')
        self.save(data)
        return data

    def save(self, data):
        (self.folder / 'frames.json').write_text(json.dumps(data), encoding='utf-8')

    def refused(self, data, text):
        self.save(data)
        code, out = run('sheet', self.folder)
        self.assertEqual(code, 1, out)
        self.assertIn(text, out)
        self.assertFalse((self.folder / 'sheet.png').exists())

    def test_an_empty_start_is_not_ready(self):
        run('init', self.folder)
        code, out = run('sheet', self.folder)
        self.assertEqual(code, 1)
        self.assertEqual(out.count('no wow moment'), 3)
        self.assertEqual(out.count('still the empty page'), 3)

    def test_init_never_overwrites(self):
        self.fill()
        self.assertEqual(run('init', self.folder)[0], 2)
        (self.folder / 'frames.json').unlink()
        self.assertEqual(run('init', self.folder)[0], 2)

    def test_the_wow_moment_must_be_concrete_short_and_its_own(self):
        data = self.fill()
        for value, text in (('', 'no wow moment'), ('Spektakularne odsłonięcie', 'praises'), ('a' * 141, '141 characters'),
                            ('drzwi numer 2 otwierają się na morze', 'the same wow moment')):
            changed = json.loads(json.dumps(data))
            changed['directions'][0]['wow'] = value
            self.refused(changed, text)

    def test_every_direction_answers_the_logo_swap(self):
        data = self.fill()
        for change, text in (({'swap': ''}, 'no answer to the logo swap'), ({'swap': 'drzwi 2 są tylko tu'}, 'the same answer')):
            changed = json.loads(json.dumps(data))
            changed['directions'][0 if not change['swap'] else 2].update(change)
            self.refused(changed, text)
        data['directions'][0]['swap'] = ''
        data['ask'] = 'what the shop does that others do not'
        self.assertEqual(frames.problems(self.folder, data), [])

    def test_exactly_one_direction_is_wild(self):
        data = self.fill()
        data['directions'][0]['breaks'] = 'Zawsze ktoś się uśmiecha'
        self.refused(data, '2 wild directions (1, 2)')
        for item in data['directions']:
            item['breaks'] = ''
        self.refused(data, 'no wild direction')
        data['wild'] = False
        data['directions'][0]['breaks'] = 'Hidden product'
        self.refused(data, 'safe-only sheet')
        data['directions'][0]['breaks'] = ''
        self.assertEqual(frames.problems(self.folder, data), [])

    def test_a_missing_repeated_or_remote_picture_is_refused(self):
        data = self.fill()
        first, second = (self.folder / data['directions'][i]['file'] for i in (0, 1))
        original = first.read_text(encoding='utf-8')
        first.write_text(second.read_text(encoding='utf-8'), encoding='utf-8')
        self.refused(data, 'the same picture as 1')
        for remote in ('<img src="https://example.com/a.png">', '<style>@import "//example.com/a.css"</style>',
                       '<p style="background:url(http://example.com/a.png)">'):
            first.write_text(original + remote, encoding='utf-8')
            self.refused(data, 'loads something from the network')
        first.write_text(original + '<svg xmlns="http://www.w3.org/2000/svg"></svg><a href="https://example.com">x</a>', encoding='utf-8')
        self.assertEqual(frames.problems(self.folder, data), [])
        first.unlink()
        self.refused(data, 'no picture')

    def test_bad_input_is_an_error_not_a_crash(self):
        self.assertEqual(run('sheet', self.folder)[0], 2)
        data = self.fill()
        for change in ({'frame': '3:1'}, {'directions': data['directions'][:1]}, {'directions': ['x', 'y']}):
            self.save({**data, **change})
            self.assertEqual(run('sheet', self.folder)[0], 2)

    @unittest.skipUnless(frames.find_browser(), 'no Chrome or Chromium')
    def test_the_sheet_is_drawn_at_the_frame_size(self):
        self.fill()
        code, out = run('sheet', self.folder)
        self.assertEqual(code, 0, out)
        self.assertEqual(frames.png_size(self.folder / 'frame-1.png'), (1080, 1920))
        width, height = frames.png_size(self.folder / 'sheet.png')
        self.assertGreater(width, 1500)
        self.assertGreater(height, 1000)


if __name__ == '__main__':
    unittest.main()
