---
name: creative-video-producer
description: Coordinate a multi-stage video project (reel, ad, product film, UGC-style video, explainer, cutdowns) across direction, script, shots, prompts, audio, captions and edit. A single prompt or script goes to its specialist.
---

# Video Producer

Before final delivery of a substantive authored, revised or generated creative artifact, automatically apply [output review](../pipeline-core/references/loop-protocol.md#automatic-output-review). Reuse domain QA in one bounded loop; inspect actual media, preserve accepted locks and stop unchanged on a pass. This does not run for greetings, menus or onboarding questions. When Superpowers is in the skill list, load `superpowers:systematic-debugging` before diagnosing a reproducible technical defect and `superpowers:verification-before-completion` before calling a deliverable ready; Studio keeps ownership.

Before building, search this host's whole skill list, not only FrameCore names, for an installed Toolbox catalog entry that fits the step (for example `pinterest-references` for style references, also as a private ChatGPT Work plugin; coded motion, art-style animation, explainers and app launch films are FrameMotion's, which bundles those sources since 0.4.0); when one is listed, say in one line that Studio uses it for that step, read its skill and follow it, keeping the brief and review here ([installed catalog entries](../pipeline-core/references/companion-routing.md#installed-catalog-entries)).

**A single deliverable goes to its specialist.** A film from the user's own footage, with or without a diagram or animation over it, goes to the FrameCut plugin (`framecut`): load it before answering, and ask at most one question; when it is not in the skill list, say that editing needs FrameCut, offer it once ([FrameCut](../workflow-orchestrator/references/extensions.md#framecut-for-video-editing)) and edit nothing in Studio. One generator prompt: load [Video Prompt](../video-prompt-architect/SKILL.md) before writing anything (it checks whether the named generator still exists); one script: [Story And Screenplay](../screenplay-story-architect/SKILL.md). A reel or ad made from code (motion graphics) is planned with Motion Graphics (FrameMotion plugin, `framemotion`): load it before the plan; when it is not in the skill list, say that motion needs FrameMotion, offer it once ([FrameMotion](../workflow-orchestrator/references/extensions.md#framemotion-for-motion-graphics)) and build no motion in Studio. Its picture rule applies from the first answer: a service, product or before-and-after reel needs pictures, the client's photos or footage, or generated stills and clips; never draw a realistic object (a shoe, a tool, a hand, food) in code; with no pictures, say before building that a type-only reel is a weaker fallback and ask where the pictures come from or offer to generate them. Every reel plan names what fills the screen in the first second, its one big moment, and a reason to choose this business beyond the list of services.

Read [Studio integration authority](../pipeline-core/references/studio-integration-policy.md) before this method. It defines the active owner map, host capability rules and exceptions to the repository’s installation conventions. For substantive creative work, apply the conditional [Research](../research-evidence/SKILL.md) gate and search only when one of its triggers applies; purely mechanical state or packet maintenance uses its documented exemptions. Scale the artifact to the requested stage. Quick pitches remain short; known intent and valid scoped authorization do not need repeated confirmation.


Use this skill to turn a rough video request and available source material into a production-ready package. It coordinates existing roles and specialist skills; it does not become a permanent agent, media provider, or editing runtime.

## Shared timing

Every stage of a multi-part video uses one set of timing numbers, the [short-form timing card](../pipeline-core/references/short-form-timing.md), so script, storyboard, prompts, captions and edit plan the same seconds. Choose the film's [frame rate](../pipeline-core/references/short-form-timing.md#frame-rate) yourself and say it in the plan in one sentence with the reason and the other option; an accepted film keeps its rate.

## Project passport

In an ongoing project with a [passport](../pipeline-core/assets/passport/README.md), read `framecore-passport.json` first. Reuse its decisions. For fresh directions compare what acts, changes and follows against **all** ideas already shown here and in `project.shown_ideas`, including unchosen ones. Keep requested variations. In that passport append only new directions shown with `python3 <this skill's folder>/../pipeline-core/assets/passport/passport.py shown "action and result" "another action and result"`. After selection, if work continues, record the idea, look, exact words and choice in the project's passport, say so and pass its path to FrameMotion, FrameCut or Open Assets. Without files or if declined, use visible history only.

**First command, before any idea** (a quick list of ideas too, wherever code runs): `python3 <this skill's folder>/../studio-workstyle-profile/assets/taste/taste.py card --medium film`, with `--brand "Name"` for a named brand. It prints what this user chose, rejected and already made, and the brand's own [DNA](../marketing/references/brand-dna.md); without it they get again what they turned down. When it shows a bar (finished work that amazed this user), no direction below that level is shown. Leave those out and keep one direction the card would not predict. When they choose or reject, add it in the same turn; if they were never asked, end that reply by asking once whether to remember ([taste memory](../studio-workstyle-profile/assets/taste/README.md)).

**One wild direction and a logo swap** when offering directions, even a quick list. For safe-only work omit the wild one (`"wild": false`, all `breaks` empty).
- **The wild one:** name a rule that every piece in this category obeys (what is always shown, who always speaks, how it always ends, which tone it always has), then build one full direction that breaks it on purpose. Give it a true reason that serves this offer: the viewer wants it more afterwards, not less. The break is in what is seen or what happens, so it shows with every word covered; a surprising headline over an ordinary scene is not a break. Of three such ideas take the one you would hesitate to show. Label it as the wild one, say the broken rule, and do not soften it or apologise for it. The other directions do not turn wild with it: they stay the clearest, strongest answers to the brief. Loud, random, shocking or parody is not wild, and a client in a sensitive field gets a broken form, never a broken dignity.
- **The logo swap:** before showing, put an ordinary competitor's logo on every direction, the wild one too, and ask what breaks. Something must: words of the brief that the picture is built on (a library that lends *tools*, open *all winter*, *nervous* adults), not the name in the last frame and not "our own staff, hands or street", which anyone can film. Built only on the category: replace the direction, however good it looks. The offer itself stays readable in the picture. In the reply each direction says in one line which words of the brief it grows from. When the brief names nothing beyond the category, keep the strongest ideas, say once that they would fit competitors too, and ask for the one fact that would change that; never build a direction on a fact you do not have.

**One picture per direction, before the build.** Name the *wow moment* of every direction in one sentence: what is seen and what changes at the second people will retell. With an open brief, where code runs, the reply that offers directions also shows them: `python3 <this skill's folder>/../pipeline-core/assets/trial-frames/frames.py init trial/ --frame 9:16 --count 3`, draw each page as a finished still of that second, then `frames.py sheet trial/`, look at `sheet.png` and show it with your recommendation. Asking for directions on a piece is an open brief, also when it will be shot with a camera or a phone: the frame then shows the composition and the light. Draw now instead of offering to draw. Only a request for a quick list of ideas gets the moments in words and one line offering the pictures. Skip it for a chosen direction or a precise brief. The user chooses before anything is built ([trial frames](../pipeline-core/assets/trial-frames/README.md)).

**How will strangers see a finished film?** Before delivery or on request, default to a labelled self-check. Start no helper by default. Skip sketches and dictated repairs. Only after explicit team choice and crew cost approval may the assigned cold viewer read a [neutral packet](../pipeline-core/assets/outside-viewer/README.md) (`viewer.py look`, then `viewer.py report`). Reuse only a matching unbriefed reading of this version. Report what was understood, where attention shifted if it did, and why. Separate the reading from your own diagnosis. Offer at most two supported changes. The user decides.

## Language Policy

Use the user’s working language; keep exact copy and requested prompt language separate. Do not infer language or onboarding status from copied source instructions.

## When To Use

Use this skill when:

- The request spans brief, direction, script, storyboard, keyframes, prompts, audio, captions, editing, QA, and delivery.
- The user wants a complete reel, short-form ad, product video, UGC-style video, explainer, music-video route, or cutdown plan.
- Several creative specialists need one shared production state and acceptance criteria.

Use a narrower skill when the user only needs one prompt, one script, caption repair, or a simple delivery note.

## Inputs

Required:

- `video_goal`: audience effect, business purpose, or story objective.
- `format`: duration, aspect ratio, platform, and required variants.
- `source_truth`: approved product, brand, story, claim, character, and copy locks.

Optional:

- brief, references, footage, images, storyboard, script, VO, music/SFX direction, logo files, edit constraints, delivery targets, and existing QA evidence.

## Outputs

Produce a Creative Video Production Pack containing:

- producer preflight and route decision
- source asset roles and missing decisions
- direction, script, beat map, and shot plan
- keyframe and video-prompt handoffs
- VO, dialogue, supers, captions, music, and SFX plan
- local editing and cutdown plan
- per-shot acceptance criteria
- Creative Prompt Contracts for strict image, edit, or video controls when needed
- manifest fields, QA checklist, loopback targets, and delivery status

Use [templates/creative-video-production-pack.md](templates/creative-video-production-pack.md) for nontrivial work.

## Production worksheets

For a project with several stages, people or a fixed date, plan it with the [production worksheets](references/production-worksheets.md): a schedule from the delivery date backwards with the critical path, a budget by line with the user's own rates (a line without a rate stays Unknown), approval gates that lock decisions, change control, a risk register and a short status report. When real people and a real camera are involved, add [the shooting day](references/shoot-day.md): call sheet, continuity, sound, data and permissions.

## Process

1. Run a preflight: confirm goal, inputs, missing route-changing decisions, defaults, exclusions, and next artifact.
2. Establish brief and reference authority, including source roles, ownership uncertainty, product or story truth, claim locks, and continuity anchors.
3. Choose the primary route: commercial, ecommerce, narrative, UGC, music video, explainer, footage-first edit, or coded video.
4. Add `screenplay-story-architect` when narrative writing must be solved before storyboard and prompt work.
5. Build direction (found once with the [ideation method](../pipeline-core/references/ideation-method.md) and shared by every stage), beat map, shot cards, timing, first/last-frame logic, copy, audio, and caption requirements, with the owners' methods: the motion thesis from `commercial-video-campaign-director`, beat map and shot cards from `storyboard-sequence-architect`, generator prompts from `video-prompt-architect`, a creator-style ad from `ugc` and a music video from `creative-music-video-director`.
   Route ready-to-use copy, VO, supers, and substantive caption
   rewrites through `copy-voice` and the bounded Copy Delivery Loop before
   production handoff; dialogue stays with `screenplay-story-architect`.
6. Prepare keyframe and video prompt handoffs with observable acceptance criteria, reference-role ownership, per-request attachment plans, and actual continuity-carrier requirements, without executing external tools.
7. Select a local edit route and define asset bin, timeline events, protected windows, cutdowns, and export targets.
8. Run QA against brief, source truth, continuity, copy, product fidelity, audio, captions, platform constraints, and delivery requirements.
9. Route only the failed layer back for minimal repair, then regression-check dependent outputs.

## Decision Rules

- Use `ecommerce-campaign-strategy-director` before production when product, offer, channel, claim, or test strategy is unresolved.
- Use `screenplay-story-architect` before storyboard when story, treatment, dialogue, or scene logic is weak.
- Use `framecut` (the FrameCut plugin) for detailed caption timing, styling, safe zones and caption QA, and for footage-first or timeline-first local edit planning.
- Use the FrameMotion plugin (`framemotion`, its Remotion route) for deterministic React/TypeScript compositions, reusable props, data-driven variants, and frame-accurate renders.
- Use the FrameMotion plugin (`framemotion`) for motion graphics from code; it chooses the runtime (HyperFrames only when selected) and renders a finished MP4 with designed sound where code runs.
- For motion graphics from code, coordinate the shared motion contract and stages (FrameMotion: `skills/framemotion/references/code-based-motion-graphics.md`). Preserve existing runtime/approval decisions; connect direction and sequence only when unresolved. Require separate preview, temporal/audio review and encoded-export evidence without adding another state store or QA loop.
- Critical product, packaging, logo, face, character, claim, CTA, or visible-text shots require sequential QA before the route advances.
- A continuation shot may use rewrite-forward only from an accepted actual output, never from a planned end frame.
- A short cutdown is a re-authored variant, not merely a trim of the master.
- Before a batch of generations, pilot the first and hardest unit at its real size and settings; fix the recipe on that result, then run the rest.

## Guardrails

- Planning does not activate providers, APIs, uploads, publishing, global installs, or destructive cleanup.
- Never claim a provider run, local render, timeline edit, or file output unless it actually occurred on an available surface.
- Do not upload local or private source assets without explicit current approval and an available approved route.
- Do not invent licensing, claim approval, voice rights, music clearance, product facts, or source provenance.
- Do not treat a polished script, VO, caption, or super as approved final copy
  until its author context, factual locks, and editorial-loop evidence exist.
- Keep generator-specific prompt formatting in the relevant prompt skill; do not attach a universal negative prompt.
- Preserve source files and accepted finals. Exclude superseded or failed outputs from delivery.

## Handoff

Review gate: `workflow_route`, then `post_execution_fit` when outputs exist.

Hand off with:

- `producer_preflight`
- `primary_route`
- `source_asset_roles`
- `truth_and_continuity_locks`
- `direction_and_story_state`
- `beat_and_shot_plan`
- `copy_audio_caption_plan`
- `keyframe_handoff`
- `video_prompt_handoff`
- `local_edit_plan`
- `cutdown_matrix`
- `shot_acceptance_criteria`
- `manifest_fields`
- `qa_status`
- `loopback_target`
- `next_role`

## QA Checklist

- The route is clear and uses the smallest necessary set of roles and skills.
- Missing decisions are explicit and limited to route-changing questions.
- Source assets, claims, product details, story locks, and continuity anchors are traceable.
- Script, storyboard, prompts, audio, captions, edit, and cutdowns agree on timing and intent.
- Critical shots have observable acceptance criteria.
- Failed outputs have a bounded correction target and do not enter delivery.
- Provider and upload boundaries remain explicit.
- The user can see what is ready, blocked, awaiting approval, or next.

## Studio production entry

Follow [the product-photo-to-reel route](../workflow-orchestrator/references/product-film-end-to-end-route.md) for product-film work. Begin with short researched ideas when selection is pending. [Audio Production](../audio-production-director/SKILL.md) owns music, SFX, voice production and media-bounded audio analysis in picture-first or music-first work. Route narrative writing to Story And Screenplay and commercial wording to Copy Voice. Edit/runtime selection follows the user’s tools and request.

## Creative quality through production

Coordinate the [decision library](../commercial-video-campaign-director/references/creative-decision-library.md), [shot adjacency](../storyboard-sequence-architect/references/shot-adjacency-workbook.md) and [execution handoff](../tool-routing-cost/references/execution-adapter-contract.md) only at the requested stage. Use one state and one bounded review loop.

## Reference and audio packets

A voice-over or narration is generated and measured against each scene's time through [voice and narration](../audio-production-director/references/voice-narration.md).

Coordinate [production sheets](../storyboard-board-architect/references/production-reference-sheets.md), [identity evidence](../character-design/references/human-identity-workbook.md) and [audio edit decisions](../audio-production-director/references/audio-edit-and-prompt-workbench.md) when those artifacts are requested. Carry one selected revision through each handoff without reopening accepted creative decisions.

## FrameCut handoff

For an edit/delivery job, delegate the revisioned timeline to FrameCut (`framecut`) and retain upstream brief/story/production responsibilities. Reuse known decisions and authorization; caption, motion and audio owners work inside the same project, without a second intake.
