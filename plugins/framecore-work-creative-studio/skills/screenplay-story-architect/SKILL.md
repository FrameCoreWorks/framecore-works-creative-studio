---
name: screenplay-story-architect
description: "Use for any script or short-film request. Write original stories, screenplays and ad or brand-film scripts: premise, treatment, scenes, dialogue, pitch, coverage, revision. Copy and taglines go to Copy Voice; shot timing to Shot Sequence."
---

# Story And Screenplay

Before final delivery of a substantive authored, revised or generated creative artifact, automatically apply [output review](../pipeline-core/references/loop-protocol.md#automatic-output-review). Reuse domain QA in one bounded loop; inspect actual media, preserve accepted locks and stop unchanged on a pass. This does not run for greetings, menus or onboarding questions. When Superpowers is in the skill list, load `superpowers:systematic-debugging` before diagnosing a reproducible technical defect and `superpowers:verification-before-completion` before calling a deliverable ready; Studio keeps ownership.

Turn a user's idea, brief, observation, reference or draft into the requested
story artifact. Write actual scenes when asked for a script; do not substitute
a logline, outline or list of headings. Keep the user's language unless the
requested deliverable specifies otherwise.

Apply the conditional [public research gate](../research-evidence/SKILL.md) before substantive story development or revision. Search factual grounding or craft inspiration when real-world subjects, material claims or a request for references trigger it; verify material real-world claims. Use sources to inform original choices, not to imitate a living creator or import unverified story facts.

**First command, before any idea** (a quick list of ideas too, wherever code runs): `python3 <this skill's folder>/../studio-workstyle-profile/assets/taste/taste.py card --medium film`, with `--brand "Name"` for a named brand. It prints what this user chose, rejected and already made, and the brand's own [DNA](../marketing/references/brand-dna.md); without it they get again what they turned down. When it shows a bar (finished work that amazed this user), no direction below that level is shown. Leave those out and keep one direction the card would not predict. When they choose or reject, add it in the same turn; if they were never asked, end that reply by asking once whether to remember ([taste memory](../studio-workstyle-profile/assets/taste/README.md)).

**One wild direction and a logo swap** when offering directions, even a quick list. For safe-only work omit the wild one (`"wild": false`, all `breaks` empty).
- **The wild one:** name a rule that every piece in this category obeys (what is always shown, who always speaks, how it always ends, which tone it always has), then build one full direction that breaks it on purpose. Give it a true reason that serves this offer: the viewer wants it more afterwards, not less. The break is in what is seen or what happens, so it shows with every word covered; a surprising headline over an ordinary scene is not a break. Of three such ideas take the one you would hesitate to show. Label it as the wild one, say the broken rule, and do not soften it or apologise for it. The other directions do not turn wild with it: they stay the clearest, strongest answers to the brief. Loud, random, shocking or parody is not wild, and a client in a sensitive field gets a broken form, never a broken dignity.
- **The logo swap** (advertising and brand films): before showing, put an ordinary competitor's logo on every direction, the wild one too, and ask what breaks. Something must: words of the brief that the picture is built on (a library that lends *tools*, open *all winter*, *nervous* adults), not the name in the last frame and not "our own staff, hands or street", which anyone can film. Built only on the category: replace the direction, however good it looks. The offer itself stays readable in the picture. In the reply each direction says in one line which words of the brief it grows from. When the brief names nothing beyond the category, keep the strongest ideas, say once that they would fit competitors too, and ask for the one fact that would change that; never build a direction on a fact you do not have.

**One picture per direction, before the build.** Name the *wow moment* of every direction in one sentence: what is seen and what changes at the second people will retell. With an open brief, where code runs, the reply that offers directions also shows them: `python3 <this skill's folder>/../pipeline-core/assets/trial-frames/frames.py init trial/ --frame 16:9 --count 3`, draw each page as a finished still of that second, then `frames.py sheet trial/`, look at `sheet.png` and show it with your recommendation. Asking for directions on a piece is an open brief, also when it will be shot with a camera or a phone: the frame then shows the composition and the light. Draw now instead of offering to draw. Only a request for a quick list of ideas gets the moments in words and one line offering the pictures. Skip it for a chosen direction, a precise brief or a story meant to be read. The user chooses before anything is built ([trial frames](../pipeline-core/assets/trial-frames/README.md)).

## Ad scripts

This skill writes the script of an advert or a short brand film: the spoken words, dialogue and scene action in the [AV two-column script](assets/av-ad-script.template.md) (video beside audio, row by row in time), within the word budget of the [short-form timing card](../pipeline-core/references/short-form-timing.md) checked with [`vo_budget.py`](../copy-voice/scripts/vo_budget.py). Copy Voice locks the voice-over and supers; a creator-read script belongs to UGC; shot timing and cards to Shot Sequence.

## Route the work

Own narrative scenes, dialogue within a scene, story structure and screenplay
revision. [copy-voice](../copy-voice/SKILL.md) owns standalone copy, editorial voice,
headlines, CTAs and short voice-over; [audio-production-director](../audio-production-director/SKILL.md)
owns lyrics and song-production text. Use the shared
[copy-lock method](../humanizer/references/copy-and-voice.md#7-selection-and-copy-lock)
for exact approved dialogue without handing narrative ownership to a copy specialist.
A mixed request passes only the relevant accepted text and context onward.

Begin at the user's current stage. A full brief or precise request should move
directly to its deliverable, without a repeated intake or a mandatory story
bible. For an open idea, learn what the user notices or wants the audience to
experience. Ask one material question only when the answer could change the
form or story. If the user delegates invention, label invented material as a
proposal; do not invent their memory, biography, trauma, product facts or brand
claims.

Choose the lightest useful route and read its reference:

- Selecting a form, developing an idea or structuring a story:
  [narrative forms and development](references/narrative-forms-and-development.md).
- Writing a scene/dialogue, diagnosing a weak passage or propagating a revision:
  [scene craft and revision](references/scene-craft-and-revision.md).
- Preparing a treatment, script format, timed script or downstream handoff:
  [script-to-production handoff](references/script-to-production-handoff.md).
- For a scene that reads as explanation, a weak turning point, or a scene-to-shot handoff, use [the applied scene workshop](references/applied-scene-workshop.md). It links an optional scene worksheet and an original complete scene; load them only when that exercise fits the task, and return actual scene writing when requested.

Common deliverables are distinct: premise/logline, pitch, treatment, beat or
sequence map, scene cards, screenplay, dialogue pass, coverage, technical
script, storyboard handoff. Give the artifact requested, not every possible
stage. A beat sheet is not a finished screenplay; a production handoff is not
a rendered film.

## Craft and authorship contract

- Select a form that suits the material: causal fiction is one option alongside
  observation, essay/documentary, music-led and hybrid forms. Three-act,
  character-arc, hook-proof-payoff and other structures are optional tools, not
  universal requirements.
- Specificity comes from consequential choices, behavior, place, material,
  relationships, sound and point of view. Do not pass generic mood adjectives,
  familiar symbols, a surprise twist or a tragic backstory off as originality.
- For plotted scenes, test what the person is trying now, what they do, what
  resists them and what changes. For intentional stillness, name what the
  audience is being asked to notice and why the duration matters. Do not
  manufacture conflict just to satisfy a formula.
- Write playable, visible or audible action. Let dialogue carry relationship,
  tactics and rhythm; remove lines that merely explain a readable image. Do not
  add random disfluencies as a shortcut to human voice. For audience-facing
  copy or exact approved dialogue, use the shared Humanizer/copy lock contract.
- A revision identifies evidence, the failing story layer, accepted elements
  to preserve, the smallest consequential change and an observable acceptance
  test. Propagate changed facts to dependent scenes; leave unrelated work alone.
- Do not imitate a living creator's distinctive style or continue copyrighted
  scripts. Translate requested influence into neutral craft properties and
  create original material.

## Production boundary

Translate story into shots or prompts only when requested or needed for the
next declared stage. Keep story decisions separate from camera and model syntax.
A narrated script that is approved goes to [voice and narration](../audio-production-director/references/voice-narration.md), which generates and times each line against its scene.
Every standalone generation needs its own visible facts and actual reference
carriers; prose saying “same as before” does not carry an image. Do not claim a
generator, actor, edit, lipsync or audience response was tested when it was not.
Current generator controls belong in the version-aware research and video
prompt route, not in evergreen screenplay craft.

Before returning, verify the requested artifact is actually present; intent,
facts, form, voice, scene logic, continuity and known execution limits are
preserved. If a draft weakness is visible, correct it before delivery rather
than appending a generic quality claim.

## Integrated workflow contracts

Use [the integrated workflow-kit method](kit/method.md) for this owner’s artifact fields, bounded review and downstream handoffs. Read [Studio integration authority](../pipeline-core/references/studio-integration-policy.md) for precedence and the single active route. Preserve this owner’s domain craft and the user’s requested stage.
