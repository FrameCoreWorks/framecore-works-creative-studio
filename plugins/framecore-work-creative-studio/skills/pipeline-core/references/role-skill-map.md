# Role To Skill Map

This file is the canonical map between public workflow role IDs and supporting
public skills.

Roles and skills are intentionally not a one-to-one inventory. A role owns a
workflow responsibility, artifact, review gate, handoff target, and stop
condition. A skill supplies reusable instructions, knowledge, templates, or
guardrails that can support one or more roles.

Studio installs skills, not project agents. The second column names the agent
file that the upstream workflow kit renders for a project that installs the kit
itself; Studio does not bundle or create them (the kit's source manifest records
them at the pinned commit).
In Studio, a role ID is a temporary responsibility inside the current task,
performed with the supporting skills from their installed directories. Only a
project that separately installed the upstream kit, and whose host registered
its agents, resolves a role to that agent. Do not require a project manifest or
invent a role-named skill.

The craft roles of a whole production company (director, colourist, PR and others) and the optional team mode are in the [production team](../../workflow-orchestrator/references/production-team.md).

Some role IDs also have same-named public skills; others are resolved through
supporting skills. A role ID does not mean a host must find or install a native
skill with the same name. What a role's skills can execute in a host, and what
they deliver instead when a tool is missing, is in the
[capability card](../../workflow-orchestrator/assets/capability-card.json).

For example, a handoff to `static-direction` means "perform the static visual
direction responsibility." It does not require ChatGPT to invent an
`@static-direction` skill. ChatGPT should load the supporting skills listed
here, create a bounded temporary responsibility, produce the expected artifact,
then stop or hand off.

| Role ID | Optional Codex project agent | ChatGPT implementation | Supporting skills |
| --- | --- | --- | --- |
| `intent-confirmation` | `.codex/agents/intent-confirmation.toml` | temporary responsibility | `pipeline-core`, `workflow-orchestrator` |
| `workflow-orchestrator` | `.codex/agents/workflow-orchestrator.toml` | temporary responsibility | `workflow-orchestrator`, `pipeline-core` |
| `brief-architect` | `.codex/agents/brief-architect.toml` | temporary responsibility | `brief-architect` |
| `reference-curator` | `.codex/agents/reference-curator.toml` | temporary responsibility | `reference-pack-curator`, `pipeline-core`, `hipson-adapter` |
| `research-evidence` | `.codex/agents/research-evidence.toml` | temporary responsibility | `research-evidence`, `pipeline-core`, `instruction-packet-factory`, `reference-pack-curator` |
| `instruction-packet-factory` | `.codex/agents/instruction-packet-factory.toml` | temporary responsibility | `instruction-packet-factory`, `hipson-adapter` |
| `static-direction` | `.codex/agents/static-direction.toml` | temporary responsibility | `static-graphic-design-creator`, `commercial-visual-campaign-director`, `ecommerce-campaign-strategy-director`, `marketing`, `character-design` |
| `motion-direction` | `.codex/agents/motion-direction.toml` | temporary responsibility | `commercial-video-campaign-director`, `creative-video-producer`, `cinematography`, `storytelling`, `framemotion` |
| `music-video-direction` | `.codex/agents/music-video-direction.toml` | temporary responsibility | `creative-music-video-director`, `audio-production-director`, `cinematography`, `storytelling` |
| `audio-production` | — | temporary responsibility | `audio-production-director` |
| `storyboard-architect` | `.codex/agents/storyboard-architect.toml` | temporary responsibility | `storyboard-sequence-architect`, `screenplay-story-architect`, `storytelling`, `cinematography` |
| `storyboard-board-architect` | `.codex/agents/storyboard-board-architect.toml` | temporary responsibility | `storyboard-board-architect`, `image-prompt-architect` |
| `copy-voice` | `.codex/agents/copy-voice.toml` | temporary responsibility | `copy-voice`, `humanizer`, `marketing`, `ugc`, `framecut` |
| `image-prompting` | `.codex/agents/image-prompting.toml` | temporary responsibility | `image-prompt-architect`, `pipeline-core` |
| `video-prompting` | `.codex/agents/video-prompting.toml` | temporary responsibility | `video-prompt-architect`, `pipeline-core`, `creative-video-producer`, `audio-production-director` |
| `tool-routing-cost` | `.codex/agents/tool-routing-cost.toml` | temporary responsibility | `tool-routing-cost`, `pipeline-core` |
| `execution-manifest` | `.codex/agents/execution-manifest.toml` | temporary responsibility | `pipeline-core`, `tool-routing-cost`, `asset-manifest`, `framemotion`, `framecut` |
| `asset-manifest` | `.codex/agents/asset-manifest.toml` | temporary responsibility | `asset-manifest`, `pipeline-core` |
| `qa-iteration` | `.codex/agents/qa-iteration.toml` | temporary responsibility | `output-critic-iteration`, `video-prompt-architect`, `framemotion`, `audio-production-director`, `framecut`, `pipeline-core` |
| `delivery-documentation` | `.codex/agents/delivery-documentation.toml` | temporary responsibility | `delivery-documentation`, `humanizer` |
| `hyperframes-producer` | `.codex/agents/hyperframes-producer.toml` | temporary responsibility | `framemotion` |

## Non-One-To-One Contracts

Some role names deliberately do not match public skill names, and some roles
need supporting skills beyond their same-named contract:

- `copy-voice` owns the Copy Pack responsibility. `humanizer` is still a
  supporting skill for natural voice and polish; it does not replace copy
  strategy, channel-sensitive hooks, supers, VO, dialogue, platform variants,
  claim checks, or the bounded Copy Delivery Loop.
- `research-evidence` owns verification and Evidence Notes. It may use
  supporting packet and reference skills to organize the work, but it must not
  invent sources, fake browsing, or treat unverified claims as facts.
- `tool-routing-cost` owns provider-neutral execution planning. It can prepare
  a Tool Routing Plan, but it does not activate providers, upload files, call
  APIs, or approve costs.
- `execution-manifest` owns traceability for an approved run. It can be
  supported by `asset-manifest`, `framemotion`, or
  `framecut`, but only after the relevant execution boundary is
  explicit.
- `hyperframes-producer` is supported by the `framemotion` skill of the
  separate FrameMotion plugin (since Studio 1.178.0), which covers workflow structure, the motion
  contract, runtime choice, captions, overlays, the bundled Python renderer
  that delivers a finished MP4 where code runs, its craft critique, designed
  sound, render QA, and delivery manifest details.

## Handoff Resolution Rules

When a workflow mentions a role ID:

1. Resolve the role ID against this map.
2. In Codex, use a corresponding registered role agent only when actually available. Otherwise use a bounded responsibility with the installed supporting Skills; the native installer does not register agents.
3. In ChatGPT, create only a temporary responsibility with clear scope,
   required inputs, expected output artifact, review gate, handoff target, and
   stop condition.
4. Load the smallest supporting skill set that covers the current task.
5. Use a same-named skill only when it exists and is the smallest useful source
   for the current responsibility.
6. Do not invent, install, or invoke a same-named skill just because a role ID
   appears in a handoff. Use one only when it exists and matches the current
   responsibility.
7. If supporting skills are unavailable, stop with the missing source instead
   of claiming the workflow is fully installed.

## Change Rule

For this Studio package update the active `skills/pipeline-core/references/` documents and `scripts/workflow-kit-routes.json` together. The list below describes upstream maintenance locations only; never edit the pinned source snapshot.

When a public role, skill, handoff, gate, or ChatGPT installation profile
changes, keep these files synchronized:

- `.agents/skills/pipeline-core/references/role-skill-map.md`
- `.agents/skills/pipeline-core/references/agent-roster.md`
- `.agents/skills/pipeline-core/references/handoff-matrix.md`
- `docs/agent-roster.md`
- `docs/workflow-map.md`
- `docs/included-agents-and-skills.md`
- `config/chatgpt-skills.json`
- `config/chatgpt-skill-sources.json`

## Media-specific review

Resolve qa-iteration by the actual artifact: stills to Output Critic, a rendered motion video with its contract to the Motion Graphics (craft critique and frame review), other video motion to Video Prompt, sound to Audio Production and caption timing to FrameCut's captions guide. Studio Core coordinates evidence; a thumbnail, transcript or metadata does not prove whole-media quality. The machine-readable [role and gate contract](../../../scripts/workflow-kit-routes.json) lists valid mapped owners and handoffs.

## Optional process support

Every existing owner applies [native Superpowers routing](superpowers-native-routing.md) when its trigger matches. Superpowers is a separately installed supporting plugin, not a Studio role or another master workflow. Resolve actual skills, carry the revision-bound support receipt in the same Project State, then return to the originating owner and checkpoint. Preserve unchanged approvals and one QA budget. Missing support does not block independent Studio work.
