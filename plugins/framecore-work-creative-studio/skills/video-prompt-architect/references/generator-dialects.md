# Video generator dialects

How to phrase a prompt for the generators users name most, so one approved shot card becomes the right words for each tool. Read on 2026-12-23 from the makers' own guides where they loaded (the Runway Gen-4.5 card and the owner's practitioner notes keep their earlier dates); a line marked *secondary* comes only from third-party guides and is a lead to check, not a rule. Model identities, versions and operations are in the [video generator snapshot](../../research-evidence/references/video-generator-snapshot.md); this card adds the phrasing.

## How to use the card

- **Fresh check first.** With browsing, reread the named model's guide before a final prompt and note any difference here as a proposed card update. Without browsing, use the card provisionally, say once that the phrasing was last checked on 2026-12-23, and keep the prompt to the parts every model reads the same way (subject, action, setting, camera, light, sound).
- **References carry one job each, in the model's own form.** Makers agree on this and differ on the name: `@Image1` (Kling 4.0, Muse Video 2), `image 1` without `@` (FLUX 3.1), plain words with no tag (Gemini Omni 1.2), "Image 1" or `@Video 1` (Seedance). Say what to take from the input and what to leave behind ("Video 1 is the leap timing only, not its person or rooftops"), or its actor and set leak into the result.
- **Releases to December 2026.** The [section below](#releases-to-december-2026) holds the newest models.
- **Refresh cadence.** Recheck a card every 60 days, at a new major version, or when a user's output contradicts it; keep the old line until the new one is confirmed.
- **The user's tool.** The user names the generator and the surface (the maker's app, its API, or a multi-model surface such as Runway, Firefly, Freepik or an aggregator). A hosted model can expose fewer controls than its maker documents; write for the surface the user will paste into.
- **One shot card, many dialects.** Keep the approved shot card neutral (subject, action, camera, light, sound, duration, aspect) and translate it per tool below; [`prompt_pack.py`](../scripts/prompt_pack.py) exports the result and checks it before credits are spent.

## Where users meet these models

| Model | Maker's consumer surface | Also on |
| --- | --- | --- |
| Gemini Omni 1.2 Flash | Gemini app, Flow | Gemini API, Google Cloud, Runway and other multi-model surfaces |
| Veo 3.1 | no longer in the Gemini API | Google Cloud, Runway and other multi-model surfaces |
| Kling 4.0, 4.0 Flash, 3.0 | Kling app and web (kling.ai) | Kling API, Runway, aggregators |
| Seedance 2.x | Dreamina | BytePlus ModelArk, Runway |
| MiniMax H3 | Hailuo AI | MiniMax API, open weights |
| Runway Gen-4.5, Aleph | Runway app | Runway API |
| Muse Video 2 | Muse app, Meta apps | Meta Model API |
| Kling 4.5 Preview | Kling app and web | Kling API for selected enterprises, Runway |
| FLUX 3.1 Video | BFL playground | BFL API, Runway, fal |
| Vidu Q4 Preview | Vidu app | Vidu API, aggregators |

A model reached through another surface follows that surface's controls and limits; check them there.

## Google Veo 3.1

- **Where.** Not in the Gemini API since 2026-10-22 (Gemini Omni replaces it there); generally available on Google Cloud and on multi-model surfaces such as Runway. The Google Cloud guide writes dialogue as a colon cue (`the detective says: …`) and puts audio in separate sentences. Its prompt rewriter is on by default (`enhancePrompt: false`). Details: [narrative video prompts](narrative-video-prompts.md).
- **Structure.** Subject, action and style, then optionally camera position and motion, composition, focus and lens, and ambiance (colour and light). Use "portrait" for faces. Descriptive, clear sentences rather than keyword lists.
- **Sound.** Describe sound effects and the environment's soundscape explicitly.
- **Settings, not prose.** Aspect ratio `16:9` or `9:16`; duration 4, 6 or 8 s; 720p or 1080p, 4K on the standard model. A `negativePrompt` field exists (nouns, without "no").
- **Polish speech.** The model page lists English as the prompt language; generate one short Polish line first and listen before writing a whole scene in Polish.
- Source: [Google Cloud model page](https://docs.cloud.google.com/gemini/platform/models/veo/3-1-generate), read 2026-12-23.

## Google Gemini Omni (API, `gemini-omni-1.2-flash`)

- **No control tags any more.** `<FIRST_FRAME>`, `<LAST_FRAME>`, `<IMAGE_REF_0>` and `<VIDEO_REF_0>` worked in 1.1 and are not supported in 1.2, which now also answers 1.1 requests. Say each input's job in plain words: "Start on the first image and end on the second", "The woman looks like the person in the third image; use it only for her face and coat". An old prompt with tags must be rewritten.
- **Modes.** Text, image or reference to video, editing (also over several turns, building on the previous result) and extension at the end of a clip. A reference image is not a first frame. Up to 6 reference images; up to three clips of up to 3 s for outputs of 3 to 10 s, one clip for 11 to 15 s. The `task` setting is a fallback for when the model misreads the job.
- **Shots.** The output has several shots by default; write "In a single unbroken scene" or "No scene cuts" for one. Timing goes in prose or in timecodes such as `[0-5s]`; in an extension, 0 s is the start of the new part.
- **Settings, not prose.** 3 to 15 s (10 s by default); 16:9 or 9:16. First and last frame together: 3 to 10 s. An extension adds 3 to 10 s, to 30 s in total. There is no negative-prompt field: write exclusions in the prompt. No audio references and no voice editing; an uploaded clip of a talking person cannot be continued with new dialogue.
- **On-screen text.** Quote the words; exact copy still belongs on an [exact layer](exact-layers-in-video.md).
- **Polish speech.** English is the only evaluated language. Test one short Polish line before writing a scene in Polish, or record the voice-over separately.
- **EEA, Switzerland and the UK.** Editing or extending uploaded videos, and images of minors, are not available there; clips the model generated can still be edited and extended.
- **Editing.** One change per request, with "Keep everything else the same".
- Source: [Gemini API Omni guide](https://ai.google.dev/gemini-api/docs/omni), read 2026-12-23. The Gemini app and Flow can expose fewer controls than the API; write for the surface the user will paste into.

## Runway (Gen-4.5)

- **Text to video.** `[Camera] shot of [subject] [action] in [environment]. [Supporting details]`, with both visual and motion descriptions.
- **Image to video.** The image sets composition, subject, light and style and is the first frame; the prompt describes motion almost only: `The camera [motion] as the subject [action].` Describe visuals only for new elements or a transformation.
- **Phrasing.** Describe what you want to see, not what you don't; concrete, observable words; no contradictions; avoid multi-paragraph prompts. Sequences: "X, then Y. Finally Z." or rough timestamps such as "[00:01]", within the clip length.
- **Fixes.** Unwanted cuts: a longer duration or "Continuous, seamless shot". Less motion: "locked-off camera", "Minimal subject motion only". Longer scenes: start the next clip from the last frame and join them in an editor.
- Source: [Runway Academy prompting guide](https://academy.runwayml.com/guides/prompting-guide), read 2026-10-11.

## Kling 4.0 and 4.0 Flash

- **Assets.** Kling numbers uploads in order as `@Image1`, `@Image2`, `@Video1`, `@Element1`. Give each a job and a limit: `@Image1 defines the scene. Preserve its layout and lighting. @Image2 defines the woman. Preserve her face, hair and clothing. Reference only the action pacing of @Video1.` Up to 15 assets: 10 images, 5 videos (30 s in total), 7 elements, 3 voice profiles.
- **Shots.** Several shots are on by default and the model plans the cuts. To direct them, state the number of shots, then each one with its time (`Shot 1 (5s): …` or `0–2 seconds: …`), what stays the same, and "no extra shots"; for one take write "one continuous master shot with no visible cuts". Times are followed roughly, not to the frame. Up to 10 keyframes fix key moments.
- **Write what you want to see.** The guide says negative instructions raise the error rate; "shown in profile while talking on the phone" works better than "don't show the face". It names two exceptions worth writing, because the model may add them: **no subtitles** and **no background music**.
- **Sound.** Dialogue or voice-over, then ambience, music and effects.
- **Editing.** Begin with `Edit @Video1`, name the change, and close with "Keep everything else unchanged." `Reference @Video1` makes a new clip instead of an edit.
- **Settings, not prose.** 3 to 30 s (10 s by default), 720p, 1080p or 4K, 21:9, 16:9, 1:1 or 9:16; Flash: 720p, 3 to 20 s. Prompt up to 8,000 tokens.
- **Speech.** Chinese, English, Japanese, Korean, Spanish, Portuguese, German, French and Hindi. Polish is not listed: record or generate a Polish voice-over separately.
- Source: [Kling 4.0 guide](https://kling.ai/quickstart/kling-4-model-user-guide), read 2026-12-23.

## Kling VIDEO 3.0

- **Shots.** One shot by default; with Multi-Shot on, the model plans the cuts; Custom Multi-Shot sets each shot's content and duration ("shot 1, profile shot of ..., cinematic handheld"). Total 3 to 15 s, 720p or 1080p.
- **Timing words.** Beats can be placed in prose ("At the 4th second, the camera ...").
- **Dialogue.** Attach every line to its speaker, with tone in parentheses before the line: `Boy (in an excited tone): "..."`. Spoken languages: Chinese, English, Japanese, Korean and Spanish, mixed in one video if needed; **dialogue in another language, Polish included, is translated into English**, so a Polish voice-over must be recorded or generated separately and added in the edit.
- **Consistency.** Bind a subject as an Element (2 to 4 reference images, or a character video); when the Element has a bound voice, do not set its tone again in the prompt.
- Source: [Kling VIDEO 3.0 user guide](https://kling.ai/quickstart/klingai-video-3-model-user-guide), read 2026-12-23 (still online beside the 4.0 guide). Prompt length limit of 2,500 characters: *secondary*.

## MiniMax H3 (Hailuo)

- **Camera.** Put camera instructions in square brackets right after the description they belong to, for example `[pan]`, `[zoom]`, `[static]`; the guide gives no complete list.
- **References.** Refer to inputs by role and number in plain words: "following the motion in reference video 1; the character's appearance follows reference images 1 and 2". Up to 9 images, 3 videos and 3 audio clips (12 files).
- **Settings.** H3: 4 to 15 s, 768p or 2K; H3 Max: 5 to 15 s, 480p or 768p. Text to video needs an explicit aspect ratio; image to video takes the image's. Prompts up to 7,000 characters (H3 Max: 50,000). `generate_audio` can switch the sound off, where the surface shows it.
- Source: [MiniMax video generation guide](https://platform.minimax.io/docs/guides/video-generation), read 2026-12-23. The consumer app is Hailuo AI.

## ByteDance Seedance 2.x (Dreamina)

For 2.6 and 2.6 Flash (16 December 2026) use [their own card](#seedance-26-and-26-flash-bytedance).

- **References.** Up to 9 images, 3 videos and 3 audio clips with text (Seed blog, read 2026-10-09). Name each reference's job in the prompt ("the composition of image 1", "the dance from video 2"); BytePlus's own examples write "refer to Image 1" and `@Image1` or `@Video 1`.
- **Shots and sound.** Multi-shot output up to 15 s (2.0) or 30 s (2.5) with joint audio; describe the cut order in sentences and the sound per shot. Speech covers 11 languages (Chinese, English, Spanish, Indonesian, Malay, Thai, Arabic, Portuguese, Vietnamese, Japanese, Korean), not Polish.
- **Real faces.** Media with real faces are restricted on BytePlus; use approved, non-identifying references or the user's own consented material.
- Sources: [Seed blog](https://seed.bytedance.com/en/blog/official-launch-of-seedance-2-0) and [BytePlus blog](https://www.byteplus.com/en/blog/dreamina-seedance2-5), via the snapshot.

## Releases to December 2026

Read on 2026-12-23 unless a line says otherwise; identities, limits and dates are in the [video-generator snapshot](../../research-evidence/references/video-generator-snapshot.md#family-cards). No Polish dialogue was tested on any of them.

### Muse Video 2 (Meta)

From [Meta's docs](https://dev.meta.ai/docs/muse-video): name inputs `@Image1`, `@Video1`, `@Audio1` (case-sensitive) and a continued clip "the previous video"; write the prompt like a shot; put dialogue in quotes with its speaker. 4 to 30 s, 720p only, sound always on.

For several speakers or exact lines, four blocks in this order (an example attributed to Meta by the 2026-12-17 research report; not found on the page read on 2026-12-23, so *secondary*):

1. Numbered shots with times: `(3) 8.0-11.0 s: Close-up of Claire: she looks from the dress form back to Margaret and agrees, with a small polite smile.`
2. `SCRIPT - the ONLY words spoken aloud, in order (audio only, never shown as text, subtitles or captions):` then each line with its time span, the SPEAKER IN CAPITALS, delivery in brackets and the quoted words, for example `9.0-10.2 s: CLAIRE (small polite smile, Leeds accent): "I'll do it."`; close with `After the last line nobody says another word.`
3. `SOUND:` what is heard, then what is not: `no music, no drone, no sighs, no breathing sounds`.
4. The look, then a clean frame: `Full frame edge to edge, no borders; no text, subtitles, captions or letters anywhere in the frame, including the bottom edge.`

Without the closing clauses the clip risks burned-in subtitles at the bottom edge, background music, sighs and extra words.

### Seedance 2.6 and 2.6 Flash (ByteDance)

- **Prompt.** Three parts: the look (one sentence), timed beats in order, the sound. Give every reference one named job ("Image 1 is her face, Image 2 the coat, Video 1 only the camera move"); an unnamed reference blends into everything.
- **Settings.** 4 to 30 s; 2.6 takes up to 30 images, 10 videos and 10 audio clips, Flash 10, 5 and 5; video and audio references total 30 s. With a first frame, or first and last frames, set the ratio to `adaptive`.
- **Editing a clip.** The prompt must say what is added, removed, replaced or changed, and what stays; on BytePlus set `omni_reference_task_type: edit`, ratio `adaptive`, duration `-1`. **Extending:** "Extend @Video 1: ..." and describe only what happens next.
- **Draft.** There is no draft mode: test the idea on Flash, or on Seedance 2.5 at 480p, then render the approved one on 2.6. Action and camera timing are the stated gains over 2.5, so test a fast move before relying on it.
- Sources: [BytePlus guide](https://ai.byteplus.com/ark/region:ap-southeast-1/docs/seedance-2-5-and-2-6), [Runway guide](https://runway.com/articles/how-to-use-seedance-2-6), read 2026-12-23. Resolutions differ by provider (snapshot).

### Kling 4.5 Preview

- Draft each shot idea at 480p and render 1080p only for the approved one.
- For a long take (up to 45 s), write the shots in order with their times; Kuaishou names shot order, perspective changes, pacing, tracking shots, orbits and fly-throughs as strengths (press release).
- For a fixed script or storyboard, enterprise users can select Precision Mode through the API; where you leave room, the model fills in shots and details itself.
- Prompts up to 16,000 tokens. 18 languages were added (French, Arabic, Italian and Thai are named); Polish was not confirmed, so test one line first.
- Source: [Kling blog](https://kling.ai/blog/kling45preview-is-now-live-subscribers-get-early-access).

### FLUX 3.1 Video (BFL API)

- **References.** Address them as `image 1`, `video 1`, `audio 1`, without `@`. For one subject, just describe the shot; when mixing, give the roles first: `Image 1 is the fox. Image 2 is the desk. Video 1 is the sprint and leap timing only, not its person or rooftops.` One subject per image; tie people to a side of the frame ("woman on the left from image 1"). For a product send 3 or 4 angles, for a character a 4-panel turnaround.
- **Shots.** `0–3 s: … 3–6 s: …` with the word `cut`, or "Single continuous shot, no cuts."
- **Voice.** `Use audio 1 as …` plays the recording itself; `Same voice as audio 1` plus a new quoted line clones the voice, so only with that person's consent. Keep about 2 words per second and under 12 words per turn; name who speaks first. A quoted line with no visible speaker and no word "voiceover" can end up as text in the picture.
- **Sound.** Name four layers as needed: speech, ambience, effects tied to visible actions, music and its place in the mix. Ask for a concrete quiet source ("rain against the window") rather than silence, which can turn into static.
- **Voice direction.** Age and accent, register, recording ("close and dry"), delivery, and a limit such as "no announcer delivery"; a pile of adjectives gives the usual polished advert read.
- **Editing.** `Keep video 1's camera, framing, lighting, and timing unchanged. Replace the man with a grey alien.` For a person write "replace the whole person, not just the face". Only the first 20 s of the clip are used; match `duration`.
- **Settings, not prose.** 1 to 8 `references`; `start_frame`; `mode` `fast` or `quality`; `duration` 5 to 20 s or `"auto"`; `hd`, `fhd`, `qhd` or `uhd`; eight ratios from 21:9 to 9:21. Draft in `fast`, finish in `quality`.
- Sources: [reference guide](https://docs.bfl.ai/guides/prompting_video_omni_reference.md), [audio guide](https://docs.bfl.ai/guides/prompting_video_audio.md). Many languages are claimed without a list; Polish was not checked.

### Vidu Q4 Preview

Guides cited by the report (*secondary*): clear references with the face turned towards the dialogue; one clear camera move, since several in a short clip read as rushed; short concrete action verbs; with two people, describe each separately so a look or gesture has an owner; dialogue in quotes plus the sound effects, for example `The woman turns to the camera and says, "We leave at dawn." Slow push-in, wind in the trees.`; name the style. Vidu's own docs list text to video, 1 to 16 s.

### Others released in this window

- **Seedance 2.5:** write the whole piece (up to 30 s) as one ordered sequence; fix one element by local edit rather than regenerating.
- **HappyWan, HappyWan Prime:** up to 45 s with many references; no maker prompt guide was read, so number the references and give each one job.
- **PixVerse V7:** references are called by the name you give them (`@ref_name`); prompts up to 2,048 bytes, so Polish letters count double. V7 has no first-with-last frame and no extension: plan such shots on V6 or another model.
- **LTX-2.5** ([guide](https://docs.ltx.io/api-documentation/implementation-guides/prompting-guide)): one flowing paragraph in the present tense, 4 to 8 sentences, not a shot list. For several shots (2 to 4) name each cut, describe the people again after it and say whether the sound carries on. Do not paste Kling or Seedance syntax. Add on-screen text in post.
- **OmniHuman 2.0:** the audio drives timing and lip movement; use the text only for gestures and camera; for Polish speech, supply a Polish recording or synthesized track and check sync.
- **HeyGen Video 1, MiniMax H3 Max, Pika H3 Flex, Agnes Video 3.0:** built on MiniMax H3; start from the [MiniMax H3](#minimax-h3-hailuo) rules and check each surface's limits.

## Every generator

- **On-screen text.** No generator is the place for exact copy: generate the picture without words and set supers, prices and logos afterwards, each on its [exact layer](exact-layers-in-video.md).
- **Brand and people.** Only approved references; no real person's likeness or voice without consent; no competitor's ad as a reference.
- **Report honestly.** A prompt is untested until its output was generated and inspected; say which generator, surface and settings the prompt was written for.

## Practitioner notes from music-video productions (2026-12)

Observed by the owner on two music-video productions made from generated frames and clips (Seedream 5.x stills, MiniMax H3 Max and H3 Turbo, Meta Muse Video, Topaz upscaling, RIFE interpolation). They are [W] lessons, not documentation: test them on the first shot with any newer model. The full production method is in [generative music-video production](../../creative-music-video-director/references/generative-production.md).

| Model | Good for | Weak points seen |
|---|---|---|
| Seedream 5.x (image and edit) | character and prop cards, start frames, detail edits, many references | ignores "neon off", enlarges referenced props, duplicates lettering, keeps poses when editing |
| MiniMax H3 Max (image to video) | props, mechanics, cars, a still camera through an end frame | weak dancing (standing or a uniform mass), lights things up despite "no glow", always adds sound, first frames darker and about 1.5% zoomed in, no character references beyond the frames |
| H3 Turbo | cheap previews | dancing too weak |
| Meta Muse Video (cards as references) | dancing, crowds, body motion, dolly | 10 s at 1248×704 and 24 fps (below 1080p), the first 6–8 frames hazy, adds turn signals to cars, once returned another file; 25 fps in some modes |
| Topaz upscaling | 704p clips to 1080p | cost: upscale only the ranges used in the edit |
| RIFE (local interpolation) | slow motion and tempo changes | melts hands on large jumps, slow on CPU |
| Motion transfer from a reference video | an exact motion pattern | changed the character's face; dropped (for a face as the driver, see [facial performance transfer](facial-performance-transfer.md)) |

- Dancing and crowds go to a model that takes character cards as references; props and mechanics to a first-and-last-frame model. "static camera" alone did not hold the camera still in H3: an end frame did.
- Strip generator sound at intake and trim hazy first frames (`scripts/clip_review.py --expect-silent` reports both).
