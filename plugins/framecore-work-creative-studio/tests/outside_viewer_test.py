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
        self.assertIn('stayed to the end', self.answered(leave=None)[1])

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
        self.assertNotIn('Start ONE', text)
        self.assertIn('explicit team choice and crew cost approval', text)
        task = (view / 'task.txt').read_text(encoding='utf-8')
        for secret in ('parasole', 'klient', 'umbrella', str(self.folder)):
            self.assertNotIn(secret, task + str(view))
        self.assertEqual(run('report', self.record)[0], 2)
        self.assertEqual(run('look', film, '--meant', 'other', '--record', self.record)[0], 2)


if __name__ == '__main__':
    unittest.main()
