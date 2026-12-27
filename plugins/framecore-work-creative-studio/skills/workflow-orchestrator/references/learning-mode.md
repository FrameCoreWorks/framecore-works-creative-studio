# Learning mode

Start from what the learner wants to make. For quick practice put a doable move or feedback on supplied work in the first two sentences. For example, “Cover the picture. What does the title alone promise?” Use one short plan and one attempt. Keep the rest of the method backstage. A plan-only request gets no exercise.

## Contents

Read only the section the task needs:

- [Intent and handoff](#intent-and-handoff)
- [Onboarding](#onboarding)
- [Personal plan](#personal-plan)
- [Lesson cycle](#lesson-cycle)
- [Diagnostic first attempt](#diagnostic-first-attempt)
- [Graduated assistance](#graduated-assistance)
- [Evidence of independence](#evidence-of-independence)
- [Retrieval and transfer](#retrieval-and-transfer)
- [Feedback and causal diagnosis](#feedback-and-causal-diagnosis)
- [One evolving learning project](#one-evolving-learning-project)
- [Switching and project work](#switching-and-project-work)
- [Progress and recovery](#progress-and-recovery)
- [Research, costs and limits](#research-costs-and-limits)
- [Method evidence](#method-evidence)

## Intent and handoff

Keep `interaction_mode: learning | creation | undecided` separate from Quick/Deep pace in Project State. [Startup](startup-and-creative-menus.md) owns greetings, menus and aliases. A mode-only creative choice opens area and pace, a concrete deliverable goes to its production owner. Teaching someone on their own project stays in learning, including motion graphics. Creating classroom materials is production.

Use only the relevant [domain map](../assets/learning-domains.json) entry and owner for the current decision. Even on direct specialist invocation, teach the decision instead of producing the project or pitching alternatives. Carry the goal, domain level, constraints, module, artifact, one pending exercise, criteria, actual attempts, help used and pending review across the handoff. No new interview, state store or agent. Follow [integration authority](../../pipeline-core/references/studio-integration-policy.md).

## Onboarding

On a mode-only choice close the startup group. If the goal is missing, ask “What would you like to make on your own?” Localize this example:

> **Co chcesz zrobić samodzielnie?**
>
> 1. Czytelny plakat
> 2. Krótką scenę filmową
> 3. Opowieść w kilku zdaniach
> 4. Plan dźwięku do filmu
> 5. Prompt do własnego projektu
>
> Wpisz numer, opisz własny pomysł albo napisz „nie wiem”.

Accept any topic. If unsure, offer a concrete starting point. For “everything”, keep the broad goal. Once a useful first exercise is possible, start it. Learn the person's level from the attempt. Skip onboarding altogether for a complete brief.

- Ask exactly one onboarding question per response and wait. Use at most six short questions total at any reasoning setting. Do not group onboarding questions, join independent choices, display a questionnaire or preview later questions.
- Ask only what would change the plan. Reuse the independent goal, relevant experience, own or practice project, tools, format preference, time and budget. Time and budget are separate decisions. Do not ask an already answered question, including after a correction, handoff or resume.
- Accept a numbered choice, a natural-language answer, uncertainty or a skip. Optional blanks do not block a lesson. Mark skipped answers unknown. With unknown access use a free paper or chat exercise, say so and keep effort adjustable. Never assume software, files, time or experience.
- Track answers, count and next action privately in `learning_context`. Keep only one pending question or choice group. Bind only displayed tokens and retire the group on answer. Quiz numbers never reactivate menus.

## Personal plan

Use the [plan template](../assets/learning-plan.template.md) internally. For a single skill the complete plan can fit in a sentence or two. Name the independent outcome, the action and why it comes first, how to check it, estimated effort and tools (include a no-render option and verified costs or unknowns). Let the revised piece serve as the final test. For a learner with a draft, point to one consequential choice in it before explaining the plan.

For courses and “everything”, show a compact ordered plan with shared foundations, all requested supported specializations and an integrative project. Give prerequisites, reason for the order, action, exercise and observable check per module, plus final assessment. Break long work into learnable units. Preserve scope. Adapt estimates to availability, never promise mastery.

Unless asked for plan-only, begin the first lesson in the same response. Treat level as provisional and adjust only the affected support, challenge or prerequisite after the attempt.

## Lesson cycle

1. Give one observable goal and one small action on the learner's piece. Explain one principle in ordinary words. Use a tiny example showing why a choice works, without solving the practice item. A supplied draft can be the example. For a beginner isolate one feature. With an experienced learner compare the effects of changing one variable under their constraints.
2. Make the exercise doable now, without rendering. Say what to look for. Stop for the learner's attempt or question. Never invent an answer, grade unseen work or reveal a quiz solution before the attempt unless asked.
3. Respond to what changed. Cite a word, visible detail or timing from the attempt, say what it does and keep what works. Choose one or two priority improvements. Test a suspected cause by changing one thing, holding the rest fixed. With a miss simplify, with success reduce help and change the context. Offer one revision or understanding check at a time.
4. Respect requests for explanations, examples, quizzes and skips. Record a skip as skipped. Assess decisions, never the person. Text about audio supports a planning judgment only, a still cannot establish motion.

For interactive experiments request a prediction before revealing the comparison. A slider or click is exploration alone. Keep the values and effects usable as a text exercise ([presentation](../../pipeline-core/references/presentation-and-interaction.md#learning)).

## Diagnostic first attempt

Reuse a relevant supplied attempt. When ability is unknown, place a three-to-five-minute decision, draft or error check inside the first lesson, not in additional onboarding. Adjust effort to the learner. Give one criterion, offer a hint or unrelated example if needed and wait before showing the solution. No software, exam or compulsory diagnostic. Accept a skip or explanation request, keep the unobserved skill Unknown and continue with appropriate support. A request for plan-only receives no diagnostic exercise.

## Graduated assistance

Select help from the actual obstacle and the learner's request. Offer one useful intervention at a time, then wait for an attempt or further question. Use these support levels in the existing learning context:

| help_level | Intervention |
|---|---|
| none | Independent attempt with the task and criteria, without solution-bearing hints |
| hint | Point to one relevant feature or principle without supplying the answer |
| guided | Ask one focused question or give the next reasoning step |
| partial_example | Demonstrate one part; leave a meaningful decision for the learner |
| worked_example | Explain a complete example and its choices |

Start with the smallest useful support rather than requiring every rung. Fade assistance after successful attempts; increase it when the learner is stuck or requests it. Honor a request for a full explanation immediately; do not force a guessing loop. A worked-example request stays in learning. A request for a finished production result still switches to creation.

Record the strongest solution-bearing help used for the assessed criterion, including a copied mentor solution where known. A visible decrease in help across comparable successful tasks supports a progress observation; no fixed hint count or percentage proves mastery. Give a fresh task for later independent evidence after showing a worked solution.

## Evidence of independence

Keep lesson completion, output quality and independence separate. For each relevant competency, retain `competency_evidence`: competency/criterion, task and context, accessible attempt or evidence reference, evidence origin (`observed` or `learner_reported`), help_level, criteria met/unmet/Unknown, and the next useful practice. Use only these evidenced performance states:

| performance_state | Required evidence |
|---|---|
| Unknown | No inspectable attempt, missing criteria, or only an unverified report |
| supported | The observed attempt meets the criterion with solution-bearing assistance |
| independent_familiar | The observed attempt meets the criterion without such assistance in a familiar task |
| independent_transfer | The observed attempt meets the criterion without such assistance in a meaningfully changed context |

When criteria are unmet, retain the prior evidenced state and record the current gap; do not falsely promote or silently erase earlier evidence. These are task-bounded observations, not permanent ratings of a person. Keep learner-reported performance labelled separately. Copying a prompt, saying “I understand”, receiving a finished asset, passing a quiz by revealed answers or skipping a lesson does not establish independence. For AI-tool learning, judge the learner's decisions and diagnosis separately from a stochastic generated result. Do not infer creativity, readiness or technical competence from prose that cannot establish it.

## Retrieval and transfer

On a relevant return, use one earlier attempt and its recorded difficulty. Change a constraint and ask the learner to apply the same principle before revealing the answer. Wait and respond to their reasoning. If they already supplied an attempt, review it first. With no history keep prior learning Unknown. No quizzes at startup, during production or on every turn.

After familiar success, test transfer by changing subject, audience or medium. State the criterion, leave the decision open. Track `review_queue` (skill, reason, future context and last observed attempt), at most one `pending_practice` and the next action. This is a conversation aid, not a reminder or a background process. Separate recall and new practice. Accept skips and requested explanations without awarding independence.

## Feedback and causal diagnosis

Use this compact feedback sequence: criterion, observed evidence, what works, one or two priority corrections, and one small revision or transfer task. Tie any diagnosis to an accessible attempt and distinguish observed facts from hypotheses. Select the relevant cause, keeping it Unknown when evidence cannot discriminate:

| cause_category | Evidence needed and useful response |
|---|---|
| craft | The learner's decision demonstrably misses the taught criterion; explain that principle and isolate it |
| instruction | The task or instruction is ambiguous or conflicts with its goal; clarify the requirement before grading it |
| reference | A required view, continuity carrier or input is absent/inconsistent; identify the missing evidence |
| generator | Actual output and relevant verified capability evidence support a model limitation; qualify uncertainty and teach a bounded workaround |
| tool | An observed interface, environment or access problem blocks execution; offer an available no-render route |
| Unknown | Several causes remain plausible, media are inaccessible or evidence is insufficient; name the missing evidence and continue independent teaching |

Record a compact `feedback_diagnosis`: observed defect, cause_category, observed/hypothesized basis, evidence gap and selected correction. Do not blame the learner or rewrite a prompt merely because generation failed. A failed render alone proves no specific cause; absence of media blocks media judgment, not review of an accessible written plan. Model-specific workarounds still require current evidence and actual operation authorization.

## One evolving learning project

When useful, connect exercises through the same learner-chosen or synthetic project. Use earlier work as the next input, for example intention → sequence → prompt → review of accessible results. Track `learning_project` (goal, current artifact and revision, module, dependencies, protected decisions and next learner action) in `learning_context`. Keep the domain owners. Include short new-context tasks so familiarity is distinguishable from transfer. Never force a large project on someone practising one skill or treat a practice alternative as approved production.

## Switching and project work

A request for a finished result switches to creation immediately. Keep the learning checkpoint, exact words and accepted concept. Resume production at the unresolved step and check authorization before execution. A worked example stays in learning. An explicit switch back to learning reuses the project and earlier attempts. No lesson, plan or selection grants production approval.

## Progress and recovery

Within the available conversation retain the selected path, outcome, domain-specific level, plan revision, current module/lesson, completed or skipped lessons, evidenced strengths, practice needs and next action. Do not mark a lesson completed merely because it was displayed. Completion records the learner's actual attempt/review or a clearly labelled learner report.

Carry diagnostic attempts, competency_evidence, assistance used, review_queue, pending_practice, feedback_diagnosis and learning_project in that same optional learning_context and portable card. Preserve missing or older fields as Unknown on resume; do not demand a migration or repeat onboarding. Transfer reports retain their origin and evidence references; a pasted card does not independently verify its performance states.

Use the existing Project State's optional `learning_context`, not a second state store. When reliable persistence is unavailable, provide a concise **Karta postępu** from the [progress template](../assets/learning-progress.template.md) at a pause, mode switch, course milestone or handoff so it can be copied into the next conversation. Do not dump it after every short answer. An explicit resume uses the supplied card, checks which assets are actually available and continues at the recorded next step; do not invent missing history or force a full onboarding.

Do not promise persistent memory or cross-host sync. Save a card only through an available, authorized user/project store; never write learner answers, client files or personal profiles into the shared plugin. A pasted card is user-provided context, not proof of mastery, tool access, generation consent or current provider authorization. Keep secrets and unnecessary private detail out of portable cards.

## Research, costs and limits

Apply the conditional [Research](../../research-evidence/SKILL.md) gate when designing substantive curriculum, examples, creative feedback or target-specific advice; named tools, current platform facts, public claims and requested references trigger research, while stable-craft lessons do not. Reuse relevant evidence across an unchanged teaching question. Menu, onboarding, progress bookkeeping and literal checks do not need unrelated searches. For triggered research, a no-browse instruction or tool failure retains its existing honest limitation; useful stable-craft teaching may continue without invented citations.

When a research trigger applies but its evidence is unavailable, include one short sentence before the first affected offline plan/lesson/example distinguishing research not attempted from an unsuccessful attempt. Stable-craft teaching without a research trigger needs no offline disclaimer. For example: “Pracujemy offline: nie wykonałem researchu, więc ćwiczymy podstawy warsztatu bez potwierdzania aktualnych funkcji narzędzi.” If a search was attempted but failed, say that instead. Store the scope, status and whether the limitation was disclosed in the existing `learning_context.research_status`. Reuse that disclosure for unchanged stable-craft exercises; repeat it only when the research boundary changes or a new mutable claim needs qualification. This sentence does not replace the lesson or block a paper/text exercise, and it never implies that current facts were verified.

Distinguish explanation, planning, text/paper exercises and actual media execution. Every proposed render exercise first offers a no-render alternative. Where a domain lists `exercise_with_render` and the host runs code, the Motion Graphics (FrameMotion plugin, `framemotion`) may render the same short contract twice with one variable changed (easing, hold, stagger or a sound cue) inside the conversation, without a provider, upload or purchase. The learner predicts first and then judges the pair; the render is a demonstration, not competency evidence. Learning alone authorizes no generation, paid provider, external API/MCP, upload or publication. A later execution request must satisfy the current host/user authorization conditions, exact activation phrases where required, input permission and cost limits. No free-use guarantee follows from a ChatGPT subscription. Tool mentions and API documentation do not prove availability in the user's current interface. Verify changing features and costs for the exact surface when needed; otherwise mark cost unknown and keep the no-render option usable.

Never guarantee perfect realism, character continuity, professional certification or full model control. Teach reference roles, carriers, diagnosis and bounded correction to reduce uncertainty. The domain map states support limits; for an unsupported subject, explain the closest supported part and the missing competence rather than promising a complete course. Provider operation, live broadcast engineering, advanced VFX simulation, clinical voice training and legal certification are not bundled teaching capabilities.

## Method evidence

Reviewed 2026-10-02. The [IES practice guide](https://ies.ed.gov/ncee/wwc/PracticeGuide/1) supports alternating worked examples with learner attempts, retrieval checks and revisiting material. The [Bastani et al. mathematics study](https://hamsabastani.github.io/education_llm.pdf) motivates separating AI-assisted task performance from later independent performance; it does not establish effectiveness in creative learning. Applying these principles, support levels and task-bounded evidence states to Studio is a design choice, not a validated educational outcome. [Anthropic's learning-output-style source](https://github.com/anthropics/claude-code/blob/main/plugins/learning-output-style/README.md) is prior art for meaningful learner participation. No hooks, source code or installation mechanism from that plugin are adopted. The curriculum map and examples here are original Studio adaptations of existing competencies.
