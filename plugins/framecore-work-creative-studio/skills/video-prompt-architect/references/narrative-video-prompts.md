# Narrative video prompts

Start at the instant the viewer can understand the change. Write the decisive action in plain verbs. Add only the context the inputs lack. Keep what the approved idea depends on, even a long empty pause. The [generator dialect](generator-dialects.md) decides how to express that intention. Check the [operation and limits](../../research-evidence/references/video-generator-snapshot.md) first. Use a [shot plan](structured-video-prompts.md) when useful. Model notes here checked 2026-12-27.

## One shot

**Brief.** Show how little force a new self-closing drawer needs. No performance claim beyond the supplied demonstration. The handle has two unequal recesses.

> Worktop height, fixed at a slight angle to the drawer front. The side gap is visible against the cabinet. Morning light from the window catches both recesses in the handle, the longer one on the left. A cook nudges the drawer with her elbow and turns back to kneading. Her elbow is already clear when the drawer takes up the last inch by itself. It settles flush. Hear the soft runner under the thud of dough on wood.

The cabinet edge gives us a fixed measure. If the last inch disappears in a head-on view, move slightly to one side before the take. The person already doing something else sells the idea. For a real demonstration verify the travel and the mechanism against source footage. No invented speed, load or miracle silence.

**Animate an approved opening still** on a [Runway first-frame route](https://help.runwayml.com/hc/en-us/articles/48324313115155-Image-to-Video-Prompting-Guide). Keep the hand clear and the elbow poised in that still. Put sound in the edit.

> The cook nudges the drawer once with her elbow, then goes back to kneading. After her elbow clears, the drawer coasts the last inch, slows and settles flush. Fixed shot throughout.

If the input already shows the drawer shut, choose the right starting frame. For an **edit** of a take filmed through a serving hatch, “Replace only the checked sleeve with plain grey linen. The cuff disappears behind the hatch frame and comes back into view at the original times. Keep her motion, the timed contact and the original sound.”

For a locked cue align source and result on the edit timeline. Step through the overlap and release with the source waveform visible. Does the same edge hide the cuff, and does the drawer stop on the same sound? Overlay the frames or use Difference mode to find drift elsewhere. Allow for compression. If only the sleeve can change, composite that region over the original and retain its track.

## Two shots by design

A visitor has to wait outside until a repair is finished. The door, the frame edge and the sound each have a job. On a [timed shot route](https://ai.byteplus.com/ark/region:ap-southeast-1/docs/seedance-2-5-prompt-guide.md) with sound, set eight seconds separately.

> Shot 1, 0–3 s. Inside a bicycle shop, at the mechanic's shoulder, an air hose rattles on the floor. Through the half-open door at screen right we see a visitor holding a bent wheel rim. The mechanic slides the door to the right until the rim vanishes.
>
> Shot 2, 3–8 s. Cut to the pavement as the door meets the jamb. Outside, the visitor faces the shut door with the bent rim against his thigh. The clatter drops to a dull buzz behind the door. Hold his profile. After a beat he sets the rim on its edge and tries to roll it. It flops over with a thin clang.

Cut on the closure. The sound changes because our listening position changes. If the close and reaction need independent generations, bind the same approved visitor, damaged rim and location to both. Re-establish each opening state in full. Time the join to one latch sound. For strict continuity inspect the actual closing and opening frames together.

## Direct only what matters

- Give movement a destination or a reason to stop. Follow a missing button rolling under a cabinet and stop low enough to discover the earlier ones. If a turn of the wrist does the revealing, keep the viewpoint steady. Name what stays sharp. Let a moving reflection come from a real source.
- Name the speaker. Give the exact line in its language and space to finish. If a gesture only repeats the line, try the listener's response. At “Stay,” a hand stops packing. A pause may be enough. Time a read with pauses before dividing the shots. The [local word warning](../../pipeline-core/assets/prompt-record/README.md) is approximate, especially across writing systems. Check the voice route and consent.
- On [FLUX 3.1 Video](https://docs.bfl.ai/guides/prompting_video_audio) sound is generated even in a quiet scene. Give it the single sound and the room you want. For an exact track keep the original for the edit. On a route without native audio write the sound note separately. A cutaway can carry a voice the target cannot speak reliably.
- A dance brief may demand precise unison, a loose crowd or one still observer. Put weight and timing in the feet. For a loose crowd stagger the landings. See [dance and crowd observations](../../creative-music-video-director/references/generative-production.md#6-motion-prompts) and [music-video trials](generator-dialects.md#practitioner-notes-from-music-video-productions-2026-12) for specific jobs. Verify sync in playback.

## Change one cause

Inspect the return in motion, then at the event. Keep the good parts. Check again at normal speed.

| Symptom | Smallest useful change | Pass |
|---|---|---|
| Contact feels weightless | Name the supporting point and what yields first | Pressure precedes the dent, release precedes recovery |
| Unwanted cut | Check the shot control. On [Omni](https://aistudio.google.com/docs/omni) specify one unbroken scene | A background edge can be tracked through the action |
| Second shot resets | Begin on the new condition. Bind the accepted outgoing frame where supported | Same hand carries the already torn piece |
| Voice becomes lettering | On [Cloud Veo](https://docs.cloud.google.com/gemini/platform/models/video/best-practice) remove quotation marks. Use `The clerk whispers: Tomorrow.` | The clerk says it once and walls stay clear |
| Wrong voice answers | Separate turns. Name the listener's silent action while the other speaks | Only the intended mouth moves |
| Wrong mark follows the object | Remove the bad pixels and track the supplied [exact layer](exact-layers-in-video.md) through occlusion | One mark, correct even on reappearance |
| End action never arrives | Give that beat time by trimming a lead-in or separating coverage with approval | Watch the consequence through its hold |
| Prompt rewrite adds a flourish | Compare submitted and expanded words. Disable a rewriter only if supported | The approved ending remains intact |

Use positive movement wording on [Runway](https://help.runwayml.com/hc/en-us/articles/46182941379347-Introduction-to-Prompting). Put exclusions in the verified field or phrasing for the target. [MiniMax H3](generator-dialects.md#minimax-h3-hailuo) camera cues and other special forms stay local to their route.

**Evidence limits.** [MinT](https://arxiv.org/abs/2412.05263), [StoryEval](https://arxiv.org/abs/2412.16211) and [TPD](https://arxiv.org/abs/2607.26706) document missed or misordered events in the systems studied. [VPO](https://arxiv.org/abs/2503.20491) discusses rewrite drift. [MSVBench](https://arxiv.org/abs/2602.23969) and [AV-Phys Bench](https://arxiv.org/abs/2605.07061) motivate checking state and sound across cuts. None fixes a universal shot count, sentence order or success rate for a new generator.
