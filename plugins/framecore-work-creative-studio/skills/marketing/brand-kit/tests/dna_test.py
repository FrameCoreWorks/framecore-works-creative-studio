"""Brand DNA: honest gaps, one page, a passport the companions can read, and a pack without private or unlicensed parts."""
import copy
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest
import zipfile

SCRIPTS = pathlib.Path(__file__).resolve().parent.parent / 'scripts'
SKILLS = SCRIPTS.parents[2]
sys.path.insert(0, str(SCRIPTS))
import dna  # noqa: E402

KIT = {
    'schema_version': 1, 'name': 'Pasieka Lipa', 'spelling': 'Pasieka Lipa; w Pasiece Lipa',
    'colours': {'primary': {'hex': '#1D3B2A', 'role': 'headlines'}, 'accent': {'hex': '#B5541C', 'role': 'prices'},
                'text': {'hex': '#1D1D1B', 'role': 'text'}, 'background': {'hex': '#F7F3EC', 'role': 'ground'}},
    'fonts': {'headline': {'font': 'Fraunces Black', 'licence': 'OFL', 'file': 'f/head.ttf'},
              'body': {'font': 'Brush Pro', 'licence': 'commercial', 'file': 'f/body.otf'}},
    'logo': {'files': {'colour': 'logo.svg'}},
    'voice': {'address': 'Ty', 'tone': ['ciepły'], 'use': ['prosto z pasieki'], 'avoid': ['najlepszy']},
    'claims': {'approved': [{'text': 'Miód z Beskidów', 'source': 'adres'}], 'banned': ['leczy']},
    'legal_lines': ['Miód nie jest lekiem.'], 'do_not': ['cartoon bees'],
    'dna': {'essence': 'Honey that says which meadow it came from.', 'audience': 'People who cook on Sundays',
            'difference': 'Every jar carries the hive number', 'character': ['calm, never sleepy'],
            'signatures': [{'what': 'a hand-stamped number', 'kind': 'visual'}, {'what': 'a lid closing', 'kind': 'sound'}],
            'imagery': {'show': 'hands and jars', 'light': 'low side light', 'avoid': 'stock smiles'},
            'movement': 'slow pour, hard stop', 'sound': 'dry and close',
            'sounds_like': ['Hive 14, lime blossom, July.'], 'never_sounds_like': ['Discover the magic of nature!'],
            'used': [{'idea': 'the jar as a calendar', 'where': 'poster'}], 'decisions': [{'choice': 'no mascot', 'reason': 'too childish'}],
            'status': {k: 'approved' for k in ('essence', 'audience', 'difference', 'character', 'signatures', 'imagery', 'movement',
                                               'sound', 'sounds_like', 'never_sounds_like')}}}


class DnaTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dir = pathlib.Path(self.tmp.name)
        (self.dir / 'brand/f').mkdir(parents=True)
        for name in ('logo.svg', 'f/head.ttf', 'f/body.otf'):
            (self.dir / 'brand' / name).write_text('x', encoding='utf-8')
        self.kit = copy.deepcopy(KIT)

    def run_it(self, *args, code=0):
        path = self.dir / 'brand/brand-kit.json'
        if not path.exists():
            path.write_text(json.dumps(self.kit, ensure_ascii=False), encoding='utf-8')
        done = subprocess.run([sys.executable, str(SCRIPTS / 'brandkit.py'), args[0], str(path), *args[1:]], capture_output=True, text=True,
                              cwd=self.dir, env={**os.environ, 'BRAND_KIT_ROOT': str(self.dir / 'catalog')})
        self.assertEqual(done.returncode, code, done.stdout + done.stderr)
        self.assertNotIn('Traceback', done.stderr)
        return done.stdout + done.stderr

    def test_a_complete_brand_passes(self):
        self.assertEqual(self.run_it('check').strip(), 'PASS')

    def test_the_plain_template_is_all_gaps_and_no_facts(self):
        kit = json.loads((SKILLS / 'pipeline-core/assets/brand-kit.template.json').read_text(encoding='utf-8'))
        kit['dna'] = json.loads((SKILLS / 'pipeline-core/assets/brand-dna.template.json').read_text(encoding='utf-8'))
        self.assertLessEqual(set(kit['dna']), set(dna.FIELDS) | {'status'})
        errors, gaps, _ = dna.check(kit, self.dir)
        self.assertIn('the brand has no name', errors)
        self.assertIn('dna.essence', gaps)
        self.assertNotIn('{', dna.card(kit))

    def test_a_kit_from_before_dna_still_works(self):
        del self.kit['dna']
        self.assertIn('missing: dna.essence', self.run_it('check'))
        self.assertIn('#1d3b2a', self.run_it('card'))

    def test_empty_words_and_bad_values_are_named(self):
        self.kit['dna']['character'] = ['nowoczesna', 'Professional']
        self.kit['dna']['signatures'][0]['kind'] = 'smell'
        self.kit['colours']['text']['hex'] = '#EEEEEE'
        self.kit['logo']['files']['white'] = 'gone.svg'
        text = self.run_it('check', code=1)
        for part in ('any competitor uses', 'kind is one of', 'contrast', 'gone.svg'):
            self.assertIn(part, text)

    def test_what_the_user_did_not_confirm_is_marked_and_kept_out_of_projects(self):
        self.kit['dna']['status'].update({'essence': 'proposed', 'sound': 'observed'})
        self.assertIn('not confirmed by the user: essence', self.run_it('check'))
        self.assertIn('In one sentence (not confirmed)', self.run_it('card'))
        self.assertIn('not confirmed: essence', self.run_it('passport'))
        doc = json.loads((self.dir / 'framecore-passport.json').read_text(encoding='utf-8'))
        self.assertNotIn('which meadow', json.dumps(doc))
        self.assertIn('dry and close', doc['sound']['direction'])

    def test_passport_is_valid_and_gives_companions_the_look(self):
        self.run_it('passport', '--title', 'Spring', '--language', 'pl')
        tool = SKILLS / 'pipeline-core/assets/passport/passport.py'
        checked = subprocess.run([sys.executable, str(tool), 'check'], cwd=self.dir, capture_output=True, text=True)
        self.assertEqual((checked.returncode, checked.stdout.strip()), (0, 'PASS'))
        doc = json.loads((self.dir / 'framecore-passport.json').read_text(encoding='utf-8'))
        self.assertEqual(doc['look']['colors'], {'ground': '#f7f3ec', 'ink': '#1d1d1b', 'accent': '#b5541c', 'second': '#1d3b2a'})
        self.assertEqual(doc['look']['fonts']['display'], {'family': 'Fraunces', 'weight': 900, 'file': 'brand/f/head.ttf'})
        self.assertEqual(doc['subject']['already_used'], ['the jar as a calendar'])
        self.assertEqual(doc['brief']['brand_kit'], 'brand/brand-kit.json')
        self.assertNotIn('locked', doc)

    def test_an_existing_passport_keeps_its_decisions(self):
        tool = [sys.executable, str(SKILLS / 'pipeline-core/assets/passport/passport.py')]
        for args in (['init', '--title', 'Mine'], ['set', 'look.colors.accent', '#ff0000'], ['set', 'look.movement', 'fast'],
                     ['decide', 'my look', '--lock', 'look.movement']):
            subprocess.run(tool + args, cwd=self.dir, check=True, capture_output=True)
        text = self.run_it('passport')
        self.assertIn('different from the brand: look.colors.accent, look.movement', text)
        doc = json.loads((self.dir / 'framecore-passport.json').read_text(encoding='utf-8'))
        self.assertEqual((doc['project']['title'], doc['look']['colors']['accent'], doc['look']['movement']), ('Mine', '#ff0000', 'fast'))
        self.assertIn('nothing to fill', self.run_it('passport'))

    def test_learn_writes_the_file_and_a_new_revision(self):
        self.run_it('learn', '--decision', 'no yellow', '--reason', 'looks like a rival')
        text = self.run_it('learn', '--used', 'hive numbers as a lottery', '--where', 'reel', '--brand', 'Pasieka Lipa')
        self.assertIn('revision 1', text)
        saved = json.loads((self.dir / 'catalog/pasieka-lipa/rev-0001.json').read_text(encoding='utf-8'))
        self.assertEqual(saved, json.loads((self.dir / 'brand/brand-kit.json').read_text(encoding='utf-8')))
        self.assertEqual((len(saved['dna']['used']), len(saved['dna']['decisions'])), (2, 2))
        self.run_it('learn', code=2)

    def test_learn_never_mixes_two_companies(self):
        self.run_it('learn', '--used', 'a', '--brand', 'Pasieka Lipa')
        path = self.dir / 'brand/brand-kit.json'
        path.write_text(json.dumps({**self.kit, 'name': 'Other'}), encoding='utf-8')
        before = path.read_text(encoding='utf-8')
        self.run_it('learn', '--used', 'b', '--brand', 'Pasieka Lipa', code=2)
        self.assertEqual(path.read_text(encoding='utf-8'), before)

    def test_pack_holds_what_may_be_shared(self):
        text = self.run_it('pack', '--out', 'out.zip', '--language', 'pl', '--without-notes')
        self.assertIn('left out: f/body.otf', text)
        with zipfile.ZipFile(self.dir / 'out.zip') as archive:
            names = archive.namelist()
            inside = json.loads(archive.read('brand-kit.json'))
            readable = archive.read('BRAND-DNA.md').decode('utf-8')
        self.assertIn('fonts/headline-head.ttf', names)
        self.assertFalse([n for n in names if 'body' in n])
        self.assertEqual(inside['logo']['files']['colour'], 'logo/colour-logo.svg')
        self.assertIn('DNA marki', readable)
        self.assertNotIn('mascot', readable + json.dumps(inside))
        self.run_it('pack', '--out', 'out.zip', code=2)

    def test_damaged_kits_are_refused_plainly(self):
        for change in ({'dna': []}, {'name': None}, {'dna': {'used': ['x']}}, {'dna': {'essence': 3}}, {'colours': 'red'}):
            with self.assertRaises(ValueError):
                dna.check({**self.kit, **change}, self.dir)


if __name__ == '__main__':
    unittest.main()
