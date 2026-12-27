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
        caption = json.loads(pr.compile_ideogram(record))
        self.assertEqual(caption, expected)
        for obj in (expected, caption):
            self.assertEqual(list(obj), ['high_level_description', 'style_description',
                                         'compositional_deconstruction'])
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

    def test_ideogram_keeps_caption_field_order_even_with_optional_boxes(self):
        self.r.update(style={'art_style': 'stencil', 'medium': 'ink'}, color_palette=['#203040'],
                      subjects=[dict(description='paper bag', bbox=[1, 3, 700, 500], color_palette=['#203040']),
                                dict(description='ink spill')],
                      text=[dict(text='OPEN', bbox=[20, 500, 220, 920], color_palette=['#FFFFFF']),
                            dict(text='7')])
        out = json.loads(pr.compile_ideogram(self.r))
        self.assertEqual(list(out['style_description'])[-3:], ['medium', 'art_style', 'color_palette'])
        self.assertEqual([list(item) for item in out['compositional_deconstruction']['elements']], [
            ['type', 'bbox', 'desc', 'color_palette'], ['type', 'desc'],
            ['type', 'bbox', 'text', 'desc', 'color_palette'], ['type', 'text', 'desc']])

    def test_published_ideogram_captions_use_the_same_field_order(self):
        for name in ('research-evidence/references/image-generator-snapshot.md',
                     'image-prompt-architect/references/structured-image-prompts.md'):
            guide = (PLUGIN / 'skills' / name).read_text(encoding='utf-8')
            blocks = [json.loads(part.split('```')[0]) for part in guide.split('```json\n')[1:]]
            caption = next(item for item in blocks if 'high_level_description' in item)
            for elem in caption['compositional_deconstruction']['elements']:
                with self.subTest(guide=name, element=elem):
                    self.assertEqual(list(elem), [k for k in ('type', 'bbox', 'text', 'desc', 'color_palette') if k in elem])

    def test_exact_text_is_kept_verbatim_in_every_target(self):
        for f in (pr.compile_ideogram, pr.compile_flux2, pr.compile_image_prose):
            self.assertIn('JAZZ NAD WISŁĄ', f(self.r))

    def test_a_repair_survives_translation_into_each_image_prompt(self):
        record = {'kind': 'image', 'summary': 'One oilcan on a shelf',
                  'references': [{'index': 1, 'role': 'product', 'take': 'dent at base', 'path': 'private/path'},
                                 {'label': 'Image 2', 'role': 'finish', 'take': 'brushed brass only'}],
                  'subjects': [{'description': 'aX-5 oilcan', 'colors': ['#11FF00'], 'relative_size': 'half height',
                                'orientation': 'spout right', 'relationship': 'cap touches seam'}],
                  'text': [{'text': 'ŁÓDŹ', 'location': 'handle', 'size': 'tiny'}],
                  'composition': 'clear upper third',
                  'edit': {'change': 'Replace the cap', 'preserve': 'the folded rim'}}
        for render in (pr.compile_image_prose, pr.compile_ideogram, pr.compile_flux2):
            with self.subTest(target=render.__name__):
                prompt = render(record)
                for detail in ('Image 1', 'product', 'dent at base', 'Image 2', 'finish', 'brushed brass only',
                               'aX-5 oilcan', '#11FF00', 'half height', 'spout right', 'cap touches seam',
                               'ŁÓDŹ', 'handle', 'tiny', 'clear upper third', 'Replace the cap', 'the folded rim'):
                    self.assertIn(detail, prompt)
                self.assertNotIn('private/path', prompt)
                self.assertNotIn('plain background', prompt)
                self.assertEqual(prompt.count('Replace the cap'), 1)

    def test_an_edit_has_a_preservation_clause_even_without_a_list(self):
        self.r['edit'] = {'change': 'Fix the split reed'}
        for render in (pr.compile_image_prose, pr.compile_ideogram, pr.compile_flux2):
            self.assertIn('Keep everything else unchanged', render(self.r))

    def test_incomplete_edit_requests_do_not_turn_into_fresh_pictures(self):
        for edit in ({}, [], False, {'change': False}):
            with self.subTest(edit=edit):
                self.r['edit'] = edit
                self.assertTrue(any('change' in e for e in pr.check(self.r)[0]))

    def test_a_declared_edit_needs_a_change_even_when_edit_is_absent(self):
        self.r['target']['mode'] = 'edit'
        for target in ('prose', 'flux2', 'ideogram'):
            with self.subTest(target=target):
                self.assertTrue(any('change' in e for e in pr.check(self.r, target)[0]))
                self.assertTrue(pr.check(dict(self.r, edit=None), target)[0])
                changed = dict(self.r, edit=dict(change='Move the concert to the left bank'))
                self.assertFalse(pr.check(changed, target)[0])
        self.r['target']['mode'] = 'generate'
        self.assertFalse(pr.check(dict(self.r, edit=None))[0])

    def test_shared_task_mode_cannot_drop_an_image_edit(self):
        for fields in (dict(target={'task_mode': 'edit'}), dict(task_mode='edit'),
                       dict(target={'mode': 'EDIT', 'task_mode': 'edit'})):
            data = dict(self.r, **fields)
            for target, compile_ in (('ideogram', pr.compile_ideogram), ('flux2', pr.compile_flux2),
                                     ('prose', pr.compile_image_prose)):
                with self.subTest(fields=fields, target=target):
                    self.assertTrue(any('change' in e for e in pr.check(data, target)[0]))
                    with self.assertRaisesRegex(pr.RecordError, 'change'):
                        compile_(data)
                    updated = dict(data, edit={'change': 'Move the stamp left'})
                    self.assertFalse(pr.check(updated, target)[0])
                    self.assertIn('Move the stamp left', compile_(updated))
        conflict = dict(self.r, target={'mode': 'generate', 'task_mode': 'edit'})
        self.assertTrue(any('disagree' in e for e in pr.check(conflict)[0]))
        with self.assertRaisesRegex(pr.RecordError, 'disagree'):
            pr.compile_image_prose(conflict)

    def test_a_new_image_cannot_inherit_a_previous_edit(self):
        for fields in (dict(target={'mode': 'generate'}), dict(target={'task_mode': 'Generate'}),
                       dict(task_mode=' generate '), dict(target={'task_mode': 'Text-to-Image'})):
            fresh = dict(kind='image', summary='Ticket number 07 forms the awning.', **fields)
            stale = dict(fresh, edit={'change': 'Replace 07 with 09'})
            for target, render in (('prose', pr.compile_image_prose), ('ideogram', pr.compile_ideogram),
                                   ('flux2', pr.compile_flux2)):
                with self.subTest(fields=fields, target=target):
                    self.assertTrue(any('generate' in e for e in pr.check(stale, target)[0]))
                    with self.assertRaisesRegex(pr.RecordError, 'generate'):
                        render(stale)
                    self.assertFalse(pr.check(fresh, target)[0])
                    self.assertIn('number 07', render(fresh))
        paper = dict(kind='image', summary='Ticket number 07.', task_mode='generate',
                     references=[{'role': 'paper texture'}])
        self.assertFalse(pr.check(paper)[0])
        self.assertIn('paper texture', pr.compile_image_prose(paper))
        source = dict(paper, task_mode='image-to-image', summary='Ticket number 09.',
                      edit={'change': 'Replace 07 with 09'})
        self.assertFalse(pr.check(source)[0])
        self.assertIn('Replace 07 with 09', pr.compile_image_prose(source))

    def test_an_omitted_background_cannot_erase_the_described_setting(self):
        record = dict(kind='image', summary='A moon in a black, crowded sky.')
        caption = json.loads(pr.compile_ideogram(record))
        self.assertIn('black, crowded sky', caption['compositional_deconstruction']['background'])
        record['background'] = 'An open observatory dome'
        caption = json.loads(pr.compile_ideogram(record))
        self.assertEqual(caption['compositional_deconstruction']['background'], record['background'])

    def test_a_source_cannot_implicitly_steal_another_input_label(self):
        for second in (dict(label='Image 1'), dict(label=' Image 1 '), dict(index=1),
                       dict(label=True), dict(index=False), dict(index=0), dict(label='   ')):
            with self.subTest(second=second):
                self.r['references'] = [dict(role='base'), dict(second, role='material')]
                self.assertTrue(any('references[1]' in e for e in pr.check(self.r)[0]))
        self.r['references'] = [dict(role='base'), dict(label='@Image0', role='material and finish')]
        self.assertEqual(pr.check(self.r), ([], []))
        self.assertIn('@Image0: material and finish', pr.compile_image_prose(self.r))
        self.r.update(references=[dict(role=['shape', 'finish'])], edit=dict(change=['Extend the tip', 'Blend the join']))
        self.assertEqual(pr.check(self.r), ([], []))
        self.assertIn('shape, finish', pr.compile_image_prose(self.r))

    def test_missing_source_roles_and_blank_changes_do_not_compile_as_edits(self):
        self.r.update(references=[{'path': 'asset.png'}], edit={'change': ' '})
        errors, _ = pr.check(self.r)
        self.assertTrue(any('role' in error for error in errors))
        self.assertTrue(any('change' in error for error in errors))
        self.r.update(references=[{'role': 'source'}], edit={'change': 'Replace the backdrop with felt'})
        self.r.pop('background')
        out = pr.compile_ideogram(self.r)
        self.assertIn('Replace the backdrop', out)
        self.assertNotIn('Keep the original background', out)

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

    def test_camera_notes_are_kept_when_the_target_uses_different_fields(self):
        self.r.update(camera={'angle': 'level', 'distance': 'one arm away', 'lens': 'normal',
                              'focus': 'the reed', 'depth_of_field': 'shallow'}, style={'photo': 'catalogue'})
        flux = json.loads(pr.compile_flux2(self.r))
        self.assertEqual(set(flux['camera']), {'angle', 'lens', 'depth_of_field'})
        self.assertIn(self.r['composition'], flux['composition'])
        self.assertIn('one arm away', flux['composition'])
        self.assertIn('the reed', flux['camera']['depth_of_field'])
        self.assertIn('shallow', flux['camera']['depth_of_field'])
        for render in (pr.compile_ideogram, pr.compile_flux2):
            words = render(self.r)
            for part in ('catalogue', 'level', 'one arm away', 'normal', 'the reed', 'shallow'):
                self.assertIn(part, words)
        self.r.update(style={'art_style': 'woodcut'}, camera='from the narrow end')
        self.assertNotIn('photo', json.loads(pr.compile_ideogram(self.r))['style_description'])
        for render in (pr.compile_ideogram, pr.compile_flux2, pr.compile_image_prose):
            self.assertIn('from the narrow end', render(self.r))

    def test_ideogram_has_a_real_description_and_style_strings(self):
        for style in ({'photo': True}, {'medium': ['photo']}, {'mood': 4}, {'art_style': {}}):
            with self.subTest(style=style):
                self.r['style'] = style
                self.assertTrue(any('style' in err for err in pr.check(self.r, 'ideogram')[0]))
        self.r.update(style={}, subjects=[{'bbox': [10, 10, 200, 200]}])
        self.assertTrue(any('description' in err for err in pr.check(self.r, 'ideogram')[0]))
        self.r.update(camera=True)
        self.assertTrue(any('camera' in err for err in pr.check(self.r, 'flux2')[0]))

    def test_ideogram_coordinates_are_integers_and_visible_copy_is_a_string(self):
        for invalid in (False, 1.5, '1'):
            self.r['text'][0]['bbox'] = [invalid, 0, 500, 1000]
            self.assertTrue(any('bbox' in e for e in pr.check(self.r)[0]), invalid)
        self.r['text'][0]['bbox'] = [0, 0, 500, 1000]
        self.r['text'][0]['text'] = None
        self.assertTrue(any('exact string' in e for e in pr.check(self.r)[0]))

    def test_subdivision_of_a_layout_box_survives_translation_to_words(self):
        item = dict(description='Moon', bbox=[0, 30.5, 700, 750])
        record = dict(kind='image', summary='A moon in a crowded sky.', subjects=[item])
        self.assertTrue(pr.check(record, 'ideogram')[0])
        for target, export in (('prose', pr.compile_image_prose), ('flux2', pr.compile_flux2)):
            with self.subTest(target=target):
                self.assertFalse(pr.check(record, target)[0])
                self.assertIn('3.05% to 75%', export(record))
                for value in (True, -1, '1', 750, 1001, float('nan')):
                    bad = dict(record, subjects=[dict(item, bbox=[0, value, 700, 750])])
                    self.assertTrue(pr.check(bad, target)[0])

    def test_ideogram_keeps_named_colours_and_binds_local_swatches(self):
        self.r['color_palette'] = ['moss green', '#FFA000']
        self.r['subjects'][0]['color_palette'] = ['#002f30']
        self.r['text'][0]['color_palette'] = ['#F6E7C1']
        self.assertEqual(pr.check(self.r), ([], []))
        out = json.loads(pr.compile_ideogram(self.r))
        self.assertIn('moss green', out['high_level_description'])
        self.assertEqual(out['style_description']['color_palette'], ['#FFA000'])
        elements = out['compositional_deconstruction']['elements']
        self.assertEqual(elements[0]['color_palette'], ['#002f30'])
        self.assertEqual(elements[1]['color_palette'], ['#F6E7C1'])
        for bad in (['#abc'], ['#FFFFFF'] * 6):
            self.r['text'][0]['color_palette'] = bad
            self.assertTrue(any('color_palette' in e for e in pr.check(self.r)[0]))

    def test_ideogram_warns_about_the_app_limit_without_clipping_copy(self):
        self.r['summary'] = 'A' * 10000
        self.assertTrue(any('10,000' in w for w in pr.check(self.r)[1]))
        self.assertIn('12.07 · 20:00', pr.compile_ideogram(self.r))

    def test_every_sample_keeps_its_colour_and_place_outside_ideogram(self):
        record = dict(kind='image', summary='Fabric samples',
                      subjects=[dict(description='silk', bbox=[50, 100, 500, 461], color_palette=['#340B00']),
                                dict(description='linen', position='on the right', color_palette=['#DE5911'])],
                      text=[dict(text='12 zł', bbox=[675, 610, 780, 820], color_palette=['#00DEFF'])],
                      avoid=['ribbons'])
        flux = json.loads(pr.compile_flux2(record))
        self.assertEqual(flux['subjects'][1]['position'], 'on the right')
        for target in ('flux2', 'prose'):
            with self.subTest(target=target):
                parts = ([json.dumps(s) for s in flux['subjects']] + [flux['text']] if target == 'flux2'
                         else pr.compile_image_prose(record).splitlines()[1:])
                self.assertEqual(len(parts), 3)
                for item, colour in zip(parts, ['#340B00', '#DE5911', '#00DEFF']):
                    self.assertIn(colour, item)
                    self.assertEqual(item.count('#'), 1)
                self.assertIn('46.1%', parts[0])
                self.assertIn('67.5%', parts[2])
                self.assertIn('12 zł', parts[2])
                self.assertNotIn('ribbons', ''.join(parts))
                self.assertTrue(any('avoid' in w for w in pr.check(record, target)[1]))
        self.assertTrue(any('avoid' in w for w in pr.check(record, 'ideogram')[1]))
        native = json.loads(pr.compile_ideogram(record))['compositional_deconstruction']['elements']
        self.assertNotIn('%', native[0]['desc'])
        self.assertEqual(native[0]['bbox'], record['subjects'][0]['bbox'])
        self.assertEqual(native[0]['color_palette'], ['#340B00'])

    def test_palette_caps_belong_to_the_chosen_output(self):
        self.r['color_palette'] = ['#000000'] * 11
        self.assertTrue(pr.check(self.r, 'recraft')[0])
        self.assertFalse(pr.check(self.r, 'ideogram')[0])
        self.r['color_palette'] *= 2
        self.assertTrue(pr.check(self.r, 'ideogram')[0])
        self.assertFalse(pr.check(self.r, 'prose')[0])


class VideoRecords(unittest.TestCase):
    def setUp(self):
        self.r = copy.deepcopy(pr.EXAMPLES['video'])

    def test_a_single_take_keeps_all_three_beats_with_one_interval(self):
        path = PLUGIN / 'skills/storyboard-sequence-architect/references/shot-adjacency-workbook.md'
        blocks = path.read_text(encoding='utf-8').split('```json\n')[1:]
        examples = [json.loads(block.split('```')[0]) for block in blocks]
        self.assertTrue(examples, 'expected a worked video record')
        record = next(item for item in examples if item.get('kind') == 'video')
        self.assertEqual(pr.check(record), ([], []))
        self.assertEqual(len(record['shots']), 1)
        beats = record['shots'][0]['beats']
        self.assertEqual(len(beats), 3)
        words = pr.compile_video(record, 'timestamps')
        self.assertIn('[00:00-00:12]', words)
        for beat in beats:
            self.assertEqual(words.count(beat), 1)
        self.assertEqual([words.index(b) for b in beats], sorted(words.index(b) for b in beats))

    def test_example_is_clean(self):
        self.assertEqual(pr.check(self.r), ([], []))

    def test_gaps_and_wrong_total_are_errors(self):
        self.r['shots'][1]['start_s'] = 5
        self.r['shots'][1]['end_s'] = 9
        errors = pr.check(self.r)[0]
        self.assertTrue(any('gaps' in e for e in errors) and any('duration_s' in e for e in errors), errors)

    def test_direct_video_export_obeys_the_same_target_check(self):
        for target in ('kling3', ['api'], 0, False):
            record = dict(self.r, target=target)
            for export in ('kling3', 'timestamps'):
                with self.subTest(target=target, export=export):
                    self.assertEqual(pr.check(record, export)[0], ['target must be an object'])
                    with self.assertRaisesRegex(pr.RecordError, 'target must be an object'):
                        pr.compile_video(record, export)
        for target in (None, {}, {'model': 'kling3'}):
            self.assertEqual(pr.compile_video(dict(self.r, target=target), 'kling3'),
                             pr.compile_video(self.r, 'kling3'))

    def test_kling3_checks_the_operation_from_the_shared_contract(self):
        for mode in ('image-to-video', 'extension', 'source-video edit', 'interpolation', 'reference input'):
            item = dict(self.r, target={'task_mode': mode})
            with self.subTest(mode=mode):
                self.assertTrue(any('text-to-video' in e for e in pr.check(item, 'kling3')[0]))
                with self.assertRaisesRegex(pr.RecordError, 'text-to-video'):
                    pr.compile_video(item, 'kling3')
                self.assertIn('baker', pr.compile_video(item, 'timestamps'))
        for mode in ([], {}, 0, ' ', 'image-to-video'):
            item = dict(self.r, target={'mode': 'text-to-video', 'task_mode': mode})
            with self.subTest(mixed=mode):
                self.assertTrue(pr.check(item, 'kling3')[0])
                with self.assertRaises(pr.RecordError):
                    pr.compile_video(item, 'kling3')
        for target in ({'task_mode': 'text-to-video'}, {'mode': 't2v', 'task_mode': 'text-to-video'}):
            self.assertEqual(pr.compile_video(dict(self.r, target=target), 'kling3'),
                             pr.compile_video(self.r, 'kling3'))

    def test_kling_multishot_needs_an_operation_as_well_as_cuts(self):
        item = dict(self.r, target={'task_mode': 'native multishot'})
        errors = pr.check(item, 'kling3')[0]
        self.assertTrue(any('text-to-video' in e and 'shots' in e for e in errors), errors)
        with self.assertRaisesRegex(pr.RecordError, 'shots'):
            pr.compile_video(item, 'kling3')
        item['target']['task_mode'] = 'text-to-video'
        request = json.loads(pr.compile_video(item, 'kling3'))
        self.assertTrue(request['settings']['multi_shot'])
        self.assertIn('shot 2,', request['prompt'])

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

    def test_endpoint_files_cannot_become_words_or_disappear(self):
        shot = dict(start_s=0, end_s=5, action='Glide.')
        record = dict(kind='video', settings=dict(duration_s=5), shots=[shot])
        frame = dict(path='private/pier.png', mode='attach')
        for target in ('prose', 'timestamps', 'kling3', 'kling', 'sora'):
            for bad in (dict(end_frame=frame), dict(end_frame=[frame]), dict(start_frame=frame),
                        dict(shots=[dict(shot, start_frame='private/pier.png')]),
                        dict(shots=[dict(shot, end_frame=frame)])):
                with self.subTest(target=target, bad=bad):
                    data = dict(record, **bad)
                    errors, _ = pr.check(data, target)
                    self.assertTrue(any('frame' in e and 'reference' in e for e in errors), errors)
                    self.assertNotIn('private', ' '.join(errors))
                    with self.assertRaises(pr.RecordError):
                        pr.compile_video(data, target)
            for value in ('The bow touches the marker', None):
                data = dict(record, end_frame=value)
                self.assertFalse(pr.check(data, target)[0])
                self.assertEqual('The bow touches' in pr.compile_video(data, target), value is not None)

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

    def test_a_silent_subject_needs_no_costume_to_survive(self):
        record = dict(kind='video', settings=dict(duration_s=5), subjects=[dict(id='porter')],
                      shots=[dict(start_s=0, end_s=5, action='He waits.')])
        for target in ('prose', 'timestamps', 'kling', 'kling3'):
            with self.subTest(target=target):
                self.assertFalse(pr.check(record, target)[0])
                self.assertIn('porter', pr.compile_video(record, target))
        record['subjects'].append(dict(id=' porter'))
        self.assertTrue(any('id' in e for e in pr.check(record, 'prose')[0]))

    def test_a_valid_framing_cannot_hide_time_fields_in_other_cues(self):
        shot = dict(start_s=0, end_s=5, framing='Locked', action='He waits.')
        for field in ('action', 'camera_move', 'sfx', 'framing', 'transition_in', 'beats', 'angle', 'lens'):
            with self.subTest(field=field):
                bad = dict(shot, **{field: dict(start_s=0, end_s=5, action='He waits.')})
                record = dict(kind='video', settings=dict(duration_s=5), shots=[bad])
                self.assertTrue(any(field in e for e in pr.check(record, 'timestamps')[0]))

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

    def test_passport_assets_are_references_not_prompt_words(self):
        source = PLUGIN / 'skills/pipeline-core/assets/passport/example.json'
        asset = json.loads(source.read_text(encoding='utf-8'))['assets'][0]
        valid = dict(asset, label='Image 1')
        image = dict(kind='image', summary='A skiff under the harbour lights.')
        video = dict(kind='video', shots=[dict(start_s=0, end_s=5, action='She rows.')],
                     settings=dict(duration_s=5))
        for target, data in (
            ('ideogram', dict(image, background=asset)),
            ('flux2', dict(image, references=[dict(valid, take=asset)])),
            ('prose', dict(video, subjects=[dict(id='rower', anchors=[asset])])),
            ('prose', dict(video, shots=[dict(video['shots'][0], dialogue=[dict(speaker=asset, line='Row.')])])),
            ('timestamps', dict(video, audio=dict(path='rope.wav', mode='attach'))),
            ('kling3', dict(video, style=asset)),
        ):
            with self.subTest(target=target), tempfile.TemporaryDirectory() as d:
                path = pathlib.Path(d, 'record.json')
                path.write_text(json.dumps(data))
                self.assertTrue(any('references' in e for e in pr.check(data, target)[0]))
                with self.assertRaises(pr.RecordError):
                    if data['kind'] == 'image':
                        pr.compile_image_prose(data)
                    else:
                        pr.compile_video(data, target)
                result = self.run_tool('compile', str(path), '--to', target)
                self.assertEqual(result.returncode, 1)
                self.assertFalse(result.stdout)
                for private in (asset['path'], asset['source'], 'rope.wav'):
                    self.assertNotIn(private, result.stderr)
        for data in (image, video):
            data.update(references=[valid], style=dict(path='parallel to the quay', medium='ink'))
            self.assertEqual(pr.check(data, 'prose'), ([], []))
            text = pr.compile_image_prose(data) if data is image else pr.compile_video(data, 'prose')
            self.assertIn(asset['role'], text)
            self.assertIn('parallel to the quay', text)
            self.assertNotIn(asset['path'], text)

    def test_a_missing_licence_does_not_turn_an_asset_into_a_description(self):
        source = PLUGIN / 'skills/pipeline-core/assets/passport/example.json'
        photo = json.loads(source.read_text(encoding='utf-8'))['assets'][0]
        licence = photo.pop('licence')
        for ref in (photo, dict(photo, license=licence), dict(path=photo['path'], license=licence)):
            for kind, field, target in (('image', 'background', 'prose'), ('video', 'audio', 'kling3')):
                with self.subTest(ref=ref, kind=kind):
                    data = dict(pr.EXAMPLES[kind], **{field: ref})
                    self.assertTrue(any('file metadata' in e for e in pr.check(data, target)[0]))
                    del data[field]
                    data['references'] = [dict(ref, role='paper stock', label='Image 1')]
                    data['lighting'] = dict(source='west window', path='across the print')
                    self.assertFalse(pr.check(data, 'prose')[0])
                    out = pr.compile_image_prose(data) if kind == 'image' else pr.compile_video(data, 'prose')
                    self.assertIn('paper stock', out)
                    self.assertIn('across the print', out)
                    self.assertNotIn(photo['path'], out)
                    self.assertNotIn(photo['source'], out)

    def test_partial_project_assets_are_not_written_into_generation_cues(self):
        outputs = PLUGIN / 'tests/fixtures/companion/open-assets-result.json'
        sound = json.loads(outputs.read_text(encoding='utf-8'))['outputs'][0]
        for asset in (dict(path='missing.jpg'), dict(path='private/red.tiff', role='material'),
                      dict(path='private/ink', source='https://example.org/scan'),
                      dict(path='shot-03'), sound):
            for kind, key in (('image', 'background'), ('video', 'audio')):
                with self.subTest(asset=asset, key=key):
                    data = dict(pr.EXAMPLES[kind], **{key: [asset]})
                    target = 'prose' if kind == 'image' else 'kling3'
                    errors, _ = pr.check(data, target)
                    self.assertTrue(any('references' in e for e in errors))
                    with self.assertRaises(pr.RecordError):
                        if kind == 'image':
                            pr.compile_image_prose(data)
                        else:
                            pr.compile_video(data, target)
                    self.assertNotIn(asset['path'], ' '.join(errors))

    def test_visual_paths_can_describe_motion_but_not_a_file(self):
        data = dict(kind='image', summary='An oar on a bench.')
        for key in ('style', 'lighting', 'camera'):
            for asset in (dict(path='hit.wav'), dict(path='private/roll'),
                          dict(path=r'private\take'), dict(path='take', sha256='a' * 64),
                          dict(path='scan', source='https://example.org/card')):
                with self.subTest(field=key, asset=asset):
                    self.assertTrue(pr.check(dict(data, **{key: asset}), 'prose')[0])
            direction = dict(data, **{key: dict(path='across the grain')})
            self.assertFalse(pr.check(direction, 'prose')[0])
            self.assertIn('across the grain', pr.compile_image_prose(direction))

    def test_ideogram_export_labels_an_edit_as_a_layout_draft(self):
        with tempfile.TemporaryDirectory() as d:
            record = pathlib.Path(d, 'design.json')
            for data in ({'edit': {'change': 'Repaint the wall'}}, {'references': [{'role': 'product'}]}, {}):
                with self.subTest(data=data):
                    record.write_text(json.dumps(dict(kind='image', summary='A painted wall', **data)))
                    run = self.run_tool('compile', str(record), '--to', 'ideogram')
                    self.assertEqual(run.returncode, 0, run.stderr)
                    self.assertIn('high_level_description', json.loads(run.stdout))
                    if data:
                        self.assertIn('generation caption', run.stderr)
                        self.assertIn('instruction', run.stderr)
                    else:
                        self.assertFalse(run.stderr)
                    self.assertFalse(self.run_tool('compile', str(record), '--to', 'prose').stderr)

    def test_kling3_request_and_archival_exports(self):
        with tempfile.TemporaryDirectory() as d:
            record = pathlib.Path(d, 'film.json')
            record.write_text(json.dumps(pr.EXAMPLES['video']))
            run = self.run_tool('compile', str(record), '--to', 'kling3')
            self.assertEqual(run.returncode, 0, run.stderr)
            body = json.loads(run.stdout)
            self.assertEqual(set(body), {'prompt', 'settings'})
            self.assertEqual(body['settings'], dict(duration=8, multi_shot=True, aspect_ratio='9:16', audio='native'))
            segments = body['prompt'].split(';')
            self.assertEqual(len(segments), 3)
            self.assertTrue(segments[0].startswith('shot 1, 4, '))
            self.assertTrue(segments[1].strip().startswith('shot 2, 4, '))
            self.assertEqual(segments[2], '')
            self.assertIn('"First batch is ready."', segments[1])
            self.assertNotIn('9:16', body['prompt'])
            for old in ('kling', 'sora'):
                run = self.run_tool('compile', str(record), '--to', old)
                self.assertEqual(run.returncode, 0)
                self.assertIn('archive', run.stderr)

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
