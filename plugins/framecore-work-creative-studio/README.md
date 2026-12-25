# FrameCore Works Creative Studio

Version: 1.199.1.

Creative Studio is a plugin for Claude, Codex and ChatGPT that works with you on ideas, ads, video, motion graphics, graphics, writing, music and sound. You choose and direct. Studio plans the work, writes it, and where the assistant can run code it also makes the file. This page is the map of the package; the [repository README](https://github.com/FrameCoreWorks/framecore-works-creative-studio#readme) introduces the product and the [full feature list](https://github.com/FrameCoreWorks/framecore-works-creative-studio/blob/main/docs/features.md) describes every part.

## How it starts

Studio's name alone gives the complete welcome in the user's language with seven options: **1** creative mode, **2** FrameMotion, **3** FrameCut, **4** learning mode, **5** skill finder, **6** recommended repositories, **7** production team (several agents). A concrete request, a file or a screenshot skips the welcome and starts the work. Creative mode then asks for one of eight work areas and a pace: **A** quick or **B** expanded. Details: [startup and menus](skills/workflow-orchestrator/references/startup-and-creative-menus.md).

## What holds a project together

| Part | What it does |
|---|---|
| [Idea method](skills/pipeline-core/references/ideation-method.md) | Sets aside what every competitor would show and the model's own first ideas, draws a random push, and offers directions that differ in what happens, not in colour. Also combines the user's loose pieces and looks at a finished idea from the side |
| [Research of the subject](skills/research-evidence/references/subject-research.md) | A named artist, song, brand, product or place is researched before the first concept, with sources |
| [Project passport](skills/pipeline-core/assets/passport/README.md) | `framecore-passport.json` in the project's folder keeps the chosen idea, look, exact words and decisions, so no plugin asks twice |
| [Taste memory](skills/studio-workstyle-profile/assets/taste/README.md) | After one yes, keeps what you choose and reject in a file on your own computer, so the next ideas start closer to you and do not repeat; finished work that amazed you becomes the bar for new directions |
| [Brand DNA](skills/marketing/references/brand-dna.md) | A passport for each brand inside its brand kit: who it is, how it is recognised without the logo, what it never does, which ideas are used; starts new projects and packs into one ZIP |
| [Trial frames](skills/pipeline-core/assets/trial-frames/README.md) | One picture per direction with its named wow moment on one sheet, so you choose by eye before anything is built; one is always the wild one, and each must pass a logo swap |
| [Outside viewer](skills/pipeline-core/assets/outside-viewer/README.md) | Shows a finished film to somebody who was told nothing: what they understood, where they would scroll on, what they remember |
| [Production team](skills/workflow-orchestrator/references/production-team.md) | A map of 48 roles and their owners. One agent does the work by default; several start only after the user accepts a crew card with the cost |
| [Learning mode](docs/learning-mode.md) | Short onboarding, a plan, exercises and feedback in 15 areas, separate from making a finished piece |
| [Delivery gate](skills/delivery-documentation/references/delivery-gate.md) | Final files are measured and looked at before they are called ready |

## Where to go

| Need | Skill |
|---|---|
| Open brief, a project across media, resuming work | [FrameCore Studio Guide](skills/workflow-orchestrator/SKILL.md) |
| Poster, ad, logo, packaging, typography and exact copy | [Graphic Design](skills/static-graphic-design-creator/SKILL.md) |
| One look for a campaign with many pieces | [Visual Campaign](skills/commercial-visual-campaign-director/SKILL.md) |
| Idea for an advertising or brand film | [Video Campaign](skills/commercial-video-campaign-director/SKILL.md) |
| Music video from a song or an artist | [Music Video](skills/creative-music-video-director/SKILL.md) |
| Music, voice-over, sound and licensed tracks | [Audio Production](skills/audio-production-director/SKILL.md) |
| Story, scenes, dialogue, screenplay | [Story And Screenplay](skills/screenplay-story-architect/SKILL.md) |
| Timed shots, then a storyboard board | [Shot Sequence](skills/storyboard-sequence-architect/SKILL.md), [Storyboard Board](skills/storyboard-board-architect/SKILL.md) |
| Prompts for image and video generators | [Image Prompt](skills/image-prompt-architect/SKILL.md), [Video Prompt](skills/video-prompt-architect/SKILL.md) |
| New copy, or better wording of existing text | [Copy Voice](skills/copy-voice/SKILL.md), [Copy Polish](skills/humanizer/SKILL.md) |
| Brand strategy, publicity and launch; a sales campaign | [Brand Strategy](skills/marketing/SKILL.md), [Sales Campaign Strategy](skills/ecommerce-campaign-strategy-director/SKILL.md) |
| Logo system and brand guide | [brand identity workflow](skills/workflow-orchestrator/references/brand-identity-workflow.md) |
| Lessons, worksheets, quizzes and games for teachers | [teacher workflow](skills/workflow-orchestrator/references/teacher-workflow.md) |
| Review of a finished image | [Output Review](skills/output-critic-iteration/SKILL.md) |
| Files and notes for print, client or publication | [Delivery Pack](skills/delivery-documentation/SKILL.md) |
| Motion graphics rendered from code | the FrameMotion plugin (`framemotion`) |
| Editing footage, captions and subtitles | the FrameCut plugin (`framecut`) |

These are the usual entrances; the package has 32 skills, named by the [naming standard](docs/skill-naming.md). The [knowledge map](docs/knowledge-map.md) links their methods and assets.

## Companions

Each works alone and together with Studio: **FrameMotion** (motion graphics from code), **FrameCut** (editing the user's footage), **Toolbox** (reviewed extra tools and the Earshot sound engine) and **Open Assets** (free media with checked licences). Studio keeps the brief, idea and final review and hands the rest over ([companion routing](skills/pipeline-core/references/companion-routing.md)). Studio works without them, except that motion graphics need FrameMotion and editing needs FrameCut. Measured voice-over and the brand kit from a website are built into Studio.

## Installation and updates

| Environment | Guide |
|---|---|
| Claude Code and the Claude apps | [Claude installation](https://github.com/FrameCoreWorks/framecore-works-creative-studio/blob/main/CLAUDE_INSTALL.md) |
| Codex | [Codex installation](https://github.com/FrameCoreWorks/framecore-works-creative-studio/blob/main/CODEX_INSTALL.md) |
| ChatGPT | [ChatGPT installation](https://github.com/FrameCoreWorks/framecore-works-creative-studio/blob/main/CHATGPT_INSTALL.md) |

[Installation overview](docs/installation.md) · [optional providers and accounts](docs/provider-setup-guide.md)

## What it does not do

- It contains no image, video or music generator and no credentials. Generation uses the tools and accounts the user has, and only when asked; a request for a prompt gives a prompt.
- Taste notes and brand kits are written only to the user's own computer (`~/.framecore-studio`), never into the plugin and never sent anywhere.
- It has one hook, the delivery gate's Stop hook (`hooks/hooks.json`). At the end of a turn it checks recent final files in `export/` folders against their reports, never changes a project file and writes only a small block counter.
- It does not certify files for print or broadcast without inspecting them, and says what was not checked.
- Dated maps of models and platforms are starting points; the current state is checked for each job. Private briefs and client data do not go into public searches.

## For maintainers

`node scripts/validate-studio.mjs` checks the package; the full list of checks is in the [maintenance guide](https://github.com/FrameCoreWorks/framecore-works-creative-studio/blob/main/docs/maintaining.md). Root `plugin.json` is the portable manifest, with compatibility manifests for Codex and Claude next to it. Status and history: [module status](docs/migration-status.md), [release history](docs/release-history.md), [release 1.0](docs/release-1.0.md), [Workflow Kit integration](docs/workflow-kit-integration.md), [creative upgrade](docs/creative-upgrade.md), [reference and audio expansion](docs/reference-audio-expansion.md), [research ledger](docs/research-ledger.json).

FrameCore Works code, instructions and documentation are licensed under [Apache-2.0](LICENSE); bundled sources keep their licences ([NOTICE](NOTICE)).
