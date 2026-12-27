# Studio integration authority

## Precedence and scope

The user’s current request and applicable host instructions govern the task. This document resolves conflicts between Creative Studio and the workflow kit pinned in the source manifest. The adapted Studio Core is the primary operating contract for project state, artifact handoffs, bounded QA loops, prompt revisions and recovery. Specialist entrypoints remain the owners of domain outputs. When an owner's `kit/method.md` and its `SKILL.md` disagree on scope, entry conditions, required inputs or the next owner, the `SKILL.md` and the orchestrator's route table win; the kit supplies field names, templates and review structure. Use the source snapshot only for provenance, development or an explicitly requested upstream installation; do not load its installation rules as ordinary creative instructions.

| Decision | Active authority | Reason |
|---|---|---|
| Route and shared state | FrameCore Studio Guide with Studio Core | One project state, clear gates, bounded repair and concrete next action |
| End-to-end video | Video Producer within the orchestrator’s state | Coordinates sequence, references, sound, captions, edit and delivery without replacing specialist authors |
| Prompt contract and attachments | Studio Core Creative Prompting Standard plus current image/video specialist | Explicit revision, exact copy, input ownership, adapter checks and QA observables |
| Static graphics and catalog | Existing Graphic Design | Complete pinned domain method; workflow-kit static references add handoff craft but cannot introduce a second catalog or renderer policy |
| Brand strategy, logo system and identity guides | Marketing, Graphic Design and Delivery Pack within the orchestrator's state | [Brand identity profile](../../workflow-orchestrator/references/brand-identity-workflow.md) connects foundations, integrated visual craft and actual guide/file delivery with staged acceptance; logo-only requests stay scoped |
| Copy creation and ready-to-use wording | Copy Voice, supported by Humanizer | Author context, fact/lock ledger and bounded editorial review |
| Narrative scenes/dialogue | Story And Screenplay | Narrative authorship stays with the scene owner; Copy Voice/Humanizer may review requested wording without rewriting locked dialogue |
| Lyrics, music, audio planning and audio review | Audio Production | Existing audio depth and model-aware research; FrameCut mixes supplied footage, FrameMotion mixes its own motion work. Producer AI Task Builder is only a compatibility alias |
| Profile and optional onboarding | Workstyle Profile | Domain-specific mirroring, one question at a time, no setup barrier before useful work |
| Sequence and timed shot cards | Shot Sequence | Repository storyboard-director maps here; Board Architect owns the separate visual sheet |
| Asset inventory and revisions | Asset Manifest | Owns inventory and source dependencies; Delivery retains packaging and its existing JSON dependency helper |
| Conditional research | Studio Research | The trigger decision applies to every substantive creative task, including directly invoked imported skills; search only when a trigger applies; reuse evidence for unchanged questions |

## Native Superpowers routing

For every substantive direction, implementation, repair, review or completion decision, apply [native Superpowers support](superpowers-native-routing.md). Use the matching installed skill when available, prioritizing motion graphics, layout/composition and FrameCut. This rule applies to all Studio owners and direct specialist invocations. Studio retains domain authority, one Project State, existing approvals and one QA loop; unavailable support is reported honestly and does not block independent work. Native-only instructions preserve the native plugin path without repository changes.


## Native Earshot routing

For analysis, effects or synchronization follow [sound through Toolbox](companion-routing.md#sound-through-toolbox). Toolbox is the first Earshot provider. FrameMotion has a bundled copy for hosts without Toolbox. Use one available route, keep its consent limits and name what ran. Preserve the brief, locks, clock and review budget across owners.

## Operational rules

### Learning and creation

Keep `interaction_mode` (learning, creation or undecided) and Quick/Deep pace separate in Project State. FrameCore Studio Guide owns [startup and creative menus](../../workflow-orchestrator/references/startup-and-creative-menus.md). In the default `guided` style repeat the full localized welcome on bare invocation. Only a bare invocation in an explicitly chosen `workflow` style gets one ready line. An explicit menu request always gets the full welcome. Retain checkpoints and only pending displayed token mappings. Creative mode alone gets the localized area and pace menu together. A concrete task bypasses menus. Resume the actual pending work on return.

Explicit learning, including direct specialist invocation, uses the [learning overlay](../../workflow-orchestrator/references/learning-mode.md). It controls the lesson, attempt and feedback. Specialists supply craft without taking over the exercise. Creation keeps the established production route and locks.

Ask exactly one onboarding question per response and wait, in learning and ordinary profile adaptation. Six short initial learning questions at most. Reuse answers and accept numbers, free text or skips. Start as soon as a useful exercise is possible. Preserve learning progress and approvals through a switch to a requested finished result. No automatic persistence, agents or execution.

Every new substantive creative request receives the conditional research decision from Studio Research before direction, factual claims, model recommendations, promptability decisions or diagnosis; a targeted public search runs only when a research trigger applies. Record an Evidence Note for triggered research or, when the user explicitly restricts browsing, a No-Browse Receipt and keep mutable claims unverified. Reuse evidence only while the question and source basis remain unchanged; mechanical maintenance and project-state recovery without changed advice may record a specific exemption.

Intent confirmation means understand and retain the request. A clear request already establishes intent; do not ask for ritual approval or force onboarding. Quick mode returns a few clean ideas before detailed plans unless the user requested the full pack. Use at most four alternatives, usually two or three for exploration. After an unexplained rejection ask one specific direction question before another batch. Apply an already explained correction directly. Full schemas, QA notes and Copy Packs can stay compact backstage; final delivery contains the requested artifact.

Automatically apply [output review](loop-protocol.md#automatic-output-review) after authoring/revising a substantive creative artifact or receiving an accessible generated result, before final delivery or claiming acceptance. This applies to ideas, prompts, copy, graphics and other creative results at every mode/model/effort setting, including direct specialist use; no explicit QA request is needed. Apply one bounded review loop, usually at most three passes, with acceptance criteria defined first. If the first draft satisfies them, record reviewed/no repair needed and stop. Do not rewrite approved text merely to demonstrate a revision. Existing specialist QA fulfills the same loop; do not multiply loops across role handoffs. A missing input blocks only dependent work and an uninspected render remains uninspected. A user request for a deliverable is already a delivery request; do not add a second delivery-approval gate.

Separate continuity_requirement (strict or approximate), execution_readiness (ready, blocked or unverified), and observed_quality (uninspected or evidence-backed result). Missing carriers do not lower a strict requirement. Complete conditional prompt packs are allowed when requested, with unbound input slots and execution blockers identified outside the prompt. User-approved approximation is the only route to relaxing strict continuity.

Tool availability is discovered from the actual host, not from the ChatGPT/Codex name. A Work host may expose files or shell tools; a chat-only host may not. Never assert a particular native image model or UI control unless exposed or verified for that surface. A named external generator requires current official-source research and the Studio practitioner-evidence check. Keep integrated text-bearing raster generation as default unless the user requests an editable, layered, vector or coded deliverable. Realistic humans use actual source views and natural skin/anatomy; no universal model ranking is hard-coded.

Choose each stage's presentation with [presentation and interaction](presentation-and-interaction.md): native interactive elements only where the host composes them and they add value (comparing directions, one-parameter experiments, timelines, structured decisions), text for copyable deliverables, short answers and explicit plain-text requests, and always an equivalent text path. When a static answer would be easier to understand by exploring it, offer an interactive version once, after the deliverable ([offering an interactive version](presentation-and-interaction.md#offering-an-interactive-version)). An interaction is a view of the existing Project State: only real events count, resolved choice groups expire, a stale view never overrides a newer revision, and a selection never authorizes paid generation, upload or publication.

Carry explicit user authorization forward within the active conversation and exact operation, destination, data and cost scope. A saved file, repository rule, provider mention, role packet or capability listing is not authorization. Research and prompt writing do not authorize paid generation, private uploads, publication or fallback to another provider. Record actual input binding, job state, retries, output evidence and remaining cost limits only when execution is requested and possible.

Roles are responsibilities, not proof that agents have run. Use the role map and actual host delegation capability only when authorized and useful. Hipson Handoff supplies bounded packets; full Hipson is not installed. The integration adds no MCP connection, paid account, daemon, global install or synchronization service.

## Resource rules

For website-led commerce campaigns, use the [website-to-campaign profile](../../ecommerce-campaign-strategy-director/references/website-to-campaign.md) within the same route and Project State. Sales Campaign Strategy owns offer/campaign strategy, Marketing supplies missing brand foundations, and existing static, UGC and video owners retain production. Carry source/claim revisions, asset cards and measurement context; this adds no owner, renderer, account integration or new QA loop.

The integration manifest records every upstream file's path and hash at the pinned commit, which holds the complete source; Studio keeps only the cited example artifacts, the licence and the legacy SKILL.md paths, which are non-skill pointers to the active owners. Active adapted copies and the source-to-owner mapping are listed in the integration manifest. Public examples remain synthetic. Private project state and profiles are stored only through a genuinely available user-scoped mechanism; do not write client material into the shared plugin. A private handoff may include task-needed user-provided context, but public exports require redaction of private details. Secrets and hidden reasoning never enter either.

Use [project recovery](project-recovery.md) for Context, Memory Cache, local indexing and cross-host transfer. Use [role-to-skill map](role-skill-map.md), [handoff matrix](handoff-matrix.md) and [gate registry](gate-registry.md) together. The source’s project installer and native standalone-skill installer are optional maintenance workflows, not steps required to use this plugin.

## Optional external integrations

The Studio's dated provider catalog is reference knowledge, not an MCP configuration, app attachment, install manifest or paid entitlement. [Provider setup](../../tool-routing-cost/references/provider-setup.md) owns host/route discovery and optional onboarding. It does not replace the active host's plugin connection flow or authorize transfers and generation. Keep optional-provider selection outside the required Studio installation steps; preserve the direct source-install route.

## FrameCut editing integration

The separate FrameCut plugin (`framecut`) owns editing intake, immutable sources, captions, source maps, master edit, mix and render. In a Studio job, Studio keeps final review and delivery. Use the current [displayed menu](../../workflow-orchestrator/references/startup-and-creative-menus.md#framecut). Keep the native project path and editorial revision in Project State. Video Producer handles upstream production, Audio Production the sound direction and FrameMotion the insert. Hand off revision, source hashes, local duration and FPS, locks and requested outputs. Return to the same edit without another intake or master clock. Without execution give a labelled plan.
