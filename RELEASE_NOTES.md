# Creative Studio 1.191.3

Trigger: owner request 2026-12-22 (Studio must know that Claude can use its own engine) and the five-repository evaluation on Claude Opus 5.6. Before: Studio sent footage-like coded films to a generator and its text named only ready engines.

- **An engine for one film:** a coded film no ready engine draws is still possible. Claude can use a ready engine, find an open one and rebuild it, or write one for a single film ([routing boundaries](plugins/framecore-work-creative-studio/skills/workflow-orchestrator/references/routing-boundaries.md#an-engine-for-one-film)). FrameMotion owns the choice and the build; Studio builds no engine itself.
- **Companion versions:** FrameMotion 0.28.0 (`084e2ea`: settings for all 110 engines, music map) and FrameCut 0.4.0 (`4e600d5`: shot list, reading of speech, cuts counted in bars and beats) in both registries and the README.
- **Repository only:** `scripts/host_eval.py` keeps the signed-in account's plugins and skills out of its isolated configuration and stops when one gets in; routing case RT22 asks for the FrameCut offer and the new RT26 for a whole production by Video Producer. Claude Opus 5.6 passes 22 of 22 routing cases ([host evals](docs/host-evals.md#results)).
- No new skill. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).
