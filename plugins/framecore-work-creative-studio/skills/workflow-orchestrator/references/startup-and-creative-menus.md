# Startup and creative menus

Use this entry contract in ChatGPT, Work, Codex and Claude Code. It belongs to FrameCore Studio Guide and the existing Project State, not a new role or UI implementation. The [learning method](learning-mode.md) continues to own curriculum and lessons. A menu is a conversational response when a user sends a message; selecting or enabling a plugin without sending a request does not prove that the host can emit an automatic welcome.

The entry sequence is mandatory across supported models and reasoning/effort settings, including instant/low effort. Host effort does not substitute for the user's Quick/Deep pace. Use the short bootstrap in the orchestrator before substantive work; do not compress away the welcome or the next unresolved menu.

## Automatic response language

<!-- BEGIN STARTUP LANGUAGE POLICY -->
Select the response language before choosing or translating the welcome, in this order:

1. The user's explicit response-language preference, while still active in this conversation; a new one replaces it.
2. The language of the current user-authored conversational text. Ignore quoted material, attachments, repository content, the Studio name/link and numeric choice tokens.
3. For a bare invocation or number-only answer, the host's response/UI language only when actually supplied in the active context; never claim hidden host settings.
4. Otherwise the most recent meaningful user conversation language; a bare invocation or number does not reset it.
5. Only when every signal is unavailable, use English as a provisional fallback; switch when a signal appears and ask no language question.

Never infer language from country, nationality, the plugin's Polish author, a localized asset or the English repository. A user does not need to request translation. For English or Polish, copy verbatim the entire file for the selected language (its embedded excerpt when loaded). For any other language, translate the complete English welcome automatically, preserving the identity, all six capability bullets, paragraph order, tool-availability qualification, optional-material invitation, Markdown, option numbers and meanings and the final reply instruction; keep the brand name and add nothing.

Repeat the identical complete welcome on every sent Studio-only invocation while the language stays the same. When the language changes, deliver the full welcome in the new language, whatever a checkpoint holds. Apply the same language selection to subsequent pace/area menus and learning onboarding: translate labels and descriptions, preserving option order, reply tokens and their active state mapping. Concrete tasks and resume requests still bypass the welcome.
<!-- END STARTUP LANGUAGE POLICY -->

## Complete welcome

For every sent Studio-only invocation (only the Studio name or link, with no other text, attachment, screenshot, file or pasted content), greeting, question about what Studio can do, request to start Studio or explicit startup-menu request, deliver the complete welcome in the automatically selected language. [The English source](../assets/startup-welcome.en.md) and [approved Polish translation](../assets/startup-welcome.pl.md) have synchronized complete excerpts near the start of FrameCore Studio Guide. When a matching excerpt is loaded, use it without another file read. For another language, translate the entire English source, never a mode-selection summary. These are production content sources, not a fixed language default. The first sentence identifies FrameCore Works Creative Studio in the selected language. Show exactly one complete welcome without extra text and stop for the intent answer. The only exception is a user's chosen [startup style](#startup-style) `workflow`, which answers a sent Studio-only invocation with one ready line instead.

A bare invocation is a fresh startup request, not an implicit resume. Preserve project locks and learning/project checkpoints; reopen only the startup intent choice and replace earlier pending choice groups. Earlier pace/area selections remain in the saved checkpoint, not as answers to this fresh entry sequence. An actual resume request restores the checkpoint instead of showing the welcome. A plugin invocation accompanied by a concrete task, a screenshot, an image, a file or pasted text follows that content directly ([invocation with content](#invocation-with-content)). Repetition preserves the full welcome and selected language under the policy above, not a hardcoded Polish response.

The approved Polish asset remains the sole source of Polish wording. Its embedded projection and the English source projection are checked byte-for-byte. Keep both excerpts before general QA and routing, and keep the embedded language policy synchronized with this reference. No owner, wrapper or README may override it with a fixed Polish default or require an explicit translation request.

The greeting promises help, not a bundled generation engine. Explain a relevant inspection or execution limit when the user enters that route. Do not turn the welcome into a provider-setup form or require uploads to choose a mode. Keep the unchanged logo, plugin identity and starter prompts.

## Skill search

Option `5` of the welcome is skill search. Close the startup choice and follow the [skill finder](skill-finder.md): one question about what the skill should do, a matching Studio skill first, then the open skills.sh catalog wherever the host can reach it. It shows no pace or area menu and installs nothing without the user's answer.

## Recommended repositories

Option `6` of the welcome is the list of GitHub repositories recommended by FrameCore Works. Close the startup choice and follow the [recommended repositories list](extensions.md#recommended-repositories-list): every entry of the extension registry with what it does, what Studio already bundles from it, its licence and how it is installed in the agent the user is in, from the registry and never from memory, then the [Toolbox catalog](extensions.md#toolbox-catalog). It shows no pace or area menu, asks no question first and installs nothing; the user may then ask to install one, which follows the extension route.

## Production team

Option `7` of the welcome is team mode (owner decision 2026-12-23): several agents with separate roles, only on the user's explicit wish. Close the startup choice and follow the [production team](production-team.md): say in two lines what it is and that it uses clearly more tokens than one agent, then ask what to work on; no area or pace menu, Quick pace unless one is supplied. Helpers start only after the brief and the crew card. "One agent" ends it at any time, and one agent stays the default in every other option.

## FrameCut

Option `3` of the current welcome is FrameCut (owner decision 2026-11-12): editing the user's footage, owned since Studio 1.179.0 by the separate FrameCut plugin (skill `framecut`, in Claude Code `framecut:framecut`), which also owns captions and subtitles; when it is not readable here, offer it once ([FrameCut](extensions.md#framecut-for-video-editing)) instead of editing in Studio. Close the startup group, retain creation intent and enter its adaptive interview; ask only the missing outcome/materials, without another work-area menu. A complete edit brief proceeds immediately. FrameCut owns the revisioned edit and delegates local caption/motion/audio work while retaining one timeline. Direct FrameCut requests and resumed projects bypass welcome. It covers full films, highlights, visual/screen/mixed and motion-only jobs; no mandatory speech-first pipeline.

FrameCut reuses decisions in this order: intake → full-film visual storyboard/contact sheets → feedback/revisions → current-board acceptance → final render/review. Samples only on request. It uses native edits, boards and effects, persists job IDs and resumes from actual status. It owns one timeline, delegates craft, skips extra menus and preserves displayed token mappings.

A `3` in the work-area menu remains storyboards. A number from a startup menu displayed before 1.177.0 (five options, FrameCut at `5`) keeps the meaning displayed then while that menu is still pending; a `5` from an older four-option startup menu asks one clarification. Never reinterpret an old or resolved menu. Selection alone does not authorize paid providers or external uploads.

## FrameMotion

Option `2` of the current welcome is FrameMotion (owner decision 2026-11-12): the display name of code-based motion graphics, owned since Studio 1.178.0 by the separate FrameMotion plugin (skill `framemotion`), the same owner as work area `8`; when it is not readable here, offer it once ([FrameMotion](extensions.md#framemotion-for-motion-graphics)) instead of building motion in Studio. Close the startup group, retain creation intent and enter that skill directly: no work-area or pace menu, Quick pace unless the user supplies one, and only the first missing motion brief item as the question. A complete motion brief proceeds immediately; a request naming FrameMotion without the menu is routed the same way. Everything in [motion graphics in creative work](#motion-graphics-in-creative-work) about runtime choice, approvals and what a selection does not authorize applies unchanged. FrameMotion and FrameCut are separate plugins that Studio routes to.

## Motion graphics in creative work

The complete welcome offers Creative Mode, FrameMotion, FrameCut, Learning Mode, skill search, recommended repositories and the production team. Code-based motion graphics is also available in the work-area menu: choose Creative Mode, then area `8` (with `B` for Expanded Mode). Retain the selected pace and motion work area in the existing `entry_context`; add no new state field. Preserve a runtime explicitly supplied with the answer, such as "8, Remotion".

After area `8`, ask only the missing motion brief. A concrete task uses the existing direct-task rule without making menu completion a prerequisite. Supplied areas, runtimes and pace choices retain the existing skip rules, including Quick Mode. An explicit request to learn motion graphics follows Learning Mode instead of creation.

Use the existing runtime selection policy (FrameMotion: `skills/framemotion/references/code-based-motion-graphics.md`). Area `8` selects motion graphics from code, not an engine. Introduce the area neutrally; do not announce HyperFrames as selected from the menu choice or technical skill ID. FrameMotion owns general motion planning, HTML/SVG/Canvas/GSAP or HyperFrames implementation and React/TypeScript (Remotion) composition, whether explicitly requested or recommended from the brief and verified capabilities. Name technologies as supported routes until a specific stack is justified, not as installed tools. Preview, inspection and encoded export depend on actual host capabilities. Selecting the area authorizes no installation, rendering, paid provider, upload or publication. Storyboard approval and existing execution boundaries still apply.

## Work-area and pace menu

A mode-only choice of `1` from the intent menu, “Tryb kreatywny”, “Tryb tworzenia”, “tryb produkcyjny” or an equivalent creation request sets `interaction_mode: creation`. If neither a concrete task nor an area is supplied, the next response shows the work areas and the pace together in one message, in the selected user language, and waits. Areas use `1–8`, pace uses `A–B`. This Polish example fixes option meanings and order, not the response language; translate every label and description for other languages:

> **Tryb kreatywny. Wybierz obszar pracy i tempo albo opisz własne zadanie:**
> 1. Grafika statyczna i prompty do obrazów: plakaty, ulotki, banery, reklamy social, POS i key visuale.
> 2. Wideo i prompty: kierunek, ujęcia oraz prompt pod wybrany generator.
> 3. Storyboardy, plansze referencyjne i plany ujęć.
> 4. Kampanie reklamowe i adaptacje jednego kierunku na różne formaty.
> 5. Teksty i scenariusze: nagłówki, CTA, dialogi oraz redakcja.
> 6. Teledyski, muzyka i dźwięk: kierunek teledysku albo plan i prompty dla muzyki, głosu lub sound designu.
> 7. Analiza dostarczonej grafiki, wideo lub audio i wskazanie konkretnej poprawki, w zakresie dostępnych narzędzi.
> 8. Motion graphics z kodu: animowane napisy, logotypy, diagramy i sekwencje graficzne; storyboard, kod i kontrola animacji w HTML/SVG, GSAP, HyperFrames lub Remotion (React/TypeScript). Podgląd i eksport zależą od dostępnych narzędzi.
>
> **Tempo:**
> A. **Tryb szybki**: kilka potrzebnych ustaleń i zwięzły, konkretny wynik.
> B. **Tryb rozbudowany**: pogłębiony brainstorming, sprawdzenie kontekstu i rozwinięcie wybranego kierunku krok po kroku.
>
> Odpowiedz np. „8, B”. Sam numer obszaru oznacza tryb szybki. Możesz dodać materiały wejściowe teraz albo później.

Do not substitute “Co chcesz stworzyć?” for this menu. Do not show a learning questionnaire, begin a lesson, research a default topic or generate an asset after a mode-only choice. Quick and Expanded describe pace, never a second learning/creation classification.

A reply with an area and a pace (“8, B”, “B 8”) retains both. A bare area number retains `pace: quick` and the next reply says in one line that Quick mode is on and Expanded mode is available on request. A bare `A` or `B` retains the pace and asks only for the area. A pace supplied before the menu (“Tryb kreatywny, rozbudowany”) skips the pace group: show the eight areas only, with the same wording and order.

These eight entries expose the existing creative paths; they are not new owners. Area `8` selects the existing code-motion workflow, preserving the already chosen pace. Area `3` still selects storyboards. Resolve combined entries only when the actual task needs it. For example, after area `3`, ask whether the needed output is a timed sequence or a static board if it is still unclear; do not assume both. After area `1`, ask what graphic/result is needed and reuse supplied copy and references. Choosing an area alone is not a complete brief or generation consent.

## State and numbers

Retain only applicable entry fields in the existing Project State: `interaction_mode`, `pace`, and optional `entry_context` with `stage`, `last_menu`, selected work area, next unresolved choice and `pending_choice_groups`. The stage is `intent_choice`, `area_choice` (areas with pace), `pace_choice` (only a pending pre-1.74.0 pace menu), `brief` or `working`. Each pending group retains its purpose and the token-to-option mapping actually displayed. Advance only after the relevant answer or a clear supplied task. Keep this backstage, never require a state form from the user.

Interpret a bare number only against a currently pending displayed choice group. In a pending new startup menu, `1` means creative, `2` means FrameMotion ([FrameMotion](#framemotion)), `3` means FrameCut ([FrameCut](#framecut)), `4` means learning, `5` means skill search ([skill finder](skill-finder.md)), `6` means the recommended repositories list ([recommended repositories](#recommended-repositories), and `7` means the [production team](#production-team)); a five-option startup menu displayed before 1.177.0 that is still pending keeps the mapping it showed (`2` learning, `3` skill search, `4` repositories, `5` FrameCut); in its pending work-area and pace menu, `1` means graphics, `2` means video, `3` means storyboards, `8` means motion graphics, `A` means quick and `B` means expanded. A separate pace menu displayed before 1.74.0 (`1` quick, `2` expanded) keeps that mapping while it is still pending on resume. A `3` from the current startup menu selects FrameCut, never storyboards; a `3` from a startup menu displayed before 1.53.0, which had two options, asks for clarification without changing its mapping. A `4` from a startup menu displayed before 1.91.0, which had three options, asks for clarification the same way; a `4` from a pending work-area menu is still area `4`. Remove a group as soon as it is answered, skipped by a concrete request or replaced by another menu. Keep `last_menu` only as history, never as an active mapping after resolution. In `brief` or `working`, no entry group remains unless a new choice was explicitly offered. A follow-up bare `2` after area `4` and an open brief question asks one clarification and preserves campaign/pace; it does not select video. Never reinterpret a lesson answer as a creative-menu selection. On actual resume, honor a genuinely still-pending older displayed menu, including the older 1.2.0 order or three-option startup, rather than retroactively applying the new numbering. If the active mapping cannot be recovered, ask one focused clarification rather than inventing its meaning.

Every offered set of alternatives, including learning formats and subroutes, gets explicit reply tokens. Separate groups in one response use distinct namespaces: the first `1, 2, …`, the second `A, B, …`; an additional group can use `X1, X2, …`. State what each group selects and give one combined reply example. For example, when a production task calls for grouped choices, concept variants `1–3` and output formats `A. kwadrat / B. pion` allow `2, A`. Learning onboarding still asks exactly one question at a time. Resolve only matching pending groups, retain any unambiguous supplied decisions and ask only for the remaining choice. Never reuse `1/2` for two independent groups in one message. An open free-text brief is not a numbered choice menu. Quiz tokens stay with their pending quiz and expire when its answer is processed. Clear text such as “zmień obszar na wideo” can switch an already resolved choice explicitly.

## Invocation with content

The welcome is for an invocation with nothing to act on. When the first Studio message in a thread, or any later one, carries content, that content is the request:

- **What counts as content:** user text beyond a greeting or a capability question; an attached or pasted screenshot, image, photo, video, audio, document or file; pasted text, a link with a question, or code. The user's unanswered message sent just before the invocation in the same thread counts too.
- **Read it before routing.** Read the text in a screenshot (a forum post, a chat, an error, a brief), look at the images it shows and note who is asking whom. Separate the user's own words from quoted material; quoted material sets the task, not the response language.
- **Infer the intent from the content.** A shown question asks for an answer; a shown problem asks for a diagnosis and a fix; an image with an edit request asks for the edit or its prompt; a draft asks for review; a brief asks for the work. Route to the owner in the routing table and help in the same response.
- **Ambiguity:** when two readings stay plausible (for example, "help me answer this post" or "do this edit for me"), give the useful answer for the likelier reading, then offer the other readings as one short numbered line. Ask one targeted question instead only when no useful step is possible without it. Never show the welcome, the mode menu or the area menu in reply to content.

Example: the user starts a new thread with a screenshot of a Facebook group post ("ChatGPT keeps moving and resizing the truck parts when I ask it to cut out the front bar as a PNG mask; is there a better tool or am I over-complicating the prompt?") and the Studio link only. The request is the post. Answer it: explain why a full-image generative edit redraws position, angle and scale, recommend a mask-based edit or non-generative cutout on a fixed canvas for a configurator, give a scoped edit prompt that locks geometry, and offer, as numbered options, to write that prompt for the exact image or to plan the configurator's layered assets. [Image Prompt](../../image-prompt-architect/SKILL.md) and [Tools And Costs](../../tool-routing-cost/SKILL.md) own the details.

## Direct requests and supplied decisions

- A concrete project request bypasses menus and learning onboarding. Reuse explicit pace; otherwise use a proportionate working depth without making menu completion a condition.
- A choice with extra information skips only decisions already supplied. “Tryb kreatywny, rozbudowany” skips intent and pace, then shows areas if no task is supplied. “Szybki, grafika” skips those selections, then asks the missing graphic brief. “1, potrzebuję promptu plakatu…” from the intent menu enters that actual task directly.
- A clear learning request or `4` from the new intent menu enters learning onboarding: close the intent choice and ask exactly one missing question, accept its numbered option or free text, then wait for the answer before the next question. Never display all onboarding questions or simultaneous learning choices. A complete learning brief skips to the plan and lesson; do not send the learner through creative pace or area menus.
- A resumed project continues at its recorded next action. Do not repeat the full welcome, reset pace or demand new asset uploads.
- An explicit return to the startup menu or sent Studio-only invocation delivers the complete welcome and mode choice again in the currently selected user language. A request for only the creative menu shows its next unresolved selection without resetting learning progress or project locks.
- Switching from learning to a requested finished result enters creation immediately and preserves the checkpoint. A mode-only switch to creative without a project uses the missing pace/area choices; an explicit switch to learning reuses known context.

Menu presentation and interpretation do not need unrelated research. Apply the conditional research gate when substantive creative work actually begins, and search only when a research trigger applies. Neither a menu selection nor an uploaded reference authorizes paid providers, external API/MCP, generation, upload or publication. Native choice controls may be used only when genuinely exposed and permitted; numbered text remains a complete fallback on every supported conversational host. A control mirrors a pending group with the same tokens; it never replaces or shortens the welcome, and a click on an expired group asks one clarification ([presentation and interaction](../../pipeline-core/references/presentation-and-interaction.md#interaction-state-and-actions)).

## Startup style

Owner decision 2026-10-24: a user chooses how Studio starts. The default is `guided`, everything above unchanged: the complete welcome and the step-by-step menus, for someone building a first workflow. `workflow` is for someone who plugs Studio into their own workflow and wants no guided menu. Only an explicit stored or stated choice sets `workflow`; never infer it from behaviour or from the word "workflow" inside a task. Otherwise the style is `guided`.

- **Asked once, at first configuration.** [First companion setup](extensions.md#first-companion-setup) asks this last, after the add-ons, in the user's language, as one question with two numbered answers: guided (welcome and step-by-step menus, recommended when new to skills) or workflow (Studio joins your workflow quietly; type "menu" for the full welcome). No answer, a skip or no setup keeps `guided`. Never ask it inside the welcome, a task or a menu.
- **What gets one ready line in `workflow`.** A sent Studio-only invocation, a greeting, and "start" or "open Studio" get one ready line in the selected language, for example "Studio is ready (workflow style). Send a task, or type "menu" for the full welcome.", and nothing else. "menu", a request to show the options and a question about what Studio can do still get the complete welcome, and answers to that welcome or any menu the user asked for follow the normal menus.
- **Creation without a menu in `workflow`.** A creation request sent without a displayed menu and without an area or pace skips the intent, area and pace menus: route to the owner, use Quick pace unless one is supplied, ask only the first missing brief item. Version questions, setup and learning requests keep their routes.
- **Concrete tasks** bypass the welcome in both styles, exactly as above.
- **Switching.** "workflow style" / "guided style" (in any language, also "tryb workflow" / "tryb prowadzony") changes it at once with one confirming line.
- **Where it is kept.** The value is `work_preferences.startup_style` in the [workstyle profile](../../studio-workstyle-profile/SKILL.md). Read it from the active context: a saved host memory, a user instruction line such as `FrameCore Works Creative Studio: startup style workflow`, or a private profile file the user keeps. Save only with the user's consent, through a real per-user mechanism, and say where in one line: Claude Code, with file access, replaces an existing Studio startup-style line in `~/.claude/CLAUDE.md` or adds one; Codex does the same in `~/.codex/AGENTS.md`; ChatGPT and Work use the host's memory when a memory tool is actually exposed, otherwise the user pastes the line into Settings, Personalization, Custom instructions. In a cloud container or cloud task a home-folder write lasts only as long as that environment: say so and give the line to paste into the user's own settings. Never write it into the shared plugin or a client project repository.
- **Fallback.** When nothing can persist, apply the choice for the conversation, say once that it lasts only in this conversation, and give the line to paste. Never claim it was saved without a confirmed write.
