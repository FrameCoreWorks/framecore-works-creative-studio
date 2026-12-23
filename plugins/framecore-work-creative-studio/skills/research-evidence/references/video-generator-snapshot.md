# Video-generator families: audited snapshot

Snapshot date: 2026-12-23. Owner: `research-evidence`. On that day the coverage table and the cards for Google, Kling, Seedance, Wan and HappyWan, MiniMax, Muse Video, FLUX, Vidu, PixVerse, LTX, Runway, Luma and Grok Imagine were reread on the makers' pages or on Runway's API pages, which list the models of many makers with their limits. Midjourney video, Sora, Adobe Firefly and the names in the watchlist were not reread and keep their older dates. Purpose: a dated starting map for identifying a named video generator, the operations it documents and where to recheck it before a model-specific prompt. It is not a ranking, a price list, a complete census or evidence that a model is exposed in the user's account or in this Studio's host. Music, song and voice generators are mapped separately in [music provider routing and rights](../../audio-production-director/references/music-provider-routing-and-rights.md).

## How to use this snapshot

How to phrase a prompt for each model (structure, sound, references, settings) is in the [generator dialects card](../../video-prompt-architect/references/generator-dialects.md), read 2026-12-23.

When a user names a video generator, identify the exact product, version and surface they mean (the maker's app, its API, or a multi-model surface such as Runway, Adobe Firefly or an aggregator). Treat the named consumer product as the target when the surface is not named; ask one narrow question only when two plausible versions would change the prompt. A model hosted on another surface can expose fewer controls than its maker documents.

Before delivering a current model-specific prompt, recheck that model's official page. This file supplies identities, operation distinctions and leads, not permission to skip fresh research. Never say a prompt was tested unless that exact prompt was generated and its output inspected.

Operation labels:

- **T2V**: text to video. **I2V**: an image as the first frame.
- **First-last**: a start and an end frame, with the motion between them generated.
- **Reference-led**: images, clips or voice samples guide identity, style or sound without being the first frame.
- **V2V edit**: an existing video is changed (restyle, replace, relight, reframe).
- **Extension**: a generated clip is continued.
- **Native audio**: speech, effects or music generated with the picture.

`documented`: the maker's page states it (read on the card's date). `via Runway`: Runway's API pages state it for the model as hosted there; the maker's own surface can differ. `docs via search`: the maker's page states it according to a search summary, but the page did not load here. `secondary`: only news, aggregator or third-party pages say so. `unknown` is not a yes. Sora appears only as a retired target.

## Coverage snapshot

| Family | Variants and IDs recorded 2026-12-23 | T2V | I2V | First-last | Reference-led | V2V edit | Extension | Native audio |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Google Veo | `veo-3.1-generate-001`, `veo-3.1-fast-generate-001` (GA on Google Cloud), `veo-3.1` on Runway and other surfaces. The Gemini API previews were shut down on 2026-10-22; Veo 2 and 3 IDs are deprecated there | documented | documented | documented | documented, asset images | unknown | documented | documented |
| Google Gemini Omni | `gemini-omni-1.2-flash` (current; 1.1 requests route to it since 2026-12-10) | documented | documented | documented, 3 to 10 s | documented: up to 6 images, up to 3 clips of 3 s; no audio references | documented, by conversation (not for uploads in the EEA, Switzerland and the UK) | documented, to 30 s in total | documented |
| Kling (Kuaishou) | Kling 4.5 Preview (14 December 2026, 3 to 45 s); Kling 4.0 (October 2026, 3 to 30 s) and 4.0 Flash (3 to 20 s); Video 3.0 and 3.0 Omni (`kling-v3`, `kling-v3-omni`) still documented | documented | documented | documented; 4.0 up to 10 keyframes | documented (4.0: 15 assets) | documented (4.0) | 4.0: announced as coming soon, to 2 minutes | documented |
| ByteDance Seedance | Seedance 2.6 and 2.6 Flash (16 December 2026), 2.5 and 2.5 Flash, 2.0 with Fast and Mini | documented | documented | documented | documented | documented | documented | documented |
| Alibaba Wan and HappyWan | `wan3.0-video`, `wan3.0-video-prime`; HappyWan and HappyWan Prime (December 2026, 2 to 45 s) | documented | documented | documented | documented | via Runway | via Runway (HappyWan) | documented |
| MiniMax | `MiniMax-H3`, `MiniMax-H3-Max` | documented | documented | documented | documented: images, videos, audio | documented (H3) | unknown | documented; `generate_audio` can switch it off |
| Meta Muse Video | `muse-video-2.0` (16 December 2026, 4 to 30 s, 720p only) | documented | documented | unknown | documented: up to 20 images, 5 videos, 5 audio | documented | documented (`previous_video`) | documented, always on |
| Runway | `gen4.5`, `aleph2` (Aleph 2.0), `gen4_turbo`, `act_two` | documented | documented | unknown | documented (Aleph 2.0: up to 5 keyframe images) | documented (Aleph 2.0, input 2 to 30 s) | unknown | unknown |
| Luma | Ray3.2 | documented | documented | documented, up to 16 keyframes | unknown | documented (Modify Video, Reframe) | unknown | documented: none for T2V and I2V |
| xAI Grok Imagine | `grok-imagine-video-1.5`, `grok-imagine-video-1.5-lite`; `grok-imagine-video` for edits | documented | documented | documented (first, key, last frames) | documented: up to 14 images, 3 voice samples | documented, clips to 8.7 s | documented | documented; `generate_audio=False` for silence |
| Midjourney | Video V1 (18 June 2025) | through an image | documented | unknown | unknown | unknown | documented | unknown |
| Lightricks LTX | LTX-2.5 Fast (to 20 s) and Pro (6 to 10 s); open weights | documented | documented | documented | documented: audio to video | documented (Shot Edit and other tools) | unknown | documented |
| Black Forest Labs FLUX | FLUX 3.1 Video (9 December 2026); FLUX 3 Video (August 2026) | documented | documented | unknown | documented: 1 to 8 images, clips, audio | documented, first 20 s of the clip | documented (continue) | documented |
| ShengShu Vidu | Vidu Q4 Preview `viduq4-preview` (October 2026), 1 to 16 s, 540p to 4K | documented | documented | documented | documented | documented | unknown | secondary |
| PixVerse | V7 (15 December 2026), 3 to 60 s, 480p to 2K | documented | documented | no (maker's table; older V6 has it) | documented: up to 30 images, 5 videos, 5 audio | documented | no | documented, can be switched off |
| OpenAI Sora | Retired: the Sora 2 models and the Videos API were removed from the API on 24 September 2026 with no replacement | retired | retired | retired | retired | retired | retired | retired |

## Family cards

### Google Veo

Veo 3.1 is generally available on Google Cloud as `veo-3.1-generate-001` and `veo-3.1-fast-generate-001` (released 17 November 2025, retirement 4 May 2027 or later): T2V, I2V, first and last frame, asset reference images, extension and sound; 4, 6 or 8 s at 24 fps, 16:9 or 9:16, 720p, 1080p and, for the standard model, 4K; the page lists English as the prompt language ([Google Cloud model page](https://docs.cloud.google.com/gemini/platform/models/veo/3-1-generate), read 2026-12-23). The Gemini API previews (`veo-3.1-*-generate-preview`) were shut down on 2026-10-22, and the Veo 2 and 3 IDs are deprecated there: in the Gemini API the current video model is Gemini Omni. Veo 3.1 also stays on Runway and other multi-model surfaces. No Veo 4 release was found on 2026-12-23. Genie 4 (`genie-4`) is a different product: interactive worlds in real time, not clips.

### Google Gemini Omni

`gemini-omni-1.2-flash`, generally available since November 2026: any combination of text, images and video in, video with sound out, edited by conversation, with a SynthID watermark. Clips of 3 to 15 s (10 s by default); 16:9 or 9:16. Up to 6 reference images; up to three reference clips of up to 3 s for outputs of 3 to 10 s, one clip for 11 to 15 s. First and last frame together: 3 to 10 s. Extension adds 3 to 10 s per turn, to 30 s in total; an uploaded clip to extend is at most 15 s. No audio references and no voice editing. In the EEA, Switzerland and the UK uploaded videos cannot be edited or extended, and images of minors are refused. **The control tags of 1.1 (`<FIRST_FRAME>`, `<IMAGE_REF_0>` and so on) are no longer supported**: describe each input's job in plain words. Requests to 1.1 route to 1.2 since 2026-12-10. Source: [Gemini API Omni guide](https://ai.google.dev/gemini-api/docs/omni), read 2026-12-23.

### Kling

**Kling 4.0** (October 2026; [official guide](https://kling.ai/quickstart/kling-4-model-user-guide) of 4 November, read 2026-12-23): 3 to 30 s (10 s by default), 720p, 1080p or 4K, 10-bit HDR, 21:9, 16:9, 1:1 and 9:16, stereo sound. First and last frames, up to 10 keyframes. Up to 15 reference assets in one task: 10 images, 5 videos (30 s in total), 7 elements of which 3 video elements, 3 voice profiles. Edits a source video. Several shots are on by default. Prompt up to 8,000 tokens. Speech: Chinese, English, Japanese, Korean, Spanish, Portuguese, German, French and Hindi; **Polish is not listed**. Extension to 2 minutes was marked "coming soon". **4.0 Flash** (5 November): 720p, 3 to 20 s, cheaper.

**Kling 4.5 Preview** ([Kling blog](https://kling.ai/blog/kling45preview-is-now-live-subscribers-get-early-access), 14 December 2026, read 2026-12-23): up to 45 s, 480p drafts before a 1080p final, prompts up to 16,000 tokens, Precision Mode through the API for a fixed script or storyboard. It adds 18 languages, naming French, Arabic, Italian and Thai; the full list is a picture that was not read, so check Polish there and test one line first. On Runway (`kling_4_5`): 3 to 45 s or automatic length, a first and/or last frame, no video input, sound always on. Preview specifications may change.

**Video 3.0 and 3.0 Omni** (5 February 2026, `kling-v3`, `kling-v3-omni`): 3 to 15 s, native speech in five languages, multi-shot storyboard; their [guide](https://kling.ai/quickstart/klingai-video-3-model-user-guide) is still online.

### ByteDance Seedance

**Seedance 2.6 and 2.6 Flash**: see the December update below. **Seedance 2.5** (Dreamina and BytePlus from August 2026): up to 30 s in one generation, up to 50 references, local edits; on Runway with 480p drafts that can be finished at 1080p within 7 days, and 4K. A 2.5 Flash followed on 16 November 2026. **Seedance 2.0** (12 February 2026; Fast and Mini variants): up to 9 images, 3 clips and 3 audio files, up to 15 s of multi-shot output, extension and editing ([Seed blog](https://seed.bytedance.com/en/blog/official-launch-of-seedance-2-0)). The [BytePlus guide](https://ai.byteplus.com/ark/region:ap-southeast-1/docs/seedance-2-5-and-2-6) for 2.5 and 2.6 covers T2V, first and first-last frame, references, editing and extension; it names 11 spoken languages for the series (Chinese, English, Spanish, Indonesian, Malay, Thai, Arabic, Portuguese, Vietnamese, Japanese, Korean): **no Polish**. BytePlus restricts media with real faces and is not available in the United States. Read 2026-12-23 ([Runway API changelog](https://docs.dev.runwayml.com/changelog)).

### Alibaba Wan

`wan3.0-video` combines T2V, I2V from a first frame or first and last frames, and reference-based generation, 2 to 30 s at 480p, 720p or 1080p, with sound; `wan3.0-video-prime` is the faster variant ([Model Studio model page](https://www.alibabacloud.com/help/en/model-studio/wan3-0-video)). **HappyWan** (one word; 7 December 2026) is on Alibaba's own Model Studio list of new models, so the earlier "secondary only" note is closed: 2 to 45 s, 480p to 1080p, sound, first and last frames, up to 50 images, 10 videos and 10 audio files as references, editing and extension; **HappyWan Prime** (18 December) adds native 4K in SDR or HDR. Limits as listed by [Runway API models](https://docs.dev.runwayml.com/guides/models/). Read 2026-12-23.

### MiniMax

`MiniMax-H3`: T2V, I2V with first and/or last frame, references (up to 9 images, 3 videos and 3 audio files, 12 in total) and editing; 4 to 15 s, 768p or 2K, 24 fps; prompts up to 7,000 characters; `generate_audio` can switch the sound off. `MiniMax-H3-Max`: faster, 5 to 15 s; prompts up to 50,000 characters ([API guide](https://platform.minimax.io/docs/guides/video-generation), read 2026-12-23). Weights of H3 are on Hugging Face (`MiniMaxAI/MiniMax-H3`) under the MiniMax H3 Community License ([MiniMax News](https://www.minimax.io/news/minimax-h3-open-source)). The consumer app is Hailuo AI.

The resolution of H3 Max depends on the provider (480p and 768p in the maker's guide, 1080p at some resellers on 2026-12-15): check the one in use. Practitioner notes from two music-video productions are in the [generator dialects card](../../video-prompt-architect/references/generator-dialects.md#practitioner-notes-from-music-video-productions-2026-12).

### Meta Muse Video

**Muse Video 2** (`muse-video-2.0`, 16 December 2026) is documented by Meta: one clip per request, 4 to 30 s (10 s by default), **720p only**, 24 fps, always with sound; up to 20 reference images, 5 videos and 5 audio files; `previous_video` continues an earlier clip. Input video must have the exact output size, 24 fps, at least 4 s each and 30 s in total. A voice can change between clips, so check joined clips by ear and replace music that runs across the join. Well-known celebrities and iconic characters are blocked ([Meta video docs](https://dev.meta.ai/docs/muse-video), read 2026-12-23). For a 1080p delivery plan an upscale or another model. The first Muse Video stayed in preview; the owner saw 10 s clips at 1248×704. Do not confuse the generator with other products or agents called Muse.

### Update 2026-12-17: new releases

Rules that held across these releases: one clear camera move per shot with short concrete action verbs and each person described separately; a timed script block for two or more speakers, an inline quote for one short line; exclusions written as sentences (of the models here only Veo 3 and 3.1 have a negative-prompt field); a cheap draft before the paid final; no promise of pixel-identical repeats from a seed. Muse Video 2, Kling 4.0 and 4.5, FLUX 3.1 Video, Vidu Q4, Seedance 2.5, HappyWan, Omni 1.2, PixVerse V7, LTX-2.5 and Grok Imagine 1.5 Lite have moved to their cards above. No source tested Polish dialogue, lip sync or on-screen Polish text: draft a short clip and check before a paid final. How to phrase each model is in the [generator dialects card](../../video-prompt-architect/references/generator-dialects.md#releases-to-december-2026).

- **Seedance 2.6 and 2.6 Flash (added 2026-12-23).** Released 2026-12-16; BytePlus `dreamina-seedance-2-6-261215` and `dreamina-seedance-2-6-flash-261215`, on Runway from 2026-12-18. 4 to 30 s with sound. 2.6: 720p, 1080p and 4K, up to 50 references (30 images, 10 videos, 10 audio). Flash: 720p and 1080p on BytePlus pricing and Runway (480p is listed only on Volcano), 20 references. ByteDance states gains in fast action, camera control, face consistency and following order and timing; no independent test was read ([BytePlus](https://ai.byteplus.com/ark/region:ap-southeast-1/docs/seedance-2-5-and-2-6), [Runway help](https://help.runwayml.com/hc/en-us/articles/58708917159315-Creating-videos-with-Seedance-2-6), [Runway API changelog](https://docs.dev.runwayml.com/changelog)).
- **MAGI-2 (Sand.ai).** MAGI-2 Preview (August 2026) has Apache-2.0 open weights and 10 s clips ([model card](https://huggingface.co/sand-ai/MAGI-2-preview)); the full MAGI-2 (2026-11-24, up to 30 s at 1080p with audio) has no public weights and an invite-only API (secondary).
- **OmniHuman 2.0 (BytePlus).** One image plus one audio track (and an optional prompt) to a talking or singing person; resellers list 720p and up to 5 minutes. One reseller found only 1.5 in BytePlus's documentation: confirm 2.0 there first.
- **Built on MiniMax H3.** MiniMax H3 Max is post-trained by fal, not MiniMax (fal and OpenRouter pages). HeyGen Video 1 (`heygen-video-1`, about 2026-09-30, 5 to 15 s with audio) is built on H3 ([HeyGen docs](https://developers.heygen.com/docs/models/heygen-video)); so are Pika H3 Flex (open weights, 480p and 768p native) and Agnes Video 3.0 Preview (text only, up to 15 s, secondary). Start their prompts from the MiniMax H3 dialect.

### Runway

Runway's own models: `gen4.5` (T2V and I2V, 2 to 10 s), `aleph2` (Aleph 2.0, video-to-video editing, input 2 to 30 s, up to 5 keyframe images), `gen4_turbo` (I2V) and `act_two` (performance to video). No newer Runway video model was listed on 2026-12-23. Runway is also a multi-model surface, and its [Runway API models](https://docs.dev.runwayml.com/guides/models/) and [changelog](https://docs.dev.runwayml.com/changelog) are the quickest single place to see dates and limits for many makers (89 models on 2026-12-23); exposed controls may differ from the makers' own. Gen-4.5 audio output is not stated.

### Luma

Ray3.2: T2V and I2V in 5 or 10 s clips with up to 16 keyframes, Modify Video (restyle footage while keeping motion and timing, up to 20 s at 24 fps) and Reframe; 360p drafts to 1080p in every mode, 16-bit HDR and EXR export; no native audio for T2V and I2V, while Modify Video and Reframe keep the original audio ([Luma Ray](https://lumalabs.ai/ray), read 2026-12-23). Earlier Ray3 and Ray3.14 remain on partner surfaces such as Adobe Firefly.

### xAI Grok Imagine

`grok-imagine-video-1.5`: T2V and I2V at 480p, 720p or native 1080p, 1 to 15 s (8 s by default); reference-to-video with up to 14 images, up to 3 voice references and pinned first, key or last frames, up to 720p. Sound with lip-synced speech is on by default; `generate_audio=False` gives a silent clip. Text to video first makes a still, then animates it. `grok-imagine-video-1.5-lite`: the cheap tier, 1080p by upscaling. `grok-imagine-video` edits an existing clip of up to 8.7 s at up to 720p. Source: [Grok video generation docs](https://docs.grok.com/developers/model-capabilities/video/generation), read 2026-12-23.

### Midjourney

Video V1, announced 18 June 2025: image to video only, from a Midjourney image or an uploaded start frame, automatic or manual motion prompts, high or low motion, four 5 s videos per job, extension by about 4 s up to four times ([announcement](https://updates.midjourney.com/introducing-our-v1-video-model/), read 2026-10-09). Audio is not mentioned. The current help page did not load.

### Lightricks LTX

**LTX-2.5**: T2V, I2V, audio to video and first with last frame, up to 4K; Fast up to 20 s, Pro 6 to 10 s, automatic length available. The older V1 endpoints were retired on 2026-10-28. Newer tools beside the generator: Shot Edit, Video Compositing, Alpha Gen (transparent video), Video Translation with lip sync, Layout to Render, HDR and Upscale ([LTX docs](https://docs.ltx.io), read 2026-12-23). Open weights under the LTX-2.x Community License: read it before commercial use ([model card](https://huggingface.co/Lightricks/LTX-2.5)).

### Black Forest Labs FLUX

**FLUX 3.1 Video** (generally available 9 December 2026): T2V, a start frame, 1 to 8 references (images, clips, audio) and editing of a supplied clip, of which the first 20 s are used; 5 to 20 s or automatic, `hd` to `uhd`, eight ratios from 21:9 to 9:21, 24 fps, `fast` or `quality`, with sound ([reference guide](https://docs.bfl.ai/guides/prompting_video_omni_reference.md), read 2026-12-23).

### ShengShu Vidu and PixVerse

**Vidu Q4 Preview** (`viduq4-preview`): text, image, reference and start-end to video plus reference edits, 1 to 16 s, 540p to 4K, 24 fps, on Vidu's own [model map](https://platform.vidu.com/docs/overview/model-map.md); the earlier doubt about text-only generation is closed. **PixVerse V7**: 3 to 60 s, 480p to 2K, sound can be switched off, a first frame, up to 30 images, 5 videos and 5 audio files, video-to-video, prompts up to 2,048 bytes; no first-with-last frame and no extension, which V6 has ([capability map](https://docs.platform.pixverse.ai/model-capability-map-2394982m0.md)). Read 2026-12-23.

### OpenAI Sora

OpenAI's deprecations page records that developers were notified on 24 March 2026 that `sora-2`, `sora-2-pro`, their dated snapshots and the Videos API would be removed from the API on 24 September 2026, with no replacement ([deprecations](https://developers.openai.com/api/docs/deprecations), read 2026-10-09). Secondary sources date the Sora app's closure to 26 April 2026. Treat a Sora request as historical: explain the retirement and offer a current target.

## Surfaces that host many models

- **Runway** exposes its own models and third-party ones through one API (see its card).
- **Adobe Firefly** offers the Firefly Video Model and partner models; Adobe's help pages list Veo 3.1 and 3.1 Fast (with audio), Runway Gen-4 and Gen-4.5, Luma Ray2 to Ray3.14, Kling 3.0 and Seedance 2.0 on some surfaces, and note that prompts and references for some partner models go to their makers (search summary of [Adobe help](https://helpx.adobe.com/firefly/web/create-mood-boards/firefly-boards/partner-models-to-generate-videos.html)).
- Aggregators such as fal, Replicate or OpenRouter host many families; an aggregator listing is not the maker's documentation.

## Watchlist and evidence gaps

- **HappyHorse 1.0 and 1.1 (not reread):** listed on Runway (`happyhorse_1_0`) and in Alibaba Model Studio's migration table (`happyhorse-1.1-i2v`); the developer's identity is disputed in secondary sources.
- **Tencent HunyuanVideo 1.5:** open weights (Apache 2.0) reported for November 2025, 720p, 5 to 10 s; no Tencent page was read.
- **Pika:** Pika H3 Flex is an H3 post-training (see the update above); older version claims conflict.
- **Named by the 2026-12 report from leaderboards only, not rechecked:** Utopai X (no public API), Hyperflow H3, P-Video-2-Pro, Agnes-Video-2.5, PixVerse V6 Max, Boreal, HappyHorse-1.1, Cherry 2 Pro, FLUX 3 Action. **No source found by the report (not searched again):** Synthesia Express-3, Adobe Firefly Video Model 2, HiDream-O1-Video-1.0, Kandinsky 6.0 and 6.5 Video.
- **Adobe Firefly Video Model:** current version and limits not read on an Adobe page.
- **Moonvalley Marey** and other licensed-data models: not checked in this snapshot.

## Fresh-update checklist

1. Open the maker's model page or changelog for the exact version and surface; record the date.
2. Confirm each operation the prompt relies on (I2V, first-last, references, edit, extension, audio) on that page, not on a sibling version or a host surface.
3. Recheck limits that shape the prompt: clip length, resolution, aspect ratio, reference counts and real-face rules.
4. Note retirements: Veo in the Gemini API, Runway Gen-3 and Gen-4 Aleph, LTX V1 endpoints and Sora are gone.
5. Record what was read and when in the evidence note; update this snapshot only with sourced facts and a new snapshot date.
