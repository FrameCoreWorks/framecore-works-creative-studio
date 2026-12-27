"""Companion results (delivery-documentation/scripts/companion_intake.py): a framecore-task-result/1 from Toolbox or
Open Assets is checked against the shared schema, the companion registry and the actual file bytes before Studio uses it."""
import contextlib
import hashlib
import importlib.util
import io
import json
import pathlib
import tempfile
import unittest
from unittest import mock

PLUGIN = pathlib.Path(__file__).resolve().parent.parent
TOOL = PLUGIN / 'skills/delivery-documentation/scripts/companion_intake.py'
spec = importlib.util.spec_from_file_location('companion_intake', TOOL)
intake = importlib.util.module_from_spec(spec)
spec.loader.exec_module(intake)
FIXTURES = PLUGIN / 'tests/fixtures/companion'
SCHEMA = PLUGIN / 'skills/pipeline-core/assets/companion-contract.schema.json'


def run(*args):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = intake.main(list(args))
    return code, out.getvalue(), err.getvalue()


class Intake(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = pathlib.Path(self.tmp.name)
        (self.dir / 'hit.wav').write_bytes(b'wav')

    def tearDown(self):
        self.tmp.cleanup()

    def result(self, name='toolbox-earshot-result.json', **change):
        doc = json.loads((FIXTURES / name).read_text())
        for item in doc['outputs']:
            item['path'] = str(self.dir / item['path'])
        doc.update(change)
        path = self.dir / ('r-' + name)
        path.write_text(json.dumps(doc))
        return path, doc

    def test_schema_is_the_shared_contract_byte_for_byte(self):
        self.assertEqual(hashlib.sha256(SCHEMA.read_bytes()).hexdigest(),
                         'e7cc0f4e612395768e8c8c6cf2a033a555bc69b4c8ea5ca45c4db019a342897a')

    def test_both_companions_pass_and_outputs_are_recorded_not_reviewed(self):
        for name in ('toolbox-earshot-result.json', 'open-assets-result.json'):
            path, _ = self.result(name)
            code, out, _ = run('check', str(path), '--json')
            report = json.loads(out)
            self.assertEqual((code, report['status']), (0, 'PASS'), report)
            entry = report['ledger_entry']
            self.assertEqual(entry['outputs'][0]['review'], 'not_reviewed')
            self.assertEqual(entry['outputs'][0]['sha256'], hashlib.sha256(b'wav').hexdigest())

    def test_framecut_bundle_cannot_answer_a_transcription_request(self):
        provider = dict(plugin='framecut', version='0.26.2', capability='framecut', operation='transcribe')
        _, doc = self.result(provider=provider, status='partial', commands_run=[
            {'argv': ['framecut.py', 'verify', '--bundle', 'cut'], 'exit_code': 0}])
        self.assertEqual(intake.check(doc, self.dir)['errors'][0]['code'], 'OPERATION_MISMATCH')
        provider['operation'] = 'render'
        self.assertEqual(intake.check(doc, self.dir)['status'], 'PASS')
        provider['operation'] = 'transcribe'
        doc['commands_run'][0]['argv'] = ['framecut.py', 'transcribe', 'project.json']
        self.assertEqual(intake.check(doc, self.dir)['status'], 'PASS')

    def test_changed_or_missing_output_bytes_fail(self):
        path, _ = self.result()
        (self.dir / 'hit.wav').write_bytes(b'changed')
        code, out, _ = run('check', str(path), '--json')
        self.assertEqual(code, 1)
        self.assertIn('HASH_MISMATCH', [e['code'] for e in json.loads(out)['errors']])
        (self.dir / 'hit.wav').unlink()
        code, out, _ = run('check', str(path), '--json')
        self.assertIn('OUTPUT_MISSING', [e['code'] for e in json.loads(out)['errors']])

    def test_unknown_companion_or_capability_fails(self):
        for provider in ({'plugin': 'earshot-audio', 'capability': 'earshot', 'operation': 'run'},
                         {'plugin': 'toolbox', 'capability': 'voice', 'operation': 'run'}):
            path, _ = self.result(provider=provider)
            code, out, _ = run('check', str(path), '--json')
            self.assertEqual(code, 1)
            self.assertIn('UNKNOWN_PROVIDER', [e['code'] for e in json.loads(out)['errors']])

    def test_schema_violation_fails(self):
        path, _ = self.result(status='completed')
        code, out, _ = run('check', str(path), '--json')
        self.assertEqual(code, 1)
        self.assertIn('SCHEMA', [e['code'] for e in json.loads(out)['errors']])

    def test_warnings_and_unexecuted_checks_are_carried_into_the_ledger(self):
        path, _ = self.result(warnings=['ran on an unlocked legacy runtime'])
        report = json.loads(run('check', str(path), '--json')[1])
        self.assertEqual(report['ledger_entry']['warnings'], ['ran on an unlocked legacy runtime'])
        self.assertEqual(report['ledger_entry']['unexecuted_checks'][0]['check'], 'listening_review')

    def test_a_non_success_result_is_recorded_but_places_nothing(self):
        for status in ('needs_consent', 'failed'):
            path, _ = self.result(status=status)
            code, out, _ = run('check', str(path), '--json')
            report = json.loads(out)
            self.assertEqual((code, report['status']), (0, 'PASS'), status)
            self.assertFalse(report['ledger_entry']['placeable'], status)

    def test_a_success_over_a_failed_check_is_refused(self):
        """K-1 (deep review 2026-12-02): whoever builds does not grade; a result that says succeeded or partial while
        its own evidence shows a failed check is refused and places nothing."""
        for status in ('succeeded', 'partial'):
            path, _ = self.result(status=status, verification_evidence=[{'check': 'frame QA every 0.5 s', 'result': 'fail'}])
            code, out, _ = run('check', str(path), '--json')
            report = json.loads(out)
            self.assertEqual((code, report['status']), (1, 'FAIL'), status)
            self.assertEqual(report['errors'][0]['code'], 'STATUS_CONTRADICTS_EVIDENCE')
            self.assertIsNone(report['ledger_entry'])
        path, _ = self.result(status='failed', verification_evidence=[{'check': 'frame QA every 0.5 s', 'result': 'fail'}])
        self.assertEqual(run('check', str(path), '--json')[0], 0, 'an honest failure is still recorded')

    def test_a_verified_success_is_placeable(self):
        path, _ = self.result()
        self.assertTrue(json.loads(run('check', str(path), '--json')[1])['ledger_entry']['placeable'])

    def test_relative_outputs_resolve_against_the_folder_the_companion_ran_in(self):
        doc = json.loads((FIXTURES / 'toolbox-earshot-result.json').read_text())
        (self.dir / 'out').mkdir()
        path = self.dir / 'out' / 'r.json'
        path.write_text(json.dumps(doc))
        code, out, _ = run('check', str(path), '--base', str(self.dir), '--json')
        report = json.loads(out)
        self.assertEqual(code, 0, report)
        self.assertEqual(report['ledger_entry']['outputs'][0]['path'], str((self.dir / 'hit.wav').resolve()))

    def test_declared_size_must_match_the_file(self):
        doc = json.loads((FIXTURES / 'toolbox-earshot-result.json').read_text())
        doc['outputs'][0].update(path=str(self.dir / 'hit.wav'), bytes=999)
        path = self.dir / 'r.json'; path.write_text(json.dumps(doc))
        code, out, _ = run('check', str(path), '--json')
        self.assertEqual(code, 1)
        self.assertIn('SIZE_MISMATCH', [e['code'] for e in json.loads(out)['errors']])

    def test_recorded_paths_are_normalised(self):
        doc = json.loads((FIXTURES / 'toolbox-earshot-result.json').read_text())
        (self.dir / 'sub').mkdir()
        doc['outputs'][0]['path'] = str(self.dir / 'sub' / '..' / 'hit.wav')
        path = self.dir / 'r.json'; path.write_text(json.dumps(doc))
        report = json.loads(run('check', str(path), '--json')[1])
        self.assertEqual(report['ledger_entry']['outputs'][0]['path'], str((self.dir / 'hit.wav').resolve()))

    def test_a_hash_with_a_trailing_newline_is_a_schema_error(self):
        path, _ = self.result(inputs=[{'path': 'a.wav', 'sha256': 'a' * 64 + '\n', 'bytes': 1}])
        self.assertIn('SCHEMA', [e['code'] for e in json.loads(run('check', str(path), '--json')[1])['errors']])

    def test_a_release_other_than_the_reviewed_one_is_warned_not_refused(self):
        path, _ = self.result(provider={'plugin': 'toolbox', 'version': '0.0.1', 'capability': 'earshot',
                                        'operation': 'run', 'command': 'sfx'})
        code, out, _ = run('check', str(path), '--json')
        report = json.loads(out)
        self.assertEqual(code, 0)
        reviewed = json.loads((PLUGIN / 'skills/pipeline-core/assets/companion-registry.json').read_text())['companions']['toolbox']['reviewed']['version']
        self.assertTrue(any(f'reviewed {reviewed}' in w for w in report['ledger_entry']['intake_warnings']))

    def test_framemotion_bundled_earshot_is_a_registered_provider(self):
        # Audit 2026-11-29 (Gemini F-03): without Toolbox, companion routing sends sound work to the Earshot copy bundled
        # in FrameMotion, whose envelope reports plugin 'framemotion', capability 'earshot'; intake must accept it.
        reviewed = json.loads((PLUGIN / 'skills/pipeline-core/assets/companion-registry.json').read_text())['companions']['framemotion']['reviewed']['version']
        path, _ = self.result(provider={'plugin': 'framemotion', 'version': reviewed, 'capability': 'earshot',
                                        'operation': 'run', 'command': 'sfx'})
        code, out, _ = run('check', str(path), '--json')
        report = json.loads(out)
        self.assertEqual((code, report['status']), (0, 'PASS'), report)
        self.assertEqual(report['ledger_entry']['intake_warnings'], [])
        path, _ = self.result(provider={'plugin': 'framemotion', 'version': reviewed, 'capability': 'earshot',
                                        'operation': 'import_source_record'})
        self.assertIn('UNKNOWN_PROVIDER', [e['code'] for e in json.loads(run('check', str(path), '--json')[1])['errors']])

    def test_an_unreadable_output_is_reported(self):
        path, _ = self.result()
        with mock.patch.object(intake, 'sha256', side_effect=PermissionError('denied')):
            code, out, _ = run('check', str(path), '--json')
        self.assertEqual(code, 1)
        self.assertIn('OUTPUT_UNREADABLE', [e['code'] for e in json.loads(out)['errors']])

    def test_unreadable_input_is_exit_2(self):
        bad = self.dir / 'bad.json'; bad.write_text('{not json')
        self.assertEqual(run('check', str(bad))[0], 2)


    def request(self, **change):
        doc = {'contract': 'framecore-task-request/1', 'task_id': 'proj-7:cue-3', 'origin': 'studio',
               'requester': {'plugin': 'framecore-work-creative-studio'},
               'provider': {'plugin': 'toolbox', 'capability': 'earshot', 'operation': 'run', 'command': 'sfx'},
               **change}
        path = self.dir / 'request.json'
        path.write_text(json.dumps(doc))
        return path

    def test_project_views_keep_the_same_companion_choices_and_edit_checkpoint(self):
        skills = PLUGIN / 'skills'
        views = ['pipeline-core/assets/project-state.md', 'pipeline-core/templates/project-state.md',
                 'workflow-orchestrator/assets/cross-host-handoff.template.md']
        for name in views:
            text = (skills / name).read_text()
            if name.startswith('pipeline-core/'):
                self.assertIn('verified output paths', text)
            else:
                self.assertIn('portable aliases', text)
            for field, terms in [('companion_setup', ('superpowers', 'open-assets', 'toolbox', 'framemotion', 'framecut', 'declined')),
                                 ('companion_tasks', ('task_id', 'resume_of', 'placeable', 'not_reviewed', 'revision')),
                                 ('framecut_context', ('board revision', 'approval', 'job ID', 'project hash'))]:
                row = next((line for line in text.splitlines() if line.startswith('- ' + field + ':')), '')
                for term in terms:
                    with self.subTest(view=name, field=field, term=term):
                        self.assertIn(term, row)

    def test_revised_cue_cannot_reuse_the_previous_receipt(self):
        # v1 responses carry task_id but do not repeat the parameters of a cue.
        routing = (PLUGIN / 'skills/pipeline-core/references/companion-routing.md').read_text()
        template = routing.split('- `task_id`: `')[1].split('`')[0]
        ids = [template.replace('<project>', 'film').replace('<item>', 'cue').replace('<revision>', str(i))
               for i in (7, 8)]
        result, _ = self.result(task_id=ids[0])
        for revision, expected in [(7, 0), (8, 1)]:
            request = self.request(task_id=ids[revision - 7], parameters={'cue_frame': revision * 10})
            code, out, _ = run('check', str(result), '--request', str(request), '--json')
            self.assertEqual(code, expected, out)
            if revision == 8:
                self.assertEqual(json.loads(out)['errors'][0]['code'], 'TASK_MISMATCH')

    def test_a_result_must_answer_the_request_it_is_checked_against(self):
        # 2026-11-04 audit ORCH-01: another task's or operation's result passed with placeable true.
        path, doc = self.result()
        code, out, _ = run('check', str(path), '--request', str(self.request()), '--json')
        self.assertEqual((code, json.loads(out)['status']), (0, 'PASS'), out)
        source = self.dir / 'source.wav'; source.write_bytes(b'src')
        record = {'path': str(source), 'sha256': hashlib.sha256(b'src').hexdigest()}
        cases = [('TASK_MISMATCH', {'task_id': 'other-project:old-revision'}, {}),
                 ('OPERATION_MISMATCH', {'provider': {**doc['provider'], 'operation': 'status'}}, {}),
                 ('OPERATION_MISMATCH', {'provider': {**doc['provider'], 'command': 'measure'}}, {}),
                 ('INPUT_MISMATCH', {}, {'inputs': [record]})]
        for code_name, result_change, change in cases:
            with self.subTest(code_name=code_name):
                result, _ = self.result(**result_change)
                code, out, _ = run('check', str(result), '--request', str(self.request(**change)), '--json')
                report = json.loads(out)
                self.assertEqual((code, report['status'], report['ledger_entry']), (1, 'FAIL', None), report)
                self.assertIn(code_name, [e['code'] for e in report['errors']])

    def test_explicit_request_must_validate_even_when_empty(self):
        result, _ = self.result()
        path = self.dir / 'request.json'
        for value in ({}, None, [], {'provider': 'toolbox'}, {'inputs': [{}]}):
            path.write_text(json.dumps(value))
            code, out, _ = run('check', str(result), '--request', str(path), '--json')
            self.assertEqual(code, 1, value)
            self.assertEqual(json.loads(out)['errors'][0]['code'], 'REQUEST_SCHEMA')
        for task in (None, '', '  '):
            result, _ = self.result(task_id=task)
            self.assertEqual(run('check', str(result), '--request', str(self.request(task_id=task)))[0], 1)
        self.assertEqual(run('check', str(result))[0], 0)

    def test_request_inputs_use_the_same_base_and_current_bytes(self):
        source = self.dir / 'source.txt'
        source.write_bytes(b'original')
        item = {'path': 'source.txt', 'sha256': intake.sha256(source)}
        request = self.request(inputs=[item])
        result, _ = self.result(inputs=[dict(item, path=str(source))])
        args = ('check', str(result), '--base', str(self.dir), '--request', str(request), '--json')
        self.assertEqual(run(*args)[0], 0)
        source.write_bytes(b'changed')
        self.assertIn('INPUT_MISMATCH', run(*args)[1])
        source.unlink()
        self.assertEqual(run(*args)[0], 1)

    def test_open_assets_requires_a_matching_production_pair(self):
        _, doc = self.result('open-assets-result.json')
        media = doc['outputs'][0]
        media['role'] = 'media'
        sidecar = self.dir / media['sidecar']
        licence = {'name': 'CC0', 'url': 'https://example.org/licence', 'rights_status': 'eligible',
                   'technical_test_only': False}
        doc['asset'] = {'provider': 'fixture', 'asset_id': 'x', 'licence': licence}
        row = {'provider': 'fixture', 'id': 'x', 'license': licence['name'], 'license_url': licence['url'],
               'rights_status': 'eligible', 'technical_test_only': False, 'saved_path': media['path'],
               'sha256': media['sha256'], 'bytes': media['bytes'], 'task_id': doc['task_id']}
        record = {'path': sidecar.name, 'media_kind': 'source_record', 'role': 'sidecar',
                  'derived_from': [media['sha256']]}

        def ledger(**change):
            sidecar.write_text(json.dumps({**row, **change}))
            record.update(sha256=intake.sha256(sidecar), bytes=sidecar.stat().st_size)
            result = intake.check(doc, self.dir)
            self.assertEqual(result['status'], 'PASS', result)
            return result['ledger_entry']

        self.assertFalse(ledger()['placeable'])
        doc['outputs'].append(record)
        entry = ledger()
        self.assertTrue(entry['placeable'], entry)
        self.assertEqual(entry['outputs'][0]['review'], 'not_reviewed')
        self.assertEqual(entry['outputs'][1]['role'], 'sidecar')
        for change in ({'technical_test_only': True}, {'rights_status': 'blocked'}, {'sha256': '0' * 64},
                       {'saved_path': 'other.wav'}, {'id': 'other'}, {'license': 'other'}):
            self.assertFalse(ledger(**change)['placeable'], change)
        doc['asset'].update(source_url='https://example.org/x', attribution='X by A',
                            credits={'creator': 'A'}, selected_variant={'url': 'https://example.org/x.wav'})
        row.update(source_page=doc['asset']['source_url'], attribution='X by A', creator='A',
                   selected_variant=doc['asset']['selected_variant'])
        self.assertTrue(ledger()['placeable'])
        for change in ({'creator': 'B'}, {'attribution': 'X by B'}, {'source_page': 'https://example.org/y'},
                       {'selected_variant': {'url': 'https://example.org/y.wav'}}):
            self.assertFalse(ledger(**change)['placeable'], change)
        licence['technical_test_only'] = True
        self.assertFalse(ledger()['placeable'])
        licence['technical_test_only'] = False
        licence.update(rights_status='review_sa', share_alike_accepted=True)
        self.assertFalse(ledger(rights_status='review_sa')['placeable'])
        self.assertTrue(ledger(rights_status='review_sa', share_alike_accepted=True)['placeable'])
        licence.update(rights_status='eligible', share_alike_accepted=False)
        media['sidecar'] = None
        self.assertFalse(ledger()['placeable'])
        media['sidecar'] = sidecar.name
        doc['status'] = 'partial'
        self.assertFalse(ledger()['placeable'])
        doc['status'] = 'succeeded'
        doc['provider']['operation'] = 'search'
        self.assertFalse(ledger()['placeable'])

    def test_malformed_paths_do_not_crash_intake(self):
        _, doc = self.result()
        doc['outputs'][0]['path'] = 'bad\x00path'
        self.assertEqual(intake.check(doc, self.dir)['status'], 'FAIL')

    def test_open_assets_helpers_do_not_return_task_results(self):
        _, doc = self.result('open-assets-result.json')
        for name in ('reach', 'domains', 'sheet', 'slice'):
            doc['provider']['operation'] = name
            self.assertEqual(intake.check(doc, self.dir)['status'], 'FAIL', name)

    def test_unchecked_motion_is_inspectable_only(self):
        provider = {'plugin': 'framemotion', 'capability': 'framemotion', 'operation': 'render'}
        for evidence in ([], [{'check': 'frames', 'result': 'not_run'}], [{'check': 'frames', 'result': 'pass'}]):
            _, doc = self.result(provider=provider, verification_evidence=evidence)
            entry = intake.check(doc, self.dir)['ledger_entry']
            self.assertEqual(entry['placeable'], bool(evidence and evidence[0]['result'] == 'pass'))

    def test_a_plan_result_may_answer_a_request_for_its_operation(self):
        path, doc = self.result(provider={**self.result()[1]['provider'], 'operation': 'plan_install', 'command': None},
                                status='needs_consent', outputs=[])
        request = self.request(provider={'plugin': 'toolbox', 'capability': 'earshot', 'operation': 'install'})
        code, out, _ = run('check', str(path), '--request', str(request), '--json')
        report = json.loads(out)
        self.assertEqual((code, report['status'], report['ledger_entry']['placeable']), (0, 'PASS', False), report)


if __name__ == '__main__':
    unittest.main()
