"""Prompt records (pipeline-core/assets/prompt-record): checks and per-model compilation of image and video planning records."""
import copy
import importlib.util
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

PLUGIN = pathlib.Path(__file__).resolve().parent.parent
TOOL = PLUGIN / 'skills/pipeline-core/assets/prompt-record/prompt_record.py'
spec = importlib.util.spec_from_file_location('prompt_record', TOOL)
pr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pr)


class ImageRecords(unittest.TestCase):
    def setUp(self):
        self.r = copy.deepcopy(pr.EXAMPLES['image'])

    def test_worked_layout_compiles_to_the_printed_ideogram_prompt(self):
        guide = PLUGIN / 'skills/image-prompt-architect/references/structured-image-prompts.md'
        examples = [json.loads(part.split('```')[0]) for part in guide.read_text(encoding='utf-8').split('```json\n')[1:]]
        record = next(item for item in examples if item.get('kind') == 'image')
        expected = next(item for item in examples if 'high_level_description' in item)
        self.assertEqual(pr.check(record, 'ideogram'), ([], []))
        self.assertEqual(json.loads(pr.compile_ideogram(record)), expected)
        lines = expected['compositional_deconstruction']['elements']
        self.assertEqual([item['text'] for item in lines if item['type'] == 'text'], ['ALLER', 'RETOUR'])

    def test_example_is_clean(self):
        self.assertEqual(pr.check(self.r), ([], []))

    def test_ideogram_output_follows_the_documented_schema(self):
        out = json.loads(pr.compile_ideogram(self.r))
        self.assertEqual(list(out)[0], 'high_level_description')
        els = out['compositional_deconstruction']['elements']
        self.assertIn('background', out['compositional_deconstruction'])
        self.assertTrue(all(e['type'] in ('obj', 'text') for e in els))
        self.assertEqual([e['text'] for e in els if e['type'] == 'text'], ['JAZZ NAD WISŁĄ', '12.07 · 20:00'])
        self.assertFalse('photo' in out['style_description'] and 'art_style' in out['style_description'])

    def test_exact_text_is_kept_verbatim_in_every_target(self):
        for f in (pr.compile_ideogram, pr.compile_flux2, pr.compile_image_prose):
            self.assertIn('JAZZ NAD WISŁĄ', f(self.r))

    def test_flux2_keeps_its_fields_and_warns_about_negatives(self):
        out = json.loads(pr.compile_flux2(self.r))
        self.assertEqual(out['scene'], self.r['summary'])
        self.assertTrue(set(out) <= {'scene', 'subjects', 'style', 'color_palette', 'lighting', 'mood', 'background', 'composition', 'camera', 'text'})
        self.r['avoid'] = ['blurry text']
        self.assertTrue(any('no negative prompt' in w for w in pr.check(self.r, 'flux2')[1]))

    def test_errors_are_found(self):
        self.r['style']['photo'] = 'shot on 35 mm'
        self.r['subjects'][0]['bbox'] = [900, 0, 100, 500]
        self.r['color_palette'] = ['#000000'] * 17
        self.r['summary'] = ''
        errors = pr.check(self.r)[0]
        self.assertEqual(len(errors), 4, errors)

    def test_settings_in_prose_are_flagged(self):
        self.r['composition'] += ', 16:9'
        self.assertTrue(any('params' in w for w in pr.check(self.r)[1]))


class VideoRecords(unittest.TestCase):
    def setUp(self):
        self.r = copy.deepcopy(pr.EXAMPLES['video'])

    def test_example_is_clean(self):
        self.assertEqual(pr.check(self.r), ([], []))

    def test_gaps_and_wrong_total_are_errors(self):
        self.r['shots'][1]['start_s'] = 5
        self.r['shots'][1]['end_s'] = 9
        errors = pr.check(self.r)[0]
        self.assertTrue(any('gaps' in e for e in errors) and any('duration_s' in e for e in errors), errors)

    def test_kling_limits(self):
        self.r['settings']['duration_s'] = 20
        self.r['shots'][1]['end_s'] = 20
        self.assertTrue(any('3 to 15 s' in e for e in pr.check(self.r, 'kling')[0]))

    def test_unknown_speaker_and_long_dialogue(self):
        self.r['shots'][1]['dialogue'][0]['speaker'] = 'customer'
        self.assertTrue(any('not in subjects' in e for e in pr.check(self.r)[0]))
        r = copy.deepcopy(pr.EXAMPLES['video'])
        r['shots'][1]['dialogue'][0]['line'] = ' '.join(['word'] * 20)
        self.assertTrue(any('too long to sync' in w for w in pr.check(r)[1]))

    def test_kling_payload_fields_and_durations(self):
        out = json.loads(pr.compile_video(self.r, 'kling'))
        self.assertTrue(out['multi_shot'])
        self.assertEqual(out['shot_type'], 'customize')
        self.assertEqual([s['duration'] for s in out['multi_prompt']], [4, 4])
        self.assertEqual(sum(s['duration'] for s in out['multi_prompt']), out['duration'])
        self.assertEqual(out['aspect_ratio'], '9:16')

    def test_identity_anchors_repeat_and_sora_blocks(self):
        sora = pr.compile_video(self.r, 'sora')
        for block in ('Cinematography:', 'Actions:', 'Dialogue:', 'Background Sound:'):
            self.assertIn(block, sora)
        self.assertIn('short grey hair', sora)
        stamps = pr.compile_video(self.r, 'timestamps')
        self.assertIn('[00:00-00:04]', stamps)
        self.assertNotIn('{', pr.compile_video(self.r, 'prose'))

    def test_a_silent_subject_and_the_handoff_survive_both_video_formats(self):
        self.r.update(subjects=[{'id': 'porter', 'anchors': ['square lapel pin', 'ecru tunic']}],
                      references=[{'id': 'private/path', 'label': '@Image1', 'role': 'identity only'}],
                      end_frame='one corner still free')
        self.r['shots'] = [{'start_s': 0, 'end_s': 4, 'action': 'aX-5 slips from the pocket',
                            'camera_move': ['pan right', 'settle'], 'sfx': 'one click'},
                           {'start_s': 4, 'end_s': 8, 'transition_in': 'cut on contact',
                            'beats': ['it catches on the pin', 'it stops']}]
        for target in ('prose', 'timestamps'):
            out = pr.compile_video(self.r, target)
            for detail in ('@Image1', 'identity only', 'square lapel pin', 'ecru tunic', 'aX-5', 'pan right',
                           'settle', 'one click', 'cut on contact', 'it catches', 'it stops', 'one corner still free'):
                self.assertIn(detail, out)
            self.assertNotIn('private/path', out)
            self.assertNotIn('[\'pan', out)
            self.assertLess(out.index('one click'), out.index('cut on contact'))
            self.assertTrue(any('2 camera' in w for w in pr.check(self.r, target)[1]))

    def test_dialogue_retains_language_line_and_delivery_without_drawing_supers(self):
        d = self.r['shots'][1]['dialogue'][0]
        d.update(language='French', line='Ça y est !')
        self.r.update(on_screen_text=['SORTIE'], avoid=['watermark'])
        for target in ('prose', 'timestamps'):
            out = pr.compile_video(self.r, target)
            for detail in ('French', 'quietly, pleased', '"Ça y est !"', 'short grey hair'):
                self.assertIn(detail, out)
            self.assertNotIn('SORTIE', out)
            warnings = ' '.join(pr.check(self.r, target)[1])
            self.assertIn('on_screen_text', warnings)
            self.assertIn('avoid', warnings)

    def test_timestamps_preserve_the_cut_without_rounding_across_a_minute(self):
        self.r['shots'][0]['end_s'] = self.r['shots'][1]['start_s'] = 2.125
        self.assertEqual(pr.compile_video(self.r, 'timestamps').count('00:02.125'), 2)
        self.assertEqual(pr.ts(59.999), '00:59.999')
        self.assertEqual(pr.ts(60.0), '01:00')
        for invalid in (True, float('inf'), float('nan')):
            self.r['shots'][1]['end_s'] = invalid
            self.assertTrue(pr.check(self.r, 'timestamps')[0])

    def test_reference_labels_are_not_guessed_from_file_names(self):
        self.r['references'] = [{'id': 'some/file.jpg', 'role': 'background'}]
        self.assertTrue(any('label' in e for e in pr.check(self.r, 'prose')[0]))

    def test_two_attachments_do_not_share_a_video_input_label(self):
        self.r['references'] = [dict(label='@Image1', role='face'), dict(label='@Image1 ', role='set')]
        self.assertTrue(any('references[1]' in e for e in pr.check(self.r, 'timestamps')[0]))
        self.r['references'][1]['label'] = '@Image2'
        self.assertEqual(pr.check(self.r, 'prose'), ([], []))

    def test_invalid_cast_or_dialogue_gets_a_finding_instead_of_a_crash(self):
        for bad in ({'subjects': ['baker']}, {'subjects': self.r['subjects'] * 2},
                    {'settings': {'duration_s': '8'}}, {'shots': [None]}, {'references': 'actor'}):
            self.assertTrue(pr.check(dict(self.r, **bad), 'timestamps')[0])
        for bad in ('line', [{'speaker': 'baker'}], [{'speaker': [], 'line': 'Hello'}]):
            self.r['shots'][1]['dialogue'] = bad
            self.assertTrue(pr.check(self.r, 'prose')[0])

    def test_shot_cues_must_survive_independently_of_headings_and_end_frame(self):
        self.r.update(end_frame='Shutters closed', shots=[dict(start_s=0, end_s=3),
                                                        dict(start_s=3, end_s=8, transition_in='Cut')])
        for target in ('prose', 'timestamps', 'kling3'):
            with self.subTest(target=target):
                errors = pr.check(self.r, target)[0]
                for n in (1, 2):
                    self.assertTrue(any(f'shot {n}' in e for e in errors))
        self.r['shots'][0]['framing'] = 'Locked view of empty shelves'
        self.r['shots'][1]['dialogue'] = [dict(speaker='baker', line='Already?')]
        self.assertFalse(pr.check(self.r, 'timestamps')[0])

    def test_invalid_beats_cannot_turn_into_raw_numbers_or_blank_text(self):
        first = self.r['shots'][0]
        for item in (dict(beats=[{'start_s': 0, 'end_s': 4, 'action': 'she waits'}]),
                     dict(beats=['hold', '']), dict(dialogue={}), dict(start_s=-0.0000001)):
            with self.subTest(item=item):
                record = dict(self.r, shots=[dict(first, **item), self.r['shots'][1]])
                self.assertTrue(any(next(iter(item)) in e for e in pr.check(record, 'timestamps')[0]))
        first['beats'] = ['0–2 s she looks up', '2–4 s she waits']
        self.assertFalse(pr.check(self.r, 'timestamps')[0])
        for cue in first['beats']:
            self.assertIn(cue, pr.compile_video(self.r, 'timestamps'))


class Cli(unittest.TestCase):
    def run_tool(self, *args):
        return subprocess.run([sys.executable, str(TOOL), *args], capture_output=True, text=True)

    def test_kling_does_not_round_each_cut_independently(self):
        r = copy.deepcopy(pr.EXAMPLES['video'])
        r['settings']['duration_s'] = r['shots'][1]['end_s'] = 5
        r['shots'][0]['end_s'] = r['shots'][1]['start_s'] = 2.5
        self.assertFalse(pr.check(r, 'timestamps')[0])
        for model in ('kling', 'kling3'):
            self.assertTrue(any('whole' in e for e in pr.check(r, model)[0]))
            with self.assertRaises(pr.RecordError):
                pr.compile_video(r, model)
            with tempfile.TemporaryDirectory() as d:
                path = pathlib.Path(d, 'fraction.json')
                path.write_text(json.dumps(r))
                run = self.run_tool('compile', str(path), '--to', model)
                self.assertEqual(run.returncode, 1)
                self.assertFalse(run.stdout)

    def test_kling3_never_discards_an_attachment_or_unsupported_setting(self):
        r = copy.deepcopy(pr.EXAMPLES['video'])
        for key, value in [('audio', 'auto'), ('aspect_ratio', '4:3'), ('resolution', '8k'), ('seed', 9)]:
            bad = dict(r, settings={**r['settings'], key: value})
            self.assertTrue(any(key in e for e in pr.check(bad, 'kling3')[0]))
        bad = dict(r, references=[{'label': 'Image 1', 'role': 'first frame'}])
        self.assertTrue(any('text-to-video' in e for e in pr.check(bad, 'kling3')[0]))
        r['target']['mode'] = 'edit'
        self.assertTrue(pr.check(r, 'kling3')[0])

    def test_kling3_single_shot_controls_and_length(self):
        r = dict(kind='video', shots=[dict(start_s=0, end_s=15, action='A wick gutters.')],
                 settings=dict(resolution='4k', duration_s=15))
        self.assertEqual(pr.check(r, 'kling3'), ([], []))
        body = json.loads(pr.compile_video(r, 'kling3'))
        self.assertEqual(body['settings'], dict(multi_shot=False, duration=15, audio='off', resolution='4k'))
        self.assertEqual(body['prompt'], 'A wick gutters.')
        r['summary'] = 'a' * 2600
        self.assertFalse(pr.check(r, 'kling3')[0])
        self.assertTrue(any('2500' in w for w in pr.check(r, 'kling3')[1]))
        r['summary'] *= 2
        self.assertTrue(any('3072' in e for e in pr.check(r, 'kling3')[0]))
        del r['settings']['duration_s']
        r['shots'][0]['end_s'] = 16
        self.assertTrue(any('3 to 15 s' in e for e in pr.check(r, 'kling3')[0]))

    def test_kling3_checks_the_actual_final_shot_strings(self):
        r = copy.deepcopy(pr.EXAMPLES['video'])
        r['shots'][1]['dialogue'][0]['line'] = 'Wait; wait.'
        self.assertTrue(any('semicolon' in e for e in pr.check(r, 'kling3')[0]))
        r['shots'][1]['dialogue'][0]['line'] = 'x' * 512
        self.assertTrue(any('512' in e for e in pr.check(r, 'kling3')[0]))
        r = copy.deepcopy(pr.EXAMPLES['video'])
        r['settings']['audio'] = 'off'
        self.assertTrue(any('audio' in w for w in pr.check(r, 'kling3')[1]))

    def test_kling3_whole_prompt_includes_the_shot_delimiters_in_its_limit(self):
        shots = [dict(start_s=i, end_s=i+1, action='X' * 511) for i in range(6)]
        r = dict(kind='video', shots=shots)
        errors = pr.check(r, 'kling3')[0]
        self.assertTrue(any('3072' in e for e in errors))
        self.assertFalse(any('512' in e for e in errors))
        self.assertTrue(any('6' in e for e in pr.check(dict(r, shots=shots+[dict(start_s=6, end_s=7)]), 'kling3')[0]))

    def test_exit_codes(self):
        with tempfile.TemporaryDirectory() as d:
            good = pathlib.Path(d, 'v.json')
            good.write_text(json.dumps(pr.EXAMPLES['video']))
            self.assertEqual(self.run_tool('check', str(good)).returncode, 0)
            bad = copy.deepcopy(pr.EXAMPLES['video'])
            bad['shots'][0]['end_s'] = 3
            badf = pathlib.Path(d, 'bad.json')
            badf.write_text(json.dumps(bad))
            self.assertEqual(self.run_tool('compile', str(badf), '--to', 'kling').returncode, 1)
            self.assertEqual(self.run_tool('compile', str(good), '--to', 'ideogram').returncode, 2)
            self.assertEqual(self.run_tool('check', str(pathlib.Path(d, 'missing.json'))).returncode, 2)


if __name__ == '__main__':
    unittest.main()
