"""Video prompt pack export (video-prompt-architect/scripts/prompt_pack.py): exact prompts, checks against the plan."""
import csv
import io
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

PLUGIN = pathlib.Path(__file__).resolve().parent.parent
TOOL = PLUGIN / 'skills/video-prompt-architect/scripts/prompt_pack.py'
PROMPT = 'Słoik miodu na drewnianym stole, światło od okna; kamera powoli najeżdża.\nBez napisów.'


def run(folder, pack, *extra):
    path = pathlib.Path(folder, 'pack.json')
    path.write_text(json.dumps(pack, ensure_ascii=False), encoding='utf-8')
    done = subprocess.run([sys.executable, '-B', str(TOOL), str(path), '--out-dir', str(pathlib.Path(folder, 'out')), *map(str, extra)], capture_output=True, text=True, timeout=60)
    return done.returncode, done.stdout, done.stderr


class Pack(unittest.TestCase):
    def test_keep_one_native_request_for_a_cut_between_planned_shots(self):
        prompt = 'shot 1, 2, Ball reaches stand.; shot 2, 3, The foot vibrates.;'
        row = dict(id='J1', duration_s=5, prompt=prompt, covers=['S1', 'S2'])
        with tempfile.TemporaryDirectory() as temp:
            plan = pathlib.Path(temp, 'plan.json')
            plan.write_text(json.dumps({'shots': [dict(id='S1', start_s=0, end_s=2),
                                                  dict(id='S2', start_s=2, end_s=5)]}))
            code, out, err = run(temp, {'shots': [row]}, '--plan', plan)
            self.assertEqual(code, 0, err or out)
            folder = pathlib.Path(temp, 'out')
            md = (folder / 'pack-prompts.md').read_text(encoding='utf-8')
            self.assertEqual(md.count(prompt), 1)
            self.assertIn('Covers: S1, S2', md)
            self.assertEqual(json.loads((folder / 'pack-prompts.jsonl').read_text(encoding='utf-8')),
                             dict(row, aspect=''))
            rows = list(csv.DictReader(io.StringIO((folder / 'pack-prompts.csv').read_text(encoding='utf-8-sig'))))
            self.assertEqual([(r['id'], r['prompt']) for r in rows], [('J1', prompt)])

    def test_check_the_whole_interval_and_each_binding_for_a_group(self):
        shots = [dict(id='S1', start_s=4, end_s=6),
                 dict(id='S2', start_s=6, end_s=9, required_refs=['foot'], bound_refs=[]),
                 dict(id='S3', start_s=9, end_s=12)]
        pack = {'shots': [dict(id='J1', covers=['S1', 'S2'], prompt=PROMPT, duration_s=4),
                          dict(id='S2', prompt=PROMPT, duration_s=3)]}
        with tempfile.TemporaryDirectory() as temp:
            plan = pathlib.Path(temp, 'plan.json')
            plan.write_text(json.dumps({'shots': shots}))
            code, out, err = run(temp, pack, '--plan', plan)
            self.assertEqual(code, 1, err)
            findings = json.loads(out)['findings']
            self.assertCountEqual(findings, ['S2: unbound plan references: foot',
                                             'J1: 4 s of video for a 5 s sequence',
                                             'S2: planned shot covered by multiple jobs',
                                             'S3: planned shot without a prompt'])

    def test_do_not_guess_grouped_coverage_from_missing_or_ambiguous_shots(self):
        for covers, start in [(['S1', 'S2'], None), ([], 2), ('S1', 2), ([None], 2),
                              (['S2', 'S1'], 2), (['S1', 'S1'], 2), (['S1', 'S3'], 2), (['old'], 2),
                              (['S1', 'S2'], 1.9), (['S1', 'S2'], 2.1)]:
            with self.subTest(covers=covers, start=start), tempfile.TemporaryDirectory() as temp:
                plan = pathlib.Path(temp, 'plan.json')
                plan.write_text(json.dumps({'shots': [dict(id='S1', start_s=0, end_s=2),
                                                      dict(id='S2', start_s=start, end_s=5),
                                                      dict(id='S3', start_s=5, end_s=6)]}))
                pack = {'shots': [dict(id='J1', covers=covers, prompt=PROMPT, duration_s=6)]}
                extra = ('--plan', plan) if start is not None else ()
                code, _, err = run(temp, pack, *extra)
                self.assertEqual(code, 2, err)
                self.assertIn('covers', err)
                self.assertFalse(pathlib.Path(temp, 'out').exists())

    def test_previous_version_cannot_add_an_unplanned_job_unnoticed(self):
        with tempfile.TemporaryDirectory() as temp:
            plan = pathlib.Path(temp, 'plan.json')
            plan.write_text(json.dumps({'shots': [dict(id='S1', start_s=0, end_s=3)]}))
            pack = {'shots': [dict(id='S1', duration_s=3, prompt=PROMPT),
                              dict(id='S2', duration_s=4, prompt='Old ending')]}
            code, out, err = run(temp, pack, '--plan', plan)
            self.assertEqual(code, 1, err)
            self.assertEqual(json.loads(out)['findings'], ['S2: prompt without a planned shot'])

    def test_ambiguous_names_cannot_match_a_different_output_id(self):
        shot = dict(id='S1', start_s=0, end_s=3)
        row = dict(id='S1', duration_s=3, prompt=PROMPT)
        for change in (dict(id='S1 '), dict(id='unknown'),
                       dict(required_refs=['cap', 'cap'], bound_refs=['cap'])):
            with self.subTest(change=change), tempfile.TemporaryDirectory() as temp:
                plan = pathlib.Path(temp, 'plan.json')
                plan.write_text(json.dumps({'shots': [dict(shot, **change)]}))
                code, _, err = run(temp, {'shots': [row]}, '--plan', plan)
                self.assertEqual(code, 2, err)
                self.assertNotIn('Traceback', err)
        for sid in (' S1', ['S1'], 'unverified'):
            with self.subTest(sid=sid), tempfile.TemporaryDirectory() as temp:
                plan = pathlib.Path(temp, 'plan.json')
                plan.write_text(json.dumps({'shots': [shot]}))
                code, out, err = run(temp, {'shots': [dict(row, id=sid)]}, '--plan', plan)
                self.assertEqual(code, 1, err)
                self.assertIn('ID', out)

    def test_example_carries_each_unbound_reference_through_to_the_pack(self):
        plan = PLUGIN / 'skills/storyboard-sequence-architect/assets/shot-plan.example.json'
        shots = json.loads(plan.read_text(encoding='utf-8'))['shots']
        pack = {'shots': [dict(id=s['id'], prompt=s['action'], duration_s=s['end_s'] - s['start_s'])
                          for s in shots]}
        with tempfile.TemporaryDirectory() as temp:
            code, out, err = run(temp, pack, '--plan', plan)
            self.assertEqual(code, 1, err)
            findings = json.loads(out)['findings']
            self.assertEqual(len(findings), 5)
            md = pathlib.Path(temp, 'out/pack-prompts.md').read_text(encoding='utf-8')
            for finding, shot in zip(findings, shots):
                self.assertIn(shot['id'], finding)
                for ref in shot['required_refs']:
                    self.assertIn(ref, finding)
                self.assertIn(finding, md)

    def test_only_unresolved_plan_aliases_need_attention(self):
        shot = dict(id='S1', start_s=0, end_s=4, continuity_requirement='strict')
        pack = {'shots': [dict(id='S1', prompt=PROMPT, duration_s=4, references=['photo.png'])]}
        for required, bound, expected in [([], [], 'strict'), (['A', 'B'], ['A'], 'B'),
                                          (['A'], ['A'], None), (['B'], [], 'B')]:
            with self.subTest(required=required, bound=bound), tempfile.TemporaryDirectory() as temp:
                pathlib.Path(temp, 'photo.png').write_bytes(b'photo')
                plan = pathlib.Path(temp, 'plan.json')
                plan.write_text(json.dumps({'shots': [dict(shot, required_refs=required, bound_refs=bound)]}))
                code, out, err = run(temp, pack, '--plan', plan)
                self.assertEqual(code, int(bool(expected)), err)
                findings = json.loads(out)['findings']
                if expected:
                    self.assertIn(expected, findings[0])
                    self.assertNotIn('A, B', findings[0])
                else:
                    self.assertEqual(findings, [])

    def test_malformed_bindings_cannot_look_resolved(self):
        pack = {'shots': [dict(id='S1', prompt=PROMPT, duration_s=4)]}
        for bad in ('AB', [None], ['unknown'], [' '], [1], [{}]):
            with self.subTest(bad=bad), tempfile.TemporaryDirectory() as temp:
                plan = pathlib.Path(temp, 'plan.json')
                plan.write_text(json.dumps({'shots': [dict(id='S1', start_s=0, end_s=4,
                                                             required_refs=['A'], bound_refs=bad)]}))
                code, _, err = run(temp, pack, '--plan', plan)
                self.assertEqual(code, 2, err)
                self.assertIn('bound_refs', err)
                self.assertNotIn('Traceback', err)

    def test_the_plan_needs_a_duration_to_check_coverage(self):
        pack = {'shots': [{'id': 'S01', 'prompt': 'Paper curls.'}]}
        with tempfile.TemporaryDirectory() as temp:
            self.assertEqual(run(temp, pack)[0], 0, 'a standalone prompt needs no timing')
        with tempfile.TemporaryDirectory() as temp:
            plan = pathlib.Path(temp, 'plan.json')
            plan.write_text(json.dumps({'shots': [dict(id='S01', start_s=1, end_s=6)]}))
            code, out, err = run(temp, pack, '--plan', plan)
            self.assertEqual(code, 1, err)
            self.assertIn('duration_s', json.loads(out)['findings'][0])
            self.assertIn('5 s', pathlib.Path(temp, 'out', 'pack-prompts.md').read_text(encoding='utf-8'))

    def test_an_ambiguous_plan_cannot_overwrite_a_longer_interval(self):
        first = dict(id='S01', start_s=0, end_s=8)
        pack = {'shots': [{'id': 'S01', 'prompt': PROMPT, 'duration_s': 4}]}
        for shots in ([first, dict(first, end_s=4)], [dict(first, start_s=False)], [dict(first, end_s=0)],
                      [dict(first, end_s=None)], [dict(first, id='')], [], [None]):
            with self.subTest(shots=shots), tempfile.TemporaryDirectory() as temp:
                plan = pathlib.Path(temp, 'plan.json')
                plan.write_text(json.dumps({'shots': shots}))
                code, _, err = run(temp, pack, '--plan', plan)
                self.assertEqual(code, 2, err)
                self.assertNotIn('Traceback', err)
                self.assertFalse(pathlib.Path(temp, 'out').exists())

    def test_a_sub_millisecond_shortfall_survives_the_comparison(self):
        with tempfile.TemporaryDirectory() as temp:
            plan = pathlib.Path(temp, 'plan.json')
            plan.write_text(json.dumps({'shots': [dict(id='S1', start_s=1, end_s=5.0004)]}))
            code, out, err = run(temp, {'shots': [dict(id='S1', prompt=PROMPT, duration_s=4)]}, '--plan', plan)
            self.assertEqual(code, 1, err)
            self.assertIn('4.0004', out)

    def test_reference_placeholders_are_reported_without_opening_urls(self):
        with tempfile.TemporaryDirectory() as temp:
            plate = pathlib.Path(temp, 'Łódź 1.png')
            plate.write_bytes(b'png')
            complete = [plate.name, plate.as_uri(), 'asset://jar', 'https://example.invalid/a.png']
            placeholders = ['://', 'asset://', 'HTTPS:// ', 'https:///a', 'https://[', 'https://?token=value']
            refs = complete + placeholders
            code, out, err = run(temp, {'shots': [dict(id='S1', prompt=PROMPT, references=refs)]})
            self.assertEqual(code, 1, err or out)
            self.assertEqual(json.loads(out)['findings'],
                             [f'S1: incomplete reference URL at position {i}' for i in range(5, 11)])
            exported = pathlib.Path(temp, 'out', 'pack-prompts.jsonl').read_text(encoding='utf-8')
            self.assertEqual(json.loads(exported)['references'], refs)

    def test_prompts_are_kept_exactly_and_checked(self):
        with tempfile.TemporaryDirectory() as temp:
            pathlib.Path(temp, 'refs').mkdir()
            pathlib.Path(temp, 'refs', 'jar.png').write_bytes(b'png')
            plan = pathlib.Path(temp, 'plan.json')
            plan.write_text(json.dumps({'shots': [{'id': 'S01', 'start_s': 0, 'end_s': 4}, {'id': 'S02', 'start_s': 4, 'end_s': 9}, {'id': 'S03', 'start_s': 9, 'end_s': 12}]}), encoding='utf-8')
            pack = {'project': 'Miód', 'model': 'the user\'s generator', 'aspect': '9:16', 'shots': [
                {'id': 'S01', 'prompt': PROMPT, 'duration_s': 4, 'references': ['refs/jar.png'], 'seed': 7},
                {'id': 'S02', 'prompt': 'Łyżka w miodzie.', 'negative': 'tekst, logo', 'duration_s': 4, 'references': ['refs/missing.png']}]}
            code, out, err = run(temp, pack, '--plan', plan)
            self.assertEqual(code, 1, err)
            self.assertEqual(json.loads(out)['findings'], ['S02: reference not found: refs/missing.png', 'S02: 4 s of video for a 5 s shot', 'S03: planned shot without a prompt'])
            md = pathlib.Path(temp, 'out', 'pack-prompts.md').read_text(encoding='utf-8')
            self.assertIn('```text\n' + PROMPT + '\n```', md)
            self.assertIn('4 s · 9:16 · seed 7', md)
            rows = list(csv.reader(io.StringIO(pathlib.Path(temp, 'out', 'pack-prompts.csv').read_text(encoding='utf-8-sig'))))
            self.assertEqual(rows[1][3], PROMPT)
            jsonl = [json.loads(line) for line in pathlib.Path(temp, 'out', 'pack-prompts.jsonl').read_text(encoding='utf-8').splitlines()]
            self.assertEqual((jsonl[1]['negative'], jsonl[1]['aspect']), ('tekst, logo', '9:16'))

    def test_a_clean_pack_exits_zero_and_bad_packs_are_refused(self):
        with tempfile.TemporaryDirectory() as temp:
            self.assertEqual(run(temp, {'shots': [{'id': 'S01', 'prompt': 'x', 'duration_s': 3}]})[0], 0)
            self.assertEqual(run(temp, {'shots': [{'id': 'S01', 'prompt': 'x'}]})[0], 2, 'outputs exist')
        with tempfile.TemporaryDirectory() as temp:
            code, out, _ = run(temp, {'shots': [{'id': 'S01', 'prompt': ''}, {'id': 'S01', 'prompt': 'y', 'duration_s': 0}]})
            self.assertEqual(code, 1)
            self.assertEqual(json.loads(out)['findings'], ['S01: empty prompt', 'shot 2: ID missing or repeated (S01)', 'S01: duration_s must be a positive number of seconds'])
            self.assertEqual(run(temp, {'shots': []})[0], 2)

    def test_each_copy_block_survives_inner_fences_and_trailing_space(self):
        prompt = 'Keep this exact sign:\n```\nWe are open!  \n'
        negative = '字幕  '
        with tempfile.TemporaryDirectory() as temp:
            code, _, err = run(temp, {'shots': [dict(id='S1', prompt=prompt, negative=negative)]})
            self.assertEqual(code, 0, err)
            folder = pathlib.Path(temp, 'out')
            md = (folder / 'pack-prompts.md').read_text(encoding='utf-8')
            self.assertIn('````text\n' + prompt + '\n````', md)
            self.assertIn('```text\n' + negative + '\n```', md)
            row = json.loads((folder / 'pack-prompts.jsonl').read_text(encoding='utf-8'))
            self.assertEqual((row['prompt'], row['negative']), (prompt, negative))
            rows = list(csv.reader(io.StringIO((folder / 'pack-prompts.csv').read_text(encoding='utf-8-sig'))))
            self.assertEqual(rows[1][3:5], [prompt, negative])

    def test_a_request_object_cannot_be_pasted_as_python_text(self):
        for item in [dict(id='S1', prompt={'prompt': 'turn', 'settings': {'multi_shot': False}}),
                     dict(id='S1', prompt='turn', negative=['text']), dict(id='S1', prompt='turn', references='picture'),
                     None]:
            with self.subTest(item=item), tempfile.TemporaryDirectory() as temp:
                code, _, err = run(temp, {'shots': [item]})
                self.assertEqual(code, 2)
                self.assertNotIn('Traceback', err)
                self.assertFalse(pathlib.Path(temp, 'out').exists())


if __name__ == '__main__':
    unittest.main(verbosity=1)
