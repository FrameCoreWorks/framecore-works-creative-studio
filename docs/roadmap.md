# Roadmap for the development surfaces

Kept by every surface (Cloud Code, Codex, ChatGPT Work). The rules for writing are in [AGENTS.md](../AGENTS.md#current-rules-consolidated-2026-10-24); this file says which way to develop and why. Update the current part when the direction changes, and move what it replaces into the history below.

## One marketplace and built-in add-ons, 2026-11-18 (Claude)

Owner decisions 2026-11-18: Studio's marketplace `framecore-works` is the single marketplace for the product (1.180.7): Studio, and Toolbox, FrameMotion and FrameCut as `git-subdir` entries of their own repositories that follow each `main`, next to the pinned Open Assets; Studio's dependencies name the three in the same marketplace. Everything that is not such a companion is built into Studio (Voice And Narration and Brand Kit, 1.180.8). A new assisting plugin gets its own repository and is listed here the same way. The companions' own marketplaces stay only for use without Studio (and Toolbox's for its third-party catalog entries). The guides, routing text and registries were brought in line with this in 1.180.15 after the 2026-11-29 audits; the current state is in the newest `docs/handover-*.md`.

## Welcome with FrameMotion and FrameCut as main options, 2026-11-12 (Claude)

Owner request 2026-11-12, after an evaluation found `workflow-orchestrator/SKILL.md` six bytes under its 32,000-byte budget. Studio 1.177.0 moves menu details to the startup reference, drops the Polish-cues column of the owner table and shortens the language policy (the file is about 30.7 KB), and reorders the welcome to six options: creative mode, FrameMotion, FrameCut, learning mode, skill finder, recommended repositories. FrameMotion is the name of the existing Motion Graphics owner and FrameCut of `opencut-video-studio`; both stay inside Studio. This prepares the menu for separate FrameMotion and FrameCut plugins, which remain planning only until the owner says "startujemy".

## Research intake 2026-11-09…11: decisions and where they live (Claude, 2026-11-11)

The temporary development handovers and their source packs were analysed, implemented where warranted and removed from the tree (owner instruction 2026-11-10, owner decisions 2026-11-11). Their last copies are in Git history at [`d7278ed`](https://github.com/FrameCoreWorks/framecore-works-creative-studio/blob/d7278ed8ecc47fdf58002340abb38796f921c6a3/docs/) ([implementation handover](https://github.com/FrameCoreWorks/framecore-works-creative-studio/blob/d7278ed8ecc47fdf58002340abb38796f921c6a3/docs/handover-fable-implementation-2026-11-11.md), [Crème de la Crème](https://github.com/FrameCoreWorks/framecore-works-creative-studio/blob/d7278ed8ecc47fdf58002340abb38796f921c6a3/docs/handover-creme-de-la-creme-2026-11-09.md), [map companion](https://github.com/FrameCoreWorks/framecore-works-creative-studio/blob/d7278ed8ecc47fdf58002340abb38796f921c6a3/docs/handover-map-motion-companion-2026-11-09.md), [FrameCut/FrameMotion](https://github.com/FrameCoreWorks/framecore-works-creative-studio/blob/d7278ed8ecc47fdf58002340abb38796f921c6a3/docs/handover-framecut-framemotion-2026-11-11.md), [Deep Research](https://github.com/FrameCoreWorks/framecore-works-creative-studio/blob/d7278ed8ecc47fdf58002340abb38796f921c6a3/docs/handover-deep-research-2026-11-11.md), [Claude Code handover 2026-10-27](https://github.com/FrameCoreWorks/framecore-works-creative-studio/blob/d7278ed8ecc47fdf58002340abb38796f921c6a3/docs/handover-claude-code-2026-10-27.md), [audit repairs 2026-10-24](https://github.com/FrameCoreWorks/framecore-works-creative-studio/blob/d7278ed8ecc47fdf58002340abb38796f921c6a3/docs/audit-repairs-and-handover-2026-10-24.md), [source packs](https://github.com/FrameCoreWorks/framecore-works-creative-studio/blob/d7278ed8ecc47fdf58002340abb38796f921c6a3/docs/source-packs/)); a copy of all 271 files is also on the owner's Mac (knowledge mirror, `research/2026-11-11-studio-source-packs`).

Done:
- Studio 1.175.0: missing-glyph stop and NFC drawing in the Python motion renderer; regression tests (FrameCut withholds EDL/OTIO for a complex sequence, seek order, 30000/1001 duration); craft decisions (whole-scene motion-blur sub-frames, looping noise, live clocks, alpha association, product light, prop hand-off, mono fold, Generative Icons note); review-round bound never waives a technical failure (owner "tak").
- Studio 1.176.0: reel starters `frame-break`, `headline-wall`, `device-showcase` (original code; Ultra Skills preview and the owner's eleven-effect list credited by link only); companion pins Toolbox 1.13.0, Open Assets 0.6.0. Rendered MP4 evidence: pending the owner's choice of render route.
- Toolbox 1.13.0: TasteSkill 2.5.1 with its Stop hook (owner "tak"); rejected reviews for Cinecode, Vork and Lemo-Opuscar (9eb7739).
- Open Assets 0.6.0: NASA audio in the existing adapter.
- Workspace token review (Phase W): inventory and proposals kept outside this public repository; changes wait for the owner.

Deferred, with reasons (reopen only on the owner's word):
- FrameCut and FrameMotion as separate plugins, their launch matrix and extraction architecture (K7): planning only until the owner says "startujemy".
- YouTube/VideoLyrics series work and DR-06 (K8): no complete viewing or listening was done; keep the lesson to separate what code produces from the strength of evidence, and the episode-sidecar idea.
- DR-03 resources beyond the two adopted rules (K9): wait for a real need; no new dependencies.
- Higgsfield-style reference-guided 3D in code (M3): conflicts with "never draw realistic objects or hands in code"; a pilot needs GPU time; owner said later.
- Map companion plugin (P1): owner said later; research report first, its own thread.
- Shader Skills (T1): owner said later; then an isolated install test and one comparison render.
- ElevenLabs knowledge (C4), Cinecode QA scripts comparison (C6), Iconify/Fontsource, Archive.org subcollections, stock alpha video (O2, O3), Marketing Psychology and Chief of Staff (W4, sources unidentified).

Rejected: Design Canvas (no licence), Vork as a source (non-open licence), billion-context (disables Remote Control and Desktop auto-compaction, mandatory attribution), Claude-Mem, Caveman and stacked compressors as defaults.

## Current direction: Studio orchestrates, Toolbox holds the recommendations, 2026-10-29

Owner decisions 2026-10-29 complete the split into three plugins. **Creative Studio** is the main plugin and orchestrates the other two; **FrameCore Works Toolbox** and **FrameCore Open Assets** also work on their own. All three are meant for Claude, Codex and ChatGPT.

- **Earshot** lives only in Toolbox (built-in capability since Toolbox 1.1.0). Studio sends Toolbox a `framecore-task-request/1` and checks the result ([sound through Toolbox](../plugins/framecore-work-creative-studio/skills/pipeline-core/references/companion-routing.md#sound-through-toolbox)); Studio has no Earshot entry, route or engine copy, only the MIT licence for code its own `listen.py` adapts.
- **Recommended third-party tools** live in Toolbox's reviewed catalog (Toolbox 1.2.0 and later). Studio's registry keeps only Studio's own companions and knowledge sources; the welcome's option 6 shows them and then the Toolbox catalog. A new repository the owner sends for review goes to Toolbox.
- **Openverse** is gone from Studio; external asset sourcing is Open Assets.
- Studio 1.153.0 physically removed the Openverse and Earshot files and the frozen `plugins/earshot-audio` and `plugins/framecore-open-assets` copies (owner exception to the path rule, listed in the changelog).

## Earlier direction: independent companions, 2026-10-28

The owner selected separate repositories for **Creative Studio**, **Open Assets** and **Toolbox**. Studio keeps creative ownership and coordinates cross-plugin dependencies, selection, sequencing and handoffs. Open Assets and Toolbox work independently. Earshot is a separately installable, independent wrapper maintained **inside Toolbox's repository**, not a fourth repository and not bundled into the catalog plugin. Companions must not require sibling plugins for ordinary standalone work.

Toolbox now has the three-host manifest/package pattern and Earshot wrapper 1.2.0. Open Assets already has that pattern at 0.2.1. Portable metadata does not certify third-party entries or fresh host activation; engine/model setup and approved external operations remain separate. Retain original Earshot attribution, pinned upstream and FrameCore adaptation boundaries; do not copy the engine into Studio or Toolbox.

Current architecture scope: **record the decisions and prepare the detailed cooperation/migration plan**. Separately, the owner authorized the bounded Toolbox 1.0.3 cleanup recorded in the [current handover](https://github.com/FrameCoreWorks/framecore-works-creative-studio/blob/d7278ed8ecc47fdf58002340abb38796f921c6a3/docs/handover-claude-code-2026-10-27.md#toolbox-103-owner-approved-removal-2026-10-28). The owner authorized this repository documentation update, not implementation of the migration. The architecture plan does not authorize extracting Studio skills, removing companion copies, changing startup or installing/updating plugins. The separate cleanup authorization applies only to its exact Toolbox entries and existing catalog synchronization. The accepted independent Earshot distribution does not need another decision.

Next: compare the actual contracts and create the task/owner/input/output/evidence/host matrix, then a bounded versioning, installation, migration and validation plan. Existing same-repository Open Assets/Earshot copies and earlier Work evidence are not proof that the new cross-repository workflow is deployed. The exact owner-selected cleanup is approved; other overlap remains a review topic and does not authorize further removal. The owner explicitly waived review retention for those 15 entries only; other historical reviews remain outside runtime. New Toolbox admissions and future entry updates require fully demonstrated improvement to FrameCore repositories. Do not mistake dependency locks for unused media.

Read the [latest decisions in the single current handover](https://github.com/FrameCoreWorks/framecore-works-creative-studio/blob/d7278ed8ecc47fdf58002340abb38796f921c6a3/docs/handover-claude-code-2026-10-27.md#latest-owner-decisions-independent-companions-2026-10-28) for exact observed commits, component responsibilities, evidence limits and the next action. Existing creative maintenance tasks retain their own scope. The older snapshots below remain history where this direction supersedes them.

## Predecessor Workflow Kit review, 2026-10-28

The owner's reuse review found that Studio already preserves the current Workflow Kit commit `55c8bf19962c7bf7fb43648637ee433d990eb2a9`: all 359 source files match and all 35 skills have active-owner mappings. There is no new upstream source delta to import. The [review in the current handover](https://github.com/FrameCoreWorks/framecore-works-creative-studio/blob/d7278ed8ecc47fdf58002340abb38796f921c6a3/docs/handover-claude-code-2026-10-27.md#workflow-kit-reuse-review-2026-10-28) proposes, in order, easier execution of existing project recovery, adaptation of the predecessor's stronger artifact field/template/fixture checks, and a few worked learning examples when needed. A temporary-copy probe demonstrated the field-validation coverage gap; it did not demonstrate a client output defect. These are recommendations, not adopted implementation scope or a change to the companion architecture. Preserve existing owners and avoid duplicate skills/installers.

## FrameCore Open Assets creation, 2026-10-28

Owner follow-up: the distributed asset plugin must contain only confirmed providers. Open Assets 0.2.1 removes unqualified catalogue entries and their dossiers completely, including hosted files through explicit guarded deletion; NASA implements photos/video only. See the [bounded cleanup record](research/open-assets-confirmed-only-2026-10-28.md). Historical research remains outside the runtime. Studio and Earshot code are unchanged by this cleanup.

The owner authorized building the named companion with Earshot's compatible package structure. The
[build record](research/framecore-open-assets-build-2026-10-28.md) separates source checks, live Work
CLI tests, saved-plugin readback and actual client behavior. Include every fully qualified source;
unqualified providers are omitted from the distributed plugin, while unrun host/category checks remain explicit. The owner then expanded the task to Studio/Earshot routing and coordinated releases: Studio 1.150.0, Open Assets 0.2.0 and Earshot 1.1.0. Actual Work media/handoff evidence is in `verification/open-assets-0.2.0-work.json`; other active-client tests remain NOT_RUN.
This authorization supersedes the earlier build-pending statements, not their qualification gates.

## Owner-directed media companion scope, 2026-10-27

The owner selected **all asset sources that fully meet the provider requirements**, without a provider-count cap or a small launch shortlist. Follow [Task 1 in the current handover](https://github.com/FrameCoreWorks/framecore-works-creative-studio/blob/d7278ed8ecc47fdf58002340abb38796f921c6a3/docs/handover-claude-code-2026-10-27.md#task-1-top-priority-a-keyless-free-media-companion-plugin-openverse-set-aside) and the [qualification rule](research/free-media-providers-2026-10.md#owner-selection-decision-2026-10-27): permitted free/keyless public APIs, enforceable per-asset rights and provider client rules, and successful required media/host tests. Unresolved material conditions remain Unknown and block enabling the affected path; technical download success is not complete qualification. Openverse remains set aside. The owner approved the companion name **FrameCore Open Assets**, identifier `framecore-open-assets` (`CW-20261027-03`); the owner subsequently authorized implementation and the coordinated Studio/Earshot/Open Assets update on 2026-10-28. Work evidence does not certify Codex or Claude.

## Earlier direction (2026-10-25, package 1.137.0)

- **State.** Studio 1.137.0 with 37 skills, plus three companion plugins in the same marketplace: Earshot Audio 1.0.8, Voice And Narration 1.0.2 and Brand Kit 1.0.1 (current versions in `.claude-plugin/marketplace.json`). Since 1.122.0 the owner opened bounded tasks: the skill rename (1.127.0), Voice And Narration (1.128.0), the Opus motion gallery (1.129.0), proactive skill search (1.130.0), Brand Kit (1.131.0), the review fixes (1.132.0), opt-in startup style (1.133.0), Cinematography decision cards (1.134.0), the motion delivery folder (1.135.0), the gallery shortlist for storyboards (1.136.0) and, in 1.137.0, dated platform caption specs (Caption Studio), a dated disclosure card (UGC) and fixes for the unstable host cases G14 and OG02. The hosted ChatGPT plugin is updated by the owner from `CHATGPT_UPDATE.md` (last saved 1.126.0; pending since 1.127.0).
- **Latest bounded tasks.** The owner's A-to-Z [review of 2026-10-24](reviews/full-review-2026-10-24.md) is closed (fix status at its end); its reference recommendations 1 to 3 are done (Cinematography, platform caption specs, UGC disclosure). Recommendations 4 to 7 wait for the owner.
- **Budgets.** Measured 2026-10-25: skill descriptions use 7,484 of 7,800 characters and the orchestrator 31,851 of 32,000 bytes, so new capabilities go to companion plugins and depth goes to references inside existing skills (priorities in the review).

Direction, in order of value:

1. **The owner's findings from real use and the review fixes**: reproduce, fix the smallest cause, test before and after.
2. **Companion plugins** for new capabilities, each with its own budget, version guard (`scripts/check_version_bump.py`) and Studio registry entry pinned to its reviewed commit.
3. **References that deepen existing skills** when the owner opens that task (cinematography, platform caption specs and UGC disclosure are done; next in the review: English source versions of the Polish delivery and copy templates, a marketing research method, producer worksheets, story diagnostics).
4. **Cheap evidence on every surface** (unchanged from 2026-10-22, below).
5. **Recommended extensions** (unchanged from 2026-10-22, below).

Not the direction: personal defaults (ready templates are allowed since the owner's decision of 2026-10-27), deleting package paths, or growing a reference without a trigger.

## History (newest first)

### Direction 2026-10-22 (package 1.121.0 to 1.122.0)

- **State.** 1.122.0, 37 skills, 1,552 canonical package files. Development is paused for the owner's real-use tests except for explicit bounded tasks. The current [temporary takeover](https://github.com/FrameCoreWorks/framecore-works-creative-studio/blob/8a8c78c8b15be8934b32c49c88c30413f185c387/docs/handover-chatgpt-work-2026-10-22-superpowers.md) records the separate hosted state and Claude's unfinished Open Design plan.
- **Latest bounded task completed.** The approved [Superpowers companion integration](superpowers/plans/2026-10-22-studio-companion-implementation.md) is published in 1.122.0 and the existing ChatGPT plugin is updated with its private overlay preserved. Superpowers is first recommended and separately installed; Studio retains creative ownership. Fresh installed-client behavior remains untested; Open Design stays paused.
- **Why the pause matters.** From 1.88.0 to 1.118.0 the package grew by about 330 files, mostly knowledge adapted from outside repositories and articles, while no version since 1.36.0 has been tested in a live client and the 204 planned host cases remain not_run. The owner's verdict on the 2026-10-16 test reel showed the gap: every automatic check passed and the reel was still too quiet for a client. New knowledge is worth less than evidence from real use.

Direction, in order of value:

1. **The owner's findings from real use** (FrameCut, motion, startup in the actual clients): reproduce, fix the smallest cause, test before and after.
2. **Fixes from the 2026-10-16 test reel** (change CC-20261021-02): a marked sound moment must never be silent; acceptance checks locked copy and motion activity for HyperFrames reels; a service reel needs pictures, never a realistic object drawn in code, and its plan names the first-second image and the one big moment.
3. **Room in the startup file.** The orchestrator `SKILL.md` was 16 bytes under its 32,000-byte budget at 1.118.0; move routing detail to references so a found defect can be fixed there. A change to startup text needs the owner's ChatGPT startup check.
4. **Cheap evidence on every surface.** Claude Code runs at most 5 headless cases per gate with the owner's plan; Codex has not run 1.77.0 onwards; ChatGPT Work records sandbox runs separately from installed-client behavior.
5. **Recommended extensions.** Every repository the owner sends is reviewed and added to the registry ([guide](extension-registry.md)). Since 2026-10-22 Studio also proposes one, once and in the user's terms, when it clearly improves a reel (FrameCut and Motion Graphics aim for the strongest result, not the simplest) and installs it only after the user agrees; replies never quote Studio's own files or rules.

Not the direction: new knowledge rounds, ready-made ideas or category lists, personal defaults, deleting package paths, or growing a reference without a trigger.

Open items with a known trigger: Motion Designer (now in the Toolbox catalog) cannot install in Codex (its front matter); the web motion probe has not run on a live script-driven site; the private hosted overlay must be preserved on every update; skill descriptions use about 7,716 of 7,800 characters.

### Account-free creative knowledge (2026-10-21)

The owner explicitly authorizes integrating useful Adobe-derived methods as skills/knowledge without Adobe accounts or services. Follow [the bounded scope](adobe-account-free-2026-10-21.md), preserve existing owners and the full FrameCut storyboard gate, and release repository first, then the same hosted plugin with its private overlay. The full upstream suite is excluded from installation under this profile; this restriction supersedes the generic extension-install convention for this source. No unrelated development is reopened.

### Supplemental creative knowledge, 2026-10-21

The owner requests applying the two reviewed articles as [supplemental knowledge](creative-knowledge-2026-10-21.md). Connect source-bound data storytelling, revision-bound feedback and calibrated creative judgment to the existing owners. Extend current ideation and scoped preference rules rather than adding a parallel workflow. This bounded knowledge release preserves FrameCut onboarding, complete visual boards, correction/acceptance, optional requested samples and final delivery. Native dashboard services and collaborative comment interfaces are not implied by the knowledge.

### Concat-inspired FrameCut development, 2026-10-21

The owner explicitly reopened development to implement all six recommended functional areas from the Concat review inside the existing FrameCut workflow. The [bounded implementation scope](framecut/concat-development-scope.md) preserves original code, current owners and the complete storyboard-review gate. Native composition stills and multi-page boards, precise transactional edits, durable jobs, keyframes and format-specific framing, freeze/variable speed and versioned effects extend the current runtime. No Concat AGPL source is incorporated. The desktop editor, Rust/GPU rewrite and optional model-backed effects remain outside this request. Source-guided exercises and decoded-media checks precede repository publication and the guarded existing-plugin update; fresh-client behavior requires separate evidence.

### Owner testing pause and Claude Code handover, 2026-10-21

Development is paused at 1.115.0 while the owner tests FrameCut, Motion Graphics and other modules. The [2026-10-21 handover](https://github.com/FrameCoreWorks/framecore-works-creative-studio/blob/8a8c78c8b15be8934b32c49c88c30413f185c387/docs/handover-chatgpt-work-2026-10-21.md) consolidates ChatGPT Work's work since 2026-10-20, the current source and saved-plugin state, executed checks and remaining real-client coverage. It supersedes older instructions to continue the audit or build the Reel Editing Assistant: those authorized tasks have been completed within their recorded scope. Do not start another feature round from this historical roadmap. The next implementation should respond to the owner's actual findings or a new explicit request. This handover changes repository documentation only; no plugin update or release is needed.

### FrameCut foundation, owner request 2026-10-20

The owner opened a development direction for **FrameCut**, a separate selectable welcome mode covering adaptive intake, footage/content analysis, traditional editing, motion, sound and final delivery. Highlights from a talking-head video are one example, not its full scope. The [research and implementation foundation](framecut/README.md) records 31 GitHub candidates, source pins, component decisions, timing/revision contracts and acceptance gates. Research and the executable v1 module now ship in **1.113.0**. The [build report](framecut/build-status.md) distinguishes working sandbox media paths, agent tests, remaining advanced capabilities and fresh-client checks.

Ownership is implemented through the existing `opencut-video-studio` ID, displayed as FrameCut, with Caption Studio, Motion Graphics Workflow and Audio Production Director as specialists. The native FFmpeg adapter follows a bounded Kinocut comparison. The common revision/timing model supports speech highlights, product montages, screen recordings and motion-only work. FrameCut is option 5; existing options 1–4 and complete localized startup remain intact. Preserve the private hosted overlay. The 59-component installer inventory remains the installation authority; research candidates are not automatic dependencies. Current AGENTS.md supersedes the old Reel Editing Assistant work order.

### Owner-directed maintenance, 2026-10-20

ChatGPT Work continues repository development and actual sandbox testing while Claude Code is unavailable. Work directly on `main`, with no working branches, and publish verified changes together with a guarded update of the existing hosted plugin. The separate integrations thread owns permanent tool connections. Preserve its current private overlay, report public and hosted versions separately, and keep private integrations out of the public repository. Record measured failures, fixes and remaining coverage gaps; source validation is not proof of fresh-host behavior.

Written 2026-10-16 by Cloud Code (change CC-20261016-04) at the owner's request, for Codex and ChatGPT Work: which way to develop Studio, what Cloud Code did from 1.70.0 to 1.87.0, and why. Read it after `AGENTS.md` and before the ledger. `AGENTS.md` and the owner's newest decision win over anything here; when one changes, update this file in the same change.

### Owner-directed update, 2026-10-17 (1.88.0)

The owner explicitly requested the full reusable resources from Logo Design Skill and the complete SVG/WebGL/3D Anatomy toolset inside Studio. This authorizes the bounded addition of their engines, technical references, templates and source examples; use examples to study APIs and craft, not as preselected client ideas. The existing static and motion owners remain responsible. Both originals are also optional pinned extensions, installed only on a separate request. Trademark SVGs excluded from upstream MIT are not republished; the logo catalogue and verified local-corpus connection retain reference functionality.

The owner also explicitly requested paired GitHub, hosted-plugin and Codex updates with PoYo preserved. Record saved-package/cache equality separately from fresh-client behavior; 1.87.1 already has that readback evidence. This supersedes the historical not-tracked/not-run distribution status below, not the requirement to test behavior honestly.

### 1. Where Studio stands (1.87.0)

- **A complete working tool in maintenance mode.** Change the package only for a trigger: a defect seen in real use or in a host evaluation, a host, model or generator change, a stale dated fact, or an explicit owner request. Name the trigger in the commit and the ledger and show the case before and after.
- **A general product.** Nothing is tuned to the owner's own rates, tools, clients or photos; what is user-specific is an input at run time. An example the owner shows is studied for its method, never written into the package (owner, 2026-10-15: "extract the essence, not the single example").
- **Motion graphics is the main paid use.** Client reels and Meta ads, built as HyperFrames compositions in Claude Code and, since 1.79.0, in a ChatGPT Work session that has Node.js, FFmpeg, Chromium and npm. Studio keeps the brief, the idea, copy locks, the board plan and the review.
- **A base for a person who chooses and directs.** Studio offers choices, recommends one with a reason, and never decides silently for the user (engines, extensions, directions).

Owner clarification, 2026-10-21: FrameCut follows onboarding and consequential questions, a complete visual storyboard/contact sheets of the entire film, user feedback and corrected-board acceptance, then final rendering and review. Samples are optional on request. This owner-requested correction replaces the 1.114.0 sample-first guidance; shared repository publication precedes the guarded existing-plugin update.

### 2. Direction, in order of value

1. **Fix what real use shows.** Owner reports and host evaluations come first. Reproduce the defect, fix it in the text the model reads (the owning `SKILL.md`, then its reference), add a regression test or host case, and record before and after.
2. **Motion graphics quality.** Continue `https://github.com/FrameCoreWorks/framecore-works-creative-studio/blob/8a8c78c8b15be8934b32c49c88c30413f185c387/docs/handover-motion-1.70.md` only when the owner asks: a recorded client reel through the HyperFrames route, starter compositions for the app-or-product and offer jobs (local service done in 1.89.0), lyric timing on a Polish song (an English CC BY-SA song ran in 1.90.1), motion activity inside `acceptance.py`. Open since 1.85.0: run the web motion probe (FrameMotion: `skills/framemotion/assets/web-motion-probe/README.md`) on a live public site (the Cloud Code container could not reach one).
3. **Recommended extensions.** Every repository the owner sends is reviewed, adapted where it fits, and added to the [registry](../plugins/framecore-work-creative-studio/skills/workflow-orchestrator/assets/extensions/extensions.json) by [the maintainer guide](extension-registry.md). Nothing in it has yet been installed into a real host: the highest-value next evidence is one real install per kind (REA in Codex or Claude Code, VoxCPM2 on a GPU machine, Voicebox with its MCP server), recorded in each entry's `observed`.
4. **Evidence in the hosts users actually use.** ChatGPT Work is `not_tracked` (the owner tests and reports); Codex has not run any of 1.77.0 to 1.87.0 (`Codex-Sync: not_run`). A Codex surface adds the most by running the host-eval cases and the extension installs in a real Codex session and recording the results.
5. **Creative quality, measured honestly.** The creative suite passes 7 of 11; the remaining failures are category motifs in two of three directions, a limit known since 1.66. Do not tune the instructions to the suite; a change needs a real defect, and the rubric judge stays advisory.

Not the direction: new skills, ready-made ideas, scenario or category lists, personal defaults, deleting or moving package paths, or growing a reference without a trigger. An idea without a trigger goes to the owner as a one-line note.

### 3. What Cloud Code did, and why

| Version | Change | Why (trigger) |
|---|---|---|
| 1.70.0 to 1.73.0 | HyperFrames as the default for client reels in Claude Code, the reel board system, motion activity check, lyric timing, technique atlas, print-ready PDF, HTML capture without npm | Owner-opened motion round (2026-10-12) and the owner's client sessions |
| 1.74.0 to 1.77.0 | One creative menu; handoffs to the owning skill; no invented claims; files stay in the project; fixes from the owner's evaluation and an external review | Defects reproduced from audits and evaluations |
| 1.78.0 | No page chrome in motion (corner labels, counters, kicker lines) | Owner decision after reviewing motionmaxxing |
| 1.79.0 | HyperFrames installable in a ChatGPT Work session | Owner test: the sandbox ran it while Studio said it could not |
| 1.80.0 | Generated cut-out assets and `asset_check.py` | A production session (lyric video from Gemini assets) |
| 1.81.0 | Eighteen fixes from the owner's technical audit, each with a regression test; no-code route first | Owner's technical audit of 1.80.0 |
| 1.82.0 | Directions that argue differently, brand versus category, effects must earn their place; the eval can no longer be passed by a template | Owner's creativity audit of 1.81.0 |
| 1.83.0 to 1.84.1 | Reconstructing an image in a prompt (model image vs REF, mechanism first, space as relations, measured colours); `image_probe.py --analyze` with accents, black and white points, focus and light maps, sRGB conversion; optics, focus and gaze per figure | Owner's reverse-engineering project knowledge; a host case on his mirror portrait where Studio misread the reflection and the focus |
| 1.85.0 | Web motion probe; recommended-extension registry with REA | Owner request to review morluto/rea and offer native installs |
| 1.86.0, 1.86.1 | Animate, Motion Designer and Meta Ads Designer as pinned extensions; probe cleanup fix | Owner request; CI failure of the 1.86.0 release |
| 1.87.0 | The user chooses a local voice engine (Voicebox, OmniVoice, VoxCPM2, MOSS-TTS, MOSS-TTSD), with a comparison and a recommendation when they do not know | Owner request |

The pattern behind these: reproduce first, change the smallest text the model reads, add a test that fails on the old behaviour, run a host case when behaviour is the point, report what was not run. Details and evidence are in `CHANGELOG.md`, `docs/reviews/` and the ledger.

### 4. Open items with a known trigger

- Motion Designer (now in FrameCore Works Toolbox's catalog) cannot install in Codex: its `SKILL.md` front matter does not parse at the reviewed commit. Recheck when upstream changes.
- G09: for a static page Studio read the animation from the source without loading a skill. The probe's value is on script-driven sites; run it there before changing routing.
- Image reconstruction has one real-photo case; the owner's own template (PRISM) filled by Studio has not been tested.
- Skill descriptions are at about 7,773 of 7,800 characters; measure before editing any description.
- FrameCut audit (2026-10-22): the owner decided the board stays a one-time host-managed preview and music ducks lightly under speech by default (1.119.3); per-deliverable caption settings, render speed, per-sequence delivery fingerprints and the receipt's sound blindness still wait. See [the audit](framecut/audit-2026-10-22.md).

### 5. Notes per surface

- **Codex.** A shell host: run `node plugins/framecore-work-creative-studio/scripts/validate-studio.mjs` and `bash scripts/check_all.sh` before every push; you can try extension installs for real (record `observed`) and run the motion routes end to end. Releases use `scripts/release.py prepare` then `publish`; never force-push, never delete a package path.
- **ChatGPT Work.** Plugin Creator updates the hosted copy from a pinned commit (`CHATGPT_UPDATE.md`); it only adds and overwrites files. The sandbox runs Python and, when the check finds them, HyperFrames for the session; it cannot run local MCP servers or GPU voice engines. Report findings from real use with the reply, the host and the version, so another surface can reproduce them.
- **All surfaces.** Read the ledger and Git history first, record the baseline SHA, add a ledger entry per change, write `synchronized` only with readback evidence, and keep this roadmap current when the direction changes.

## Owner handover continuation, 2026-10-24

The authorized continuation applies the [28 audited repairs and four reference workflows](https://github.com/FrameCoreWorks/framecore-works-creative-studio/blob/d7278ed8ecc47fdf58002340abb38796f921c6a3/docs/audit-repairs-and-handover-2026-10-24.md), preserving 37 owners after bounded mixed-routing measurement. Hallmark is an optional complete native design companion with narrow Studio routing. The [full naming list and five future companion plans](https://github.com/FrameCoreWorks/framecore-works-creative-studio/blob/8a8c78c8b15be8934b32c49c88c30413f185c387/docs/handover-development-proposals-2026-10-24.md) are ready for owner selection; none is auto-installed or renamed by this proposal.
