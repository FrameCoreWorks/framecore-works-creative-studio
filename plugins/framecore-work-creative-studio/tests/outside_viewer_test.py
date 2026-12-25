"""Outside viewer: the viewer's folder gives nothing away, and the report sets what was meant beside what was seen."""
import contextlib
import importlib.util
import io
import json
import pathlib
import shutil
import subprocess
import tempfile
import unittest

TOOL = pathlib.Path(__file__).resolve().parents[1] / 'skills/pipeline-core/assets/outside-viewer/viewer.py'
spec = importlib.util.spec_from_file_location('outside_viewer', TOOL)
viewer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(viewer)
READY = bool(shutil.which('ffmpeg') and shutil.which('ffprobe') and importlib.util.find_spec('PIL'))
SEEN = {'first_seconds': 'a red screen', 'story': 'colours change', 'about': "I don't know", 'wants': '', 'leave': {'second': 2.5, 'why': 'nothing happens'},
        'weak': [{'second': 1, 'why': 'still'}], 'unclear': ['the sign at 3 s'], 'seen_before': '', 'remember': 'the red'}


def run(*args):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = viewer.main([str(a) for a in args])
    return code, out.getvalue() + err.getvalue()


class OutsideViewer(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = pathlib.Path(tmp.name)
        self.record = self.folder / 'record.json'

    def answered(self, **change):
        view = self.folder / 'view'
        view.mkdir(exist_ok=True)
        self.record.write_text(json.dumps({'schema': viewer.SCHEMA, 'film': 'f', 'seconds': 5.0, 'meant': 'the shop mends umbrellas', 'folder': str(view)}), encoding='utf-8')
        (view / 'answer.json').write_text(json.dumps({**SEEN, **change}), encoding='utf-8')
        return run('report', self.record)

    def test_moments_are_dense_at_the_start_and_reach_the_end(self):
        opening, rest = viewer.moments(15)
        self.assertEqual((opening[0], opening[-1], rest[0]), (0, 2.75, 3))
        self.assertGreater(rest[-1], 14.4)
        self.assertLessEqual(sum(map(len, viewer.moments(3600))), viewer.MOST + 2)
        self.assertGreater(viewer.moments(3600)[1][-1], 3590)
        self.assertTrue(viewer.moments(1)[0])

    def test_report_puts_meant_beside_understood(self):
        code, text = self.answered()
        self.assertEqual(code, 0, text)
        self.assertLess(text.index('mends umbrellas'), text.index('colours change'))
        self.assertIn('Would leave: 2.5 s: nothing happens', text)
        self.assertIn('no shift reported', self.answered(leave=None)[1])
        self.assertIn('Would leave: unknown', self.answered(leave='unknown')[1])
        self.assertIn('Historical only', text)
        for change in ({'leave': False}, {'leave': 0}, {'leave': {}}, {'story': ' '}, {'about': []}, {'weak': 1}):
            self.assertEqual(self.answered(**change)[0], 2)

    def test_an_answer_that_cannot_be_true_is_refused(self):
        self.assertEqual(self.answered(leave={'second': 40, 'why': 'x'})[0], 2)
        self.assertEqual(self.answered(leave={'second': 2})[0], 2)
        self.record.unlink()
        self.assertEqual(run('report', self.record)[0], 2)

    @unittest.skipUnless(READY, 'needs ffmpeg and Pillow')
    def test_the_viewers_folder_gives_nothing_away(self):
        film = self.folder / 'parasole-klient.mp4'
        subprocess.run(['ffmpeg', '-v', 'error', '-f', 'lavfi', '-i', 'testsrc=size=180x320:rate=10:duration=4', '-pix_fmt', 'yuv420p', str(film)], check=True)
        code, text = run('look', film, '--meant', 'Bring your umbrella', '--record', self.record)
        self.assertEqual(code, 0, text)
        view = pathlib.Path(json.loads(self.record.read_text(encoding='utf-8'))['folder'])
        self.addCleanup(shutil.rmtree, view, True)
        self.assertEqual(sorted(p.name for p in view.iterdir()), ['1.png', '2.png', 'task.txt'])
        task = (view / 'task.txt').read_text(encoding='utf-8')
        for secret in ('parasole', 'klient', 'umbrella', str(self.folder)):
            self.assertNotIn(secret, task + str(view))
        self.assertEqual(run('report', self.record)[0], 2)
        self.assertNotIn('Start ONE', text)
        self.assertIn('explicit team choice and crew cost approval', text)
        self.assertNotIn('most videos', task)
        data = json.loads(self.record.read_text())
        answer = view / 'answer.json'
        answer.write_text(json.dumps({**SEEN, 'view': 'different'}))
        self.assertEqual(run('report', self.record)[0], 2)
        answer.write_text(json.dumps({**SEEN, 'view': data['view']}))
        self.assertEqual(run('report', self.record)[0], 0)
        extra = view / 'words.txt'
        extra.write_text('A transcript added after the viewing was prepared')
        self.assertIn('changed', run('report', self.record)[1])
        extra.unlink()
        for source in (view / '1.png', view / 'task.txt', film):
            original = source.read_bytes()
            source.write_bytes(b'changed')
            self.assertIn('changed', run('report', self.record)[1])
            source.write_bytes(original)
        self.assertEqual(run('look', film, '--meant', 'other', '--record', self.record)[0], 2)


if __name__ == '__main__':
    unittest.main()
