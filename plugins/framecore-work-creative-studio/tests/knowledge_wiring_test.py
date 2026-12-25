"""Knowledge adapted from outside repositories is wired into the skills that must use it, not only stored.

Each row names a shared reference or tool and the entry files (a SKILL.md or a routing reference) that must link it,
so a model loading that owner reaches it in one hop. Add a row when a new reference or tool is integrated.
"""
import os
import pathlib
import unittest

PLUGIN = pathlib.Path(__file__).resolve().parent.parent
S = 'skills/'

WIRING = {
    # Motion-module rows moved to FrameMotion with Studio 1.178.0.
    'pipeline-core/references/craft-rules.md': ['static-graphic-design-creator/SKILL.md', 'pipeline-core/SKILL.md', 'output-critic-iteration/SKILL.md', 'workflow-orchestrator/references/routing-boundaries.md'],
    'pipeline-core/assets/passport/README.md': ['pipeline-core/SKILL.md', 'workflow-orchestrator/SKILL.md', 'creative-video-producer/SKILL.md', 'static-graphic-design-creator/SKILL.md', 'pipeline-core/references/companion-routing.md', 'pipeline-core/references/ideation-method.md'],
    'studio-workstyle-profile/assets/taste/README.md': ['studio-workstyle-profile/SKILL.md', 'workflow-orchestrator/SKILL.md', 'pipeline-core/SKILL.md', 'creative-video-producer/SKILL.md', 'screenplay-story-architect/SKILL.md', 'static-graphic-design-creator/SKILL.md', 'creative-music-video-director/SKILL.md', 'commercial-video-campaign-director/SKILL.md', 'commercial-visual-campaign-director/SKILL.md', 'audio-production-director/SKILL.md', 'pipeline-core/references/ideation-method.md'],
    'marketing/references/brand-dna.md': ['marketing/SKILL.md', 'workflow-orchestrator/SKILL.md', 'pipeline-core/SKILL.md', 'creative-video-producer/SKILL.md', 'static-graphic-design-creator/SKILL.md', 'commercial-video-campaign-director/SKILL.md', 'commercial-visual-campaign-director/SKILL.md', 'pipeline-core/references/brand-kit.md', 'pipeline-core/references/ideation-method.md', 'pipeline-core/references/companion-routing.md'],
    'workflow-orchestrator/references/production-team.md': ['workflow-orchestrator/SKILL.md', 'workflow-orchestrator/references/startup-and-creative-menus.md', 'pipeline-core/SKILL.md'],
    'creative-video-producer/references/shoot-day.md': ['creative-video-producer/SKILL.md'],
    'cinematography/references/production-design.md': ['cinematography/SKILL.md'],
    'marketing/references/pr-launch-and-community.md': ['marketing/SKILL.md'],
    'pipeline-core/assets/craft-lint/README.md': ['static-graphic-design-creator/SKILL.md', 'pipeline-core/SKILL.md', 'output-critic-iteration/SKILL.md'],
    'pipeline-core/assets/design-md/README.md': ['static-graphic-design-creator/SKILL.md', 'pipeline-core/SKILL.md', 'delivery-documentation/SKILL.md', 'workflow-orchestrator/references/brand-identity-workflow.md'],
    'pipeline-core/assets/prompt-examples/README.md': ['static-graphic-design-creator/SKILL.md', 'pipeline-core/SKILL.md'],
    'copy-voice/references/ai-writing-patterns.md': ['copy-voice/SKILL.md', 'pipeline-core/references/loop-protocol.md'],
    'copy-voice/scripts/ai_writing_check.py': ['copy-voice/SKILL.md', 'humanizer/SKILL.md', 'pipeline-core/SKILL.md'],
    'static-graphic-design-creator/references/upscaling.md': ['static-graphic-design-creator/SKILL.md', 'workflow-orchestrator/references/routing-boundaries.md', 'delivery-documentation/references/print-ready-pdf.md'],
    'pipeline-core/references/companion-routing.md': ['pipeline-core/SKILL.md', 'audio-production-director/SKILL.md', 'pipeline-core/references/open-assets-native-routing.md'],
    'delivery-documentation/scripts/companion_intake.py': ['delivery-documentation/SKILL.md', 'pipeline-core/references/companion-routing.md'],
    'ugc/references/disclosure-by-platform-and-market.md': ['ugc/SKILL.md', 'ugc/references/formats-scripts-and-disclosure.md'],
    'delivery-documentation/assets/handoff-letter.en.md': ['delivery-documentation/SKILL.md', 'delivery-documentation/references/client-handoff.md'],
    'delivery-documentation/assets/acceptance-protocol.en.md': ['delivery-documentation/SKILL.md', 'delivery-documentation/references/client-handoff.md'],
    'copy-voice/assets/client-emails.en.md': ['copy-voice/SKILL.md', 'brief-architect/references/client-offer-and-quote.md', 'pipeline-core/references/client-projects.md'],
    'marketing/references/positioning-and-audience-research.md': ['marketing/SKILL.md'],
    'creative-video-producer/references/production-worksheets.md': ['creative-video-producer/SKILL.md'],
    'image-prompt-architect/references/structured-image-prompts.md': ['image-prompt-architect/SKILL.md', 'pipeline-core/assets/prompt-record/README.md', 'static-graphic-design-creator/SKILL.md'],
    'video-prompt-architect/references/structured-video-prompts.md': ['video-prompt-architect/SKILL.md', 'pipeline-core/assets/prompt-record/README.md'],
    'pipeline-core/assets/prompt-record/README.md': ['image-prompt-architect/SKILL.md', 'video-prompt-architect/SKILL.md'],
    'image-prompt-architect/references/narrative-image-prompts.md': ['image-prompt-architect/SKILL.md', 'static-graphic-design-creator/SKILL.md'],
    'video-prompt-architect/references/narrative-video-prompts.md': ['video-prompt-architect/SKILL.md'],
    'video-prompt-architect/references/facial-performance-transfer.md': ['video-prompt-architect/SKILL.md', 'video-prompt-architect/references/generator-dialects.md'],
    'pipeline-core/references/craft-rules.md#frame-empty-space-and-pictures': ['static-graphic-design-creator/SKILL.md', 'output-critic-iteration/references/review-and-repair.md'],
    'output-critic-iteration/references/review-and-repair.md#authored-design-review': ['static-graphic-design-creator/SKILL.md'],
    'research-evidence/references/subject-research.md': ['research-evidence/SKILL.md', 'creative-music-video-director/SKILL.md', 'commercial-video-campaign-director/SKILL.md', 'commercial-visual-campaign-director/SKILL.md', 'static-graphic-design-creator/SKILL.md', 'workflow-orchestrator/SKILL.md', 'pipeline-core/references/ideation-method.md'],
    'pipeline-core/assets/trial-frames/README.md': ['pipeline-core/SKILL.md', 'pipeline-core/references/ideation-method.md', 'workflow-orchestrator/references/studio-contract.md', 'creative-video-producer/SKILL.md', 'screenplay-story-architect/SKILL.md', 'static-graphic-design-creator/SKILL.md', 'creative-music-video-director/SKILL.md', 'commercial-video-campaign-director/SKILL.md', 'commercial-visual-campaign-director/SKILL.md'],
    'pipeline-core/references/short-form-timing.md#frame-rate': ['creative-video-producer/SKILL.md', 'storyboard-sequence-architect/SKILL.md', 'workflow-orchestrator/references/studio-contract.md'],
    'pipeline-core/assets/idea-seeds/README.md': ['pipeline-core/SKILL.md', 'pipeline-core/references/ideation-method.md'],
    'research-evidence/assets/web-reach/README.md': ['research-evidence/SKILL.md'],
    'creative-music-video-director/references/generative-production.md': ['creative-music-video-director/SKILL.md', 'pipeline-core/references/workflow-blueprints.md', 'workflow-orchestrator/references/routing-boundaries.md', 'character-design/SKILL.md', 'image-prompt-architect/references/visual-subject-craft.md', 'output-critic-iteration/references/review-and-repair.md', 'video-prompt-architect/references/narrative-video-prompts.md', 'storyboard-sequence-architect/references/sequence-contract-and-continuity.md', 'creative-video-producer/references/production-worksheets.md'],
}


class KnowledgeWiring(unittest.TestCase):
    def test_startup_references_follow_the_entry_style_and_current_menu(self):
        for name in ('skills/workflow-orchestrator/references/intake-and-reference-authority.md',
                     'skills/pipeline-core/references/studio-integration-policy.md', 'docs/learning-mode.md'):
            page = (PLUGIN / name).read_text(encoding='utf-8')
            for phrase in ('`guided`', '`workflow`', 'one ready line', 'menu request'):
                self.assertIn(phrase, page, name)
            self.assertNotIn('2. Learning mode', page)
            self.assertNotIn('five numbered choices', page)

    def test_every_integrated_reference_is_linked_from_its_owners(self):
        missing = []
        for target, entries in WIRING.items():
            self.assertTrue((PLUGIN / S / target.partition('#')[0]).exists(), target)
            for entry in entries:
                text = (PLUGIN / S / entry).read_text(encoding='utf-8')
                own, _, anchor = target.partition('#')
                rel = os.path.relpath(own, pathlib.Path(entry).parent).replace(os.sep, '/')
                # a link to the file, or to a heading in it, counts; a named anchor must be linked as named
                needles = ['(' + rel + '#' + anchor + ')'] if anchor else ['(' + rel + ')', '(' + rel + '#']
                if not any(n in text for n in needles):
                    missing.append(f'{entry} does not link {target}')
        self.assertEqual(missing, [], '\n'.join(missing))

    def test_the_capability_card_names_every_wired_tool(self):
        card = (PLUGIN / S / 'workflow-orchestrator/assets/capability-card.json').read_text(encoding='utf-8')
        for tool in ('craft_lint.py', 'contrast_check.py', 'design_md.py', 'prompt_examples.py', 'ai_writing_check.py',
                     'web_reach.py', 'taste.py', 'dna.py', 'frames.py'):
            self.assertIn(tool, card)


# The music-video editing page is shared byte for byte with FrameCut (skills/framecut/references/music-video-editing.md),
# whose tools/check.py pins the same hash: change both copies and both pins in the same release.
MUSIC_VIDEO_EDITING_SHA256 = 'c758eb58789e2412e1edf80c1f2a99d1e57412f02f2fe66836ca0fad07c1d092'


class SharedPagesTest(unittest.TestCase):
    def test_music_video_editing_matches_the_framecut_pin(self):
        import hashlib
        data = (PLUGIN / S / 'creative-music-video-director/references/music-video-editing.md').read_bytes()
        self.assertEqual(hashlib.sha256(data).hexdigest(), MUSIC_VIDEO_EDITING_SHA256)


if __name__ == '__main__':
    unittest.main(verbosity=2)
