"""The repository as a Claude plugin marketplace: manifests, documented naming rules and limits, and Claude's own
validator when the `claude` command is installed."""
import json
import pathlib
import re
import shutil
import subprocess
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
PLUGIN = ROOT / 'plugins/framecore-work-creative-studio'
MARKET = json.loads((ROOT / '.claude-plugin/marketplace.json').read_text())
CLAUDE = json.loads((PLUGIN / '.claude-plugin/plugin.json').read_text())
PORTABLE = json.loads((PLUGIN / 'plugin.json').read_text())
RESERVED = {'claude-plugins-official', 'claude-code-plugins', 'anthropic-plugins', 'agent-skills', 'claude-community', 'github', 'gh', 'npm', 'pip', 'uv', 'cargo'}


class Manifests(unittest.TestCase):
    def test_companion_pins_carry_the_version_they_declare(self):
        # 2026-10-30: Toolbox 1.3.2 reached main while this marketplace still pinned 1.3.1 at a1295ea, so the
        # owner's Claude Desktop kept installing 1.3.1. Each pinned commit must hold the version its entry declares.
        import urllib.request
        entries = {e['name']: e for e in MARKET['plugins']}
        # Since 1.163.1 Toolbox is not listed here (it lives only in its own marketplace), so only Open Assets is pinned.
        for name in ('framecore-open-assets',):
            source = entries[name]['source']
            repo = source['url'].removeprefix('https://github.com/').removesuffix('.git')
            url = f"https://raw.githubusercontent.com/{repo}/{source['sha']}/{source['path']}/.claude-plugin/plugin.json"
            try:
                with urllib.request.urlopen(url, timeout=15) as response:
                    manifest = json.loads(response.read().decode('utf-8'))
            except OSError as error:
                self.skipTest(f'GitHub not reachable for the {name} pin: {error}')
            self.assertEqual((manifest['name'], manifest['version']), (name, entries[name]['version']), name)

    def test_companion_pins_agree_across_marketplace_and_registries(self):
        # 2026-10-31 Codex retest: the marketplace pinned Toolbox 1.3.3 while both registries still described 1.3.1,
        # so intake warned "Studio reviewed 1.3.1" and `extensions.py list` showed nothing.
        entries = {e['name']: e for e in MARKET['plugins']}
        companions = json.loads((PLUGIN / 'skills/pipeline-core/assets/companion-registry.json').read_text())['companions']
        extensions = {e['id']: e for e in json.loads(
            (PLUGIN / 'skills/workflow-orchestrator/assets/extensions/extensions.json').read_text())['extensions']}
        for market, registry, extension in (('framecore-open-assets', 'framecore-open-assets', 'framecore-open-assets'),):
            pin = (entries[market]['version'], entries[market]['source']['sha'])
            reviewed = companions[registry]['reviewed']
            self.assertEqual((reviewed['version'], reviewed['commit']), pin, registry)
            self.assertEqual((extensions[extension]['package']['version'], extensions[extension]['reviewed_commit']), pin, extension)

    def test_companion_skill_names_cover_each_host(self):
        # 2026-10-31 Codex retest: Codex lists the native entries as `toolbox` and `open-assets`, so a check for
        # `toolbox:toolbox` alone reported an installed Toolbox as missing.
        companions = json.loads((PLUGIN / 'skills/pipeline-core/assets/companion-registry.json').read_text())['companions']
        self.assertEqual(companions['toolbox']['skill_names'], {'claude': 'toolbox:toolbox', 'codex': 'toolbox'})
        self.assertEqual(companions['framecore-open-assets']['skill_names'],
                         {'claude': 'framecore-open-assets:open-assets', 'codex': 'open-assets'})
        routing = (PLUGIN / 'skills/pipeline-core/references/companion-routing.md').read_text()
        self.assertIn('## Skill names by host', routing)
        for path in ('skills/pipeline-core/references/companion-routing.md', 'skills/reference-pack-curator/SKILL.md',
                     'skills/workflow-orchestrator/references/extensions.md'):
            text = (PLUGIN / path).read_text()
            self.assertIn('skill-names-by-host', text, path)

    def test_claude_manifest_matches_the_package_identity(self):
        for key in ('name', 'version', 'description', 'author', 'keywords'):
            self.assertEqual(CLAUDE[key], PORTABLE[key], key)
        self.assertEqual(CLAUDE['license'], 'Apache-2.0')

    def test_marketplace_lists_the_package_by_relative_source(self):
        self.assertEqual(MARKET['name'], 'framecore-works')
        self.assertTrue(MARKET['owner']['name'])
        # Studio plus companions in this repository; Open Assets is standalone and pinned to its own repository (2026-10-29).
        # Earshot comes only through FrameCore Works Toolbox, which has its own marketplace: no earshot-audio entry here.
        entries = {e['name']: e for e in MARKET['plugins']}
        self.assertNotIn('earshot-audio', entries)
        entry = entries[PORTABLE['name']]
        self.assertEqual(entry['version'], PORTABLE['version'])
        self.assertEqual((ROOT / entry['source']).resolve(), PLUGIN.resolve())
        assets = entries['framecore-open-assets']['source']
        self.assertEqual((assets['source'], assets['url'], assets['path']),
                         ('git-subdir', 'https://github.com/FrameCoreWorks/framecore-open-assets.git', 'plugins/framecore-open-assets'))
        self.assertRegex(assets['sha'], r'^[0-9a-f]{40}$')
        # Owner question 2026-10-30: installing Studio from this marketplace in Claude Code also installs Toolbox.
        # Owner report 2026-10-31: the Claude apps listed Toolbox twice, once from this marketplace and once from
        # Toolbox's own. Toolbox is now listed only in its own marketplace and the dependency names it there, which
        # needs the cross-marketplace allowlist (checked with Claude Code 2.1.316). It sits in the marketplace entry,
        # not in plugin.json, so an uploaded or synced copy still loads.
        # Owner decision 2026-11-18 (one marketplace test, then rollout): Toolbox, FrameMotion and FrameCut are listed
        # here as git-subdir entries of their own repositories without a sha, so each follows its repository's main and
        # its plugin.json version; Open Assets stays pinned. The dependencies name them in this same marketplace, so no
        # cross-marketplace allowlist is needed (checked 2026-11-18 with Claude Code 2.1.327: "+ 3 dependencies").
        for name, repo in (('toolbox', 'framecore-works-toolbox'), ('framemotion', 'framemotion'), ('framecut', 'framecut')):
            source = entries[name]['source']
            self.assertEqual((source['source'], source['path']), ('git-subdir', f'plugins/{name}'), name)
            self.assertTrue(source['url'].lower().startswith('https://github.com/framecoreworks/' + repo), name)
            self.assertNotIn('sha', source, name)
            self.assertNotIn('version', entries[name], name)
        self.assertNotIn('allowCrossMarketplaceDependenciesOn', MARKET)
        self.assertEqual(entry['dependencies'], ['toolbox', 'framemotion', 'framecut'])
        self.assertNotIn('dependencies', CLAUDE)
        for item in MARKET['plugins']:
            if isinstance(item['source'], dict):
                continue
            self.assertTrue(item['source'].startswith('./') and '..' not in item['source'], item['name'])
            manifest = json.loads((ROOT / item['source'] / '.claude-plugin/plugin.json').read_text(encoding='utf-8'))
            self.assertEqual((manifest['name'], manifest['version']), (item['name'], item['version']))

    def test_documented_naming_rules(self):
        self.assertRegex(MARKET['name'], r'^[A-Za-z0-9][A-Za-z0-9._-]*$')
        self.assertNotIn(MARKET['name'].lower(), RESERVED)
        self.assertFalse(MARKET['name'].startswith('claudeai-'))
        self.assertRegex(CLAUDE['name'], r'^[a-z0-9]+(-[a-z0-9]+)*$')
        self.assertFalse(re.match(r'^(claude-|anthropic-|anthropics-|cc-plugin-)', CLAUDE['name']))
        for skill in (PLUGIN / 'skills').glob('*/SKILL.md'):
            name = skill.parent.name
            self.assertTrue(len(name) <= 64 and re.fullmatch(r'[a-z0-9-]+', name) and 'claude' not in name and 'anthropic' not in name, name)

    def test_documented_limits_of_the_claude_apps(self):
        files = [p for p in PLUGIN.rglob('*') if p.is_file() and '__pycache__' not in p.parts]
        self.assertLess(len(files), 5000)
        self.assertLess(sum(p.stat().st_size for p in files), 200 * 1024 * 1024)
        self.assertFalse((PLUGIN / 'bin').exists(), 'a top-level bin/ folder makes the Claude apps refuse the plugin')

    def test_install_guide_names_the_marketplace_and_plugin(self):
        guide = (ROOT / 'CLAUDE_INSTALL.md').read_text()
        self.assertIn('/plugin marketplace add FrameCoreWorks/framecore-works-creative-studio', guide)
        self.assertIn('framecore-work-creative-studio@framecore-works', guide)
        self.assertIn('[CLAUDE_INSTALL.md](CLAUDE_INSTALL.md)', (ROOT / 'INSTALL.md').read_text())

    def test_install_guide_runs_from_the_shell_and_handles_a_synced_copy(self):
        guide = (ROOT / 'CLAUDE_INSTALL.md').read_text()
        prompt = guide.split('## Paste this prompt', 1)[1].split('```text', 1)[1].split('```', 1)[0]
        # Owner request 2026-10-30: one plain sentence for non-technical users; the guide carries the procedure.
        for phrase in ('https://github.com/FrameCoreWorks/framecore-works-creative-studio', 'installation guide', 'five plain sentences'):
            self.assertIn(phrase, prompt)
        for phrase in ('claude plugin list', 'Synced from claude.ai', '32 skills', 'CLAUDE_CODE_REMOTE', 'Customize > Plugins',
                       'command -v claude', 'framecore-work-creative-studio@synced', 'claude plugin disable framecore-work-creative-studio@synced',
                       'releases/latest', 'only in the terminal CLI'):
            self.assertIn(phrase, guide)
        self.assertIn('CLAUDE_INSTALL.md#paste-this-prompt', (ROOT / 'README.md').read_text())
        self.assertIn('CLAUDE_INSTALL.md#6-update-and-remove', (ROOT / 'UPDATE.md').read_text())
        for case in ('CI-01', 'CI-02', 'CI-03', 'CI-04', 'CI-05'):
            self.assertIn(case, (ROOT / 'docs/host-evals.md').read_text())


class Guides(unittest.TestCase):
    def test_installation_flows_into_the_same_companion_setup_on_every_host(self):
        # Owner request 2026-10-30: the same plain prompt and the same setup (Open Assets, then Toolbox's numbered list) everywhere.
        prompts = set()
        for name in ('CODEX_INSTALL.md', 'CHATGPT_INSTALL.md', 'CLAUDE_INSTALL.md'):
            text = (ROOT / name).read_text()
            prompts.add(text.split('## Paste this prompt', 1)[1].split('```text', 1)[1].split('```', 1)[0])
            self.assertIn('first\ncompanion setup in the same conversation', text, name)
            self.assertIn('Right after the final check, in the same conversation', text, name)
            earshot = text.split('## Earshot in FrameCore Works Toolbox', 1)[1].split('\n## ', 1)[0]
            for needle in ('plain words', 'full (recommended, about 2.6 GB', 'light (about 470 MB)', 'install --tier <full|light>',
                           'fetch-models --yes', 'status --json', '*.hf.co', 'capabilities/earshot/scripts/runtime.py', 'candidates'):
                self.assertIn(needle, earshot, name)
        self.assertEqual(len(prompts), 1)

    def test_every_install_guide_offers_open_assets_then_toolbox(self):
        # Owner request 2026-10-30: Open Assets first, then Toolbox with a numbered list split into session and computer tools.
        # Owner decisions 2026-10-29: Earshot comes only through FrameCore Works Toolbox;
        # the old earshot-audio plugin is named only in the step that removes it, and Open Assets is standalone.
        for guide in ('CODEX_INSTALL.md', 'CHATGPT_INSTALL.md', 'CLAUDE_INSTALL.md'):
            text = (ROOT / guide).read_text()
            setup = text.split('## After installation: Open Assets, then Toolbox', 1)[1].split('\n## ', 1)[0]
            self.assertLess(setup.index('FrameCore Open Assets'), setup.index('FrameCore Works Toolbox'), guide)
            for needle in ('numbered list', 'ready to use', 'also installs programs', 'how long they last', 'come back later', 'Superpowers'):
                self.assertIn(needle, setup, guide)
            self.assertIn('FrameCoreWorks/framecore-works-toolbox', text, guide)
            self.assertIn('runtime.py status', text, guide)
            self.assertNotIn('plugins/earshot-audio', text, guide)
            self.assertNotIn('earshot-audio:earshot', text, guide)
            rest = text.split('### Moving from Earshot Audio', 1)
            self.assertEqual(len(rest), 2, guide)
            self.assertNotIn('earshot-audio', rest[0], guide)
            self.assertIn('FrameCoreWorks/framecore-open-assets', text, guide)
        self.assertIn('toolbox@framecore-works`', (ROOT / 'CLAUDE_INSTALL.md').read_text())
        self.assertIn('Plugin Creator', (ROOT / 'CHATGPT_INSTALL.md').read_text().split('FrameCore Works Toolbox', 1)[1])

    def test_existing_users_update_without_losses_or_duplicates(self):
        # Owner request 2026-10-31: an update must keep the user's own plugins and skills and never leave two copies.
        # Observed in Claude Code 2.1.316 (CC-20261031-05): re-adding the marketplace with a new tag fails ("source doesn't
        # match"), `claude plugin prune` lists Studio's Toolbox as unneeded, and Toolbox from its own marketplace stays
        # enabled next to Studio's dependency copy.
        guide = (ROOT / 'CLAUDE_INSTALL.md').read_text()
        install = guide.split('## 4. Install', 1)[1].split('```sh', 1)[1].split('```', 1)[0]
        self.assertIn('claude plugin marketplace add FrameCoreWorks/framecore-works-creative-studio\n', install)
        # Since 1.180.7 Studio's marketplace lists Toolbox, FrameMotion and FrameCut itself: no other marketplace is added first.
        self.assertNotIn('framecore-works-toolbox\n', install)
        for phrase in ('claude plugin marketplace remove framecore-works', 'claude plugin list --json',
                       'claude plugin uninstall toolbox@framecore-works-toolbox', 'claude plugin install toolbox@framecore-works`',
                       'Never run `claude plugin prune`',
                       'own plugins, marketplaces, skills and settings'):
            self.assertIn(phrase, guide)
        self.assertNotIn('add the marketplace again with the new tag', guide)
        codex = (ROOT / 'CODEX_INSTALL.md').read_text()
        for phrase in ('codex plugin marketplace add FrameCoreWorks/framecore-works-creative-studio',
                       'codex plugin add framecore-work-creative-studio@framecore-works',
                       'codex plugin add toolbox@framecore-works\n', 'codex plugin add framemotion@framecore-works\n',
                       'codex plugin add framecut@framecore-works\n', 'codex plugin add framecore-open-assets@framecore-works',
                       'installation.json'):
            self.assertIn(phrase, codex)
        update = (ROOT / 'CODEX_UPDATE.md').read_text()
        for phrase in ('codex plugin marketplace upgrade framecore-works', 'codex plugin add framecore-work-creative-studio@framecore-works',
                       'installation.json'):
            self.assertIn(phrase, update)

    def test_guides_install_companions_only_from_the_single_marketplace(self):
        # Audits 2026-11-29 (Fable F-002, Gemini F-04): after 1.180.7 the guides still told users to add the companions'
        # own marketplaces and install toolbox@framecore-works-toolbox, framemotion@framemotion and framecut@framecut,
        # which installs a second copy next to Studio's dependency. Old names may appear only in removal steps.
        files = ['CLAUDE_INSTALL.md', 'CODEX_INSTALL.md', 'CODEX_UPDATE.md', 'CHATGPT_INSTALL.md', 'UPDATE.md',
                 'plugins/framecore-work-creative-studio/skills/workflow-orchestrator/references/extensions.md']
        for name in files:
            text = (ROOT / name).read_text()
            for stale in ('plugin install toolbox@framecore-works-toolbox', 'plugin add toolbox@framecore-works-toolbox',
                          'plugin install framemotion@framemotion', 'plugin add framemotion@framemotion',
                          'plugin install framecut@framecut', 'plugin add framecut@framecut',
                          'marketplace add FrameCoreWorks/framemotion', 'marketplace add FrameCoreWorks/framecut',
                          'voice-narration@framecore-works', 'brand-kit@framecore-works', 'describes the older layout'):
                self.assertFalse(stale in text, f'{name}: {stale}')
        guide = (ROOT / 'CLAUDE_INSTALL.md').read_text()
        for name in ('toolbox', 'framemotion', 'framecut', 'framecore-open-assets'):
            self.assertIn(f'`{name}@framecore-works`', guide, name)

    def test_companion_versions_agree_across_registries_and_readme(self):
        # Audits 2026-11-29 (Fable F-003, Gemini F-10): the registries still described Toolbox 1.17.0, FrameMotion 0.4.0
        # and FrameCut 0.1.4 and the README other versions again. One reviewed version per companion, stated everywhere.
        companions = json.loads((PLUGIN / 'skills/pipeline-core/assets/companion-registry.json').read_text())['companions']
        extensions = {e['id']: e for e in json.loads(
            (PLUGIN / 'skills/workflow-orchestrator/assets/extensions/extensions.json').read_text())['extensions']}
        readme = (ROOT / 'README.md').read_text()
        for registry, extension, label in (('toolbox', 'framecore-works-toolbox', 'Toolbox'), ('framemotion', 'framemotion', 'FrameMotion'),
                                           ('framecut', 'framecut', 'FrameCut'), ('framecore-open-assets', 'framecore-open-assets', 'Open Assets')):
            reviewed = companions[registry]['reviewed']
            self.assertEqual((extensions[extension]['package']['version'], extensions[extension]['reviewed_commit']),
                             (reviewed['version'], reviewed['commit']), registry)
            self.assertIn(f'{label} {reviewed["version"]}', readme, label)
        # Without Toolbox, routing sends sound work to the Earshot copy bundled in FrameMotion (Gemini F-03).
        self.assertEqual(companions['framemotion']['capabilities']['earshot']['operations'],
                         companions['toolbox']['capabilities']['earshot']['operations'])

    def test_installation_ends_with_the_final_check_and_updates_with_the_update_check(self):
        for guide in ('CODEX_INSTALL.md', 'CHATGPT_INSTALL.md', 'CLAUDE_INSTALL.md'):
            self.assertIn('--final --host', (ROOT / guide).read_text(), guide)
        for guide in ('CODEX_UPDATE.md', 'CHATGPT_UPDATE.md', 'CLAUDE_INSTALL.md', 'UPDATE.md'):
            self.assertIn('--update --host', (ROOT / guide).read_text(), guide)


@unittest.skipUnless(shutil.which('claude'), 'the claude command is not installed')
class ClaudeValidator(unittest.TestCase):
    def test_claude_plugin_validate_passes_for_plugin_and_marketplace(self):
        for target in (PLUGIN, ROOT):
            done = subprocess.run(['claude', 'plugin', 'validate', str(target), '--strict'], capture_output=True, text=True, timeout=120)
            self.assertEqual(done.returncode, 0, done.stdout + done.stderr)


if __name__ == '__main__':
    unittest.main()
