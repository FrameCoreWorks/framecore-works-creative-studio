# Companion routing

Studio is the orchestrator. FrameCore Works Toolbox (skill `toolbox:toolbox`) and FrameCore Open Assets (skill `framecore-open-assets:open-assets`) are standalone companions: each installs and works without Studio, and Studio works without either (owner decisions 2026-10-29). In Claude Code, Studio's marketplace entry still names Toolbox, FrameMotion and FrameCut as dependencies, so installing Studio there brings all three (owner decision 2026-11-13: the terminal install brings the whole package); Open Assets is always asked for. A missing companion only limits what Studio can hand over. Studio chooses when to ask a companion, sends one task, and checks what comes back. On a Studio job, requests between companions below describe what one needs from another. Studio routes each subtask and checks the return. FrameCut owns the master timeline for a mixed edit. FrameMotion gets the insert brief and returns it to that timeline. A directly invoked companion can lead its own job. A skill handoff grants no permission to start another agent.

## Skill names by host

Hosts list the same companion skill under different names (2026-10-31 Codex retest). Claude, and Codex plugins installed with `codex plugin add` (checked 2026-10-31): `toolbox:toolbox`, `framecore-open-assets:open-assets`, `framemotion:framemotion` and `framecut:framecut`. Codex native entries from the companions' older installers: `toolbox` and `open-assets`. Another host: the name its catalog shows for that plugin's skill. Any of these names in the host's skill list means the companion is installed; never report it missing because the Claude name is absent. The registry's `skill_names` keeps this mapping. In this file and the skills, `toolbox:toolbox` and `framecore-open-assets:open-assets` stand for the companion under whatever name the host lists.

The [companion registry](../assets/companion-registry.json) lists each companion, its skill, its capabilities and operations, the minimum contract version and the release Studio reviewed. The [shared contract schema](../assets/companion-contract.schema.json) is byte-identical in all five repositories (SHA-256 `e7cc0f4e612395768e8c8c6cf2a033a555bc69b4c8ea5ca45c4db019a342897a`); each package runs independently, including its local copies of shared tools.

## Choosing a companion

| Need | Companion and capability | Without it |
|---|---|---|
| Sound analysis, procedural SFX, sound kits, audio-to-picture sync checks | Toolbox, capability `earshot` ([sound through Toolbox](#sound-through-toolbox)) | FrameMotion's bundled Earshot copy, or its `sound-listen/listen.py` and `motion-sound/sound.py` when `framemotion:framemotion` is readable ([without Toolbox](#sound-through-toolbox)), named as the engine that ran; Studio has no sound tools of its own since 1.178.0 |
| Motion graphics from code: animated type and logos, reels, ads, explainers, product and data films rendered to MP4; a pop-up paper world (FrameMotion 0.10.0 `papercraft`); a drawing the user made in Excalidraw (`.excalidraw`), drawn on by hand (`excalidraw-sketch`); words acted out by glass controls, alone or as the seam between scenes of different engines (FrameMotion 0.54.0 `word-gestures`) | FrameMotion, capability `framemotion` (operations `brief`, `storyboard`, `build`, `render`, `review`, `sound`): Studio keeps the brief, idea, copy locks, board approval and delivery and sends the motion plan, build, render and frame QA; FrameMotion returns `framecore-task-result/1` | Say that motion needs FrameMotion and offer it once ([FrameMotion](../../workflow-orchestrator/references/extensions.md#framemotion-for-motion-graphics)); build no motion in Studio |
| Editing the user's own footage: highlights, full films, mixed footage and motion, edit revisions, captions and subtitles (timing, check, burn-in) | FrameCut, capability `framecut` (operations `brief`, `analyze`, `transcribe`, `edit`, `captions`, `storyboard`, `render`, `review`, `export`): Studio keeps the brief, idea, copy locks and delivery and sends the edit, captions, render and review; FrameCut returns `framecore-task-result/1` | Say that editing needs FrameCut and offer it once ([FrameCut](../../workflow-orchestrator/references/extensions.md#framecut-for-video-editing)); edit nothing in Studio |
| Openly licensed photos, graphics, audio, music, SFX or video from public sources | Open Assets, capability `open-assets` ([Open Assets routing](open-assets-native-routing.md)) | Explain the gap; ask before installing or changing route |
| A reviewed third-party plugin, skill or app for a task (the tools FrameCore Works recommends) | Toolbox catalog entry: when its skill is already readable here, use it ([installed catalog entries](#installed-catalog-entries)); otherwise read Toolbox's index and offer the entry once | Studio's own owner |

Resolve the companion's skill from the host's catalog and read it before asking. A skill name in this file does not prove the companion is installed, ready or allowed to run anything.

## Installed catalog entries

A Toolbox catalog entry the user installed is a tool Studio may use, found by its skill in this host's catalog under any name: `<entry>:<skill>` from a Claude or Codex marketplace, or a private ChatGPT Work plugin saved from that entry ([Toolbox's Work route](https://github.com/FrameCoreWorks/framecore-works-toolbox/blob/main/plugins/toolbox/skills/toolbox/references/installation.md#chatgpt-work-an-entry-as-a-private-plugin); its plugin carries the upstream's name, for example `pinterest-references`). No registration is needed: before offering an entry, check the skill list for its name; when it is there, say in one line that Studio uses it for this step, read its skill and follow it for that step only. Studio keeps the brief, copy locks, plan and review, and checks the result as for any other engine; the entry never takes over the project. A private plugin listed but whose skill is not readable in this conversation loads in a new one; say so and continue with Studio's own route.

## Project passport

Check the [passport](../assets/passport/README.md) belongs to this project. For a named brand seed it from [brand DNA](../../marketing/references/brand-dna.md#tools) with `brandkit.py passport`. Give companions its path and revision, never the private taste file. Without shared files or passport support, pass the relevant agreed values inline. FrameMotion and FrameCut use look, idea and exact words. Open Assets uses idea and look. Toolbox uses sound.

On a Studio handoff keep Studio as the only passport writer. Return proposed changes, including retained assets with source records. Reread the passport before merging. If decisions changed, reconcile what still applies and reopen only affected work. Preserve locked copy unless the user explicitly changed it. With read-only files state what still needs updating and carry that correction in the handoff.

## Request

Studio describes the task as a `framecore-task-request/1`:

- `task_id`: `<project>:<item>:r<revision>` from Project State. Keep the ID for an unchanged resume, including older jobs. Change the task revision when the requested content, timing, inputs or acceptance criteria change. Keep the earlier ID in history. Use `resume_of` for a linked continuation only. Compare the receipt with the current request before use. A v1 result can echo the ID without echoing the changed instructions.
- `origin: "studio"`, `requester: {"plugin": "framecore-work-creative-studio"}`, `owner`: the Studio owner skill that asked.
- `provider`: `plugin`, `capability`, `operation` and, for Earshot `run`, `command` (for example `sfx`, `measure`, `kit`).
- `inputs`: local paths with SHA-256; `parameters`: the operation's own options; `acceptance`: what Studio will check.
- `constraints`: limits such as `runtime_root` (only a root the user picked from Toolbox's `candidates`), tier or offline.
- `consent`: what the user already agreed to, in their words; empty means nothing was agreed.

Hosts with a shell run the companion's own launcher (Toolbox `capabilities/earshot/scripts/envelope.py`, Open Assets `scripts/runtime.py --envelope-out`); the companion's skill gives the exact command. A shell-less host gets the request as a plan and no run is claimed.

### Toolbox Earshot operations

| Studio intent | Operation | Changes anything? |
|---|---|---|
| Is Earshot ready, which runtime roots exist | `status` | No |
| Set up the light or full tier | `plan_install`, then `install` after consent | Writes the runtime root |
| Download the models | `plan_fetch_models`, then `fetch_models` after consent | Writes the model cache |
| Reuse models from another root | `plan_reuse_models`, then `reuse_models` after consent | Links or copies into the chosen root |
| Add the real-sound source to a root | `plan_attach_source`, then `attach_source` after consent | Writes the source snapshot |
| Measure, rank, match, render SFX or a kit, review sync | `run` with `command` | Writes declared outputs only |
| Real-sound script from a verified recording | `real_sound_script` | Writes declared outputs only |
| Bring an Open Assets file into Earshot | `import_source_record` (a separate Toolbox tool, not an envelope operation) | Writes a source record |

`exec` is user-only and is never requested by Studio. A plan operation returns `needs_consent` with Toolbox's plan; Studio relays it as one question and runs the follow-up only after the user agrees.

## Result

The companion returns a `framecore-task-result/1`: `status` (`succeeded`, `partial`, `needs_input`, `needs_consent`, `blocked`, `refused`, `failed`, `cancelled`), `readiness` (`ready`, `ready_full`, `ready_light`, `unlocked_legacy`, `unavailable`, `blocked_host`), the commands that actually ran, inputs and outputs with SHA-256, verification evidence, warnings, errors and `unexecuted_checks`.

Before anything goes on a timeline, board or delivery, check the result with the [companion intake check](../../delivery-documentation/scripts/companion_intake.py):

```sh
python3 <studio>/skills/delivery-documentation/scripts/companion_intake.py check result.json --request request.json --base <folder the companion ran in> --json
```

Pass the original request as `--request`. Both documents must match their v1 definitions. Studio requests need a nonempty task ID. Intake compares the task, provider, operation or plan, requested command and input hashes. Resolve relative inputs and outputs against `--base` (defaulting to the result folder). Intake rechecks the requested files on disk for successful and partial results, then checks every output hash and size. **Check the project revision and acceptance criteria separately.** The v1 result does not echo all request parameters.

Use the registry's `envelope_operations` where present. Open Assets `domains`, `reach`, `sheet` and `slice` are helpers. FrameCut's bundle writer verifies a render only. Use the operation's own report for other work.

`PASS` records the receipt. Read `ledger_entry.placeable` before using its files. A successful or partial result with failed checks is refused (`STATUS_CONTRADICTS_EVIDENCE`). Listings, technical-only files, incomplete Open Assets pairs and FrameMotion renders without a passing check remain available for inspection only. Keep each eligible file with its source record. The automatic check handles one adjacent pair with a source record up to 1 MiB, eligible rights or explicit share-alike acceptance in both records. Other cases need separate review. All outputs remain `not_reviewed`. Verify the operation itself, rights and creative fit before use. Exit 1 rejects a receipt and exit 2 indicates an unreadable input document.

Record in Project State what the result says, not more: an `unlocked_legacy` run keeps its warning, a light-tier run says recognition did not run, and `unexecuted_checks` stay open. For Open Assets, the `.asset.json` sidecar, licence and attribution travel with the file into the [asset manifest](../../asset-manifest/SKILL.md); a verified download is not rights clearance for every use.

## Versions

Studio accepts contract major version 1 and the companions' `min_contract` from the registry. A result with another contract version or an unregistered capability or operation fails the intake check. A companion release older or newer than the reviewed one is used as reported, with an `intake_warnings` line naming both releases, and Studio says which release ran; it never guesses a mapping. Update the registry only after reviewing a companion release.

## Sound through Toolbox

For analysis, procedural SFX, kits or sync checks, first resolve and read Toolbox (`toolbox:toolbox`) in the host catalog. Its bundled Earshot (v0.4.0 by Leon Lin, MIT, pinned to `591fa3e`) runs through `capabilities/earshot/scripts/envelope.py` and `runtime.py`. The provider owns runtime roots, candidates and consent prompts. Never invoke standalone binaries, a bare interpreter or a separate Earshot plugin. Keep Studio's brief, locks, acceptance and review. A listing proves no execution or permission.

In a Studio job, route each request through Studio. For footage, FrameCut owns the master timeline and final mix. Give FrameMotion just the insert's in/out points, local clock, copy and audio boundaries. Return a timed insert and cues, never a second full film or a second music bed. A plan or conversation needs no runtime setup.

If Toolbox is absent under all [host names](#skill-names-by-host), use the same engine bundled in readable FrameMotion (`framemotion:framemotion`, `skills/framemotion/assets/earshot/scripts/`) or its own supported sound tools. With neither available, offer Toolbox once ([setup](../../workflow-orchestrator/references/extensions.md#first-companion-setup)). Name the engine actually used.

When the skill is listed but Toolbox's `status` reports `unavailable` (owner decision 2026-10-23), ask one question with both routes: install Earshot through Toolbox, full (about 2.6 GB, chooses sounds by listening) or light (about 470 MB, makes and measures sounds but does not choose them by listening), saying what is written, local, from the pinned commit, or make the sound now with FrameMotion's `sound.py` and check it with its `listen.py` when `framemotion:framemotion` is readable (Studio has no sound tools of its own since 1.178.0). Run neither before the answer, never fall back silently, and say which engine made the delivered sound. Toolbox returns that setup as `needs_consent` with its own plan; Studio relays the one question and does not restate Earshot's requirements. A runtime Toolbox lists under `candidates` (for example an earlier Studio-built `~/.framecore-studio/extensions/earshot`) is the user's choice: pass it as `constraints.runtime_root` only after the user picks it; an `unlocked_legacy` root is labelled in every result.

Pass each cue's character (from the picture and the request, e.g. a heavy landing: a deep dull thud, no metallic tail) to Earshot and accept a take only with its selection readings: ranked candidates, a match against likely confusions, onsets per second and speaker-audible bands (owner report 2026-10-23: a preset's hit with a debris tail). On the light tier only the measurement gates run (onsets per second, bands, duration); say that recognition (`rank`, `match`) needs the full tier and offer it. With FrameMotion's engine, apply the same measurement checks with its `listen.py`.

`llm` and `mcp` are out of scope (owner decision 2026-10-22): no audio goes to Gemini or any other model service, no MCP server is installed or started, and Studio does not configure keys for them. Earshot runs locally through the selected provider, a request to send audio to an external model is declined with the local route offered instead.

### Route by the task

| Trigger | Owner and native operation |
|---|---|
| Authorized sound for motion graphics, kinetic type, transitions, UI, reveals or logo cues | FrameMotion (`framemotion:framemotion`) asks Toolbox for SFX/kit generation when ready (or uses its bundled Earshot copy), then implements the mix against existing motion-score cues. Preserve a selected Remotion or other visual engine. |
| FrameCut needs generated effects or checks of speech/music/SFX timing | FrameCut (`framecut:framecut`) requests Toolbox effects or FrameMotion insert audio with its current revision, rational FPS, cue mapping and master timeline. Toolbox returns assets and evidence to FrameCut, which keeps the master timeline. |
| Supplied audio needs description, candidate ranking, trimming or semantic comparison | Audio Production asks Toolbox for the corresponding Earshot analysis command and reports model availability and uncertainty. |
| Finished soundtrack/delivered MP4 needs objective QA | Ask Toolbox for the applicable Earshot measurement/timeline/sheet checks within the existing bounded QA. Select a genre-appropriate critique profile. |
| Runtime or technical failure | `superpowers:systematic-debugging` when available: read the result's `errors[]`, `readiness` and `commands_run[]`, identify the real failing tier or blocked host before repairing or offering the fallback. |
| Code around Earshot (scripts on `earshot.api`, cue files, placement, mix, mux) | Superpowers' method ([sound with Earshot](superpowers-native-routing.md#sound-with-earshot)): a plan for a multi-step soundtrack, a failing onset check per cue before the mix, verification on the encoded MP4 before reporting done. |

Earshot through Toolbox is the preferred procedural SFX/kit engine when available and appropriate. FrameMotion's `sound.py`, `synth.py`, `listen.py`, mixing/mastering and placement tools (in `framemotion:framemotion`, not in Studio) remain available for their supported roles and fallback. Do not make every audio task run all tools or repeat QA. Earshot does not supply general music generation, voice synthesis or speech transcription. Recorded-only briefs use licensed recordings rather than mislabelling procedural takes as recorded.

### Capability and initialization

Read the Toolbox skill and its Earshot instructions (readiness and consent first). Toolbox runs `status` at the actual materialized plugin path and distinguishes native plugin availability, `light_ready`, cached neural files, successful model inference and task-specific verified results; Studio reads them from the returned `readiness`. Ordinary runs default to offline. Installation, model downloads, model reuse and source attachment are Toolbox operations that print a plan and run only after the user agrees. No automatic external audio upload follows from installing Toolbox.

Judge ChatGPT, ChatGPT Work, Codex and other hosts by available execution, files and dependencies, not a blanket brand-level support flag. A shell-less host gets a precise plan/handoff with execution unavailable. A saved plugin persists; a sandbox runtime may need restoration. No global remote server, runtime synchronization or MCP endpoint is implied. Do not initialize, modify or push a project repository for this native integration.

Studio has no `listen.py` since 1.178.0; FrameMotion's `listen.py` keeps its own model-free measurements, and Earshot's model commands (`describe`, `match`, `kit` and the rest) run only through Toolbox's launcher or FrameMotion's bundled Earshot copy. Keep the native catalog path dynamic.

### Handoff and timing

Send a `framecore-task-request/1` ([request](#request)) with `provider.capability: "earshot"` and include project/revision, asset paths/hashes, owner, operation, exact `fps_num/fps_den`, frame-index convention, local/global origin, source trim/speed mapping, sample rate, cue ID/frame, requested onset/peak/end anchor, palette/rights and acceptance criteria. Use the same Project State, accepted board and FrameCut master clock.

Convert zero-based frame `f` as `f * fps_den / fps_num`; place the take at `round(t * sample_rate) - round(measured_anchor_s * sample_rate)`. Use measured anchors from `kit.lock.json` or SFX output. Export numeric fps and explicit seconds for Earshot 0.4.0's cue reader; retain rational metadata in Studio. `30000/1001` is not an accepted string fps in Earshot's parser. Account for offsets/retiming once; resolve negative placement rather than silently clipping the onset.

Toolbox returns a `framecore-task-result/1`: runtime/model readiness, actual commands, audio paths/hashes, kit lock, measured onset/peak/end, warnings, errors and what did not run. Check it with [companion intake](../../delivery-documentation/scripts/companion_intake.py) (re-hashes every output, records `not_reviewed`) before placing anything on the master timeline. Reuse accepted generated assets for later renders. Models and scores do not prove taste, licences or recorded provenance; `timeline --detail low` still requires CLAP. A failed or unavailable neural route may use FrameMotion's `listen.py` measurements as a clearly labelled fallback; Studio has no measurement tools of its own.

Inspect the final encoded MP4 for the checked synchronization and audio scope, not just a source WAV. Retain valid storyboard acceptance; technical repairs do not restart intake. New films follow the existing full-board gate. Intentionally silent deliveries stay silent without sound authorization.

### Maintenance

Keep this section, the shared policy link, the companion registry and the `framecore-works-toolbox` extension record together. Toolbox owns the Earshot pin, launcher and instructions; Studio records which Toolbox release it reviewed. Preserve the separate Superpowers route. This integration creates no automatic synchronization.

### External asset sourcing

Use [Open Assets native routing](open-assets-native-routing.md) for external audio. Studio forwards the Open Assets file and its `.asset.json` to Toolbox's separate `import_source_record` tool; Toolbox checks bytes and its narrower rights policy, then audits and measures it; Studio retains the brief. Return the file and evidence to the current timeline owner. Do not re-download a received file.
