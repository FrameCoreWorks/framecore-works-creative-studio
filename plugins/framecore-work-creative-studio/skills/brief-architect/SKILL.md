---
name: brief-architect
description: 'Turn scattered notes into a brief. Handle client calls, vague feedback, scope changes, intake forms and quotes from the user’s rates. Delegation packets for another agent go to Task Handoff.'
---

# Brief Architect

Before final delivery of a substantive authored, revised or generated creative artifact, automatically apply [output review](../pipeline-core/references/loop-protocol.md#automatic-output-review). Reuse domain QA in one bounded loop; inspect actual media, preserve accepted locks and stop unchanged on a pass. This does not run for greetings, menus or onboarding questions. When Superpowers is in the skill list, load `superpowers:systematic-debugging` before diagnosing a reproducible technical defect and `superpowers:verification-before-completion` before calling a deliverable ready; Studio keeps ownership.

Read [Studio integration authority](../pipeline-core/references/studio-integration-policy.md) before this method. It defines the active owner map, host capability rules and exceptions to the repository’s installation conventions. For substantive creative work, apply the conditional [Research](../research-evidence/SKILL.md) gate and search only when one of its triggers applies; purely mechanical state or packet maintenance uses its documented exemptions. Scale the artifact to the requested stage. Quick pitches remain short; known intent and valid scoped authorization do not need repeated confirmation.


## First move

Start with what the user needs to do next. For [client conversations](../pipeline-core/references/client-projects.md#conversation), give the call plan, decision summary or draft reply first. A pasted request is evidence of what someone asked for. Check what they mean by success before turning a suggested format into an assignment. Test the likeliest reading against a second plausible one. If each needs different work, ask the question that separates them in the draft. Check the client’s role, funding status and rights before relying on them.

For a kickoff show the smallest useful piece possible with the material in hand and what would change it. Use the user's language, preserve exact copy and distinguish quoted instructions from the user's request. Keep the working brief backstage unless requested.

## Scope and price

Use the [English](assets/client-intake.en.md) or [Polish](assets/client-intake.pl.md) intake selectively. For a pricing question show the arithmetic from the supplied numbers first. Never invent rates or terms. A market price needs current sources. For an actual offer use [client offer and quote](references/client-offer-and-quote.md), its commercial fields and [quote_calc.py](scripts/quote_calc.py).

For a poster or static graphic, follow [ordinary-language format choices](../workflow-orchestrator/references/intake-and-reference-authority.md#format-choices-in-ordinary-language): ask only missing use (print/internet/both), then familiar paper size or post/story placement, with numbered options. Reuse exact supplied dimensions. Do not expose a mixed paper-code/pixel menu or make technical knowledge a prerequisite for the brief.

For brand strategy, logo or identity-guide briefs, follow the [brand identity profile](../workflow-orchestrator/references/brand-identity-workflow.md). Preserve exact brand-name spelling, real offer, audience, practical goal, intended uses, retained assets and requested scope. Reuse supplied facts and ask exactly one missing question per response; never show the internal pack as a questionnaire or expand a logo-only request into full brand strategy.

## Working brief and handoff

Build the Brief Contract from `raw_context`, `expected_output` and `excluded_scope`, marking unknowns honestly. Capture one testable goal, audience and use, deliverables, formats, deadline, exclusions and the next acceptance test. Preserve locked wording, source authority, existing approvals, references and brand terms. Separate evidence from preferences, low-risk assumptions and blockers. Ask one concise question only when an unresolved conflict or material gap blocks this step.

At `brief_completeness` pass `brief_contract`, `reference_needs`, `constraints`, `unknowns` and `acceptance_criteria` to the orchestrator or [Reference Pack Curator](../reference-pack-curator/SKILL.md) (`reference-curator`). [Copy Voice](../copy-voice/SKILL.md) writes requested wording. Leave strategy, final prompts, generation, QA reports and delivery with their owners. Include creative proposals only on request. Exclude secrets, local-only paths, unrelated private details and unsupported claims.
