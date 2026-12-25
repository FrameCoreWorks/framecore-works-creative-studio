#!/usr/bin/env python3
"""The production team: every role has a real owner, rooms use known roles, a brief carries its limits."""
import json
import subprocess
import sys
import unittest
from pathlib import Path

PLUGIN = Path(__file__).resolve().parents[1]
FOLDER = PLUGIN / 'skills/workflow-orchestrator/assets/team'
TEAM = json.loads((FOLDER / 'roles.json').read_text(encoding='utf-8'))
COMPANIONS = {'framemotion', 'framecut', 'toolbox', 'framecore-open-assets'}


def run(*args, code=0):
    done = subprocess.run([sys.executable, str(FOLDER / 'team.py'), *args], capture_output=True, text=True)
    assert done.returncode == code, done.stdout + done.stderr
    return done.stdout + done.stderr


class TeamTest(unittest.TestCase):
    def test_every_role_has_an_owner_that_exists(self):
        self.assertEqual(TEAM['schema'], 'framecore-team/1')
        ids = [r['id'] for r in TEAM['roles']]
        self.assertEqual(len(ids), len(set(ids)))
        for role in TEAM['roles']:
            for field in ('title', 'title_pl', 'department', 'does', 'hands_in'):
                self.assertTrue(role[field], role['id'])
            if role['owner'].startswith('plugin:'):
                self.assertIn(role['owner'].split(':')[1], COMPANIONS)
            else:
                self.assertTrue((PLUGIN / 'skills' / role['owner'] / 'SKILL.md').is_file(), role['id'])
            for path in role.get('read', []):
                self.assertTrue((PLUGIN / 'skills' / path).is_file(), path)

    def test_rooms_are_small_and_known(self):
        ids = {r['id'] for r in TEAM['roles']}
        for name, room in TEAM['rooms'].items():
            self.assertLessEqual(max(map(len, room['waves'])), 5, name)
            self.assertLessEqual(sum(map(len, room['waves'])), 5, name)
            self.assertLessEqual({r for wave in room['waves'] for r in wave}, ids, name)
            self.assertIn('helpers:', run('plan', name))

    def test_brief_has_absolute_paths_and_limits(self):
        text = run('brief', 'copywriter', '--task', 'Write', '--out', 'a.md', '--passport', 'p.json')
        self.assertIn(str(PLUGIN / 'skills/copy-voice/SKILL.md'), text)
        for part in (str(Path('a.md').resolve()), str(Path('p.json').resolve()), 'No paid services', 'Start no helpers', 'do not change the file'):
            self.assertIn(part, text)
        self.assertIn('skill `framecut`', run('brief', 'editor', '--task', 'Cut', '--out', 'b.md'))

    def test_scout_can_deliver_one_file_without_downloading_assets(self):
        text = run('brief', 'asset-scout', '--task', 'Rank the supplied results', '--out', 'sources.md')
        for part in ('shortlist', 'licence', 'Write no other file', 'Start no helpers'):
            self.assertIn(part, text)
        self.assertNotIn('files with licences', text)

    def test_team_card_includes_reviewers_and_menu_is_not_consent(self):
        rules = (FOLDER.parent.parent / 'references/production-team.md').read_text()
        for part in ('Option `7` explains the cost and starts nobody', 'every reviewer', 'self-check'):
            self.assertIn(part, rules)

    def test_cold_viewer_gets_no_background(self):
        text = run('brief', 'cold-viewer', '--task', 'Look', '--out', 'c.md', '--passport', 'p.json')
        self.assertNotIn('Read first', text)
        self.assertNotIn('p.json', text)

    def test_list_names_roles_in_english_first(self):
        self.assertIn('Creative director (Dyrektor kreatywny)', run('list'))

    def test_unknown_role_is_refused(self):
        self.assertIn('no role "chef"', run('brief', 'chef', '--task', 'x', '--out', 'y', code=1))


if __name__ == '__main__':
    unittest.main()
