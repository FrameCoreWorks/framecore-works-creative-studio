# Generative music-video production: from brief to file

Read this when a music video, lyric-led film or performance film is made from generated stills and clips (image and video generators) over a fixed song. It is the production half: stages and approvals, the song measurement, the plan on bars, character, prop and location cards, start and end frames, motion prompts, clip intake, client notes, costs and checklists. Direction stays in [the direction method](direction-method.md); the edit, colour, sync and the delivery file follow [music-video editing](music-video-editing.md), which FrameCut carries too.

Version 1 (2026-12-15), from the owner's generative music-video compendium v3: lessons from two complete music-video and lyric-video productions made from AI clips (2026-11 and 2026-12), with about 120 notes from the studio owner and clients. Markers as in the editing page: **[F]** fact, **[P]** practice from several sources, **[W]** our lesson from those productions. [W] lessons are reliable for the generators and the style they came from; with a new generator, test them on the first shot. Everything user-specific (rates, the number of revision rounds, preview resolution, watermark, the client's dance level) is an input the user gives, never a default. 💸 marks a paid step: it needs the user's approval with its cost first.

## Who does what

| Stage | Owner | Result | Approves |
|---|---|---|---|
| 0 Agreements | [Brief Architect](../../brief-architect/SKILL.md) | format, length, platform, resolution, style, budget, dance and realism level, revision rounds | client |
| 1 Song | [Audio Production](../../audio-production-director/SKILL.md) with FrameCut `beats` | master and checksum, grid, section and accent map | studio |
| 2 Idea and plan | this skill, then [Shot Sequence](../../storyboard-sequence-architect/SKILL.md) | story, scenes, shots placed on bars | client |
| 3 Cards 💸 | [Character Design](../../character-design/SKILL.md), [References](../../reference-pack-curator/SKILL.md) | characters, props, locations with control points | client |
| 4 Look | [Cinematography](../../cinematography/SKILL.md), [Image Prompt](../../image-prompt-architect/SKILL.md) | colour and grain test on one or two frames | client |
| 5 Frames 💸 | [Image Prompt](../../image-prompt-architect/SKILL.md), checked by [Output Review](../../output-critic-iteration/SKILL.md) | start (and end) frame of every shot | studio, then client |
| 6 Clips 💸💸 | [Video Prompt](../../video-prompt-architect/SKILL.md), [Tool Routing](../../tool-routing-cost/SKILL.md) | approved frames animated, clips checked at intake | studio |
| 7 Edit preview | FrameCut (FrameCut plugin), reviewed against the editing page | the whole film in a preview | client |
| 8 Revisions | the owner of the stage the note belongs to | fixes within the agreed rounds | client |
| 9 Final | FrameCut `render --mode final`, [Delivery](../../delivery-documentation/SKILL.md) | final file, upscaled ranges, thumbnail, timeline export | client |

- Every stage ends with an approval; do not move on without it, because every later step costs more to undo. [W]
- Agree the dance and realism level at the start: "dancing" means one thing to a client and another to a generator. In one production the client expected a professional house dancer and said so only after the first clips. [W]
- Test the look (stage 4) before any clip: a look changed at the end forces new comparisons and new rounds. [W]
- At every stage show only what you would accept yourself. The client and the owner are not there to catch obvious errors. [W]
- Give the client a plain description of the stages, without jargon (wording through [Copy Voice](../../copy-voice/SKILL.md)). [W]
- Lyric video or beat-reactive typography without generated footage goes to FrameMotion instead (see the skill's routing).

## 1. The song

- One master from the first frame to the last; record its checksum and length. A new mix means recomputing every cut. [P]
- Measure the tempo on the whole song and test the drift, map the accents and the chorus entry: [music-video editing](music-video-editing.md#11-measuring-the-tempo-precisely-the-most-important-15-minutes-of-the-project-w) sections 1.1 and 1.2. FrameCut's `beats` gives the grid; without a measured grid, placements stay estimates and are labelled so.
- Listen three times without picture: sections, then pulse and phrases (4, 8, 16 bars), then signature sounds. Write a table with times from the grid. [P]

## 2. Story and plan on bars

**Story** [W]
- Characters' stories one after another, then everyone together at the end, read more clearly to the client than interleaved threads. A choice, not a rule: the direction decides.
- A connecting motif (each character's own "play" device; the music "calls" them) repeated at the same point of the phrase teaches the viewer the film's rhythm, and its return should change something (light, state, intensity). [W/P]
- First and last frame rhyme. Do not illustrate the lyrics literally. [W]

**Every shot in the plan has** [W]: a number (4.2 = scene 4, shot 2), bars from–to and time from the grid, character, place, time of day, the action in one sentence (what happens on the downbeat), shot size and camera move, generator and estimated cost.
- Shot length per section: [music-video editing](music-video-editing.md#2-shot-length-by-tempo-and-section) section 2.
- Vary the camera: do not repeat the previous scene's shot type (twice "walks towards camera"); close a scene from above, from below or handheld.
- Plan to use 2–4 s of a 10 s clip: a short clip makes a stronger edit.
- Concert and party shots: handheld, a slightly tilted horizon, from the side, something in the foreground, flares, haze. Perfectly frontal looks artificial.
- Inserts of 1–2 s (details, hands, instruments, tight frames) give more energy than long 8 s shots.
- One place per idea: do not show signs and places the plan does not need, or the generator invents "another pizzeria".

## 3. Character, prop and location cards

**Character card** [W] (with [Character Design](../../character-design/SKILL.md))
- White background; separate views: front, side, back, three-quarter, a face close-up, close-ups of costume details. Empty hands: props get their own card.
- Upload only the views a shot needs, not the whole six-panel sheet (the model mixes panels). The face reference is the separate face close-up.
- Realism "of flesh and blood": natural skin and imperfections, ordinary faces, no AI smoothing; attractive but neither sexualised nor plastic. Adults visibly adult, the minimum age written into the prompt. Period accuracy in every detail (cut, material, shoes, hair). No real brand logos.
- **Control points**: every card lists the details checked in EVERY frame and EVERY clip, with sides labelled from the character's point of view:

```
CHARACTER: <name>
- left patch: silver star
- right patch: purple crescent
- jacket back: plain
- player: at the belt, cable in front under the jacket
- face: oval, no teeth showing in the smile
```

Why: generators swap the sides of details, duplicate them (two moons instead of a star and a moon) or drop them. In one production this surfaced only at the end and forced new frames and clips for two shots; checked at every frame it would have cost several times less.
- **Face first.** Prompt "FACE MUST BE PRESERVED EXACTLY as image X" plus face shape, chin and smile as on the card; compare a face close-up beside the card before showing a frame (a wider face, teeth in the smile, another eye colour = fix first). Never fix a face by pasting in code; only a full edit with a prompt. A motion-transfer tool that changes the face is dropped: the card's face matters more than the motion.
- A real artist: likeness, consent and reference capture follow [Character Design](../../character-design/SKILL.md); never present an "inspired" character as the real person.
- An approved card goes straight into the "approved for generation" folder.

**Props** [W]
- Never generate a prop from a description alone. First research how it works (where the PLAY key is, which side the tape goes in, how it is held, its period), then real photographs from several sides (licensed sources through Open Assets or the user's own photos), then a white-background card with front, side, top and bottom views. Without the views a prop comes out small and blurred.
- Held naturally, not presented to camera. Check scale against the body (a ball is about head size); some generators enlarge a referenced prop and "make it smaller" barely helps, while a pose photo with the real proportion does.
- Lettering on props (keys, logos) gets duplicated and twisted: check in close-up and fix only the lettering in code on the finished frame or clip.
- A fictional brand's logo keeps one layout everywhere (clothes, sign, prop).
- A hard grip (a board held by its edge) fails: change the situation (board on the ground, foot on it).

**Locations and world** [W] (with [Cinematography](../../cinematography/SKILL.md))
- Logical geography: town, fields, road and hill must connect; elements squeezed together look pasted.
- One light source in a night scene (moon or street lamps) and one time of day.
- A natural moon matched to the exposure, light haze, thin clouds at its edge; a sharp telephoto moon looks pasted. Do not move it in code (halo).
- An approved location visible in a new shot: use a crop of the approved frame as the reference, not a generic wall. A shot from the opposite side: no location photo as reference (the model copies the view); describe it in words.
- Period realism comes best from real period photographs used as references ("do NOT copy any person"): flash, grain, tilted framing, motion blur. A clean cinematic frame looked "not very realistic".
- A clean foreground: large dark objects from the location card pull the eye.

## 4. Start and end frames

General [W]
- A frame is a clean generator image: no pasted elements, masks or lamps added in code. Changes in the frame only through the generator; code comes only on the finished clip.
- A clip only after the frame is approved. 💸 A frame costs cents, a clip costs dollars.
- An edit keeps poses: a new pose or action = a new generation; edits are for details. Change only what was pointed at, and check that the character, the place and the good details did not change.
- At most two attempts, then show the result and ask instead of generating on.

Content [W] (with [Image Prompt](../../image-prompt-architect/SKILL.md), its still-to-video section)
- The planned action is visible: "drives in" = a car in motion, wheels turned, a driver at the wheel, not parked.
- A stable state from which the motion is simple: both feet already on the moving board instead of pushing off; the key already pressed instead of pressing it.
- Nobody stands like a pillar of salt: every person mid-activity, hands at something, head turned, weight on one leg, varied poses, live faces.
- Lights and things that will change are in their initial state (the neon off before the drop). Some image generators ignore "switched off": plan the change differently or make it by editing the finished frame.
- Continuity with the previous frame: number of people, gaze direction, screen direction, the moon's position, time of day, the view through a window. A frame approved earlier as a prop shot is checked against its neighbours too.
- Car interiors: state the camera geometry (where it looks from, where the driver and wheel are, "ONE radio, ONE wheel"), or the model duplicates objects. A moving vehicle shot from the ground reads as parked; a distant drone shot shows the path and the lights.
- Several characters seen from the ground stand in a line: spread them, describe each one, give each a path. Keep people close enough to recognise; "entering the dance" = close, walking towards camera, prop behind the back, hair already moving.

Crowds [W]
- Describe every person separately (age, origin, clothing, activity, place in frame). A generic "natural mix" gave an almost uniform crowd, and edits kept the old crowd.
- Varied in every shot: ages 18–70, different origins, women and men.
- A different crowd in every shot: an approved neighbouring frame as a style reference makes the model copy the whole crowd one to one. Take appearance references only from unrelated photos.
- People from earlier scenes as crowd references in the finale: the crowd "remembers" the film.

End frames [W] (generator-specific behaviour, observed 2026-12; check it on the first shot)
- Start = end (the same frame): the camera stays almost still, but motion died after about 5 s.
- A different end frame with the same framing: a still camera and motion through the whole clip.
- Before generating an end frame, say in one sentence where from, where to, which side of the frame, which pose; best, mark it with an arrow on the start frame. One end frame took five attempts because the position was guessed.
- An end frame must not bring a character right up to the lens when small details (patches) must stay correct.
- The change between frames must be reachable in the clip's time: three simple actions in 4 s at most.

**Frame check before showing it** (with [Output Review](../../output-critic-iteration/SKILL.md))

```
[ ] Face beside the card (close-up)
[ ] Control points beside the card
[ ] Hands: five fingers, nothing passes through anything
[ ] Prop: scale, side, lettering
[ ] Continuity with the previous frame
[ ] The planned action visible
[ ] No real brand logos, no wrong lettering
[ ] Crowd: no clones, varied
[ ] Nothing changed that was not asked for
```

Before reporting a defect, make sure it is one (check at 100%). [W]

## 5. Choosing generators

Current models, operations and prices come from [Video Prompt](../../video-prompt-architect/SKILL.md) and [Research](../../research-evidence/SKILL.md) at the time of the project, never from this page. What held across two productions [W]:
- **Dance and crowds:** a video model that takes character cards as references. A model that only takes start and end frames danced weakly (standing or a uniform mass); use it for one dancer at most, with a strong prompt.
- **Props, mechanics, vehicles, a still camera:** a first-and-last-frame model; the still camera comes from the end frame.
- **Upscale only the ranges used in the edit** (with a small margin), never whole clips: it saved about half the upscale cost.
- **Small living details** (cigarette smoke, an ember, a flame) are added in code on the finished clip from the start.
- A provider's queue can fail (one model failed twice, after 7 and 37 minutes): do not retry without approval; change the route.
- The same model can cost up to half as much at another provider: compare the price per second before the project ([Tool Routing](../../tool-routing-cost/SKILL.md)).
- Motion transfer from a reference video changed the character's face and was dropped.

## 6. Motion prompts

**Dance and crowd motion are asynchronous and realistic by default** [W]. Each person in a different tempo and phase (some half-time, some faster, some off-beat). Never "everyone together on the beat", "all knees dip together" or shared accents: a shared accent in the prompt gives drill-like motion. Sync with the music is made in the edit (dance tempo measured and set there). Exception: a brief that asks for a synchronised choreography (a dance crew) gets one; say that generators hold such sync poorly.

**Wording** [W] (observed with the models of 2026-12)
- Words that produced swaying or standing: `sway`, `rock`, `nod`, `slowly`, `gentle`, `soft`, `elegantly`, `upright`, `calm`.
- What worked: "DANCES HARD like at an all-night rave, whole body bounces fast, arm pumps, head whips, hair whipping, not swaying"; physical steps instead of a style name ("heel-toe, shuffle, skate step, jacking chest" rather than "house dance"); "from the first half second" (a dead start kills a cut on the downbeat); the tempo sentence at the END of the prompt; the look written out (light, grain, period).
- The agreed dance level ("amateur" versus "professional house dancer") means different prompts and references.
- Trance or hypnosis = vigorous, hypnotic dancing, not swaying: eyes closed through the whole clip, each in their own tempo, no smiles or gestures to each other, strangers, focused. A "hypnotised" march: everyone walks with a dance step, the elderly too.

**Crowd in motion** [W]: out of phase, each group with a concrete activity; heroes scattered INSIDE the crowd, picked out among people, not in a circle or a line. A camera rising over a crowd turns it into a carpet of clones; a dolly out from low works better than a crane up.

**Camera** [W]: a crane up "stays high for the whole clip, does not come down"; "static camera" alone was not enough for one model (the end frame gives it); never add a push-in nobody asked for, because a camera move is a directing decision; concerts and parties handheld, slight shake, the camera "searching for the frame".

**Physics and logic** [W]: props that must stand are "bolted to the ground, zero movement"; a thin line on a radio dial is read as a needle and turned upright (make animation marks thick and short, or keep them out of frame); a board turned in a clip shows the wrong underside (keep it flat on its wheels); headphone cables never run down the back.

**Performance and lip-sync** [P]: a singing shot needs a model that takes the vocal as audio reference or a dedicated lip-sync pass; lips within ±1 frame of the vocal (the editing page, section 10). Check mouth shapes on the hard consonants (p, b, m) frame by frame; a mismatch is regenerated, not masked.

## 7. Clip intake (before the edit and before anyone sees it)

Automatic, about a minute per clip [W] ([Video Prompt](../../video-prompt-architect/SKILL.md)'s `clip_review.py`)
- The first 10 frames: sharpness (variance of the Laplacian) and brightness. A hazy start ("spinning up" from a still) is trimmed; in 2026-12 one model needed 6–8 frames trimmed, another 4–5.
- The last frames: does the clip fall apart?
- Format: frame rate, resolution, pixel format, audio and video length. Generator sound is stripped at once.

By eye: a sheet every 0.5 s plus close-ups [W]
- Face and control points every 0.5 s; hands, feet, objects passing through each other.
- Car lights frame by frame: generators add pulsing orange turn signals at the front corners; measuring the brightest pixels shows nothing because the headlights are saturated. Look at orange at the front corners and at the rear lights in the first frames.
- Clones in a crowd, duplicates in the last seconds; glows nobody asked for (chalk, cassette windows, lettering); background morphing, cars appearing from nowhere.
- A file from someone else: check the frames, not the name (once a folder held another clip under the right name). Compare its first frame with the approved start frame.

When not to rescue: a changed face, costume or prop, or impossible anatomy is regenerated (💸 with approval), never masked; the editing page, section 8.4.

## 8. Notes, costs and organisation

- Client notes, frozen approvals, a note that comes back twice, the third attempt: [music-video editing](music-video-editing.md#111-client-notes-w) section 11.1. A note about a frame or a clip goes back to its stage's owner, and the stages after it are checked again.
- Before every paid step, the user's approval with the amount; never "a try", never a retry without approval. A frame before a clip. The most expensive things are mistakes: a clip from an unapproved frame, a guessed end position, details caught at the end. [W]
- One session or thread runs the edit; two editing sessions split versions. One paid step at a time. [W]
- A project log with every decision, cost and generation ID, so work resumes after a break without asking the owner again. Approved files in one folder, working and rejected ones in another; only approved files go to the shared drive, named consistently (`2.1 <character> <action>.mp4`). Clean up intermediate files after each approved stage: video fills a working disk fast. [W]
- Previews for the client at the resolution and watermark the user chooses; internal previews at the clips' native quality (people in the background at low resolution look poor and mislead the review). A fix is shown as a short excerpt with context. [W]
- A vertical teaser or cutdown (9:16) is its own edit: reframe each shot, keep titles in the platform's safe zones, a hook in the first second; lyric subtitles (SRT for YouTube, burned-in for social) go through FrameCut's captions.
- Rights: who uploads the film and whether the song is registered with a content-identification system is the user's question to answer before publishing ([Audio Production](../../audio-production-director/SKILL.md)).

## 9. Checklists

**Project start**
```
[ ] Song master saved, checksum recorded
[ ] Tempo on the whole song, drift under 5 ms in 20 s windows
[ ] Downbeat checked with a metronome
[ ] Section map + bass accent map
[ ] Format, length, platform, resolution
[ ] Dance and realism level agreed with the client
[ ] Look test on one or two frames approved
[ ] Generation budget and cost rules agreed
```

**Character or prop card**
```
[ ] White background, separate views, face close-up
[ ] Empty hands (props separate)
[ ] Real photos of the prop as reference
[ ] Period in every detail, no brand logos
[ ] Control-point list written
```

**Before generating a frame**
```
[ ] Planned action visible
[ ] Full reference set (face, views, prop, previous frame)
[ ] Prompt does not contradict the card
[ ] Initial state of lights and changing things
[ ] Continuity: side, gaze, moon, time of day
[ ] Crowd described person by person
[ ] End frame: from where, to where, which side
```

**Before a motion prompt**
```
[ ] Dance asynchronous, no shared accents (unless the brief asks for sync)
[ ] None of: sway, rock, gentle, slowly, elegantly
[ ] Motion from the first half second
[ ] Dance level as agreed
[ ] Camera described, no push-in nobody asked for
[ ] Generator chosen (dance/crowd versus prop/mechanics)
```

**After downloading a clip**
```
[ ] First 10 frames: sharpness, brightness, ghost
[ ] Generator sound stripped
[ ] Face and control points every 0.5 s
[ ] Hands, feet, passing through
[ ] Car lights frame by frame (turn signals)
[ ] Clones, glows, background morphing
[ ] First frame matches the start frame
```

Before EVERY preview and before the final: the delivery checklist of [music-video editing](music-video-editing.md#12-delivery-checklist) section 12.

## 10. Mistakes that already cost us

| Mistake | Who caught it | How to catch it yourself |
|---|---|---|
| Patches swapped and invisible in three shots | owner and client, at the end | control points in the card, checked in every frame and clip |
| Shot colours from different generators | owner | match from the first preview, a colour sheet |
| 126.15 instead of 126.00 BPM, cuts off the beat from 2:20 | client | tempo on the whole song + drift test |
| Cuts half a bar beside a strong bass hit | client | bass accent map |
| A character entering 0.33 s after the chorus kick | client | measure the kick, enter on it |
| An old repeat back after a rebuild | client | manual segments in the build script, version comparison |
| Hazy first frames of clips | owner | automatic sharpness check at the clip start |
| Turn signals on a car | owner | the lights frame by frame |
| Static or amateur dancing | owner, client | the motion wording, the dance level agreed at the start |
| Drill-like synchronised dancing | owner (many times) | the asynchrony rule before every prompt |
| Clones in a crowd | owner, client | each person described separately |
| Another clip under the right name | owner | check frames, not names |
| An end frame in five attempts | owner | the "from where, to where, which side" sentence |
| A costume detail fixed in code | owner ("terrible") | do not fix, regenerate |
| Motion control changed the face | owner | the face matters more than the motion |
| A shimmering title, no fade at the end | owner | the editing page, section 10.2 |
| A clip before the frame was approved | owner | the cost rule |
| Smoke or an ember generated instead of coded | owner | small details in code |
