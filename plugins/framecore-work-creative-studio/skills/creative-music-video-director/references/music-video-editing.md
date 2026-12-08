# Music-video editing from AI clips: compendium

Read this when a music video, lyric-led montage or beat-cut film is edited from generated (AI) clips, stock or camera footage over a fixed song. It is the editing half of a music video: the beat grid, shot length per section, cut placement, transitions, joins between AI clips, colour continuity, sync and the delivery checklist. Direction (concept, song-to-image logic, persona, motifs) stays with the music-video director; this page starts once a direction and a song master exist.

This file is shared byte-for-byte by FrameCut (`skills/framecut/references/music-video-editing.md`) and Creative Studio (`skills/creative-music-video-director/references/music-video-editing.md`), so each plugin works alone. Paths below are written as text with the owning plugin's name.

Version: 2 (2026-12-08). Research access date for all sources: 2026-12-08.

**Attribution.** Section 13b restates, in our own words, editing rules from Vidmoat Skills (`music-video-editor`, `music-montage`, `music-performance`) by Vidmoat Skills contributors, https://github.com/vidmoat/skills (reviewed at commit `ec2c2a944a2d4524d4b3affc6af315511946d6b5`), licensed under CC-BY-4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: translated, condensed, renumbered and merged with other sources; no Vidmoat text or code is copied. The Vidmoat name is used for attribution only and implies no endorsement. Everything else here is FrameCore Works' own synthesis of the sources listed in section 14.

## Evidence markers

- **[F]** fact: documentation, a study, or a number from arithmetic.
- **[P]** editors' practice: repeated across several independent sources, but craft, not science.
- **[W]** FrameCore Works conclusion or a lesson from our own edits.

Sources are numbered S1, S2… and graded in section 14. Treat [P] as a strong default and check it by eye; treat [W] as our house rule, which the user's brief can override.

---

## 0. One-page summary

1. The music is the spine. Lay the final master of the song and do not change it until the end. [P] S1
2. Compute the grid from a formula, never by adding frames. Every cut = the bar time from the formula, rounded to the nearest frame on its own. [F/W]
3. Change shots on the bar (beat 1); change scenes and places on a phrase boundary (4 or 8 bars). [P] S1, S3, S5
4. Cut density rises with energy: verse 2–4 bars, the build shortens (2 → 1 → ½ bar), the drop is fastest and carries the strongest frame. [P] S1–S5
5. Put the MOMENT OF ACTION on the bar (the foot lands, the head turns), not the first frame of the clip. [P] S4, S5
6. Hard cut by default. A dissolve only with a reason (time passing, dream, memory). A long dissolve between two AI clips shows two faces at once: avoid it. [P] S6, S9, S12
7. Cut in motion: movement carries the eye through the cut and hides the seam. [F] S10, S11 / [P] S8
8. An AI clip extended from a frame: find the frame where the next clip really starts and cut exactly there (section 8.2). [W]
9. Colour: first match the clips to each other, then one look over everything, grain last. [F] S14, S15 / [P] S16
10. Before delivery, watch the exported file, not the timeline (checklist in section 12). [P] FrameCut

---

## 1. Foundation: the music grid

**Rules**
- Lock one version of the song: the same file from the first cut to the last. If a new mix arrives, even shifted by a few frames at the start, every beat cut drifts. [P] S1
- Listen three times without picture: sections, then pulse, then signature sounds (drum fills, vocal entries, the silence before a drop). Write them down as a timed map. [P] S5
- Beat detection makes mistakes: double or half tempo, a downbeat shifted by one beat. Check with a metronome: a strong click on every downbeat must hit the kick drum through the whole song. [P] S7, FrameCut: `references/editor-craft.md`
- Pop and electronic music: 4 beats per bar, phrases of 4, 8 or 16 bars. [P] S3, S5, S8

**Arithmetic** [F]
- 1 beat = 60 / BPM seconds; 1 bar = 4 beats.
- Compute each cut time WITH THE FORMULA for that bar, for example `bar n start = offset + (n − 1) × bar length`, then round to a frame. Do not add "47 frames, 48 frames…" by hand: the rounding error accumulates (at 126 BPM and 25 fps a bar is 47.56 frames; after 20 bars the drift is about 0.4 s, clearly off the beat). [F/W]

FrameCut: the `beats` operation gives the grid; check its downbeat and tempo as above before cutting to it.

---

## 2. Shot length by tempo and section

| Section | What the edit does | Shot (bars) |
|---|---|---|
| Intro | builds the world, long frames | 2–4, even 8 |
| Verse | holds, cuts at phrase ends, gives the lyric room | 2–4 |
| Pre-chorus / build | shortens step by step | 2 → 1 → ½ |
| Chorus / drop | strongest frames, fastest, on the downbeat | 1 (short runs of ½) |
| Bridge / break | change of texture: another place, slow motion, a long frame | 2–4 |
| Outro | slows down, a closing frame | 4+ |

Sources: S1 (section table), S3 and S4 (tempo tables), S5 (bar formula). All [P].

**Refinements**
- Cutting on every beat for the whole song tires the viewer within seconds. Every-beat cutting only briefly, at the peak of the drop (4–8 beats). [P] S2, S5, S8
- A constant cutting rate, even a fast one, reads flat because the viewer adapts within seconds. Energy comes from a CHANGE of rate at a section boundary. [P] S8
- Vary the pattern, for example 4 shots of 1 bar, 1 of 2 bars, 2 of half a bar. [P] S5
- Before the drop, keep everything slightly longer than needed so the drop is earned. The strongest cut of the film is the first downbeat of the drop. [P] S8
- A drum fill before a section: hold the shot through the fill and cut on the downbeat after it. A cut in the middle of the fill wastes the tension. [P] S8
- Do not cut in the middle of a sung line while the singer is in frame: move the cut to the start or end of the line. [P] S7

---

## 3. Cutting on the bar and on the phrase

- A shot on the downbeat = strong, tight. The default in the chorus and drop. [P] S1, S7
- A cut on the off-beat ("and") or just before the beat = looser, syncopated, pulls the eye forward. Good in a verse. [P] S1, S5
- Counter-rhythm: cuts between beats build tension that resolves on the next downbeat. [P] S2
- **1–3 frames early.** Many editors place the cut 1–2 frames before the beat, because late picture reads as sloppy and slightly early picture reads as punch. A practitioners' rule, not a study result; check by eye (one measured example in section 13a). [P] S2, S5
- **Movement inside the frame is rhythm too.** A hand strike, a head turn or a light switching on at the downbeat reads like a cut without one. It lets long shots keep the pulse. [P] S8
- Big changes (new place, time of day, new character, palette change) only at a section boundary. [P] S3, S7, S12

---

## 4. Hard cut or dissolve

| Transition | Meaning | Length |
|---|---|---|
| Hard cut | default, continuous time | 0 |
| Short dissolve ("soft cut") | softens a small jump within a scene | 3–15 frames |
| Dissolve | time passing, memory, dream | 1–2 s (longer = more time passed) |
| Fade to / from black or white | end of a chapter | 0.5–1.5 s |
| Whip pan | energy, change of place in the direction of motion | 6–12 frames |
| 1–2 frame flash | impact, hides a small mismatch | 1–2 frames |

Sources: FrameCut: `references/editor-craft.md` (lengths), S10/S13 (meaning of dissolves), S12 (flash, whip pan). Meanings [F] (film theory), lengths [P].

- About 95% of joins in a feature film are cuts. [F] S10 (Cutting 2005, cited in Magliano & Zacks 2011)
- A dissolve signals a gap in time; used automatically between scenes it creates a false pause. [F] S10, S13 (Reisz & Millar)
- AI clips: two semi-transparent generated images expose every difference between them. A short cut or a short dip reads cleaner. [P] S9, S12
- A dissolve across a moment of face drift = two different faces at once. Never. [P] FrameCut: `references/mixed-source-footage.md`
- Every stylised transition (whip, zoom, glitch) lands on the beat and carries a sound (whoosh, hit). [P] FrameCut: `references/editor-craft.md`
- **Our rule** [W]: between clips from the same chain (clip B generated from a frame of clip A), 2–4 frames of dissolve at the matched frame work well (3 frames in the edit the lesson in 8.2 comes from).

---

## 5. Cutting on motion and match cuts

- **Cut on action:** end shot A in the middle of a movement, start shot B at the same moment of that movement. The eye follows the movement, not the cut. [F] S11 (Smith & Henderson 2008: viewers missed a large share of cuts on action), S10, S17
- **Graphic match cut:** shape, colour or position similar on both sides (a round lamp → a record). [F] S13, S17
- **Eyeline match:** a character looks off frame → what they look at. [F] S17
- Murch's priorities for a cut: emotion 51%, story 22%, rhythm 10%, eye-trace 7%, two-dimensional screen plane 6%, three-dimensional space 4%. When something has to give, give from the bottom. [F, a practitioner's theory] S18
- Eye-trace: put the important point of frame B near where the eye was in frame A. A big jump of attention across the screen reads as a jolt. [P] S18
- Screen direction: exit frame right → enter the next frame from the left. When that is impossible, insert a neutral frame (a detail, a wide shot). [P] S20, S21
- The same shot size twice in a row = a jump cut. Change shot size (wide → medium → close-up); the change hides small mismatches because the viewer expects a new image. [P] S12, S20

---

## 6. Repeated motifs

- A motif (object, gesture, frame, colour) earns its place when the viewer notices it and when its return changes the reading. Not the number of appearances, the change. [P] Creative Studio: `skills/creative-music-video-director/references/persona-performance-motifs.md`
- Repeat a motif at the same points of the song (for example every return on the same part of the phrase): the viewer learns the film's rhythm. [W]
- First and last frame rhyme: close on an image that answers the opening. [W]
- The same frame can return in each chorus; only the light, the state of an object or the intensity of the performance changes. Repetition is a choice, not a lack of ideas. [P] Creative Studio: `skills/creative-music-video-director/SKILL.md`

---

## 7. Rhythm in the build and the drop

- Build: shorten shots step by step (2 bars → 1 → ½), tighten shot sizes, speed up camera movement. [P] S2, S3, S5
- The last half bar before the drop: you may hold (stillness in the picture = tension) or give one "suspended" frame. [P] S5, S8
- Drop: the strongest frame on the first downbeat, then a short run of fast cuts, then perhaps one wide frame held for a bar or two as a breath. [P] S5, S8 (another school in 13b, rule 4)
- Speed ramp: accelerate between beats, normal speed on the beat where the action lands. [P] S4
- Effects (flash, zoom) sparingly. Test: switch the effects off and watch with the music. If it is not exciting without them, the problem is the shot selection. [P] S6

---

## 8. Working with AI clips

### 8.1 Choosing the clean range
- Watch every clip at normal speed and frame by frame. Mark where face drift, background "swimming" or morphing starts. Take what comes before. [P] FrameCut: `references/mixed-source-footage.md`
- In one documented AI-clip production, on average 5 s of each 15 s clip were used and 41 of 164 clips made the film (about 25%). [P, one source, a tool vendor] S19
- The start and end of a clip are often unstable: the first 2 frames of an extension are often wrong, and the tail can fall apart (one practitioner trimmed about 10 frames from the end of each Veo clip). [P] S19, S22
- **Our rule** [W]: at 126 BPM a 3.8 s clip = 2 bars, 7.6 s = 4 bars. Motion must begin within the first 0.5 s, because a dead start kills a cut on the downbeat. If a clip has a dead start, trim it by that time and choose the cut time so the moment of action falls on the bar.

### 8.2 Joining clips from one chain
(extensions, where the start frame of a clip is a frame from the previous one)
- **Lesson from an AI-clip film edit (2026-12)** [W]: the jumps came from the next clip starting at a frame 0.4–1.8 s BEFORE the end of the previous one, not at its last frame. Assuming "end of A = start of B" gives a jump backwards. Procedure:
  1. Take the first frame of clip B.
  2. Find the most similar frame in roughly the last 5 s of clip A (smallest image difference; compare several first frames of B, for example 12).
  3. Cut A exactly at that frame and start B at the matched frame.
  4. 2–4 frames of dissolve on the seam.
  5. Colour must match across the join (section 9).
- Do not trim heads and tails of chained clips by eye: every trim must hit the matched frame. [W] (same lesson, first cut of that edit)
- Other tools generate an overlap at the join: stack the clips and choose the transition point (for example from the 3rd frame). [P] S19
- Chains inherit errors: every few shots return to the approved start frame instead of extending forever. [P] S12

None of the reviewed music-video skills or repositories (13c) covers joining frame-extended AI clips; this lesson is our own.

### 8.3 Hiding seams
- Cut in motion (camera or character): movement draws the eye away from artefacts. A still frame between two movements is the worst case. [P] S19
- Insert: a detail, a hand, a prop, a neon sign, rain on glass. A bridge between shots that do not match. [P] S12, S20
- Occlusion: something in the foreground covers the frame for a moment. [P] S20
- Sound leads: the next scene's sound early (J-cut) or the previous scene's sound longer (L-cut). [P] S20, FrameCut
- A 1–2 frame flash on a hit. [P] S12

### 8.4 When not to rescue in the edit
- A changed face, costume or prop, or impossible anatomy: regenerate (with the cost approved by the user), do not mask. [P] S20
- [W] A delivered generated clip is not repaired with patches and masks; code only ADDS on top (titles, grain, overlays); a defect that cannot be fixed is shown to the user and named.

### 8.5 Retiming
- Slowing AI clips down "to fill time" amplifies deformation; trim a shorter range instead. [P] FrameCut: `references/mixed-source-footage.md`
- Exception: retiming a dance clip so the movement hits the beat is our rule (section 10). Speeding up is safer than slowing down (no invented frames). [W]
- When needed, optical flow gives the smoothest motion but can melt hands and edges; check frames at 100%. [F] S23 (Adobe), [P] S20
- 60 fps smoothness: interpolate (for example RIFE) per shot, never across cuts. [W]
- 24 fps clips on a 25 or 30 fps timeline judder; run the timeline at the clips' rate and confirm it with `ffprobe` on the first clip. [P] FrameCut, S24

---

## 9. Colour and grain continuity

Order (most important first):
1. **Balance** each clip: exposure and white balance (lift/gamma/gain, curves). [P] S16, S20
2. **Match clips to a reference clip:** Premiere Color Match in Comparison View (with face detection, weighting skin tone) [F] S14; DaVinci Resolve Shot Match and clip groups [F] S12 (citing the Resolve documentation).
3. **One look over everything** (timeline level, timeline node or an adjustment layer). [F] S15, S16
4. **Texture last:** grain, VHS, vignette. Grain sharpens, so it comes after softening. [P] S16, S25

- Even a 1% colour difference between stitched clips shows on a still subject. [P, one source] S19
- AI clips drift darker or cooler along a chain: the correction must change smoothly and match at every clip boundary, not jump clip by clip. [W] (same lesson as 8.2)
- A colour shift (for example a warmer chorus) only at a section boundary, where it reads as a choice. [P] S12
- Grain should be "barely visible": set it, then pull back about 10%. [P] S25. Animated grain (new in every frame). [F] S15
- Grain and VHS as ONE layer over the whole film, never per clip, or the grain jumps at cuts. After AI upscaling, add it again. [W/P]

**1980s VHS look** [P] S26, S27, S28
- Chroma bleed: blur only the colour (U/V channels in YUV), not the detail. Blurring everything looks out of focus, not like tape.
- Lower the resolution / soften first, then add damage. Scan lines on a sharp image look fake.
- Colour: slightly desaturated, lifted blacks, a warm or magenta cast.
- Tracking errors and dropouts very rarely, best on hits; scan lines become annoying over time.
- Resolve: Analog Damage (Old VHS preset) in the Studio edition [F] S15; by hand in the free edition [P] S28.
- Authentic VHS is 4:3; 16:9 is an anachronism. [P] S26, S27. [W] Keep the delivery format the brief fixes (often 16:9 Full HD for YouTube) and make the "VHS style" with texture and colour; changing the aspect ratio is the user's decision.

---

## 10. Sound and sync

- In a music video the soundtrack is the song: no sound from the AI clips (muted or replaced). [W], [P] FrameCut
- Perception limits for offset: viewers detect sound about 45 ms early or 125 ms late, and accept up to about 90 ms early / 185 ms late. [F] ITU-R BT.1359 (cited in FrameCut: `references/mixed-source-footage.md`). At 25 fps one frame = 40 ms: keep lip movement, a dance step or a drum hit within ±1 frame.
- **Studio rule (2026-12-08): dance tempo is set in the edit, not in the prompts.** For every clip with dancing: measure the rhythm of the movement (bounces, steps), speed the clip up or slow it down so it matches the song's tempo, and put the movement accent (bottom of the bounce, the step) on the beat. It must look as if the character hears this music. [W] Example: a dance at about 104 BPM cut to 126 BPM = a speed-up of ×1.208. After retiming, check hands and feet at 100%.
- The music never fades out mid-phrase: the end of the song lands on the last frame. [P] FrameCut: the `backtime-music` operation
- Delivery loudness for online platforms: −14 LUFS integrated, true peak below −1 dBTP, unless the brief or platform says otherwise. [W]

---

## 11. Beginner mistakes

1. Cutting on every beat for the whole song. [P] S5, S8
2. A constant cutting rate with no change between sections. [P] S8
3. The first frame of a clip on the beat instead of the moment of action. [P] S4
4. A grid built by summing frames (drift). [F/W]
5. A wrong downbeat from automatic detection (shifted by a beat) or double tempo. [P] S7
6. Dissolves everywhere, especially between AI clips. [P] S9, S12, S13
7. Assuming a chained clip starts at the last frame of the previous one. [W]
8. Keeping an AI clip past its drift point. [P] FrameCut
9. Slowing an AI clip to fill time. [P]
10. Grading each clip with its own look instead of matching + one look. [P] S16, FrameCut
11. Grain or VHS per clip (it jumps at cuts). [W]
12. Effects instead of good shots. [P] S6
13. A new mix of the song in the middle of the edit. [P] S1
14. Judging on the timeline instead of the exported file. [P]

---

## 12. Delivery checklist

**Music and rhythm**
- [ ] The same song master from start to end.
- [ ] Grid checked with a metronome on the downbeat.
- [ ] Scene changes on phrase boundaries; the drop on the first downbeat of the drop.
- [ ] Cutting rate changes with the section.
- [ ] Dance steps and hits within ±1 frame of the beat.
- [ ] Every cut within ±1 frame of its grid mark (or deliberately off the beat), and the number of cuts per chorus matches the plan (13b, rule 16).

**Joins**
- [ ] Every join between chained clips at its matched frame (no jump backwards).
- [ ] No dead starts (motion within the first 0.5 s of a shot).
- [ ] No shot runs past its drift point.
- [ ] Screen direction and eyelines consistent.
- [ ] No dissolve across face drift.

**Characters and world**
- [ ] Face, costume and props match the character cards.
- [ ] The same time of day and light direction within a scene.

**Colour**
- [ ] No colour jump at any cut (compare the frames on both sides).
- [ ] One look over the whole film; grain/VHS as a single, final layer.

**File** (the exported file, not the timeline)
- [ ] Resolution and aspect ratio as the brief says (for example 1920×1080, 16:9).
- [ ] Constant frame rate, no dropped frames.
- [ ] Frame sheets every 0.5 s plus every frame within ±0.5 s of a cut reviewed (FrameCut: the `qa-frames` operation): black, frozen, flash frames, jumps.
- [ ] No more than 3 flashes per second.
- [ ] Sound: −14 LUFS, true peak below −1 dBTP (or the brief's target), no clip sound, the song ends with the picture.
- [ ] Watched in full at normal speed, on headphones. Say plainly what was not watched or heard.

---

## 13a. What the research says

- **Cuts on the downbeat are liked more.** Viewers rated the same shots cut on the accented beat of the bar as more pleasant than a version cut off the beat, even when they did not consciously notice the difference. [F] S29
- **On-beat and off-beat cuts work differently on attention.** A study measuring viewer response: both are tools (the first orders, the second unsettles); there is no single "correct" version. [F] S30
- **In real music videos** (548 official clips): shot lengths line up with the beat length in about 2/3 of the clips and with the bar in about 1/5; rarely with a whole phrase. Cut density changes with the song's sections (for example sparse in the verse, dense in the chorus). Editors interviewed: sync matters most at emotional peaks; an off-beat cut "surprises". [F] S31
- **Cutting just BEFORE the downbeat** was measured in one real video (systematic cuts ahead of the downbeat from a point in the second half). It supports the 1–2 frames early practice, as one example, not a law. [F] S31
- **Sync tolerance is larger for music than for speech:** viewers detect an audio/picture offset less in music than in speech or simple actions (a hit). Slightly late sound is perceived as better synced than early sound. [F] S32, S33
  → [W] Picture may lead sound by 1–2 frames, never the other way round. Keep lips and hits (a foot, a ball on a board) within ±1 frame: these are the "simple actions" where viewers catch an offset most easily.
- **A model of concert cuts:** professional editors' cuts follow repeatable patterns relative to the bar grid, and these can be modelled; viewers preferred such cuts to random ones. [F] S34

## 13b. Rules from published music-video skills

Restated from the comparison of published music-video editing skills (13c). All [P]: written-down practitioner knowledge, not research. Rules from S35 and S36 are adapted from Vidmoat Skills under CC-BY-4.0 (see the attribution at the top).

1. **Frames per beat are computed, not tapped.** Frames per beat = (60 ÷ BPM) × fps. With a fraction (for example 100 BPM at 24 fps = 14.4), beats alternate between 14 and 15 frames. Hand-tapped markers drift. S35
2. **Without a reliable tempo, do not fake sync.** If analysis finds no steady beat, cut on action and do not claim the edit is "on the beat". A guessed grid is worse than none. S35
3. **Do not change the idea mid-phrase.** An edit that switches ideas in the middle of a phrase grates, even when every cut is on a beat. S35
4. **Contrast at the drop: two schools.** (a) the fastest cutting on the drop (section 7); (b) ONE shot through the whole phrase of the drop, because the breath gives meaning to the density before it. Choose deliberately for each drop. S35, S36
5. **Flash, whip and strobe on the snare**, not scattered. S35
6. **No dissolves in the chorus.** S35
7. **End on the last beat**, not a fade on a held note. S35, S36
8. **One transition style repeated on the beat** reads as intent; a different one at every cut looks like a template demo. S36
9. **Accent every hit = accent none.** Accent only the biggest hits. S36
10. **Change the style on the frame that CONTAINS the hit** (round down, not to the nearest frame). Snap analysed beats to real transients (within 60 ms). S37
11. **Coherence beats parameters.** Many mismatched clips stitched on beats look like chaos, even with a shared motif. If the material clashes, change the structure and say so. S37
12. **One effects language per film**, growing with the song; random one-off effects read as chaos. S37
13. **Do not repeat the same scene within about 30 s** (viewers notice); do not split one detected shot into pieces. S38
14. **Plan before render:** the emotional arc, cuts per section and a cut list against the lyrics for approval; then an automatic check (for example that the same clip range is not used twice). S38
15. **Client notes → a concrete time window.** "The word doesn't hit" = check the entry frame and the visual peak at that word; "the chorus feels like the verse" = change one variable of space or emotion (for example close-up → wide); "ugly, the colour breaks" = compare the last frame of the previous shot, the middle of this one and the first frame of the next. S39
16. **Acceptance test** (added to section 12): every cut within ±1 frame of its marker (or deliberately off the beat), and the number of cuts in the chorus matches the plan. S35

## 13c. Reviewed skills and repositories (2026-12-08)

A dated snapshot (licences from the repositories; nothing installed or run). Adding any of these to a FrameCore Works plugin or catalog goes through that repository's own review rules.

| Repository | What it does | Licence | Assessment |
|---|---|---|---|
| [vidmoat/skills](https://github.com/vidmoat/skills) | instruction skills: music-video-editor, music-montage, pacing, j-l-cuts, seamless-loop | prose CC-BY-4.0, code Apache-2.0 | Best-written music-video craft (grid, phrases, acceptance tests); rules restated in 13b with attribution. |
| [guigulaoshi/music-video-director-skill](https://github.com/guigulaoshi/music-video-director-skill) | skill + CLI: song and scene analysis, cut plan for approval, checks, render | MIT | Ideas used: a cut plan against the lyrics for approval and validation before render. Downloads from YouTube, which we do not need. |
| [BusyBee3333/viral-video-edit-skills](https://github.com/BusyBee3333/viral-video-edit-skills) | ten "laws" of short music edits, transient cutting, grading, QC | MIT | Ideas used (laws 2–5 and 9). Aimed at vertical shorts; some scripts macOS-only. |
| [chanlyccc/VibeFilming](https://github.com/chanlyccc/VibeFilming) | music-video director agent with paid generation APIs and a revision skill | MIT | Study only (very new, large app); its "client note → fix" table informs 13b rule 15. |
| [ZiadAbdelkarim/beat-synced-edit](https://github.com/ZiadAbdelkarim/beat-synced-edit) | Python/ffmpeg auto-edit from one source | MIT | Skipped: an auto-editor, while we plan shots. |
| [ecliptic-ai/skills](https://github.com/ecliptic-ai/skills) | beat montages with Gemini + FFmpeg | MIT | Skipped: needs a paid API key and uploads footage. |
| [Merserk/BeatSync-Engine](https://github.com/Merserk/BeatSync-Engine) | Windows auto music-video app | GPL-3.0 | Skipped: GPL, Windows only. |
| [330312/beat-sync-video-editor](https://github.com/330312/beat-sync-video-editor) | Codex skill: beat and lyric map for approval | no licence | Skipped (no licence); idea only: `/` in the lyric sheet marks a new shot. |

Conclusion [W]: install nothing. FrameCut already has beat analysis (`beats`), song backtiming (`backtime-music`), frame QA around cuts (`qa-frames`) and a storyboard for approval; the missing piece was written music-video rules, which this page supplies.

---

## 14. Sources and reliability

Scale: A = research or manufacturer documentation; B = recognised practitioner or textbook; C = practitioner or tool blog (consistent with others); D = single source, often vendor marketing. Accessed 2026-12-08.

| # | Source | Grade |
|---|---|---|
| S1 | Hanna Eng, "How to Edit a Music Video" — https://www.hanna-eng.com/guides/monter-un-clip-musical | C |
| S2 | Kudoflix, "How to Cut to the Beat" — https://kudoflix.com/blog/2026/10/27/cut-to-the-beat/ | C |
| S3 | VDOAPP, "Beat sync editing" — https://vdoapp.com/guides/beat-sync-editing | C |
| S4 | Umbrella Creators, "Edit video to the beat" — https://umbrellacreators.com/blog/how-to-edit-video-to-the-beat-of-music | C |
| S5 | Mixider, "Cut video on the beat" — https://mixider.com/blog/how-to-cut-video-on-the-beat | C |
| S6 | Image Studio, "Music Video Editing Workflow" — https://imagestudio.com/editorial/post/music-video-editing-workflow | C |
| S7 | EasyVid, "Sync a music video to the beat" — https://easyvid.app/blog/sync-music-video-to-the-beat | C |
| S8 | Beatmotion, "Cut a music video to the beat (with the maths)" — https://beatmotion.io/blog/cut-music-video-to-the-beat | C |
| S9 | Soundverse, "Coherence of AI video sequences" — https://www.soundverse.ai/blog/article/how-to-improve-coherence-ai-video-sequences | C |
| S10 | Magliano & Zacks 2011, Cognitive Science — https://onlinelibrary.wiley.com/doi/10.1111/j.1551-6709.2011.01202.x | A |
| S11 | Smith & Henderson 2008, "Edit Blindness", Journal of Eye Movement Research — https://www.mdpi.com/1995-8692/2/2/11 | A |
| S12 | Soundverse (as S9) with its citation of the Resolve documentation on Shot Match; whip pan, flash | C |
| S13 | Reisz & Millar, "The Technique of Film Editing" — https://eclass.asfa.gr/modules/document/file.php/DIGITALARTS121/%5BKarel_Reisz%2C_GAVIN_MILLAR%5D_Technique_of_Film_Editting.pdf | B |
| S14 | Adobe, "Match color between shots" — https://helpx.adobe.com/premiere/desktop/correct-color/add-color-effects/match-color-between-shots.html | A |
| S15 | Blackmagic Design, Colorist Guide to DaVinci Resolve 20 — https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-20-Colorist-Guide.pdf | A |
| S16 | Frame.io, "How a Pro Colorist Uses Film Grain" — https://blog.frame.io/2023/08/14/how-a-pro-colorist-uses-film-grain | B |
| S17 | Yale Film Analysis, "Editing" — https://filmanalysis.yale.edu/editing | B |
| S18 | Walter Murch, "In the Blink of an Eye" (excerpt) — https://ccrma.stanford.edu/courses/32n/Walter_Murch_Blink.pdf | B |
| S19 | invideo, "Edit AI clips into a short film in Premiere" — https://invideo.io/faq/how-do-you-edit-ai-generated-video-clips-into-a-short | D (vendor; numbers from one production) |
| S20 | QuestStudio, "Edit AI video clips without continuity breaks" — https://queststudio.io/blog/how-to-edit-ai-video-clips-together and Elser AI — https://www.elser.ai/blog/how-to-edit-and-assemble-ai-video-scenes-in-elser-ai | C/D |
| S21 | XMA Media, "Make AI videos longer" — https://www.xmamedia.ai/blog/how-to-make-ai-videos-longer | C |
| S22 | AI Video School (Glasp video summary) — https://glasp.co/youtube/31GR1pXlB1g | C |
| S23 | Adobe, "Time interpolation methods" — https://helpx.adobe.com/premiere/desktop/edit-projects/change-clip-speed/apply-time-interpolation-methods-to-adjust-clip-speed.html | A |
| S24 | Loopdesk, "Stitch AI-generated clips" — https://loopdesk.ai/blog/how-to-stitch-ai-generated-clips | C |
| S25 | Noam Kroll, "Make digital footage look like film" — https://noamkroll.com/how-to-make-your-digital-footage-look-like-film-in-post-production | B |
| S26 | davinciresolve21.com, "VHS look in Resolve" — https://davinciresolve21.com/blog/davinci-resolve-how-to-create-a-vhs-retro-look | C |
| S27 | Noam Kroll, "VHS look in post" — https://noamkroll.com/how-to-create-a-vhs-look-in-post-tutorial-free-vhs-texture-download | B |
| S28 | Onset Engine, "VHS effect without plugins" — https://onsetengine.com/guides/add-vhs-retro-effects-without-plugins | C |
| S29 | "Subliminal audio-visual temporal congruency in music videos enhances perceptual pleasure", Neuroscience Letters 2022 — https://www.sciencedirect.com/science/article/pii/S030439402200180X | A |
| S30 | "On-Beat/Off-Beat", Projections 15(1) 2021 — https://www.berghahnjournals.com/view/journals/projections/15/1/proj150103.xml | A (abstract read) |
| S31 | "Is there a language of music-video clips?", ISMIR 2021 — https://arxiv.org/abs/2108.00970 | A |
| S32 | Vatakis & Spence 2006, Brain Research — https://www.sciencedirect.com/science/article/abs/pii/S0006899306015903 | A |
| S33 | "Perceived Asynchrony of Rhythmic Stimuli…", CHI 2025 — https://dl.acm.org/doi/full/10.1145/3706598.3713152 | A |
| S34 | Roininen et al. 2016, "Modeling the timing of cuts in automatic editing of concert videos" — https://link.springer.com/article/10.1007/s11042-016-3304-7 | A (abstract read) |
| S35 | Vidmoat Skills, `music-video-editor` — https://github.com/vidmoat/skills/blob/main/skills/vidmoat/music-video-editor/SKILL.md | C (CC-BY-4.0) |
| S36 | Vidmoat Skills, `music-montage` and `music-performance` — https://github.com/vidmoat/skills/blob/main/skills/vidmoat/music-montage/SKILL.md | C (CC-BY-4.0) |
| S37 | BusyBee3333, viral-video-edits `SKILL.md` — https://github.com/BusyBee3333/viral-video-edit-skills | C |
| S38 | guigulaoshi, music-video-director-skill — https://github.com/guigulaoshi/music-video-director-skill | C |
| S39 | chanlyccc, VibeFilming `vf2-mv-revision` — https://github.com/chanlyccc/VibeFilming/blob/main/skills/vf2-mv-revision/SKILL.md | C/D (very new) |
| — | Tim J. Smith, "An Attentional Theory of Continuity Editing" (2006) — https://era.ed.ac.uk/bitstream/handle/1842/1076/smith_ATOCE_0506.pdf | A (background to section 5) |
| — | FrameCut: `references/editor-craft.md`, `references/mixed-source-footage.md` (with links to ITU-R BT.1359) | B |

**Limits of this research**
- Rules on shot length are mostly practice (C). Some now rest on research (A): downbeat cuts are liked more (S29), cut density changes with the section (S31), late sound is tolerated better than early sound (S33). "1–2 frames before the beat" has only one measured example (S31), so still check it by eye.
- Two studies (S30, S34) were read as abstracts only (full text paywalled).
- The share of AI clips used (S19) comes from a tool vendor and a single production.
- A generator's delivery frame rate is not assumed: check it with `ffprobe` on the first clip.
- The films in the sources were not watched; this page relies on the sources' text.
