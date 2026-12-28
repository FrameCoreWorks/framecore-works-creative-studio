# Video generator dialects

Checked 2026-12-27. Read the matching operation in the [video map](../../research-evidence/references/video-generator-snapshot.md#family-cards) first. The links below document controls. Example prompts are Studio writing tests. No generation or measured sync.

**Choose the verb before the style.** Generate a new scene, animate a given frame, follow a reference, change a supplied take or extend it. Preserve the approved event, direction and end state through translation. Give each input one job. Where the host inserts an attachment token, select the actual upload. A typed alias cannot attach it.

Use the [research gate](../../research-evidence/SKILL.md) for a newer release, uncertain host or contradictory result. Verify the exact combination before promising it. If a new model lacks a guide, use plain shot direction and label the unknown outside the prompt. Do not transplant brackets, language lists or limits.

## The same beat on different inputs

A courier pulls a delivery cart. The handle comes off in her hand. Each version needs to show the sudden loss of resistance.

### Runway Gen-4.5

[Text](https://help.runwayml.com/hc/en-us/articles/42460036199443-Text-to-Video-Prompting-Guide) establishes the frame, action and setting. [First image](https://help.runwayml.com/hc/en-us/articles/48324313115155-Image-to-Video-Prompting-Guide) carries appearance. Use positive, visible motion. Plan sound separately where the route lacks audio controls.

- Text, 6 s. “Side view at handle height in a narrow delivery bay. The courier braces a foot against a crate and tugs the cart handle. It comes free. She takes one quick step back, still gripping it. The cart remains against the crate. Locked camera.”
- Same take from an approved first frame showing the grip. “She braces and pulls. The handle slips out in one piece. She catches her balance a step back, holding it clear of the stationary cart. The camera stays still throughout.”

If the cart follows her, keep the grip action and anchor one wheel visibly against the crate. If the shot cuts, simplify the action or allow enough time for the recovery.

### Google Veo 3.1

[Google Cloud](https://docs.cloud.google.com/gemini/platform/models/veo/3-1-generate) expects English prompts. Use a separate [sound sentence](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide). [Current guidance](https://docs.cloud.google.com/gemini/platform/models/video/best-practice) says to put a colon after the speaker's action and omit speech quotes. The [older tutorial](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1) uses quotes. Prefer the current guide. Describe movement on image input.

8 s, `generateAudio` true. Optional `negativePrompt` list `subtitles, music`.

```text
A waist-high side view holds the loading bay in one shot. The courier pulls and the handle breaks free, leaving the cart in place. She checks her balance, raises the detached handle and asks the dockhand: Is this yours? He studies it, then slowly shakes his head. The metal snaps once. The bay fan keeps turning audibly behind them.
```

Check who spoke and whether the words became subtitles. Put approved subtitles on a separate track.

### Google Gemini Omni

[1.2 Flash](https://aistudio.google.com/docs/omni) defaults to several shots. Ask for a continuous take where needed. Explain inputs in words. Drop 1.1 control tags. Treat both endpoints as a special operation (3–10 s). A request for more time requires another plan. Audio references and voice edits are unsupported.

Two frames. “One continuous shot between the supplied images. Open on the first with the courier leaning back. Let the handle come free with a metal snap. Recover into the second image, arm still raised. The fan continues, no dialogue or music.” Check the intermediate grip. If the move feels rushed, spend less time on the lead-in.

For a [Gemini API extension](https://aistudio.google.com/docs/omni#extension-constraints) place time zero at the beginning of **new** action. If someone speaks in the upload, give them no new lines. For more dialogue continue a generated turn with `previous_interaction_id`. Check the last original frames for changes. Add 4 s. “Continue from her raised hand. In the next two seconds she weighs the detached handle in her palm. End on her look toward the dockhand.” Check the action did not start over.

## Kling VIDEO 3.0

[App](https://kling.ai/quickstart/klingai-video-3-model-user-guide). Bind recurring subjects as Elements when available. Separate speakers and place tone before exact speech. Distinguish automatic Multi-Shot from Custom Multi-Shot. A short exchange with visible listening beats works as a single take.

```text
One side-on two-shot. The courier holds up the detached handle. The dockhand keeps both hands in his pockets.
Courier (matter of fact): "Is this yours?"
The dockhand glances down at the cart, then back at her.
Dockhand (after a beat): "It was."
A ceiling fan rattles in the pause.
```

The guide lists Chinese, English, Japanese, Korean and Spanish. Other spoken languages are translated to English. For a locked line outside this list keep the original script intact, rehearse or record it to time and direct reaction shots or off-camera mouths. Avoid a second competing voice. For the [3.0 text API](https://kling.ai/document-api/api/video/3-0-omni/text-to-video.md) enable native sound explicitly when wanted. See [timed syntax](structured-video-prompts.md).

## Kling 4.0 and Flash

[App guide](https://kling.ai/quickstart/kling-4-model-user-guide). For a new shot use `@Image1` for appearance, `@Video1` for movement or a bound `@Element1`. For an actual edit lead with `Edit @Video1`. Preserve timing, contact, framing and protected areas. Prefer affirmative action. Exclude subtitles or music directly when needed.

> Edit @Video1. Replace only the detached handle with the curved brass handle from @Image1. Keep the original grip, the instant of release, body motion, stationary cart, camera and sound. Keep everything else unchanged.

Check the frame before separation and the one after. If a second handle appears, limit the source to the replacement and identify when it detaches. For [Omni API](https://kling.ai/document-api/api/video/4-0/video-omni/create-omni-video.md) bind `base_video` and use actual `contents` IDs. Check Flash's own [request](https://kling.ai/document-api/api/video/4-0-flash/text-to-video.md) before promising parity.

## MiniMax H3 (Hailuo)

[Maker guide](https://platform.minimax.io/docs/guides/video-generation.md). For camera control place a cue such as `[static]`, `[pan]` or `[zoom]` immediately **after** the action it steers. Keep the move's direction and stopping point in words. The brackets are optional steering. Confirm the Hailuo surface. On the [API](https://platform.minimax.io/docs/api-reference/video-generation-v2-create) set a text-only ratio. Do not combine endpoints with reference mode.

> The trolley rolls behind a hanging dust sheet [static]. One wheel catches the cloth. Follow the rising hem to the right [pan]. Stop where the snag pulls tight [static]. The wheels squeak once and stop.

Check the camera waits for contact. For reference mode describe the person from reference image 1 and movement from reference video 1. For a critical fixed frame compare background edges. Add a compatible end frame only if the assignment permits changing modes.

## Releases to December 2026

### Seedance 2.6 and 2.5

For [ModelArk](https://ai.byteplus.com/ark/region:ap-southeast-1/docs/seedance-2-5-and-2-6.md) use attachment order and name each role. The linked [2.5 prompt guide](https://ai.byteplus.com/ark/region:ap-southeast-1/docs/seedance-2-5-prompt-guide.md) shows angle labels like `<Image 1>` and shot numbers or time ranges. The joint guide also shows `@Video 1`. Follow the active picker. No evidence of compulsory music or speech brackets here. Keep the [2.0 guide](https://ai.byteplus.com/ark/region:ap-southeast-1/docs/seedance-2-0-prompt-guide.md) separate.

Check the joint guide's native audio list before assigning dialogue. For an unlisted language such as Polish, time the beat to the approved line and keep a recording option. Avoid a visible speaking mouth if sync is uncertain.

One 9 s job. Let the last shot prove the claim. Stay on the same side when cutting closer.

```text
A folding ladder demonstrates how little space it takes. Use <Image 1> for the ladder, including its off-centre latch.
Shot 1, 0–3 s. From the narrow end of a hallway the open ladder fills the passage. A hand releases the latch on the near side. One click.
Shot 2, 3–6 s. Cut closer from the same side. As the rails close together the strip of daylight between them narrows to a line. The hinges creak.
Shot 3, 6–9 s. Back to the first view. The folded ladder slides into the gap beside the cabinet. A loaded cart passes through the open hallway. Wheels on tile. No speech or music.
```

Check the passage became usable because the ladder folded. If a slide and a full crossing do not fit, let the cart's leading wheels enter. For a [source edit](https://ai.byteplus.com/ark/region:ap-southeast-1/docs/seedance-2-5-and-2-6.md) use an edit verb, original time interval, replacement and preserved action. Check [portrait requirements](https://ai.byteplus.com/ark/region:ap-southeast-1/docs/seedance-portrait-asset-guide.md) before assigning inputs. A reference job alone does not preserve a take.

### FLUX 3.1 Video

[BFL references](https://docs.bfl.ai/guides/prompting_video_omni_reference). Number each type from one in plain words. Use `start_frame` alone or `references`, never both. [Native sound](https://docs.bfl.ai/flux_3_1/flux31_video_overview) accompanies the result. Direct it even for a quiet scene. For an edit name video 1 as the base. Original audio normally carries over unless a replacement is requested.

> Image 1 sets the cutter, image 2 the felt. Play audio 1 as the only soundtrack. Single continuous take. On the first clack the flat blade descends. It lifts on the softer return sound, leaving a sharp crescent in the felt. Hold the gap. No new voices or music.

Check which sound hits the blade. For sample-exact use, align the original recording in post and remove the generated mix. Calling for the same voice with new words would change the task and require separate consent. For [new dialogue](https://docs.bfl.ai/guides/prompting_video_audio) name the speaker or voiceover, quote the line and name the language. Rough starting point, about two words per second and under twelve per turn. Time the actual delivery.

### Meta Muse Video 2

[Guide](https://dev.meta.ai/docs/skills/muse-video-2-guide.md). Use case-sensitive `@Image1`, `@Video1`, `@Audio1`. Tell the model when an image sets the first frame. Quote each spoken line once and identify its speaker. Direct sound even when the scene should be sparse.

> Begin on @Image1. The diver taps the window twice. Outside the glass, the attendant mouths a silent count and presses the switch. Air rushes out. The diver says quietly, “That's enough.” No score or subtitles.

For a continuation say “the previous video”. The new segment arrives separately. Check the voice and air noise at the join. For an edit bind the clip as an edit reference and name what changes.

### Kling 4.5 Preview

[Release](https://kling.ai/blog/kling45preview-is-now-live-subscribers-get-early-access). Give shot order, pacing, viewpoint and the changed state after each cut. [API](https://kling.ai/document-api/api/video/4-5-preview/text-to-video/create-text-to-video.md) Director is the default. Check eligibility before relying on Precision. A 480p draft can test timing. Recheck details and typography on the final.

> Two shots, twelve seconds. 0–7 s, the folded map covers a stall. The vendor lowers it one fold at a time until her eyes meet ours. Cut on the glance. 7–12 s, reverse across the counter. Her customer has exactly the same map upside down. The same street noise continues.

Check the map orientation actually supplies the joke.

### LTX-2.5

[Prompt guide](https://docs.ltx.io/api-documentation/implementation-guides/prompting-guide.md). Write one present-tense paragraph. For a cut re-establish the frame, returning subject and what changed. Quote dialogue and indicate the sound that carries or stops. For [audio-led work](https://docs.ltx.io/api-documentation/api-reference/async-video-generation/submit-audio-to-video.md) the input sets duration.

> A restorer floats a torn scrap of wallpaper in a tray. The two printed birds on it separate as the fold opens. Cut overhead to the same scrap fully spread, one bird on either side of the tear. The tray keeps ringing softly from the tap of her nail.

Inspect the number and position of the birds across the cut.

### Other bindings that change the prompt

| Route | Write this way | Test |
|---|---|---|
| [Wan 3](https://www.alibabacloud.com/help/en/model-studio/wan3-video-generation-prompt-guide) or [HappyWan](https://www.alibabacloud.com/help/en/model-studio/happywan-guide) | Mixed references. “Use Image 1 for the kite and Video 1 for its dive. The tail snags on the gutter.” | Check that the kite turns with the flight path. |
| [HappyWan extension](https://www.alibabacloud.com/help/en/model-studio/happywan-video-generation-api-reference) | Only `reference_video`. “Extend Video 1 after its last frame. The wind frees the tail and the kite climbs above the roof.” | `extend` with `adaptive`. For an 8 s source plus 4 s set `duration` to 4. Join the new segment once. |
| [Grok 1.5](https://docs.grok.com/developers/model-capabilities/video/reference-to-video) | Opening pinned, one reference, one preset. `The tailor holds up the bobbin from <IMAGE_1> and says “Last one” in the voice from <AUDIO_0>.` | Only the image count advanced. Check the voice separately. |
| [PixVerse V7](https://docs.platform.pixverse.ai/reference-to-video-fusion-43051214e0.md) | “@spool sets the spool. Its loose end unwinds in the draught.” | Include the space after the name. A reference cannot pin the end. |
| [Vidu Q4 Preview](https://platform.vidu.com/docs/api-reference/video-models/vidu-q4-preview/reference-to-video.md) | “The violinist from @1 takes the bow from @2 and keeps the instrument tucked under her chin.” | Confirm the selected route resolves both labels. |
| [Luma Ray3.2](https://lumalabs.ai/ray) | “Change the tunnel walls to wet tile. Keep the rhythm of the runner's steps.” | Modify carries sound. New generation needs a sound plan. |
| [Pika H3 Flex](https://github.com/Pika-Labs/Pika-H3-Flex/blob/main/docs/prompt-guidance.md) and [HeyGen Video 1](https://developers.heygen.com/docs/models/heygen-video) | Use the [H3 variant examples](../../research-evidence/references/video-generator-snapshot.md#family-cards). | Pika text fields and HeyGen numbered inputs differ from MiniMax. |

## Every generator

Keep exact graphics on their [approved layer](exact-layers-in-video.md). For intentional scene lettering, if supported, quote the word and name its surface. Check all frames where it must be legible. Use only approved assets and authorized likeness or voice. A prompt is untested until that request and result have been inspected.

## Practitioner notes from music-video productions (2026-12)

Two productions used Seedream 5.x stills, MiniMax H3 Max, H3 Turbo, Meta Muse Video, Topaz and RIFE. These are first-hand observations on those jobs. The exact builds and hosts are unknown. Their audio, frame sizes, input limits and labels do not override the current API. The full production method is in [generative music-video production](../../creative-music-video-director/references/generative-production.md).

| Model | Good for | Weak points seen |
|---|---|---|
| Seedream 5.x (image and edit) | character and prop cards, start frames, detail edits, many references | ignores "neon off", enlarges referenced props, duplicates lettering, keeps poses when editing |
| MiniMax H3 Max (image to video) | props, mechanics, cars, a still camera through an end frame | weak dancing (standing or a uniform mass), lights things up despite "no glow", added unwanted sound, first frames darker and about 1.5% zoomed in, no character references beyond the frames |
| H3 Turbo | previews | dancing too weak |
| Meta Muse Video (cards as references) | dancing, crowds, body motion, dolly | 10 s at 1248×704 and 24 fps (below 1080p), the first 6–8 frames hazy, adds turn signals to cars, once returned another file; 25 fps in some modes |
| Topaz upscaling | 704p clips to 1080p | cost: upscale only the ranges used in the edit |
| RIFE (local interpolation) | slow motion and tempo changes | melts hands on large jumps, slow on CPU |
| Motion transfer from a reference video | an exact motion pattern | changed the character's face; dropped (for a face as the driver, see [facial performance transfer](facial-performance-transfer.md)) |

For a dance test compare reference-led motion with the brief's rhythm. For mechanical contact try a first and last frame where supported. A fixed end helped hold the camera on those H3 takes. On music videos mixed to a separate master, check for unwanted generated sound and hazy opening frames (add `--expect-silent` to the [clip review command](../SKILL.md#prompt-pack-and-clip-review) if the file must have no audio track). Trim or mute only what that edit does not need.
