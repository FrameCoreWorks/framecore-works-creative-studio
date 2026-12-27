# Video generation, editing and continuation

Snapshot date: 2026-12-27. Owner: `research-evidence`. Linked evidence checked on this date. Limits are for the named operation and surface. Unlisted limits, endpoint combinations, other hosts and account access are unknown. Examples are Studio prompt tests. No footage was generated.

## How to use this snapshot

1. Match the **version, host and task**. Generating from a first frame, taking visual direction from a reference, editing an existing clip and extending one give different control. Check whether the required duration, aspect, audio and inputs work **together**. If they conflict, keep the requested model, explain the trade and offer a feasible cut or finish.
2. Newer model, different host, conflicting guide or unexpected result? Open that request body and current maker guide, even with recent notes. Record the URL, date and relevant difference. Offline, keep the useful direction, mark the unresolved setting outside the prompt and omit borrowed syntax.
3. Read the matching [prompt dialect](../../video-prompt-architect/references/generator-dialects.md). Keep settings separate from pasteable words. For an exact line, graphic, beat or endpoint verify the render against the original. Budget a real recording, tracked artwork or cut to the supplied frame where necessary.

## Family cards

Where a card gives three input counts in order they mean **images / videos / audio**. The numbers are ceilings. Times in prose guide motion. Measure the returned duration and sound before promising an edit point.

### Google Veo

[Gemini API retirements](https://aistudio.google.com/docs/deprecations) include Veo 2 and 3.0 on 30 June and 3.1 previews on 22 Oct 2026. [Google Cloud](https://docs.cloud.google.com/gemini/platform/models/veo/3-1-generate) lists `veo-3.1-generate-001` and `veo-3.1-fast-generate-001`. English. Text, first or first and last, 4/6/8 s, 24 fps, 16:9 or 9:16, 720p/1080p. Standard and Fast [asset route](https://docs.cloud.google.com/gemini/platform/models/video/generate-videos-from-references) takes up to three images of one subject, 8 s on Standard. Lite preview `veo-3.1-lite-generate-001` supports endpoints and extension but excludes asset references. Check 4K on the endpoint, absent from [shared parameters](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoGenerationModelParams). Native audio defaults on.

[Extension](https://docs.cloud.google.com/gemini/platform/models/video/extend-videos) takes a 1–30 s MP4 at 24 fps in either ratio and adds **7 s**, up to 37 s total.

8 s. `The locksmith turns a key until the cylinder catches. She whispers: Wrong house. Her hand freezes. The metal scrape stops. A dog barks behind the door.` Check for drawn words. Follow [Cloud speech guidance](https://docs.cloud.google.com/gemini/platform/models/video/best-practice) over the [earlier quoted example](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1). Use [`negativePrompt`](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide) for a list such as `subtitles, score`.

### Google Gemini Omni

[Interactions](https://aistudio.google.com/docs/omni) [`gemini-omni-1.2-flash`](https://aistudio.google.com/docs/models/gemini-omni-flash), [1.1 reroutes](https://aistudio.google.com/docs/deprecations) since 10 Dec. 131,072 input tokens. `response_format.duration` from `"3s"` to `"15s"`, default `"10s"`. **First and last together cap at 10 s.** 24 fps, 16:9 or 9:16, 360p/720p, upscaled 1080p/4K. Up to six [reference images](https://aistudio.google.com/docs/omni#subject-reference) total, **up to three per character for up to two characters**. Name each input’s role. For three required likenesses, propose separate coverage. Visual reference clips for new generation only (up to three, ≤3 s each, just one above 10 s output). Native sound, no audio references or voice edits.

Interactions edit input up to 15 s. [Extension](https://aistudio.google.com/docs/omni#extension-constraints) uses the last 10 s and adds 3–10 s, **30 s total**. A talking upload cannot add dialogue. Use a prior generated turn with `previous_interaction_id` for that. Uploaded edits and extensions unavailable in EEA, UK and Switzerland.

[Google Cloud extension](https://docs.cloud.google.com/gemini/platform/models/video/extend-videos) uses up to the last 10 s, keeps up to the last 30 s and adds 3–10 s, **40 s total**. 1.2 Flash can add two reference images. For a 24 s take plus 8 s, Interactions has room for six, Cloud for eight. Check the join.

Two images, 8 s. “Use the first image to open and the second to close. One continuous overhead shot. A draught rolls the blank receipt into a tight curl until its printed reverse faces up. Paper crackle only.” Check for a hidden cut and compare both ends. Add extra hold time from the approved stills in the edit.

### Kling VIDEO 3.0

[App](https://kling.ai/quickstart/klingai-video-3-model-user-guide) supports Chinese, English, Japanese, Korean and Spanish speech. Other languages translate to English. For another language with fixed wording, block for a supplied recording and time to that track. [API text](https://kling.ai/document-api/api/video/3-0-omni/text-to-video.md) uses `prompt` plus `settings`, 3–15 s, 16:9/9:16/1:1, 720p/1080p/4k. `multi_shot` true and `audio` off by default. Up to six named shots ≥1 s each, 512 characters per description, 3,072 total (≤2,500 advised). [Turbo](https://kling.ai/document-api/api/video/3-0-turbo/text-to-video.md) has separate controls.

5 s, native sound. `shot 1, 2, Side view. A skater taps the tip of her blade on the ice. One sharp tick; shot 2, 3, Tight on the same tip in the fresh pit. She pivots on it and a circle of frost gathers. A low scrape;` Check the 2+3 split and pivot point.

[Image](https://kling.ai/document-api/api/video/3-0-omni/image-to-video.md) and [Omni](https://kling.ai/document-api/api/video/3-0-omni/video-omni.md) use `contents`, first or first plus last. Omni can edit `base_video`. Use its `@image_1` form for reference images. Up to seven pictures plus multi-image Elements combined without video, fewer with video. [Motion Control](https://kling.ai/quickstart/motion-control-user-guide) takes an appearance image and 3–30 s driver. Match orientation to the driver to keep the move.

### Kling 4.0 and Flash

[App](https://kling.ai/quickstart/kling-4-model-user-guide) 8,000 tokens, up to ten keyframes. Direct cuts with times. Speech adds Portuguese, German, French and Hindi to 3.0's list. [Text API](https://kling.ai/document-api/api/video/4-0/text-to-video.md) 3–30 s, 720p/1080p/4k, six ratios. [Flash](https://kling.ai/document-api/api/video/4-0-flash/text-to-video.md) 3–20 s at 720p. English characters / 26,000 plus other characters / 11,000 ≤1.

[4 Omni API](https://kling.ai/document-api/api/video/4-0/video-omni/create-omni-video.md) uses unique IDs in `contents` and `@id` in the prompt. Up to 15 assets, including up to ten images and five reference videos or video characters combined. At most one `base_video`. Clip budget 3–30 s per clip and combined. Sound native by default, original from base or first feature video.

App edit. “Edit @Video1. Replace the frayed pennant with the cloth pattern from @Image1. Follow each gust. Keep the knot, pole, skyline, camera and timing unchanged.” Check the knot when the cloth wraps around it. A reference alone may produce a new shot.

### Kling 4.5 Preview

[Release](https://kling.ai/blog/kling45preview-is-now-live-subscribers-get-early-access) describes 16K tokens and multilingual sound. [Text](https://kling.ai/document-api/api/video/4-5-preview/text-to-video/create-text-to-video.md) and [image](https://kling.ai/document-api/api/video/4-5-preview/image-to-video/create-image-to-video.md) API budget English characters / 52,000 plus other / 22,000 ≤1. 3–45 s, 480p draft or 1080p final. Director default. Precision requires approved enterprise access. First plus last follows the first aspect. Alternatively up to nine `refer_image` with `@id` roles.

12 s draft. “0–5 s. Above the auction floor, one hand lifts a numbered paddle. Cut at full reach. 5–12 s. Reverse down the same aisle as a second paddle rises behind it. Bids overlap, then the hammer falls and the room stops.” Check the first hand stays up across the cut.

### ByteDance Seedance

[ModelArk 2.6 / 2.5 families](https://ai.byteplus.com/ark/region:ap-southeast-1/docs/create-video-generation-task-api.md), 4–30 s or `-1`. Up to 500 Chinese characters or 1,000 English words recommended. Six ratios including 9:16 and 21:9, or adaptive. 2.6 at 720p/1080p/4K, Flash 480p/720p/1080p. Full 30/10/10 inputs, Flash 10/5/5. Clips 2–30 s each with separate 30 s totals for video and audio. Audio-only references possible. Sound or silent. [Real faces](https://ai.byteplus.com/ark/region:ap-southeast-1/docs/seedance-portrait-asset-guide.md) need the approved asset workflow even with permission.

[First or first and last](https://ai.byteplus.com/ark/region:ap-southeast-1/docs/seedance-2-5-and-2-6.md) require adaptive ratio. For a 4–30 s edit use `reference_video`, explicit intent, `ratio` adaptive and `duration` -1. Set `omni_reference_task_type` to `edit` to validate early. Extension also needs a reference video and adaptive ratio. Name the direction. [Shot guide](https://ai.byteplus.com/ark/region:ap-southeast-1/docs/seedance-2-5-prompt-guide.md) uses ordered roles and shots or times.

[Runway-hosted 2.6](https://help.runwayml.com/hc/en-us/articles/58708917159315-Creating-videos-with-Seedance-2-6) takes 15,000 characters. Keyframes accepts references alongside both ends. Edit takes a 4–30 s source with **no duration, resolution or aspect controls**. Check for drift at the cut. In Extend set the added seconds and say whether the action comes before or after the source. **Only new footage returns.** Join it on the requested side.

The joint guide lists native prompts and sound in Chinese, English, Spanish, Indonesian, Malay, Thai, Arabic, Portuguese, Vietnamese, Japanese and Korean. For an unlisted language, preserve the words and plan a recording if exact delivery matters.

“Edit @Video 1. From 2 to 4 s, replace only the falling leaves with torn squares of newsprint. Match their paths. Keep the cyclist, curb, camera and bell unchanged.” Check duration before reusing the cut. Edits can lose about 0.4 s.

[2.0](https://ai.byteplus.com/ark/region:ap-southeast-1/docs/seedance-2-0-prompt-guide.md) is a different route. 4–15 s, 9/3/3 inputs and 15 s per time-based type. Include a visual with audio.

### Black Forest Labs FLUX 3.1 Video

[API](https://docs.bfl.ai/flux_3_1/flux31_video_overview) text, `start_frame` alone **or** 1–8 [references](https://docs.bfl.ai/flux_3_1/flux31_video_references) including video edits. Mixing frame and references fails. First 20 s of a clip used. Fast or quality. Whole 5–20 s or auto. Eight ratios from 21:9 to 9:21, hd to uhd at 24 fps. Verify actual pixels (16:9 hd is 1280×704). [Sound](https://docs.bfl.ai/guides/prompting_video_audio) always generated. No `generate_audio`.

[Reference edit](https://docs.bfl.ai/guides/prompting_video_omni_reference). “In video 1 replace the paper fan with the bamboo fan from image 1. Keep the wrist motion, blink, framing, light and timing. Each snap of the fan cuts through a low ceiling hum. No speech or music.” Check the beat at full spread. Replace the mix in post if a supplied track must be exact.

### MiniMax H3

[V2 API](https://platform.minimax.io/docs/api-reference/video-generation-v2-create.md) integer seconds. H3 4–15 s at 768P/2K (480P partner route), Max and Max Turbo 5–15 s at 480P/768P/1080P. Check the other variants separately. 7,000 characters except 50,000 for `MiniMax-H3-Max`. Text needs a ratio. First, last or both adapt to the image. Keep frames separate from reference mode (12 files total, 9/3/3, clips 2–15 s and ≤15 s per type). `generate_audio` defaults on.

[Camera direction](https://platform.minimax.io/docs/guides/video-generation.md) for 6 s at 16:9. `The platform is empty [static]. A single glove skids out from under the train. Follow it to the right [pan]. It catches on the drain. Air brakes sigh.` Check the pan begins with the skid. Avoid assuming Hailuo exposes every API field.

### Runway

[Gen-4.5 web](https://help.runwayml.com/hc/en-us/articles/46974685288467-Creating-with-Gen-4-5) 2–10 s at 720p, 24 or 25 fps. [API](https://docs.dev.runwayml.com/api.md) `gen4.5` `promptText` up to 1,000 UTF-16 units. Text ratios 1280:720 or 720:1280. Image input adds four ratios and takes one first frame. No end position or audio switch listed there. [Text](https://help.runwayml.com/hc/en-us/articles/42460036199443-Text-to-Video-Prompting-Guide) sets the scene and movement. [Image](https://help.runwayml.com/hc/en-us/articles/48324313115155-Image-to-Video-Prompting-Guide) supplies appearance. [Phrase the motion positively](https://help.runwayml.com/hc/en-us/articles/46182941379347-Introduction-to-Prompting).

From a still of a laden rack, 5 s. “A coat slides off its peg. The sudden loss of weight makes the rack spring left, sway twice, then settle upright. Locked view throughout.” Check the rack moves after the slip. Plan effects separately.

[Runway Dev retirement](https://docs.dev.runwayml.com/changelog/) of `gen3a_turbo` and `gen4_aleph` on 30 July 2026. For an edit `aleph2` takes 2–30 s and up to five optional keyframes. [Act-Two](https://help.runwayml.com/hc/en-us/articles/42311337895827-Performance-Capture-with-Act-Two) takes a 3–30 s driving performance, target image or video. Use an image for gestures. [Kling motion on Runway](https://help.runwayml.com/hc/en-us/articles/50280558448147-Creating-with-Kling-3-0-Motion-Control) has different duration limits by orientation.

### Alibaba Wan

[Model Studio](https://www.alibabacloud.com/help/en/model-studio/wan3-video-generation-guide) `wan3.0-video` and `wan3.0-video-prime` preview. [API](https://www.alibabacloud.com/help/en/model-studio/wan3-video-generation-api-reference) English or Chinese to 20,000 characters. 2–30 s or -1. **Video in plus out ≤30 s.** 30 fps, 480P/720P/1080P, six ratios or adaptive. First or both ends, separately from references (10/5/5, 15 s total per time-based type). Audio and prompt expansion default on. Name the task for an edit or extension with `reference_video`. [Shot guide](https://www.alibabacloud.com/help/en/model-studio/wan3-video-generation-prompt-guide) uses type and number, continuous ranges, optional exclusions in prose.

“Use Image 1 for the cart and Video 1 for the gait. 0–4 s, the porter limps toward the hill. 4–7 s, cut beside the wheel as his steps shorten. Each squeak follows the bent spoke.” Check stride and direction together. [Wan-Animate-2](https://github.com/Wan-Video/Wan-Animate-2) is a separate motion transfer project.

### HappyWan

[Guide](https://www.alibabacloud.com/help/en/model-studio/happywan-guide) and [API](https://www.alibabacloud.com/help/en/model-studio/happywan-video-generation-api-reference). English or Chinese up to 25,000 characters. 2–45 s or -1. 480P/720P/1080P. Prime adds 4K, required for HDR. Audio defaults on. Choose `reference_task_type` first.

- `auto` for text, first, last or both ends. For mixed inputs choose `reference`. Number each type separately. Up to 50 images, 10 videos (45 s total) and 10 audio clips (45 s total). Six ratios or adaptive. At 4K, `UHD` (3840×2160) and `DCI` (4096×2160) override a supplied still’s aspect. For a vertical 2160×3840 frame choose `9:16`.
- `edit` needs `ratio` = `adaptive` and `duration` = -1. Check actual frames.
- `extend` takes only `reference_video` with `ratio` = `adaptive`. Say before the first or after the last frame. For one end `duration` counts only the new segment returned. For both ends it counts the whole returned clip including the source.

Last frame only, 6 s. “End on the supplied stack of towels. Wind drops. The top towel falls out of the air, lands folded over the corner and goes still. Only a soft slap on contact.” Check that the last fold matches, then inspect how it got there.

### Meta Muse Video

[API](https://dev.meta.ai/docs/muse-video) `muse-video-2.0` 4–30 s whole, default 10. 720p, 24 fps, six ratios including 1:1 and 21:9. [Guide](https://dev.meta.ai/docs/skills/muse-video-2-guide.md) 20/5/5, case-sensitive `@Image1` `@Video1` `@Audio1` in order by type. Clips at supported sizes and 24 fps, no rotation tags, ≥4 s each and ≤30 s total. Edit with `reference_videos`. Continue with `previous_video`, same shape. Only new footage returns. Sound always provided.

“Continue the previous video. The diver finishes the turn she started and surfaces by the red float. As the lens clears the water, muffled knocking becomes a bright double tap. No music or speech.” Check the first new frame beside the last original one.

### PixVerse

[V7 map](https://docs.platform.pixverse.ai/model-capability-map-2394982m0) gives 1–60 s. Use **3–60 s** per [text](https://docs.platform.pixverse.ai/text-to-video-13016634e0.md) and [image](https://docs.platform.pixverse.ai/image-to-video-13016633e0) request bodies. 480p/720p/1080p/`2k`. Text has eight fixed ratios. A first image supplies shape. Direct shots in prose. Set `generate_audio_switch` explicitly. 2,048 bytes applies to input URLs, prompt maximum unconfirmed. V6 Max is a separate text/image route.

[Fusion](https://docs.platform.pixverse.ai/reference-to-video-fusion-43051214e0.md) supports 30/5/5, time-based clips 3–30 s with separate 30 s totals. Use `@ref_name` followed by a space. Audio-only conflicts with the map. No V7 [first plus last](https://docs.platform.pixverse.ai/first-and-last-frame-video-43051213e0.md) or extension documented. If both frames are essential, offer V6 with approval or finish on the supplied artwork in the edit.

Fusion, 8 s. “Use @press for the machine and @leaf for the paper stock. One side view. The platen descends, pauses under load, rises to expose a single embossed vein.” Check one cycle only and look for a mark embossed into the machine itself.

### Vidu

[Q4 Preview map](https://platform.vidu.com/docs/overview/model-map.md) `viduq4-preview` at 24 fps says 1–16 s. [Text](https://platform.vidu.com/docs/api-reference/video-models/vidu-q4-preview/text-to-video), [start](https://platform.vidu.com/docs/api-reference/video-models/vidu-q4-preview/image-to-video.md) and [reference](https://platform.vidu.com/docs/api-reference/video-models/vidu-q4-preview/reference-to-video.md) routes say 3–16 s, default 5. Up to 20,000 characters. 540p to 4K, audio switch, automatic shot changes. References 1–15 pictures, up to three MP3 clips (3–12 s). Numbered `@1` examples. Confirm subject syntax and request bodies for [paired frames](https://platform.vidu.com/docs/api-reference/video-models/vidu-q4-preview/start-end-to-video) and [edit](https://platform.vidu.com/docs/api-reference/video-models/vidu-q4-preview/video-reference-edit) where parameter descriptions overlap.

First frame, 5 s. **Set `is_rec` to false** on the start route to use your prompt. The default uses a system suggestion. “One held close view. The needle sticks in the groove and springs back twice. The same clipped syllable repeats with each jump.” Count the jumps and listen for the restart. Cut the sound by hand for a precise loop.

### Grok Imagine

[Generation](https://docs.grok.com/developers/model-capabilities/video/generation) `grok-imagine-video-1.5`, 1–15 s, 8 default. Text or a first image up to native 1080p. Lite upscales. [Reference route](https://docs.grok.com/developers/model-capabilities/video/reference-to-video) up to 720p, 14 images, three preset voices, `last_frame` and up to four inner keyframes at ⅓ s steps. First reference is `<IMAGE_0>` unless `image` pins the opening and takes that index. In `reference_audios` send a preset `voice_id`. The first voice stays `<AUDIO_0>`. Own audio files require trusted-partner access.

For an MP4 switch to `grok-imagine-video`. Send `prompt` and `video` (e.g. `{"url":"…"}`). Omit `aspect_ratio` and `resolution`. Both follow the source, capped at 720p. [Edit](https://docs.grok.com/developers/model-capabilities/video/editing) `/v1/videos/edits` keeps source length up to 8.7 s. Omit `duration`. [Extend](https://docs.grok.com/developers/model-capabilities/video/extension) `/v1/videos/extensions` takes 2–15 s. Set `duration` to the 2–10 added seconds (default 6). **The result includes the input.** Use the joined clip once.

Pinned opening plus one reference. `Keep the empty shelf from <IMAGE_0>. The cook slides the enamel pan from <IMAGE_1> into the only dry gap. A single scrape ends at the back wall.` Check the pan came from the second input.

### Lightricks LTX

[2.5 Fast and Pro](https://docs.ltx.io/models/ltx-2-5.md) [text](https://docs.ltx.io/api-documentation/api-reference/async-video-generation/submit-text-to-video.md) or [image](https://docs.ltx.io/api-documentation/api-reference/async-video-generation/submit-image-to-video.md). 720p–4K, 16:9/9:16/1:1/3:2/2:3, 24/25/48/50 fps. 6/8/10 s, also even 12–20 on Fast 720/1080 at 24/25. `duration` required, null for auto except with `last_frame_uri`. Sound defaults on. [Audio input](https://docs.ltx.io/api-documentation/api-reference/async-video-generation/submit-audio-to-video.md) sets duration 2–10 s, up to 20 on Fast 720/1080, optional first and last. [V1 retired](https://docs.ltx.io/migrate-v1-to-v2.md) 26 Oct 2026. V2 [retake](https://docs.ltx.io/api-documentation/api-reference/async-video-generation/submit-retake.md) and [extend](https://docs.ltx.io/api-documentation/api-reference/async-video-generation/submit-extend.md) list 2.3 Pro.

[Two shots](https://docs.ltx.io/api-documentation/implementation-guides/prompting-guide.md), 8 s. “A potter dips a fired cup in a pail of white glaze. The wheel hums behind her. Cut beneath the same cup as she lifts it by the foot. The hum carries through a single white drip from the rim.” Check that the new coating survives the cut.

### Luma Ray

[Ray3.2](https://lumalabs.ai/ray) text or image for 5 or 10 s, 360p/540p/720p/1080p, six ratios. Up to 16 keyframes with image. Generation is silent. Modify and Reframe retain sound. Modify up to 20/15/7 s at 24/30/60 fps. Conflicting Reframe durations (12 or 16 s), verify before committing.

Modify, 5 s. “Turn the silk sail to coarse burlap. Keep the sailor's hands and rope path fixed to the original motion. Carry the deep fold through the turn.” Inspect where rope crosses fabric.

### Midjourney Video

[Starting image required](https://docs.midjourney.com/hc/en-us/articles/37460773864589-Video), optional end or loop. Five seconds plus up to four extensions of four seconds. 480p/720p. Shape follows input. [Video flags](https://docs.midjourney.com/hc/en-us/articles/32859204029709-Parameter-List) differ from image flags. Sound unconfirmed.

Animate a still of a shop mannequin behind a window. `The reflection of a passing bus crosses her face, then clears. The mannequin stands perfectly still --motion low --raw`. Check the face stays fixed.

### Adobe Firefly

[Video lesson](https://www.adobe.com/learn/firefly/web/create-ai-video-with-text-prompts) and [editor](https://helpx.adobe.com/id_id/firefly/web/firefly-video-editor/generate-videos/generate-video-using-firefly-models.html) cover text or first frame with optional last, 540p drafts, camera motion samples and shot controls. Timeline defaults to 24 fps and 5 s. Confirm audio and active model in the picker. [Model 2 disclosure](https://www.adobe.com/trust/resources/adobe-firefly-video-model-2-model-details.html) alone establishes no request limits.

5 s, camera set overhead. “On a tailor's cutting mat a pattern piece peels up along the chalk line. Only the pinned corner stays down.” Compare that corner in the first and last frames.

### Sand.ai MAGI-2

[Full release](https://sand.ai/blog/magi-2) and [guide](https://sand.ai/resource/magi-2-prompt-guide/). 4–30 s, 1080p, 25 fps, six ratios, 20,000 characters. Inputs 10/5/5, clips 2–30 s, 30 s per type. Select the matching upload with `@` in Playground. Sound and enhancement default on. Confirm access. [Preview weights](https://huggingface.co/sand-ai/MAGI-2-preview) are separate.

“Use @Image1 as the instrument. A single rehearsal, seen from the pit. 0–3 s, the horn player empties the water key. 3–6 s, she lifts the horn and plays one note. The stage manager's steps halt.” Check the horn's valve layout and where the note starts.

### Pika 2.5

[Web](https://pika.art/apps/pika-2-5) renders silent clips, 5 s from text or 5/10 s from one still. [Pikaframes](https://pika.art/apps/pikaframes) takes 2–5 ordered stills and one optional prompt for the whole sequence. Each gap lasts 1–5 s. Two images also allow a 10 s transition. 720p or 1080p, five stills force 720p. Check [H3 Flex](#h3-variants) separately.

Four states of a flooded football pitch, 2 s per gap. “The water rises steadily. Keep both posts fixed as the crossbar meets its reflection and goes under.” Check three transitions over 6 s and add sound in the edit.

### H3 variants

Use the actual guide for the host. [fal H3 Max](https://blog.fal.ai/introducing-h3-max-by-fal/) and [HyperFlow](https://www.videorebirth.com/blog/hyperflow_accelerates_minimax_h3_nvidia_gpus) have their own documentation. Do not infer MiniMax syntax or access.

- [HeyGen Video 1](https://developers.heygen.com/docs/models/heygen-video), [API](https://developers.heygen.com/docs/reference/create-heygen-video). 32,000 characters, first or 9/3/3 including a visual. With quality or turbo enhancement 5–30 s, otherwise check the 15 s cap. Sound generated. `Use the uniform from <Picture 1> and the shrug from <Video 1>. The porter shrugs once and the heavy keys jangle against his belt.` Check both shoulders and the late sound.
- [P-Video-2-Pro](https://docs.pruna.ai/en/stable/docs_pruna_endpoints/performance_models/p-video-2-pro.html) first and/or last, 5–15 s at 24 fps, 480p/768p, higher sizes upscaled. [Reference variant](https://docs.pruna.ai/en/stable/docs_pruna_endpoints/performance_models/p-video-2-pro-reference.html) 9/3/3 with a visual. “The sheet slips off the statue from top to bottom and collects at its feet.” Check the final pile against the intended end.
- [Pika H3 Flex](https://huggingface.co/Pika-Labs/Pika-H3-Flex) 1–8,000 characters, 5–15 s at 24 fps rounded to a frame grid (5 s yields 124 frames). 480p/768p. Endpoints and references have different [field sets](https://github.com/Pika-Labs/Pika-H3-Flex/blob/main/docs/prompt-guidance.md). Use the three fields below for text. Check contact and sound at the same frame.

```text
integrated_multimodal_description: [Shot 1] A wooden lift gate drops into its iron catch with a clack. The camera stays on the latch as it shivers to rest.
overall_soundscape: One metal clack over the low rush of the mill stream.
non_diegetic_music: N/A
```

## Retirements and other leads

[OpenAI Sora 2 and Pro API](https://developers.openai.com/api/docs/deprecations) shut down on 24 Sep 2026. Keep headed blocks for archives. Transfer the approved action, timing and camera only after choosing a supported target. Other leads below need a host check before use.

| Surface | Bounded test |
|---|---|
| [HappyHorse 1.1 / 1.0](https://www.alibabacloud.com/help/en/model-studio/happyhorse-text-to-video-api-reference/), Alibaba text, 3–15 s, 480P–1080P, 2,500 Chinese or 5,000 other characters | “A milk crate slips one step down the stairs, catches and rocks to a stop.” Check one step. |
| [HunyuanVideo 1.5](https://huggingface.co/tencent/HunyuanVideo-1.5), text and image variants at 480p/720p, [Tencent Community license](https://huggingface.co/tencent/HunyuanVideo-1.5/blob/main/LICENSE) | “A stiff brush drags a single streak of tar across dry roofing felt.” Inspect the trailing edge. |
| [Boreal](https://marketing-cdn.creatify.ai/Aurora%20Website/Boreal/Playbook/boreal-framer-embed%20%281%29.html), up to 15 s in playbook. Check [Boreal-H3](https://labs.creatify.ai/models/boreal-h3) separately | “The barber lowers the mirror, meets our eye and says ‘Again?’” Check one speaker. |
| [Cherry 2 Pro](https://www.mage.space/blog/cherry-2-pro-video) on Mage, sound, up to 720p/30 s | “A soprano inhales. The stage curtain sticks halfway up and she lets the breath go.” Listen across the pause. |
| [Utopai X](https://www.utopaistudios.com/en/pai/utopai-x) sound in PAI | “A drummer cuts off the roll. The loose snare wires buzz on.” Check the tail. |

[OmniHuman](https://docs.byteplus.com/zh-CN/docs/byteplus-vision/omnihuman-2-0-video-generation), [Agnes](https://agnes-ai.com/) and [Kandinsky](https://www.sberbank.ru/ru/sberpress/tekhnologii/article?blockID=69b149cd-6db4-45aa-ade1-b6920d771b11&lang=ru&newsID=04e81e59-e42a-4bce-b4bd-7400fc372b26&regionID=77&type=NEWS) only surfaced in headings or search excerpts. [Marey](https://www.moonvalley.com/marey) and [Synthesia Express-3](https://www.synthesia.io/assistant-express-3) product leads, [HiDream O1 Video](https://arxiv.org/abs/2612.22396) paper, exact controls unconfirmed. [FLUX 3 Action](https://docs.us.bfl.ai/flux_3/flux3_action_overview) concerns control prediction.

## What to verify in the clip

[Artificial Analysis](https://artificialanalysis.ai/methodology/video) separates modalities and audio. [MSVBench](https://arxiv.org/abs/2602.23969) examines identity and state across shots. [AV-Phys](https://arxiv.org/abs/2605.07061) studies sound with physical events. One small [commercial comparison](https://picsart.com/blog/seedance-2-6-vs-kling-4-5/) reports a board disappearing after a jump. The systems and settings differ. Check what changed immediately across the cut, whether the object still exists after the main action and which sounds die or carry.
