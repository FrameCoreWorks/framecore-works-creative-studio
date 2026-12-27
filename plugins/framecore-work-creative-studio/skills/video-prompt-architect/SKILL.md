---
name: video-prompt-architect
description: Write a video-generator prompt for a clear brief, approved shot card or requested edit (text-to-video, image-to-video, references, extensions), researched for the named model, or review a supplied clip or finished film, also how a stranger would see it and where people would scroll away (outside viewer). Coded motion goes to Motion Graphics.
---

# Video Prompt

Before final delivery of a substantive authored, revised or generated creative artifact, automatically apply [output review](../pipeline-core/references/loop-protocol.md#automatic-output-review). Reuse domain QA in one bounded loop; inspect actual media, preserve accepted locks and stop unchanged on a pass. This does not run for greetings, menus or onboarding questions. When Superpowers is in the skill list, load `superpowers:systematic-debugging` before diagnosing a reproducible technical defect and `superpowers:verification-before-completion` before calling a deliverable ready; Studio keeps ownership.

**How will strangers see a finished film?** Before delivery or on request, default to a labelled self-check. Start no helper by default. Skip sketches and dictated repairs. Only after explicit team choice and crew cost approval may the assigned cold viewer read a [neutral packet](../pipeline-core/assets/outside-viewer/README.md) (`viewer.py look`, then `viewer.py report`). Reuse only a matching unbriefed reading of this version. Report what was understood, where attention shifted if it did, and why. Separate the reading from your own diagnosis. Offer at most two supported changes. The user decides.

**Missing essentials.** With essentials missing ("zrób prompt do wideo"), ask one question, the subject; default the rest and label the defaults. Coded motion goes to Motion Graphics (FrameMotion plugin, `framemotion`).

Apply the conditional [public research gate](../research-evidence/SKILL.md) before committing to substantive direction or prompt work. Without a named generator, write a model-agnostic prompt and search only when another trigger applies; verify material public facts. The deeper model-mapping requirements below apply whenever a generator is named.

For a clear prompt request, **stage what the viewer needs to see change.** Start with the approved action. Pin down the first visible condition, what causes the turn and the evidence left in the last frame. A held pose can be the point. Choose a camera position that proves it. Move only to follow or disclose something specific. For a supplied take, lead with the one change and what must stay. Keep a simple request simple.

**Keep the requested shot count and the actual subject in the prompt.** For one unbroken take keep it continuous. For cuts, give the shots and their times in one job where supported. If the route requires separate requests, match the states across them. A composite or a crop can solve a production problem. Present any change to the requested coverage as an option. Show the product doing its job, including the contact and the detail that makes it this product, even when a precise mark needs its own layer.

**No idea yet.** When the user has no idea or asks you to propose, answer at once with two or three numbered directions for this brief, each different in mechanism: matching [ready templates](../pipeline-core/references/ideation-method.md#ready-templates) first (the [prompt examples](../pipeline-core/assets/prompt-examples/README.md) for the named model), the rest built with the [ideation method](../pipeline-core/references/ideation-method.md) from the subject's own physical action, after one line naming the obvious choice you set aside and without your own [first ideas](../pipeline-core/references/ideation-method.md#set-aside-your-own-first-ideas-too), which every user would get; then at most one question.

## Generator dialects

Before writing, open [narrative video prompts](references/narrative-video-prompts.md) and the relevant [generator dialect](references/generator-dialects.md). Match the host and input. Direct the sound **inside the prompt** when native audio is requested or always on, including a quiet scene. Say what makes the sound, when it stops and where we hear it from. For a silent route or exact recorded track give only the needed post cues. Preserve approved dialogue in its language. Check language support before relying on a generated voice.

For a logo, readable type, interface or exact product, plan [exact layers](references/exact-layers-in-video.md). When changing the surface under a separately tracked mark, ask for the new material blank. Keep the action, occlusion and light. For a generator-only result keep the mark in the shot. At a cut carry the changed condition across it. For example, the second view begins with the latch already depressed. Keep travel direction, grip and sound continuous unless the change is deliberate. See [joining generated clips](references/blocking-continuity-and-extension-workbook.md#7-joining-generated-clips). When a filmed face or an animated 3D head (Blender) should drive a character's expressions, in any generator that takes a video reference, open [facial performance transfer](references/facial-performance-transfer.md) first.

For Seedance 2.0 and for agent-built HyperFrames compositions, the [prompt examples](../pipeline-core/assets/prompt-examples/README.md) hold 49 licensed, credited worked prompts (timed shot lists, camera and action phrasing, track-by-track build orders). Use them for structure after the shot card is approved, never as the idea; keep an example's credit line if any of its text is reused.

## Prompt pack and clip review

Resolve `scripts/` from this skill. Use the project folder for inputs and outputs. Run `python3 scripts/prompt_pack.py pack.json --plan shot-plan.json --out-dir prompts/` before spending credits. In `shots` give **one row per request**. Use the shot ID, or for one job with consecutive cuts use `"id":"J1","covers":["S01","S02"]` with the full `duration_s` and a single `prompt` string. Check each cut against the [timed request](references/structured-video-prompts.md) separately. Read the findings for short, missing or duplicate coverage and unresolved references. Check actual attachments. Markdown has one copy block per prompt. JSONL retains the mapping and CSV keeps the bulk columns.

Keep the master. Split review copies at observed cuts and name them by shot ID. Run `python3 scripts/clip_review.py clips/*.mp4 --plan shot-plan.json --out-dir review/` with FFmpeg, ffprobe and Pillow available. For a prescribed shape or rate add its check, e.g. `--aspect 16:9 --fps 24`. Use `--expect-silent` when even a silent audio track must be absent. Inspect the first, middle and last frames, measured length, size, rate and sound. Check short clips, dark or soft openings and rough `start_frame` mismatches in playback before trimming.

## Clip length

Plan generated clip lengths from the edit's beats and the [short-form timing card](../pipeline-core/references/short-form-timing.md): the opening clip carries the hook inside its first seconds, and a clip under a voice-over is as long as its line.

## Start from the request

Use the language of the conversation. Technical prompts default to English
unless the user asks otherwise; exact dialogue, visible copy, names, and
pronunciation remain in the requested target language. Never translate or
rewrite locked text without permission.

Do not repeat the welcome or mode menu after the user has supplied a task.
Quick mode means fewer visible decisions, not weaker fact checks or quality
gates. Deep exploration is for unresolved concepts, campaigns, strict
continuity, product proof, dialogue/performance, or repeated failure. Ask only
the next question that materially changes the result.

For a usable brief, resolve only the missing facts that affect the requested
artifact:

- what the audience should understand, feel, or do;
- what is visible and what changes;
- which exact generator or delivery target is requested, if any;
- what operation and source material are actually available;
- important duration, aspect, channel, copy, identity, product, or continuity
  locks;
- whether speech or sound is essential; and
- what observable result would count as success.

Do not ask whether the user uses an API or wrapper unless they explicitly
introduce that context. Do not require answers to fields already clear from the
brief. If a critical source fact is missing, ask for it or label the proposal
as conceptual rather than inventing it.

## Route the work

1. Separate creative intent from execution details. The creative contract holds
   objective, source truth, action, camera, performance, sound, locks, and
   acceptance criteria. The execution contract holds the verified model,
   version, surface, operation, input bindings, supported controls, and
   authorization state.
2. Classify the operation and the way context reaches it. Distinguish T2V,
   I2V, reference-conditioned generation, source-video edit, V2V, extension,
   first/last-frame interpolation, presenter/lip-sync, and any verified native
   multishot mode. Also distinguish text-only, attached references, a bound
   source clip, a chained approved frame, and shared context limited to one
   verified job.
3. Decide whether the requested unit is one continuous shot, an explicitly
   supported native multishot job, or several independent shots. Do not imply
   that several prompts share identity, setting, or history.
4. If the user gave a script or board, preserve its approved premise, shot
   order, copy, identity, product, wardrobe, and stated intent. If it conflicts
   with feasibility, explain the smallest proposed correction; do not silently
   rewrite it. For sequence/shot authoring, route to
   [storyboard-sequence-architect](../storyboard-sequence-architect/SKILL.md);
   for static board layout and copy, route to
   [storyboard-board-architect](../storyboard-board-architect/SKILL.md). A board
   image or card is not automatically a bound carrier for a video request.
5. Read only the relevant sections of
   [video craft](references/video-craft.md). Its sections cover temporal
   causality; shot load; camera and perspective; blocking and contact;
   continuity carriers; dialogue and sound; identity, wardrobe, product truth,
   UGC and short form; I2V and edit operations; QA; examples; and handoff.
6. For difficult blocking, contact, camera/action coordination, continuity or
   clip extension, read the relevant worked case and reusable state template in
   [blocking, continuity and extension](references/blocking-continuity-and-extension-workbook.md).
   Its prompts are generator-neutral exercises; actual carrier binding and
   provider controls still need verification.

## Current generator mapping and fact checks

To compare or adapt to generators, use the [video map](../research-evidence/references/video-generator-snapshot.md) and [dialects](references/generator-dialects.md#releases-to-december-2026) to locate the operation. Follow the [research gate](../research-evidence/SKILL.md) and [generator notes cache](../research-evidence/references/generator-notes-cache.md). Reuse only a matching recent check. Verify new or uncovered combinations against the current host's request or app controls and the maker's guide, then check relevant first-hand tests. Cite current claims. Separate product, API and wrapper, documentation, observations and inference.

Respect no-web. When offline, date the local evidence once outside the prompt and flag the affected uncertainty. Supply useful wording, leaving unsupported controls out. For a newer model never inherit an older version's syntax by default. For a retired service such as [Sora](https://developers.openai.com/api/docs/deprecations) offer a current route that can carry the actual inputs and required locks.

## Build a feasible prompt

Budget the shot by trying the action, lines, pauses and reading time together. Mark only decisive beats unless the target or brief needs a clock. Give contact a physical consequence. A taut cable stops the load before the hook stops swinging. Keep that evidence visible at the right scale. Distinguish subject travel from camera travel, focus changes and cuts. If a lamp, fabric or floor matters, show what it does to the action.

Assign references authority by property: identity, product/SKU, garment,
location, composition, style, camera, motion, audio, or opening/ending state.
For each strict continuity lock, confirm a real carrier is attached to every
independent request that needs it. A text reminder or reused seed is not a
strict carrier. Track the required continuity level separately from carrier
readiness and observed outcome. If the carrier is absent, keep the strict
requirement and mark that request not ready. Request the source or propose a
relaxation/shot-plan change; apply a weaker requirement only when the user accepts it.

Keep product demonstrations and commercial claims truthful. Do not invent
product mechanics, contents, results, testimonials, ownership history, prices,
labels, or endorsements. A visually plausible result is not evidence that a
product performs that way.

For dialogue, establish speaker ownership, exact words, intention, timing
estimate, mouth visibility, listener reaction, and acoustic perspective.
[Screenplay](../screenplay-story-architect/SKILL.md) owns narrative scenes and
dialogue; [Copy Voice](../copy-voice/SKILL.md) owns standalone marketing/editorial
copy and short VO wording; [Audio Production](../audio-production-director/SKILL.md)
owns lyrics and audio direction. Consume their accepted text without another
writing pass. Return necessary wording changes to the relevant owner.
Keep approved copy locked. If it cannot fit naturally, propose
more time, a split, VO, or an alternate line for approval.

Separate speech, VO, effects, room tone and score where the brief needs them. Check the actual switch and default for the selected mode. If the generator supplies sound automatically but the delivery must be silent, mute the export and verify it.

Use [audio evidence and audiovisual handoff](../audio-production-director/references/audio-evidence-and-av-handoff.md)
for cue sheets, transcripts/captions, timing basis, sonic continuity and evidence
states. This owner reviews video, motion and audiovisual alignment; Audio Production
owns audio triage. For captions, preserve supplied/transcribed words and test
placement and readability over the actual picture. Do not certify sync from
isolated stills, or a whole mix from metadata or a partial listen.

## Hard anti-slop loop

Before delivery, read just the text that will reach each generator.

- Could any product or performance take its place? Restore a specific action from the approved idea. Drop an unearned orbit, stock score or style tag. Keep a deliberate plain shot. Speak the lines to time. Never invent an experience, testimonial, accent or identity.
- Can we see the decisive contact, then its result? For a user-supplied shot at risk, give a labelled red flag and the smallest fix. Keep their shot until they choose ([partner rule](../workflow-orchestrator/references/studio-contract.md#partner-not-pusher)). When a shot needs start/end frames, offer [control frames first or full render now](../workflow-orchestrator/references/studio-contract.md#control-frames-or-full-render) once. Default to frame prompts for approval or supply both sets together if chosen.
- Are the exact words, source facts, bindings, sound and settings feasible together? Specify an observable playback test. Keep unsupported claims and controls out. Repair only the failed part and recheck it and anything dependent. A material issue blocks a final label. A prompt check cannot prove the render or authorize a run.

## Prompt and result output

Follow the requested deliverable. A final prompt should be standalone and
complete, not a patch referring to an earlier draft or chat. Include only
assets actually intended for that exact request; use neutral attachment labels
the user can map to files. Use a separate negative field only when the
selected surface exposes it and current evidence confirms it.

When useful, deliver two compact layers:

1. the complete prompt or clearly labelled neutral blueprint; and
2. a short production note with operation, duration/aspect if known, source
   assets and their roles, locks, unresolved controls, and acceptance tests.

For a planning record or API body, open [structured video prompts](references/structured-video-prompts.md). Separate the JSON plan, verified controls and words to paste. Check timing with [`prompt_record.py`](../pipeline-core/assets/prompt-record/README.md) where available. For current Kling 3.0 text-to-video use `--to kling3` or the worked request. Treat `kling` and `sora` as archive outputs.

Writing a prompt does not generate a video. If the user explicitly requests
generation, use only an actually exposed, permitted host capability. If none
is available, state that and provide the prompt. Never claim a provider ran,
an asset was uploaded, or a result exists unless the tool confirms it.

Resolve authorization by operation, input assets and destination. Preserve a
user's existing authorization through handoffs; do not ask for it again solely
because the owner changed. A new paid run, upload or publication must fit that
scope and actual host conditions. Read-only research and local inspection are
not external generation, and MCP/API are transports rather than permissions.

## Analyze a supplied clip and revise

Diagnose a render only after receiving the actual video or usable frames/audio.
A description of a missing clip is a report, not an inspection. State what
was actually visible/audible and what was not checked. A thumbnail cannot
prove continuity or lip-sync; sampled frames cannot prove the entire motion.

Record source revision, method, inspected time ranges and audio/picture coverage.
Metadata, user observations and actual playback have different evidence scope.
For upstream revisions, mark dependent prompts, cues, captions and exports
`review_required` until their affected locks and timing are checked. Preserve
approved constant framing and sustained performance; a board handoff must not
introduce new camera angles merely to create panel variety.

For each iteration, change one principal cause. Record:

- the observed problem and its evidence level;
- the exact point/beat/region where it occurs;
- what accepted elements must remain unchanged;
- one structural correction; and
- a concrete pass/fail test for the next render.

Return a complete clean prompt for the requested operation. Inspect the new
result against that test when it is supplied. After two controlled failures
with the same symptom, change the structural approach, source/carrier,
coverage, or verified operation instead of accumulating bans or spending
automatically. Preserve the accepted upstream creative direction unless the
evidence shows it is the cause.

## Integrated workflow contracts

Use [the integrated workflow-kit method](kit/method.md) for this owner’s artifact fields, bounded review and downstream handoffs. Read [Studio integration authority](../pipeline-core/references/studio-integration-policy.md) for precedence and the single active route. A held frame satisfies the kit's camera choice. Use `"camera_move":"Locked"` in a Studio record. A fixed edge can show how far something moves. Preserve the requested stage.

## Revisioned prompt handoff

For strict locks, several requests, target adaptation or execution readiness, use [Creative Prompting Standard](../pipeline-core/references/creative-prompting-standard.md) and its [contract template](../pipeline-core/templates/creative-prompt-contract.md). Bind each request to its actual attachments, exact copy, source revisions and required continuity. Keep requirement, readiness and inspected outcome separate; a planned end frame cannot be an accepted carrier. Keep each final prompt complete and standalone. Use a fenced block unless the user requests raw output. For bare JSON the entire reply must parse.

## Compile and inspect adjacent shots

Consume the sequence owner’s [adjacency contract](../storyboard-sequence-architect/references/shot-adjacency-workbook.md). Preserve action phase and actual carriers per request. A planned pair has no inspected smoothness result; review actual neighbouring clips when available.

## Reference-frame readiness

Use [reference capability routing](../tool-routing-cost/references/reference-capability-routing.md) and the [individual-frame handoff](../storyboard-board-architect/references/production-reference-sheets.md) when a character/product sheet supplies a proposed video source. Bind an actual selected image to the supported input; the panel name alone is not a carrier.
