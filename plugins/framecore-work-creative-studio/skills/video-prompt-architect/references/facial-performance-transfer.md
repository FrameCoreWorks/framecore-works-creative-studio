# Facial performance transfer: one face drives another

Use when a character should repeat exact expressions, glances or head turns taken from a video: the user's own filmed face, an actor's take, or an animated 3D head (for example from Blender). The **driving video** gives the performance; a **character image** gives the person who appears. The method works for **any generator that accepts a video as a reference**, not for one brand; section 5 only lists what some of them document. For an expression that merely has to feel right, image-to-video with the expression written in the prompt is simpler and enough.

**Status: not tested by Studio.** Compiled from the makers' pages read on 2026-12-23; no clip was generated. Say so when you use it, start with one short test clip and reread the target's page before a final. An earlier owner trial of motion transfer changed the character's face ([practitioner notes](generator-dialects.md#practitioner-notes-from-music-video-productions-2026-12)), so identity is the first thing to check.

## 1. Check the generator, whichever it is

Answer these from the current page of the exact service the user has (app, API and resellers differ):

1. **Does it take a video input next to a character image?** If not, it cannot do this job: use image-to-video with written expressions, or change the generator.
2. **What does it use the video for?** Motion or performance: suitable. Only editing or restyling: use the re-render route below. Only looks, voice or style: not suitable.
3. **Limits:** how many videos, seconds per video and in total, size, frame rate, whether a first frame may be combined with references.
4. **Real faces:** are uploads of real people allowed? This decides the driving video (section 2).
5. **Address and sound:** how the prompt names an input (`@Video1`, `Video 1`, `video 1`), and whether sound is generated, kept or off.

Then take the matching route:

| Route | What the generator offers | How to work |
|---|---|---|
| **A. Performance tool** | a dedicated motion or performance function | upload the driving video and the character image, set the controls, little or no prompt |
| **B. Reference generation** | images and videos as references plus a prompt | give each input one job in the prompt (section 4) |
| **C. Re-render** | video editing, restyle or "clay" rendering | the 3D head or filmed take is the source; the prompt replaces the person and keeps timing, camera and expressions |

A face that must follow exactly: A first, then B. A new scene, light or sound around the performance: B. A finished 3D shot whose framing and light are already right: C.

## 2. Choose the driving video

| Source | Choose it when | Work |
|---|---|---|
| **Filmed face** (default where real faces are allowed) | the expressions can be acted | minutes: a phone on a stand |
| **Animated 3D head** | the service refuses real faces, documents 3D or clay references, or an expression must be set by hand or cannot be acted | hours: a head with facial controls, posed and keyframed by a person |

Offer the filmed face first even when the user arrives with a Blender example, unless the generator's rules point to the 3D head.

**Film it:** one person, one unbroken take, no camera move; face visible all the time, chest-up or closer; even front light; no hair, hands or glasses over eyes and mouth. Begin in the pose of the character image, move at moderate speed, hold each key expression for about a second.

**Or animate it:** separate controls for brows, lids, gaze, jaw, lips, cheeks and tongue. [MPFB](https://extensions.blender.org/add-ons/mpfb) builds a rigged human in Blender free of charge (add-on GPL; asset packs CC0 or CC-BY, so record the licence of each pack used). Render the clean head on a plain background: no control points, trajectory lines, cursor, interface or labels. Studio has no tool that animates such a head by itself; the posing is the user's or an animator's work.

Trim the video to the action and to the generator's limit, and match the output's length and aspect ratio to it.

## 3. Prepare the character image

- One person, sharp, evenly lit, face unobstructed; framing, head size and direction like the first frame of the driving video.
- Neutral expression for the main image. Where more pictures are accepted, add the same character smiling, with the mouth open and from the side.
- An original character, or a real adult who agreed to this use. The performer in the driving video agrees too. No lookalike of an actor or of a character from a film or series; several services also block well-known people.

## 4. Prompt

Neutral wording for routes B and C. Replace `[image 1]` and `[video 1]` with the generator's own notation and translate the rest with its [dialect](generator-dialects.md):

```text
Photorealistic close-up, one continuous shot, static camera.
Mara is the woman in [image 1]. She performs the facial
performance from [video 1]: the same expressions, gaze, blinks
and head turns, in the same order and timing.
[image 1] alone defines her face, hair, clothes and skin.
[video 1] is the movement only, not its person, clothing,
background or look.
Dark green studio background, soft key light from the left.
No speech, no music. No text or captions in the frame.
```

- **Route C** replaces the third and fourth sentences: `Replace the head in [video 1] with the woman from [image 1]. Keep the expressions, their timing, the head movement, framing and camera unchanged.`
- Describe the wanted result in detail even with a precise driving video. "Blender", "render" or "mannequin" as a description of the person can bring mannequin-like people into the picture (Meta's guide); a generator that documents clay references may be told once that the video is a clay model.
- Name the two or three expressions that matter most, in order, if the first take skips one.
- Speech is a separate decision: keep the performer's recording, or plan voice and lip-sync as their own step.

## 5. What the makers document (2026-12-23)

Examples, not a closed list. A generator missing here goes through section 1 in the same way.

| Generator | Route | For this job |
|---|---|---|
| **Runway Act-Two** | A | Made for it. 3 to 30 s, 720p class; facial expressiveness 1 to 5 (default 3; higher shows more with more artifacts, lower keeps the character steadier); no sticking-out tongue; asks for a video of a person ([guide](https://help.runwayml.com/hc/en-us/articles/42311337895827-Performance-Capture-with-Act-Two)) |
| **Kling 3.0 Motion Control** | A | Body, hands and expressions. Bind a facial element for a steadier face (only when orientation follows the video). Up to 30 s that way, 10 s when it follows the image. Real performers recommended, some stylized ones work ([Kling](https://kling.ai/quickstart/motion-control-user-guide), [Runway's guide](https://help.runwayml.com/hc/en-us/articles/50280558448147-Creating-with-Kling-3-0-Motion-Control)) |
| **Wan-Animate-2** | A | Open weights, Apache-2.0; motion and expressions straight from the driving video. The authors' settings need several data-centre GPUs: use a hosted version ([repository](https://github.com/Wan-Video/Wan-Animate-2)) |
| **Seedance 2.0, 2.5** | B, C | Documents action and expression reference; 2.5 also 3D clay-model reference and rendering, coarse or complete models. Direct uploads with real human faces are refused, so a 3D head, a preset or an authorised person is the way in. 2.0: 3 videos, 15 s in total; 2.5: 10 videos, 30 s ([2.5 guide](https://ai.byteplus.com/ark/region:ap-southeast-1/docs/seedance-2-5-prompt-guide), [portrait rules](https://ai.byteplus.com/ark/region:ap-southeast-1/docs/seedance-portrait-asset-guide)) |
| **Wan 3.0** | B, C | Documents action and expression reference and clay-render re-rendering ([guide](https://help.aliyun.com/en/model-studio/wan3-video-generation-prompt-guide)) |
| **HappyWan** | B, C | Reference videos for action and camera: up to 10, 45 s in total; separate edit mode ([guide](https://www.alibabacloud.com/help/en/model-studio/happywan-guide)) |
| **MiniMax H3** | B | Reference videos for motion: up to 3, 2 to 15 s, 15 s in total; not together with a first or last frame ([guide](https://platform.minimax.io/docs/guides/video-generation)) |
| **FLUX 3.1 Video** | B, C | Motion transfer documented, with the "movement only, not its person" wording; first 20 s of the video used; not together with a start frame ([docs](https://docs.bfl.ai/flux_3_1/flux31_video_references)) |
| **Muse Video 2** | B, C | Motion and 3D previs references documented, exact facial transfer not; up to 5 videos; Meta advises a short prompt, several takes and previs pieces of about 10 s or less; well-known people and characters blocked ([API](https://dev.meta.ai/docs/muse-video), [prompt guide](https://dev.meta.ai/docs/skills/muse-video-2-guide.md)) |
| **Kling 3.0 Omni** | B, C | One video of 3 to 15.5 s, as a feature reference or as the clip to edit ([API](https://kling.ai/document-api/api/video/3-0-omni/video-omni)) |
| **Gemini Omni Flash** | weak fit | Reference videos of up to 3 s, best for likeness: too short for a performance ([docs](https://ai.google.dev/gemini-api/docs/omni)) |

LivePortrait's code is MIT, but the InsightFace models it uses are for non-commercial research only: not for client work as shipped.

Prefer a generator the user already has if section 1 passes. Most runs cost money or credits: give the current price of one test clip and get a yes first ([Tool Routing](../../tool-routing-cost/SKILL.md)).

## 6. Test, then judge

1. Cut 4 to 5 s of the driving video with the hardest expression and one head turn. Run it once.
2. Put driving video and result side by side at the same time; look at a frame every 0.5 s and at each expression's peak.
3. Pass when all four hold: the same person from first to last frame and the same as the character image; each key expression recognisable and on time; gaze and blinks follow; teeth, tongue, ears and hairline stay whole.
4. Fix one cause at a time:

| Seen | Change |
|---|---|
| The face drifts towards the performer | the "movement only, not its person" sentence; more face references or a bound facial element; lower expressiveness; closer match of framing |
| Expressions too weak | act them larger and hold them longer, then raise expressiveness |
| The head looks like a plaster or plastic bust | describe real skin and light; remove render words; try the filmed face where allowed |
| Good start, then drift | shorter pieces that end on a cut |
| The upload is refused | read the service's rule on real faces; use the 3D head or its authorised-person route, never a workaround |
| One extreme grimace fails | leave it out or cover it with a cut; no setting guarantees it |

To compare generators, run the same driving piece and character image on each and judge with the same four conditions. After two failed tests with the same symptom, change the generator or the driving video instead of paying for more takes. The edit, sound and captions of approved clips belong to FrameCut.
