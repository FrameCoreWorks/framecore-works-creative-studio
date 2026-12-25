"""Clip review sheet (video-prompt-architect/scripts/clip_review.py): measured clips checked against the shot plan."""
import importlib.util
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest

PLUGIN = pathlib.Path(__file__).resolve().parent.parent
TOOL = PLUGIN / 'skills/video-prompt-architect/scripts/clip_review.py'
READY = shutil.which('ffmpeg') and shutil.which('ffprobe') and importlib.util.find_spec('PIL')


def clip(folder, name, size, seconds, fps, audio=False):
    path = pathlib.Path(folder, name)
    command = ['ffmpeg', '-v', 'error', '-f', 'lavfi', '-i', f'testsrc2=size={size}:rate={fps}:duration={seconds}']
    if audio:
        command += ['-f', 'lavfi', '-i', f'sine=frequency=440:duration={seconds}', '-shortest']
    subprocess.run(command + ['-pix_fmt', 'yuv420p', str(path)], check=True)
    return path


@unittest.skipUnless(READY, 'ffmpeg, ffprobe and Pillow are needed')
class Review(unittest.TestCase):
    def test_fractional_fps_is_compared_before_display_rounding(self):
        with tempfile.TemporaryDirectory() as temp:
            path = clip(temp, 'a.mp4', '160x90', 1, '30000/1001')
            for i, (fps, status) in enumerate((('30000/1001', 0), ('2997/100', 1), ('29.97', 0), ('30/0', 2))):
                with self.subTest(fps=fps):
                    result = subprocess.run([sys.executable, str(TOOL), str(path), '--fps', fps, '--out-dir', str(pathlib.Path(temp, str(i)))],
                                            capture_output=True, text=True, timeout=120)
                    self.assertEqual(result.returncode, status, result.stderr)

    def test_clips_are_measured_and_checked_against_the_plan(self):
        with tempfile.TemporaryDirectory() as temp:
            plan = pathlib.Path(temp, 'plan.json')
            plan.write_text(json.dumps({'shots': [{'id': 'S01', 'start_s': 0, 'end_s': 2}, {'id': 'S02', 'start_s': 2, 'end_s': 4}]}), encoding='utf-8')
            clips = [clip(temp, 'S01_take2.mp4', '360x640', 2, 30, audio=True), clip(temp, 'S02.mp4', '640x360', 1, 25), clip(temp, 'extra.mp4', '360x640', 1, 30)]
            done = subprocess.run([sys.executable, '-B', str(TOOL), *map(str, clips), '--plan', str(plan), '--aspect', '9:16', '--fps', '30', '--out-dir', str(pathlib.Path(temp, 'review'))],
                                  capture_output=True, text=True, timeout=300)
            self.assertEqual(done.returncode, 1, done.stderr)
            review = json.loads(pathlib.Path(temp, 'review', 'review.json').read_text(encoding='utf-8'))
            first, second, third = review['clips']
            self.assertTrue(review['temporal'].startswith('UNVERIFIED'))
            self.assertEqual((first['shot'], first['findings']), ('S01', []))
            self.assertEqual((first['measured']['frames'], first['measured']['fps'], first['measured']['audio']), (60, 30.0, True))
            self.assertEqual(second['shot'], 'S02')
            self.assertEqual(second['findings'], ['shorter than its shot: 1.0 s for 2 s', 'frame 640 x 360 is not 9:16', '25.0 fps, not 30'])
            self.assertEqual(third['findings'], ['no shot ID from the plan in its file name'])
            from PIL import Image
            with Image.open(pathlib.Path(temp, 'review', 'contact-sheet.png')) as sheet:
                self.assertEqual(sheet.height, 3 * (240 + 28) + 14)

    def test_a_short_shot_id_never_claims_a_longer_one(self):
        with tempfile.TemporaryDirectory() as temp:
            plan = pathlib.Path(temp, 'plan.json')
            plan.write_text(json.dumps({'shots': [{'id': 'S1', 'start_s': 0, 'end_s': 1}, {'id': 'S10', 'start_s': 1, 'end_s': 2}]}), encoding='utf-8')
            clips = [clip(temp, 'S10.mp4', '360x640', 1, 30), clip(temp, 'spot_S1_v2.mp4', '360x640', 1, 30)]
            subprocess.run([sys.executable, '-B', str(TOOL), *map(str, clips), '--plan', str(plan), '--out-dir', str(pathlib.Path(temp, 'review'))],
                           capture_output=True, text=True, timeout=300)
            review = json.loads(pathlib.Path(temp, 'review', 'review.json').read_text(encoding='utf-8'))
            self.assertEqual(sorted(c['shot'] for c in review['clips']), ['S1', 'S10'])

    def test_without_a_plan_clips_are_only_measured(self):
        with tempfile.TemporaryDirectory() as temp:
            path = clip(temp, 'a.mp4', '320x320', 1, 24)
            done = subprocess.run([sys.executable, '-B', str(TOOL), str(path), '--out-dir', str(pathlib.Path(temp, 'r'))], capture_output=True, text=True, timeout=120)
            self.assertEqual(done.returncode, 0, done.stderr)
            again = subprocess.run([sys.executable, '-B', str(TOOL), str(path), '--out-dir', str(pathlib.Path(temp, 'r'))], capture_output=True, text=True, timeout=120)
            self.assertEqual(again.returncode, 2)
            self.assertIn('output folder exists', again.stderr)

    def test_a_hazy_start_sound_and_a_wrong_first_frame_are_found(self):
        with tempfile.TemporaryDirectory() as temp:
            source = clip(temp, 'raw.mp4', '320x180', 2, 25, audio=True)
            # The first 6 frames blurred and darkened, as a generator "spinning up" from a still.
            hazy = pathlib.Path(temp, 'S01.mp4')
            subprocess.run(['ffmpeg', '-v', 'error', '-i', str(source), '-vf', "gblur=sigma=12:enable='lt(n,6)',eq=brightness=-0.15:enable='lt(n,6)'",
                            '-c:a', 'copy', '-pix_fmt', 'yuv420p', str(hazy)], check=True)
            approved = pathlib.Path(temp, 'approved.png')
            subprocess.run(['ffmpeg', '-v', 'error', '-f', 'lavfi', '-i', 'color=c=red:size=320x180', '-frames:v', '1', str(approved)], check=True)
            same = pathlib.Path(temp, 'same.png')
            subprocess.run(['ffmpeg', '-v', 'error', '-i', str(source), '-frames:v', '1', str(same)], check=True)
            plan = pathlib.Path(temp, 'plan.json')
            plan.write_text(json.dumps({'shots': [{'id': 'S01', 'start_s': 0, 'end_s': 2, 'start_frame': 'approved.png'},
                                                  {'id': 'S02', 'start_s': 2, 'end_s': 4, 'start_frame': 'same.png'}]}), encoding='utf-8')
            clean = pathlib.Path(temp, 'S02.mp4')
            subprocess.run(['ffmpeg', '-v', 'error', '-i', str(source), '-an', '-c:v', 'copy', str(clean)], check=True)
            done = subprocess.run([sys.executable, '-B', str(TOOL), str(hazy), str(clean), '--plan', str(plan), '--expect-silent', '--out-dir', str(pathlib.Path(temp, 'r'))],
                                  capture_output=True, text=True, timeout=300)
            self.assertEqual(done.returncode, 1, done.stderr)
            first, second = json.loads(pathlib.Path(temp, 'r', 'review.json').read_text(encoding='utf-8'))['clips']
            self.assertIn('sound track present: strip the generator sound before the edit', first['findings'])
            self.assertEqual(first['start']['trim_frames'], 6)
            self.assertIn('hazy or dark start: trim the first 6 frames', first['findings'])
            self.assertTrue(any(f.startswith('first frame differs from the approved start frame') for f in first['findings']))
            self.assertEqual(second['findings'], [])
            self.assertEqual(second['start']['trim_frames'], 0)
            self.assertLessEqual(second['start_frame_difference'], 12)
            self.assertEqual(second['measured']['pix_fmt'], 'yuv420p')


if __name__ == '__main__':
    unittest.main(verbosity=1)
