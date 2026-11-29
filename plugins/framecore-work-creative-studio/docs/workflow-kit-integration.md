# Workflow kit integration, dev.30

Source: https://github.com/FrameCoreWorks/framecore-works-codex-chatgpt-workflow-kit

Pinned commit: `55c8bf19962c7bf7fb43648637ee433d990eb2a9`. Upstream package version: 1.1.0. The complete 359-file tracked source (including 35 skill bundles, agent templates, CLI, schemas, examples, tests, docs and license) is recorded path by path with hashes in `integrations/workflow-kit/source-manifest.json`; the source itself is the pinned commit. Since 1.181.0 (owner decision 2026-11-29) Studio keeps only the non-skill pointers at the old `SKILL.md` paths, the example artifacts that the artifact schemas cite, and the upstream licence and notice; the archive, the `SKILL.source.md` copies and the rest of the mirror were removed. The active plugin contains 37 top-level skills, including one existing compatibility alias. Twenty new skill entrypoints were added; fifteen source capabilities were merged into existing Studio owners. The remaining files are provenance, not another set of installed agents or skills.

## Authority decisions

Pipeline Core now governs shared artifact/state/handoff contracts, the bounded Loop Protocol and source-to-request prompt binding. Copy Voice owns ready-to-use copy and Humanizer remains its voice-review support. Creative Video Producer coordinates end-to-end video; Caption Studio, OpenCut, Remotion and HyperFrames own their scoped production routes. Reference Pack Curator and Asset Manifest add explicit source authority and version traceability. Hipson Adapter adds bounded instruction/research packets. Existing deep domain knowledge stays connected through the same route.

Studio’s stronger decisions govern conditional, trigger-based creative research, Quick-first short ideas, one targeted clarification after rejection, complete Static Graphic Design Creator, Audio Production Director naming, observed host capabilities, required continuity versus execution readiness, and user-scoped profile persistence. Repository onboarding-preference-tuning merges into studio-workstyle-profile; storyboard-director merges into storyboard-sequence-architect; producer-ai-task-builder merges into audio-production-director. No second active catalog, onboarding sequence or music owner is introduced.

Upstream installation instructions describe separate native/project-local installations. They are retained as source material only. The plugin does not automatically execute the installer, install permanent agents, connect providers, run embeddings, upload private material, schedule a review or synchronize hosts. Local recovery/index utilities are available as optional source tools when the host exposes execution and the user requests the operation. Their actual scope and limitations are in the active project-recovery guide.

## Source to active owner

| Repository skill | Studio owner | Integration |
|---|---|---|
| asset-manifest | asset-manifest | new |
| brief-architect | brief-architect | new |
| caption-studio | framecut | companion (FrameCut plugin since 1.179.0) |
| character-design | character-design | new |
| cinematography | cinematography | new |
| commercial-video-campaign-director | commercial-video-campaign-director | merged |
| commercial-visual-campaign-director | commercial-visual-campaign-director | merged |
| copy-voice | copy-voice | new |
| creative-music-video-director | creative-music-video-director | merged |
| creative-video-producer | creative-video-producer | new |
| delivery-documentation | delivery-documentation | merged |
| ecommerce-campaign-strategy-director | ecommerce-campaign-strategy-director | new |
| hipson-adapter | hipson-adapter | new |
| humanizer | humanizer | merged |
| hyperframes-workflow | hyperframes-workflow | new |
| image-prompt-architect | image-prompt-architect | merged |
| instruction-packet-factory | instruction-packet-factory | new |
| marketing | marketing | new |
| onboarding-preference-tuning | studio-workstyle-profile | merged |
| opencut-video-studio | framecut | companion (FrameCut plugin since 1.179.0) |
| output-critic-iteration | output-critic-iteration | merged |
| pipeline-core | pipeline-core | new |
| producer-ai-task-builder | audio-production-director | merged |
| reference-pack-curator | reference-pack-curator | new |
| remotion-video-production | remotion-video-production | new |
| research-evidence | research-evidence | merged |
| screenplay-story-architect | screenplay-story-architect | merged |
| storyboard-board-architect | storyboard-board-architect | merged |
| storyboard-director | storyboard-sequence-architect | merged |
| storytelling | storytelling | new |
| tool-routing-cost | tool-routing-cost | new |
| ugc | ugc | new |
| video-prompt-architect | video-prompt-architect | merged |
| workflow-orchestrator | workflow-orchestrator | merged |
| workflow-self-improvement | workflow-self-improvement | new |

## Evidence scope

Source verification and package/contract tests are reproducible local checks. Planned behavioral fixtures do not become passed model runs. Actual results are recorded in the [verification record](workflow-kit-verification.json).

## Release verification

- Unchanged upstream `npm run check`: 210 tests passed; privacy, secret, syntax, workflow and agent checks completed.
- Adapted package: 29 Node tests passed, including ten integration/regression tests; 23 existing Python asset-manifest tests passed.
- Canonical validation checks 37 roots, 35 source mappings, 359 pinned source files, 20 roles, 41 handoffs, 19 gates and active Markdown links.
- Two fresh subagent use probes exercised short ideation with rejected-direction follow-up and a strict-identity handoff with missing references. They passed those narrow response checks. They used explicit local skill paths and an explicit no-web constraint; they do not validate host discovery or current provider capabilities.
- The effective loader retains 167 planned specifications, including 12 new integration scenarios. It executes zero model tests.
- Relocated helper testing found and fixed a source entrypoint-guard bug for stdin imports. The source snapshot remains unchanged; the active helpers contain the repair.
- Isolated Memory Cache initialization and validation passed. The active recovery guide maps the source templates to Studio paths and gate IDs.

No paid provider, image/video/audio render, production account, persistent agent installation or cross-host synchronization was tested or activated. The source GitHub checkout was left unchanged. Plugin release persistence is confirmed separately by the update service and readback.
