# Development ledger

Repository development metadata. Each integrated change made from ChatGPT Work, Codex, Cloud Code or another authorized surface gets one entry. The ledger is outside the shared runtime package. Git history and current file content remain the authority; an entry records intent, provenance and verification limits.

Entry fields: change ID, origin (`human`, `chatgpt-work`, `codex`, `cloud-code` or another named environment), baseline SHA, result SHA, package version change, scope, whether the shared package changed, verification and cross-host state. Use only `synchronized`, `pending`, `unknown` or `not_run` for cross-host state, and `synchronized` only with readback evidence.

Entries up to Studio 1.169.1 (2026-10-06 to 2026-11-04) are in [archive/development-ledger-to-1.169.md](archive/development-ledger-to-1.169.md).

## CC-20261105-01

- Origin: cloud-code
- Branch: `main`, fast-forwarded into `main` under the owner's standing rule
- Baseline: `ef490f5` (main, package 1.169.1); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.170.0)
- Package version: 1.169.1 -> 1.170.0
- Scope: Studio 1.170.0 adds GPT Image 2.6 (Flare, Sunburst) and its animated GIF output to Image Prompt through a new reference, routes short looping GIFs there and updates the dated GPT Image facts. Hosted plugin pending; host behavior NOT_RUN.
- Shared package changed: yes; 11 changed, 1 added, 0 removed ([scope](../verification/scope-1.170.0.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 244 Node tests (233 passing, 11 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 5 suite 3, 6 suite 4, 6 suite 5, 10 suite 6, 14 suite 7, 2 suite 8, 13 suite 9, 6 suite 10, 7 suite 11, 8 suite 12 (3 skipped; see the suite log for reasons), 23 suite 13, 20 suite 14, 24 suite 15, 22 suite 16, 40 suite 17, 6 suite 18, 14 suite 19, 10 suite 20, 14 suite 21, 36 suite 22, 11 suite 23, 5 suite 24, 17 suite 25, 12 suite 26 (12 skipped; see the suite log for reasons), 2 suite 27, 8 suite 28, 8 suite 29, 16 suite 30, 17 suite 31, 12 suite 32, 6 suite 33, 4 suite 34, 45 suite 35, 21 suite 36, 26 suite 37, 17 suite 38, 10 suite 39, 6 suite 40, 4 suite 41, 2 suite 42, 2 suite 43, 3 suite 44, 6 suite 45 (6 skipped; see the suite log for reasons), 6 suite 46, 4 suite 47, 6 suite 48, 8 suite 49, 8 suite 50, 11 suite 51, 6 suite 52, 7 suite 53, 15 suite 54, 13 suite 55, 3 suite 56, 20 suite 57, 3 suite 58, 8 suite 59, 4 suite 60, 9 suite 61, 2 suite 62, 2 suite 63, 17 suite 64, 57 suite 65, 7 suite 66, 17 suite 67, 17 suite 68, 6 suite 69, 10 suite 70, 7 suite 71, 37 suite 72: PASS ([record](../verification/release-1.170.0.json))

Cross-host state:

- GitHub: synchronized. `main` at `aff537b`; workflows Check Studio sources 41976591813, Refresh current release notes 41976591745, Publish verified Studio release 41976591617: success; [v1.170.0](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.170.0) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (1614 of 1614) ([record](../verification/github-publication-1.170.0.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261105-03

- Origin: cloud-code
- Branch: `main`, fast-forwarded into `main` under the owner's standing rule
- Baseline: `3816108` (main, package 1.170.0)
- Result: the commit carrying this entry (package unchanged)
- Package version: unchanged (1.170.0)
- Scope: trigger: owner's stabilization decision 2026-11-05 (review of the state before stable tests). The handover gets a current-state section (stabilization, versions, Work = `main`) and the review's open items; the 2026-10-28 state is marked as history. Documentation only.
- Shared package changed: no

Verification:

- canonical validator: PASS; `scripts/check_all.sh`: PASS (full run, cloud container)

Cross-host state:

- GitHub: pending until push
- ChatGPT Work: not_run (no package change)
- Codex: not_run

## CC-20261105-04

- Origin: cloud-code
- Branch: `main`, fast-forwarded into `main` under the owner's standing rule
- Baseline: `453509f` (main, package 1.170.0); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.170.1)
- Package version: 1.170.0 -> 1.170.1
- Scope: Studio 1.170.1 is a stabilization fix: an interrupted FrameCut render no longer leaves its render lock behind (the cause of an intermittent check failure on main), and five links to removed handovers point to commit 8a8c78c. Hosted plugin pending; host behavior NOT_RUN.
- Shared package changed: yes; 10 changed, 0 added, 0 removed ([scope](../verification/scope-1.170.1.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 244 Node tests (233 passing, 11 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 5 suite 3, 6 suite 4, 6 suite 5, 10 suite 6, 14 suite 7, 2 suite 8, 13 suite 9, 6 suite 10, 7 suite 11, 8 suite 12 (3 skipped; see the suite log for reasons), 23 suite 13, 20 suite 14, 24 suite 15, 22 suite 16, 40 suite 17, 6 suite 18, 14 suite 19, 10 suite 20, 14 suite 21, 36 suite 22, 11 suite 23, 5 suite 24, 17 suite 25, 12 suite 26 (12 skipped; see the suite log for reasons), 2 suite 27, 8 suite 28, 8 suite 29, 16 suite 30, 17 suite 31, 12 suite 32, 6 suite 33, 4 suite 34, 45 suite 35, 21 suite 36, 27 suite 37, 17 suite 38, 10 suite 39, 6 suite 40, 4 suite 41, 2 suite 42, 2 suite 43, 3 suite 44, 6 suite 45 (6 skipped; see the suite log for reasons), 6 suite 46, 4 suite 47, 6 suite 48, 8 suite 49, 8 suite 50, 11 suite 51, 6 suite 52, 7 suite 53, 15 suite 54, 13 suite 55, 3 suite 56, 20 suite 57, 3 suite 58, 8 suite 59, 4 suite 60, 9 suite 61, 2 suite 62, 2 suite 63, 17 suite 64, 57 suite 65, 7 suite 66, 17 suite 67, 17 suite 68, 6 suite 69, 10 suite 70, 7 suite 71, 37 suite 72: PASS ([record](../verification/release-1.170.1.json))

Cross-host state:

- GitHub: synchronized. `main` at `4d4b677`; workflows Publish verified Studio release 42021154414, Refresh current release notes 42021154377, Check Studio sources 42021154237: success; [v1.170.1](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.170.1) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (1614 of 1614) ([record](../verification/github-publication-1.170.1.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261105-05

- Origin: cloud-code
- Branch: `main`, fast-forwarded into `main` under the owner's standing rule
- Baseline: `2d5ea56` (main, package 1.170.1); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.171.0)
- Package version: 1.170.1 -> 1.171.0
- Scope: Pixel art effects craft reference from a review of pixelfx (MIT) and routing to Toolbox's pixelfx entry; owner-requested exception to the stabilisation stage.
- Shared package changed: yes; 10 changed, 1 added, 0 removed ([scope](../verification/scope-1.171.0.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 244 Node tests (233 passing, 11 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 5 suite 3, 6 suite 4, 6 suite 5, 10 suite 6, 14 suite 7, 2 suite 8, 13 suite 9, 6 suite 10, 7 suite 11, 8 suite 12 (3 skipped; see the suite log for reasons), 23 suite 13, 20 suite 14, 24 suite 15, 22 suite 16, 40 suite 17, 6 suite 18, 14 suite 19, 10 suite 20, 14 suite 21, 36 suite 22, 11 suite 23, 5 suite 24, 17 suite 25, 12 suite 26 (12 skipped; see the suite log for reasons), 2 suite 27, 8 suite 28, 8 suite 29, 16 suite 30, 17 suite 31, 12 suite 32, 6 suite 33, 4 suite 34, 45 suite 35, 21 suite 36, 27 suite 37, 17 suite 38, 10 suite 39, 6 suite 40, 4 suite 41, 2 suite 42, 2 suite 43, 3 suite 44, 6 suite 45 (6 skipped; see the suite log for reasons), 6 suite 46, 4 suite 47, 6 suite 48, 8 suite 49, 8 suite 50, 11 suite 51, 6 suite 52, 7 suite 53, 15 suite 54, 13 suite 55, 3 suite 56, 20 suite 57, 3 suite 58, 8 suite 59, 4 suite 60, 9 suite 61, 2 suite 62, 2 suite 63, 17 suite 64, 57 suite 65, 7 suite 66, 17 suite 67, 17 suite 68, 6 suite 69, 10 suite 70, 7 suite 71, 37 suite 72: PASS ([record](../verification/release-1.171.0.json))

Cross-host state:

- GitHub: synchronized. `main` at `92227b5`; workflows Refresh current release notes 42026012442, Publish verified Studio release 42026012468, Check Studio sources 42026012445: success; [v1.171.0](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.171.0) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (1615 of 1615) ([record](../verification/github-publication-1.171.0.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261105-06

- Origin: cloud-code
- Branch: `main`, fast-forwarded into `main` under the owner's standing rule
- Baseline: `17d4a84` (main, package 1.171.0); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.171.1)
- Package version: 1.171.0 -> 1.171.1
- Scope: Pins Toolbox 1.7.0 (bfce3e7, pixelfx entry) in the extension and companion registries; consistency after Toolbox 1.7.0.
- Shared package changed: yes; 10 changed, 0 added, 0 removed ([scope](../verification/scope-1.171.1.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 244 Node tests (233 passing, 11 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 5 suite 3, 6 suite 4, 6 suite 5, 10 suite 6, 14 suite 7, 2 suite 8, 13 suite 9, 6 suite 10, 7 suite 11, 8 suite 12 (3 skipped; see the suite log for reasons), 23 suite 13, 20 suite 14, 24 suite 15, 22 suite 16, 40 suite 17, 6 suite 18, 14 suite 19, 10 suite 20, 14 suite 21, 36 suite 22, 11 suite 23, 5 suite 24, 17 suite 25, 12 suite 26 (12 skipped; see the suite log for reasons), 2 suite 27, 8 suite 28, 8 suite 29, 16 suite 30, 17 suite 31, 12 suite 32, 6 suite 33, 4 suite 34, 45 suite 35, 21 suite 36, 27 suite 37, 17 suite 38, 10 suite 39, 6 suite 40, 4 suite 41, 2 suite 42, 2 suite 43, 3 suite 44, 6 suite 45 (6 skipped; see the suite log for reasons), 6 suite 46, 4 suite 47, 6 suite 48, 8 suite 49, 8 suite 50, 11 suite 51, 6 suite 52, 7 suite 53, 15 suite 54, 13 suite 55, 3 suite 56, 20 suite 57, 3 suite 58, 8 suite 59, 4 suite 60, 9 suite 61, 2 suite 62, 2 suite 63, 17 suite 64, 57 suite 65, 7 suite 66, 17 suite 67, 17 suite 68, 6 suite 69, 10 suite 70, 7 suite 71, 37 suite 72: PASS ([record](../verification/release-1.171.1.json))

Cross-host state:

- GitHub: synchronized. `main` at `2ac6aeb`; workflows Refresh current release notes 42031170111, Publish verified Studio release 42031170184, Check Studio sources 42031170137: success; [v1.171.1](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.171.1) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (1615 of 1615) ([record](../verification/github-publication-1.171.1.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261106-01

- Origin: cloud-code
- Branch: `main`, fast-forwarded into `main` under the owner's standing rule
- Baseline: `818e463` (main, package 1.171.1); full SHA in the commit trailer
- Result: the commit carrying this entry; package unchanged (1.171.1)
- Trigger: owner report 2026-11-06 from ChatGPT Work: the Plugin Creator update 1.170.0 -> 1.171.1 (and Toolbox 1.6.3 -> 1.7.0) found 17 changed files and two manifests with private host settings, then stopped because "the environment could not download the GitHub files" to build the archive. The No-ZIP route already avoids downloads, but the prompt did not say that a failed download is expected, nor how to update a manifest that carries private settings without breaking the hash check.
- Scope: `CHATGPT_UPDATE.md` prompt and step 3/4: a blocked download is never a reason to stop, the connector text is written into code cells; an optional raw.githubusercontent.com fetch at the pinned commit when the network is on; private-settings manifests are merged (only keys changed between OLD and NEW, usually `version`) and checked by version through `/mnt/data/merged.json`. Same rule in Toolbox `CHATGPT_INSTALL.md` and Open Assets `INSTALL.md`. Repository documentation only. The check-and-zip cell was run locally on a sample (one hashed file, one merged manifest): OK and ZIP written.
- Shared package changed: no

Verification:

- canonical validator: PASS; `scripts/check_all.sh --fast`: PASS; new `WorkUpdateGuideTest` (3 tests in `tests/test_hosted_update.py`, part of the full release run) guards the prompt rules and runs the check-and-zip cell; Toolbox `1234d6f`, Open Assets `a0a5151`; hosted Work rerun: NOT_RUN

Cross-host state:

- GitHub: this commit on `main`
- ChatGPT Work: unchanged (hosted update for 1.171.1 still pending)
- Codex: not_run

## CC-20261106-02

- Origin: cloud-code
- Branch: `HEAD`, fast-forwarded into `main` under the owner's standing rule
- Baseline: `872178d` (main, package 1.171.1); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.171.2)
- Package version: 1.171.1 -> 1.171.2
- Scope: Pins Toolbox 1.8.0 (cc1b3de: gl-transitions, threejs-skills, bang-motion) and Open Assets 0.4.3 (b92cae1: Incompetech music) in the extension and companion registries; consistency after both companion releases. Commit 818e463 (docs only) reused Change-ID CC-20261105-01 and is recorded here as CC-20261105-07.
- Shared package changed: yes; 10 changed, 0 added, 0 removed ([scope](../verification/scope-1.171.2.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 244 Node tests (233 passing, 11 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 5 suite 3, 6 suite 4, 6 suite 5, 13 suite 6, 14 suite 7, 2 suite 8, 13 suite 9, 6 suite 10, 7 suite 11, 8 suite 12 (3 skipped; see the suite log for reasons), 23 suite 13, 20 suite 14, 24 suite 15, 22 suite 16, 40 suite 17, 6 suite 18, 14 suite 19, 10 suite 20, 14 suite 21, 36 suite 22, 11 suite 23, 5 suite 24, 17 suite 25, 12 suite 26 (12 skipped; see the suite log for reasons), 2 suite 27, 8 suite 28, 8 suite 29, 16 suite 30, 17 suite 31, 12 suite 32, 6 suite 33, 4 suite 34, 45 suite 35, 21 suite 36, 27 suite 37, 17 suite 38, 10 suite 39, 6 suite 40, 4 suite 41, 2 suite 42, 2 suite 43, 3 suite 44, 6 suite 45 (6 skipped; see the suite log for reasons), 6 suite 46, 4 suite 47, 6 suite 48, 8 suite 49, 8 suite 50, 11 suite 51, 6 suite 52, 7 suite 53, 15 suite 54, 13 suite 55, 3 suite 56, 20 suite 57, 3 suite 58, 8 suite 59, 4 suite 60, 9 suite 61, 2 suite 62, 2 suite 63, 17 suite 64, 57 suite 65, 7 suite 66, 17 suite 67, 17 suite 68, 6 suite 69, 10 suite 70, 7 suite 71, 37 suite 72: PASS ([record](../verification/release-1.171.2.json))

Cross-host state:

- GitHub: synchronized. `main` at `555e09a`; workflows Refresh current release notes 42216268122, Publish verified Studio release 42216268072, Check Studio sources 42216268032: success; [v1.171.2](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.171.2) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (1615 of 1615) ([record](../verification/github-publication-1.171.2.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261106-03

- Origin: cloud-code
- Branch: `HEAD`, fast-forwarded into `main` under the owner's standing rule
- Baseline: `ca43373` (main, package 1.171.2); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.171.3)
- Package version: 1.171.2 -> 1.171.3
- Scope: Pins Toolbox 1.9.0 (8c39edc: gsap-skills, motion-launch-videos, manim-skill, papercut-explainer) in the extension and companion registries; consistency after the Toolbox release.
- Shared package changed: yes; 10 changed, 0 added, 0 removed ([scope](../verification/scope-1.171.3.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 244 Node tests (233 passing, 11 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 5 suite 3, 6 suite 4, 6 suite 5, 13 suite 6, 14 suite 7, 2 suite 8, 13 suite 9, 6 suite 10, 7 suite 11, 8 suite 12 (3 skipped; see the suite log for reasons), 23 suite 13, 20 suite 14, 24 suite 15, 22 suite 16, 40 suite 17, 6 suite 18, 14 suite 19, 10 suite 20, 14 suite 21, 36 suite 22, 11 suite 23, 5 suite 24, 17 suite 25, 12 suite 26 (12 skipped; see the suite log for reasons), 2 suite 27, 8 suite 28, 8 suite 29, 16 suite 30, 17 suite 31, 12 suite 32, 6 suite 33, 4 suite 34, 45 suite 35, 21 suite 36, 27 suite 37, 17 suite 38, 10 suite 39, 6 suite 40, 4 suite 41, 2 suite 42, 2 suite 43, 3 suite 44, 6 suite 45 (6 skipped; see the suite log for reasons), 6 suite 46, 4 suite 47, 6 suite 48, 8 suite 49, 8 suite 50, 11 suite 51, 6 suite 52, 7 suite 53, 15 suite 54, 13 suite 55, 3 suite 56, 20 suite 57, 3 suite 58, 8 suite 59, 4 suite 60, 9 suite 61, 2 suite 62, 2 suite 63, 17 suite 64, 57 suite 65, 7 suite 66, 17 suite 67, 17 suite 68, 6 suite 69, 10 suite 70, 7 suite 71, 37 suite 72: PASS ([record](../verification/release-1.171.3.json))

Cross-host state:

- GitHub: synchronized. `main` at `4cac77e`; workflows Check Studio sources 42259702067, Refresh current release notes 42259702228, Publish verified Studio release 42259702198: success; [v1.171.3](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.171.3) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (1615 of 1615) ([record](../verification/github-publication-1.171.3.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261106-04

- Origin: cloud-code
- Branch: `claude/project-thread-ryjho0`, fast-forwarded into `main` under the owner's standing rule
- Baseline: `2f473d7` (main, package 1.171.3); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.172.0)
- Package version: 1.171.3 -> 1.172.0
- Scope: Adds Pinterest (Toolbox pinterest-references) as an optional, reference-only source in reference-pack-curator and research-evidence with a no-error fallback, and pins Toolbox 1.10.0 and Open Assets 0.5.0.
- Shared package changed: yes; 12 changed, 0 added, 0 removed ([scope](../verification/scope-1.172.0.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 244 Node tests (233 passing, 11 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 5 suite 3, 6 suite 4, 6 suite 5, 13 suite 6, 14 suite 7, 2 suite 8, 13 suite 9, 6 suite 10, 7 suite 11, 8 suite 12 (3 skipped; see the suite log for reasons), 23 suite 13, 20 suite 14, 24 suite 15, 22 suite 16, 40 suite 17, 6 suite 18, 14 suite 19, 10 suite 20, 14 suite 21, 36 suite 22, 11 suite 23, 5 suite 24, 17 suite 25, 12 suite 26 (12 skipped; see the suite log for reasons), 2 suite 27, 8 suite 28, 8 suite 29, 16 suite 30, 17 suite 31, 12 suite 32, 6 suite 33, 4 suite 34, 45 suite 35, 21 suite 36, 27 suite 37, 17 suite 38, 10 suite 39, 6 suite 40, 4 suite 41, 2 suite 42, 2 suite 43, 3 suite 44, 6 suite 45 (6 skipped; see the suite log for reasons), 6 suite 46, 4 suite 47, 6 suite 48, 8 suite 49, 8 suite 50, 11 suite 51, 6 suite 52, 7 suite 53, 15 suite 54, 13 suite 55, 3 suite 56, 20 suite 57, 3 suite 58, 8 suite 59, 4 suite 60, 9 suite 61, 2 suite 62, 2 suite 63, 17 suite 64, 57 suite 65, 7 suite 66, 17 suite 67, 17 suite 68, 6 suite 69, 10 suite 70, 7 suite 71, 37 suite 72: PASS ([record](../verification/release-1.172.0.json))

Cross-host state:

- GitHub: synchronized. `main` at `6c6a6b9`; workflows Refresh current release notes 42296054438, Publish verified Studio release 42296054445, Check Studio sources 42296054289: success; [v1.172.0](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.172.0) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (1615 of 1615) ([record](../verification/github-publication-1.172.0.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261106-05

- Origin: cloud-code
- Baseline: `b0df718` (main, package 1.172.0); full SHA in the commit trailer
- Result: the commit carrying this entry
- Package version: 1.172.0 (unchanged)
- Trigger: owner request 2026-11-06 ("przygotuj testy całego studia") for whole-Studio behaviour tests on his Claude API credits; repository test infrastructure, not a Studio feature
- Scope: `host_eval.py` gains a billed API mode with a whole-run dollar ceiling (`--max-cost-usd`, required with `--allow-api-billing`) and records `cost_usd`; `scripts/host_eval_api.sh` runs the gate, one suite or every suite under one ceiling; a manual GitHub workflow runs it with the `ANTHROPIC_API_KEY` secret; the new coverage suite (CV01 to CV05) names the five skills no suite named; a unit test requires a case for every skill. Before: 6 of 37 skills had no case and an API key made the harness exit 2; after: 36 of 37 (the legacy alias excepted) and capped API runs.
- Shared package changed: no

Verification:

- `tests/test_host_eval.py`: PASS (offline, nothing spent); `host_eval_api.sh all 0.25` against a stand-in `claude`: stopped after the first case over the ceiling, skipped the other suites and the companion suite (record removed)
- API run: release gate on the owner's go-ahead, GitHub run 42304905886: 5 of 5 PASS, USD 0.33 ([record](../verification/host-evals/2026-11-06-1.172.0-gate-api.json))

Cross-host state:

- GitHub: pending until this commit is on `main`
- ChatGPT Work: not affected (package unchanged)
- Codex: not affected

## CC-20261107-01

- Origin: cloud-code
- Branch: `main`, fast-forwarded into `main` under the owner's standing rule
- Baseline: `4cf066e` (main, package 1.172.0); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.173.0)
- Package version: 1.172.0 -> 1.173.0
- Scope: Adds the stickman explainer craft reference to hyperframes-workflow (own words from reviews of stickman-kino and Stickman Video Director), routes stickman and faceless explainers to it and to the new Toolbox entry stickman-kino when installed, and pins Toolbox 1.11.0.
- Shared package changed: yes; 11 changed, 1 added, 0 removed ([scope](../verification/scope-1.173.0.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 244 Node tests (233 passing, 11 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 5 suite 3, 6 suite 4, 6 suite 5, 13 suite 6, 14 suite 7, 2 suite 8, 13 suite 9, 6 suite 10, 7 suite 11, 8 suite 12 (3 skipped; see the suite log for reasons), 23 suite 13, 20 suite 14, 24 suite 15, 22 suite 16, 40 suite 17, 6 suite 18, 14 suite 19, 10 suite 20, 14 suite 21, 36 suite 22, 11 suite 23, 5 suite 24, 17 suite 25, 12 suite 26 (12 skipped; see the suite log for reasons), 2 suite 27, 8 suite 28, 8 suite 29, 16 suite 30, 17 suite 31, 12 suite 32, 6 suite 33, 4 suite 34, 45 suite 35, 21 suite 36, 27 suite 37, 17 suite 38, 10 suite 39, 6 suite 40, 4 suite 41, 2 suite 42, 2 suite 43, 3 suite 44, 6 suite 45 (6 skipped; see the suite log for reasons), 6 suite 46, 4 suite 47, 6 suite 48, 8 suite 49, 8 suite 50, 11 suite 51, 6 suite 52, 7 suite 53, 15 suite 54, 13 suite 55, 3 suite 56, 20 suite 57, 3 suite 58, 8 suite 59, 4 suite 60, 9 suite 61, 2 suite 62, 2 suite 63, 17 suite 64, 57 suite 65, 7 suite 66, 17 suite 67, 17 suite 68, 6 suite 69, 10 suite 70, 7 suite 71, 41 suite 72: PASS ([record](../verification/release-1.173.0.json))

Cross-host state:

- GitHub: synchronized. `main` at `b6db62b`; workflows Refresh current release notes 42354822322, Publish verified Studio release 42354822321, Check Studio sources 42354822369: success; [v1.173.0](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.173.0) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (1616 of 1616) ([record](../verification/github-publication-1.173.0.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261107-02

- Origin: cloud-code
- Branch: `main`, fast-forwarded into `main` under the owner's standing rule
- Baseline: `9aa5650` (main, package 1.173.0); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.173.1)
- Package version: 1.173.0 -> 1.173.1
- Scope: Studio 1.173.1 fixes the defects of the first full API host-evaluation pass (51 FAIL of 159): the orchestrator description and entry route every Studio message to its owning skill, four skills open their references before writing, three name FrameCore Open Assets as the asset source, and contrast questions are measured. Validator and check_all pass; local gate 5/5 PASS.
- Shared package changed: yes; 15 changed, 0 added, 0 removed ([scope](../verification/scope-1.173.1.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 244 Node tests (233 passing, 11 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 5 suite 3, 6 suite 4, 6 suite 5, 13 suite 6, 14 suite 7, 2 suite 8, 13 suite 9, 6 suite 10, 7 suite 11, 8 suite 12 (3 skipped; see the suite log for reasons), 23 suite 13, 20 suite 14, 24 suite 15, 22 suite 16, 40 suite 17, 6 suite 18, 14 suite 19, 10 suite 20, 14 suite 21, 36 suite 22, 11 suite 23, 5 suite 24, 17 suite 25, 12 suite 26 (12 skipped; see the suite log for reasons), 2 suite 27, 8 suite 28, 8 suite 29, 16 suite 30, 17 suite 31, 12 suite 32, 6 suite 33, 4 suite 34, 45 suite 35, 21 suite 36, 27 suite 37, 17 suite 38, 10 suite 39, 6 suite 40, 4 suite 41, 2 suite 42, 2 suite 43, 3 suite 44, 6 suite 45 (6 skipped; see the suite log for reasons), 6 suite 46, 4 suite 47, 6 suite 48, 8 suite 49, 8 suite 50, 11 suite 51, 6 suite 52, 7 suite 53, 15 suite 54, 13 suite 55, 3 suite 56, 20 suite 57, 3 suite 58, 8 suite 59, 4 suite 60, 9 suite 61, 2 suite 62, 2 suite 63, 17 suite 64, 57 suite 65, 7 suite 66, 17 suite 67, 17 suite 68, 6 suite 69, 10 suite 70, 7 suite 71, 41 suite 72: PASS ([record](../verification/release-1.173.1.json))

Cross-host state:

- GitHub: synchronized. `main` at `dea90d3`; workflows Refresh current release notes 42363338671, Check Studio sources 42363338682, Publish verified Studio release 42363338619: success; [v1.173.1](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.173.1) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (1616 of 1616) ([record](../verification/github-publication-1.173.1.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261107-03

- Origin: cloud-code
- Branch: `release-1.173.2`, fast-forwarded into `main` under the owner's standing rule
- Baseline: `d84285b` (main, package 1.173.1); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.173.2)
- Package version: 1.173.1 -> 1.173.2
- Scope: Pins Toolbox 1.12.0 (adc8094: new cutaway entry) in the extension and companion registries; consistency after the Toolbox release.
- Shared package changed: yes; 10 changed, 0 added, 0 removed ([scope](../verification/scope-1.173.2.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 244 Node tests (233 passing, 11 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 5 suite 3, 6 suite 4, 6 suite 5, 13 suite 6, 14 suite 7, 2 suite 8, 13 suite 9, 6 suite 10, 7 suite 11, 8 suite 12 (3 skipped; see the suite log for reasons), 23 suite 13, 20 suite 14, 24 suite 15, 22 suite 16, 40 suite 17, 6 suite 18, 14 suite 19, 10 suite 20, 14 suite 21, 36 suite 22, 11 suite 23, 5 suite 24, 17 suite 25, 12 suite 26 (12 skipped; see the suite log for reasons), 2 suite 27, 8 suite 28, 8 suite 29, 16 suite 30, 17 suite 31, 12 suite 32, 6 suite 33, 4 suite 34, 45 suite 35, 21 suite 36, 27 suite 37, 17 suite 38, 10 suite 39, 6 suite 40, 4 suite 41, 2 suite 42, 2 suite 43, 3 suite 44, 6 suite 45 (6 skipped; see the suite log for reasons), 6 suite 46, 4 suite 47, 6 suite 48, 8 suite 49, 8 suite 50, 11 suite 51, 6 suite 52, 7 suite 53, 15 suite 54, 13 suite 55, 3 suite 56, 20 suite 57, 3 suite 58, 8 suite 59, 4 suite 60, 9 suite 61, 2 suite 62, 2 suite 63, 17 suite 64, 57 suite 65, 7 suite 66, 17 suite 67, 17 suite 68, 6 suite 69, 10 suite 70, 7 suite 71, 41 suite 72: PASS ([record](../verification/release-1.173.2.json))

Cross-host state:

- GitHub: synchronized. `main` at `1caffe1`; workflows Refresh current release notes 42366043574, Publish verified Studio release 42366043550, Check Studio sources 42366043525: success; [v1.173.2](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.173.2) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (1616 of 1616) ([record](../verification/github-publication-1.173.2.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261107-03

- Origin: cloud-code
- Baseline: `ec33127` (main, package 1.173.1); full SHA in the commit trailer
- Result: `d84285b` (cases target) and the commit carrying this entry (records)
- Package version: 1.173.1 (unchanged)
- Trigger: owner decision 2026-11-07 ("Naprawić i powtórzyć test"): rerun only the 51 failures of the full API pass after the 1.173.1 fixes
- Scope: `scripts/host_eval_api.sh cases` and the workflow input `cases` (`suite:ID,ID;suite:ID`) run chosen cases; the rerun records are added. Before: 51 FAIL; after: 21 of them PASS, 30 FAIL ([triage](host-evals.md#api-runs-owner-request-2026-11-06)).
- Shared package changed: no

Verification:

- `bash scripts/check_all.sh --fast`: PASS; `host_eval_api.sh` case parsing checked offline
- API run: GitHub run 42365023120 on the owner's go-ahead: 21 PASS, 30 FAIL, USD 4.26 (records `verification/host-evals/2026-11-07-1.173.1-*-api.json`)

Cross-host state:

- GitHub: pending until this commit is on `main`
- ChatGPT Work: not affected (package unchanged)
- Codex: not affected

## CC-20261107-04

- Origin: cloud-code
- Branch: `main`, fast-forwarded into `main` under the owner's standing rule
- Baseline: `cf2b7af` (main, package 1.173.2); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.173.3)
- Package version: 1.173.2 -> 1.173.3
- Scope: Studio 1.173.3 is the second round of fixes after the API rerun of the 51 failures (30 still failing on 1.173.1): routing before asking for missing files, Motion Graphics opening its kit or reference first, and Open Assets named at the start of asset sourcing replies. Validator and check_all pass.
- Shared package changed: yes; 9 changed, 0 added, 0 removed ([scope](../verification/scope-1.173.3.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 244 Node tests (233 passing, 11 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 5 suite 3, 6 suite 4, 6 suite 5, 13 suite 6, 14 suite 7, 2 suite 8, 13 suite 9, 6 suite 10, 7 suite 11, 8 suite 12 (3 skipped; see the suite log for reasons), 23 suite 13, 20 suite 14, 24 suite 15, 22 suite 16, 40 suite 17, 6 suite 18, 14 suite 19, 10 suite 20, 14 suite 21, 36 suite 22, 11 suite 23, 5 suite 24, 17 suite 25, 12 suite 26 (12 skipped; see the suite log for reasons), 2 suite 27, 8 suite 28, 8 suite 29, 16 suite 30, 17 suite 31, 12 suite 32, 6 suite 33, 4 suite 34, 45 suite 35, 21 suite 36, 27 suite 37, 17 suite 38, 10 suite 39, 6 suite 40, 4 suite 41, 2 suite 42, 2 suite 43, 3 suite 44, 6 suite 45 (6 skipped; see the suite log for reasons), 6 suite 46, 4 suite 47, 6 suite 48, 8 suite 49, 8 suite 50, 11 suite 51, 6 suite 52, 7 suite 53, 15 suite 54, 13 suite 55, 3 suite 56, 20 suite 57, 3 suite 58, 8 suite 59, 4 suite 60, 9 suite 61, 2 suite 62, 2 suite 63, 17 suite 64, 57 suite 65, 7 suite 66, 17 suite 67, 17 suite 68, 6 suite 69, 10 suite 70, 7 suite 71, 41 suite 72: PASS ([record](../verification/release-1.173.3.json))

Cross-host state:

- GitHub: synchronized. `main` at `5971f88`; workflows Refresh current release notes 42369799386, Publish verified Studio release 42369799564, Check Studio sources 42369799390: success; [v1.173.3](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.173.3) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (1616 of 1616) ([record](../verification/github-publication-1.173.3.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261107-05

- Origin: cloud-code
- Baseline: `ac8a01d` (main, package 1.173.3); full SHA in the commit trailer
- Result: the commit carrying this entry (records only)
- Package version: 1.173.3 (unchanged)
- Trigger: owner decision 2026-11-07 ("Druga runda poprawek i pełny test"): full API pass after the second round of fixes
- Scope: records of the full pass. Before (1.172.0): 108 PASS, 51 FAIL; after (1.173.3): 133 PASS, 25 FAIL, 1 not run ([triage](host-evals.md#api-runs-owner-request-2026-11-06)).
- Shared package changed: no

Verification:

- API run: GitHub run 42371075106 on the owner's go-ahead, USD 14.15 (records `verification/host-evals/2026-11-07-1.173.3-*-api.json`)

Cross-host state:

- GitHub: pending until this commit is on `main`
- ChatGPT Work: not affected (package unchanged)
- Codex: not affected

## CC-20261107-06

- Origin: cloud-code
- Branch: `main`, fast-forwarded into `main` under the owner's standing rule
- Baseline: `ced3a9f` (main, package 1.173.3); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.173.4)
- Package version: 1.173.3 -> 1.173.4
- Scope: Studio 1.173.4 makes six skill descriptions open with when to use them, so short requests without the Studio name reach their owner (7 of 8 such failures pass locally). Validator and check_all pass.
- Shared package changed: yes; 13 changed, 0 added, 0 removed ([scope](../verification/scope-1.173.4.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 244 Node tests (233 passing, 11 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 5 suite 3, 6 suite 4, 6 suite 5, 13 suite 6, 14 suite 7, 2 suite 8, 13 suite 9, 6 suite 10, 7 suite 11, 8 suite 12 (3 skipped; see the suite log for reasons), 23 suite 13, 20 suite 14, 24 suite 15, 22 suite 16, 40 suite 17, 6 suite 18, 14 suite 19, 10 suite 20, 14 suite 21, 36 suite 22, 11 suite 23, 5 suite 24, 17 suite 25, 12 suite 26 (12 skipped; see the suite log for reasons), 2 suite 27, 8 suite 28, 8 suite 29, 16 suite 30, 17 suite 31, 12 suite 32, 6 suite 33, 4 suite 34, 45 suite 35, 21 suite 36, 27 suite 37, 17 suite 38, 10 suite 39, 6 suite 40, 4 suite 41, 2 suite 42, 2 suite 43, 3 suite 44, 6 suite 45 (6 skipped; see the suite log for reasons), 6 suite 46, 4 suite 47, 6 suite 48, 8 suite 49, 8 suite 50, 11 suite 51, 6 suite 52, 7 suite 53, 15 suite 54, 13 suite 55, 3 suite 56, 20 suite 57, 3 suite 58, 8 suite 59, 4 suite 60, 9 suite 61, 2 suite 62, 2 suite 63, 17 suite 64, 57 suite 65, 7 suite 66, 17 suite 67, 17 suite 68, 6 suite 69, 10 suite 70, 7 suite 71, 41 suite 72: PASS ([record](../verification/release-1.173.4.json))

Cross-host state:

- GitHub: synchronized. `main` at `f5d85d4`; workflows Refresh current release notes 42387180906, Publish verified Studio release 42387181019, Check Studio sources 42387180887: success; [v1.173.4](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.173.4) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (1616 of 1616) ([record](../verification/github-publication-1.173.4.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261107-07

- Origin: cloud-code
- Branch: `main`, fast-forwarded into `main` under the owner's standing rule
- Baseline: `76bc602` (main, package 1.173.4); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.174.0)
- Package version: 1.173.4 -> 1.174.0
- Scope: Studio 1.174.0 (owner request 2026-11-07) adds After Effects craft to Motion Graphics, editor craft to FrameCut, a routing table for the 16 Toolbox motion entries, and FrameCut transition styles, audio micro-fades at hard cuts, a silence cut plan and a beat grid. Validator and check_all pass; new framecut_editor_test.py 8 tests.
- Shared package changed: yes; 17 changed, 4 added, 0 removed ([scope](../verification/scope-1.174.0.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 244 Node tests (233 passing, 11 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 5 suite 3, 6 suite 4, 6 suite 5, 13 suite 6, 14 suite 7, 2 suite 8, 13 suite 9, 6 suite 10, 7 suite 11, 8 suite 12 (3 skipped; see the suite log for reasons), 23 suite 13, 20 suite 14, 24 suite 15, 22 suite 16, 40 suite 17, 6 suite 18, 14 suite 19, 10 suite 20, 14 suite 21, 36 suite 22, 11 suite 23, 5 suite 24, 17 suite 25, 12 suite 26 (12 skipped; see the suite log for reasons), 2 suite 27, 8 suite 28, 8 suite 29, 16 suite 30, 17 suite 31, 12 suite 32, 6 suite 33, 4 suite 34, 45 suite 35, 21 suite 36, 27 suite 37, 17 suite 38, 10 suite 39, 8 suite 40, 6 suite 41, 4 suite 42, 2 suite 43, 2 suite 44, 3 suite 45, 6 suite 46 (6 skipped; see the suite log for reasons), 6 suite 47, 4 suite 48, 6 suite 49, 8 suite 50, 8 suite 51, 11 suite 52, 6 suite 53, 7 suite 54, 15 suite 55, 13 suite 56, 3 suite 57, 20 suite 58, 3 suite 59, 8 suite 60, 4 suite 61, 9 suite 62, 2 suite 63, 2 suite 64, 17 suite 65, 57 suite 66, 7 suite 67, 17 suite 68, 17 suite 69, 6 suite 70, 10 suite 71, 7 suite 72, 41 suite 73: PASS ([record](../verification/release-1.174.0.json))

Cross-host state:

- GitHub: synchronized. `main` at `72c148d`; workflows Refresh current release notes 42389738044, Publish verified Studio release 42389738185, Check Studio sources 42389738240: success; [v1.174.0](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.174.0) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (1620 of 1620) ([record](../verification/github-publication-1.174.0.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261108-01

- Origin: cloud-code
- Branch: `main`, fast-forwarded into `main` under the owner's standing rule
- Baseline: `074bb47` (main, package 1.174.0); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.174.1)
- Package version: 1.174.0 -> 1.174.1
- Scope: Studio 1.174.1 adds verified facts from the owner's Gemini and ChatGPT Deep Research reports to the After Effects and editor craft compendia (text only, no engine change). Checks pass; no host or API evaluation was run (NOT_RUN).
- Shared package changed: yes; 9 changed, 0 added, 0 removed ([scope](../verification/scope-1.174.1.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 244 Node tests (233 passing, 11 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 5 suite 3, 6 suite 4, 6 suite 5, 13 suite 6, 14 suite 7, 2 suite 8, 13 suite 9, 6 suite 10, 7 suite 11, 8 suite 12 (3 skipped; see the suite log for reasons), 23 suite 13, 20 suite 14, 24 suite 15, 22 suite 16, 40 suite 17, 6 suite 18, 14 suite 19, 10 suite 20, 14 suite 21, 36 suite 22, 11 suite 23, 5 suite 24, 17 suite 25, 12 suite 26 (12 skipped; see the suite log for reasons), 2 suite 27, 8 suite 28, 8 suite 29, 16 suite 30, 17 suite 31, 12 suite 32, 6 suite 33, 4 suite 34, 45 suite 35, 21 suite 36, 27 suite 37, 17 suite 38, 10 suite 39, 8 suite 40, 6 suite 41, 4 suite 42, 2 suite 43, 2 suite 44, 3 suite 45, 6 suite 46 (6 skipped; see the suite log for reasons), 6 suite 47, 4 suite 48, 6 suite 49, 8 suite 50, 8 suite 51, 11 suite 52, 6 suite 53, 7 suite 54, 15 suite 55, 13 suite 56, 3 suite 57, 20 suite 58, 3 suite 59, 8 suite 60, 4 suite 61, 9 suite 62, 2 suite 63, 2 suite 64, 17 suite 65, 57 suite 66, 7 suite 67, 17 suite 68, 17 suite 69, 6 suite 70, 10 suite 71, 7 suite 72, 41 suite 73: PASS ([record](../verification/release-1.174.1.json))

Cross-host state:

- GitHub: synchronized. `main` at `7abaa12`; workflows Refresh current release notes 42462783395, Publish verified Studio release 42462783457, Check Studio sources 42462783458: success; [v1.174.1](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.174.1) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (1620 of 1620) ([record](../verification/github-publication-1.174.1.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CW-20261110-03

- Origin: chatgpt-work
- Branch: `main`
- Baseline: `8ee1e061caab9c58eed96b8eaa6de6bd8fd7c0ba`
- Result: the commit carrying this entry (repository documentation and source attachment only)
- Package version: 1.174.1 (unchanged)
- Trigger: owner request to publish the supplied eleven-effect ZIP with an independent assessment, followed by the instruction that Claude must read all handovers, present a step-by-step plan and remove the temporary materials and all older development handovers.
- Scope: unchanged ZIP and separate assessment in `docs/source-packs/11-free-video-effects/`; support link in the existing Crème de la Crème handover; temporary-material notices in both current handovers; intake and cleanup instruction in the roadmap. No new handover is created and no handover is deleted before Claude's intake.
- Shared package changed: no; no catalog, runtime, version, manifest, installed plugin or hosted release changed.

Verification:

- Archive CRC, inventory, original/member SHA-256, documentation links, preservation of earlier handover content and change-scope checks: PASS; six paths affected, with no shared-package change.
- Canonical Studio validator and full `bash scripts/check_all.sh`: PASS, both exited 0. The Node set reports 244 tests: 233 passed, 11 optional tests skipped; other optional skips remain unverified.
- Source-pack rendering, sound review, installation and fresh-host acceptance: NOT_RUN. Optional skipped repository checks do not certify those behaviors.

Cross-host state:

- GitHub: pending until guarded publication and readback; publication result is reported by the saving session.
- ChatGPT Work: not_run (shared package unchanged; no hosted update required).
- Codex: not_run.

## CW-20261110-04

- Origin: chatgpt-work
- Branch: `main`
- Baseline: `264c38bcf6ca8962f03f7eb4b787177e504497ec`
- Result: the commit carrying this entry (repository reference materials only)
- Package version: 1.174.1 (unchanged)
- Trigger: owner supplied the ChatGPT Work / GPT-6 Astra map experiments handover and Warsaw photogrammetry v2 ZIP for Claude, explicitly clarifying that they are one option to analyze, not the prescribed implementation direction.
- Scope: preserve both original attachments with an English evidence/scope note; link them from the existing map-companion handover and request a justified comparison/recommendation; include the packet in the previously authorized temporary-handover cleanup.
- Shared package changed: no. Map implementation, Toolbox qualification, existing plugin/runtime, manifests and release version are unchanged; Lemo remains a separate task.

Verification:

- Original attachment hashes, ZIP inventory/CRC, documentation links/anchors, preservation of the earlier map handover and bounded six-path scope: PASS; both attachments remain byte-identical, shared package unchanged.
- Canonical Studio validator and full `bash scripts/check_all.sh`: PASS, both exited 0. The Node set reports 244 tests: 233 passed, 11 optional tests skipped; optional skipped checks remain unverified.
- Source-report outcomes remain PASS_REPORTED; prototype rerender, dependency installation, map-provider access and fresh-host tests: NOT_RUN. Source rights and acquisition date remain UNKNOWN.

Cross-host state:

- GitHub: pending until guarded publication and readback; result is reported by the saving session.
- ChatGPT Work: not_run (shared package unchanged; no hosted update required).
- Codex: not_run.

## CW-20261110-05

- Origin: chatgpt-work
- Branch: `main`
- Baseline: `1eea5ddca4d1f81cb31ffeadad97e7133278bf35`
- Result: the commit carrying this entry (documentation only)
- Package version: 1.174.1 (unchanged)
- Trigger: owner asks to add Design Canvas to Claude's handover for assessment of selective Crème de la Crème extraction, then adds a separate question about fully local, internet-independent reel production comparable in quality to Opus 5.5-assisted work.
- Scope: sections 10–11 of the existing Crème de la Crème handover: Design Canvas source pin, overlap/rights findings and requested decisions; a separate offline-tool feasibility question with quality scope, hardware unknowns and proof plan. Align current external-source count to eight while preserving original screenings and separate Motion Graphics implementation, map and Lemo tasks.
- Shared package changed: no; no Toolbox entry, runtime implementation, asset import, version, manifest or hosted release change.

Verification:

- Source main remains `51a367d8d54b24f756ce6adcec1c8dea1ff98e73`; prior read-only findings were checked against this pin.
- Focused document links/scope and preservation checks: PASS; both additions and their analysis-only boundaries are present, the external-source queue has eight entries, previous topics are retained and only two documentation paths changed.
- Canonical Studio validator and full `bash scripts/check_all.sh`: PASS, both exited 0; optional skipped checks remain unverified. The canonical validator and focused document checks were rerun after the offline-tool question was added.
- Upstream execution, local browser/CLI tests, installation, Studio adaptation and renders: NOT_RUN. Upstream CI status is separate evidence.

Cross-host state:

- GitHub: pending until guarded publication and readback; result is reported by the saving session.
- ChatGPT Work: not_run (shared package unchanged; no hosted update required).
- Codex: not_run.

## CW-20261110-06

- Origin: chatgpt-work
- Branch: `main`
- Baseline: `018da662fb5c9d42fe4268d838b6d55d4659ac9d`
- Result: the commit carrying this entry (documentation only)
- Package version: 1.174.1 (unchanged)
- Trigger: the owner withdraws the separate offline-app idea from Claude's current handover and leaves it for the distant future.
- Scope: remove section 11 and its header/status/deliverable references from the Crème de la Crème handover. This supersedes the offline-tool portion of CW-20261110-05; it is no longer a current task. Preserve Design Canvas and all other research, Toolbox, Motion Graphics and map-companion topics. Do not add the CBR Studio video analysis or a replacement deferred task.
- Shared package changed: no; no runtime, version, manifest, source pack or hosted-plugin change.

Verification:

- Focused scope/preservation checks and `git diff --check`: PASS. The remaining handover equals the baseline except for the exact section/header/status/deliverable removals; only the two allowed documentation paths changed.
- Canonical Studio validator: PASS, exit 0. All commands in the full `scripts/check_all.sh` list completed successfully across the initial run and a resumed run. The initial run stopped at `framecut_development_test.py` because `/tmp` had less free space than its 2 GiB render budget; that complete suite and every remaining command passed with `TMPDIR` on the workspace filesystem (exit 0). No test or runtime code was changed, and optional skipped checks remain unverified.
- Runtime, media and hosted-client tests: NOT_RUN; not required for this documentation withdrawal.

Cross-host state:

- GitHub: pending until guarded publication and readback; result is reported by the saving session.
- ChatGPT Work: not_run (shared package unchanged; no hosted update required).
- Codex: not_run.

## CW-20261110-07

- Origin: chatgpt-work
- Branch: main
- Baseline: `2ec907ebed86202e3306cbb3e045101c1931a67b`
- Result: the commit carrying this entry (documentation only)
- Package version: 1.174.1 (unchanged)
- Trigger: owner supplies a token-efficiency research report for Claude's handover and explicitly expands its scope to the whole personal Claude environment, including desktop Code and mobile Chat, rather than Creative Studio alone.
- Scope: preserve the complete original Polish report in a temporary source pack; add section 11 to the existing handover with account/project/machine/session boundaries, native-first assessment, quality-preserving proposals, measurement and authorization limits; retain the report's two unidentified marketing/organization skill leads as a separate assessment; register the pack in the existing cleanup inventory.
- Shared package changed: no. No Toolbox entry, account setting, installed skill/plugin/hook/MCP, runtime, version or hosted release changed. The standalone offline-app task remains withdrawn.

Verification:

- Original report byte equality/SHA-256, local links, exact scope and preservation checks: PASS.
- Native scope documentation: account/project instructions, Code user-level instructions, account-synced skills and usage guidance read on 2026-11-10. This is not a complete re-audit of all report claims.
- Canonical Studio validator and full scripts/check_all.sh: PASS (exit 0). The complete suite was rerun with a workspace TMPDIR and OPENBLAS_NUM_THREADS=1, OMP_NUM_THREADS=1, MKL_NUM_THREADS=1 after two earlier runs were interrupted during slow multithreaded audio calculations; no test or runtime source was changed. Node: 233 passed, 11 skipped, 0 failed. Optional unavailable checks remained SKIP, not verified host behavior.
- Personal account/configuration/log inspection, tool installation, token benchmarks and host behavior: NOT_RUN.

Cross-host state:

- GitHub: the commit carrying this entry is prepared for guarded main publication; publication and readback results are reported by the saving session.
- ChatGPT Work: not_run (shared package unchanged; no hosted update required).
- Codex: not_run.

## CW-20261110-08

- Origin: chatgpt-work
- Branch: main
- Baseline: `ae19cde91b07026c40c84ca25330630ced955326`
- Result: the commit carrying this entry (documentation only)
- Package version: 1.174.1 (unchanged)
- Trigger: owner asks to add the screenshot-source findings to Claude's handover for possible introduction across the whole workspace.
- Scope: extend existing section 11 with Grill Me/Grilling, Agent Browser, Find Skills, existing HyperFrames reuse, and the Lance Martin cost/quality reference; request a per-host implementation proposal, bounded pilot and separate source/tool decisions. Preserve the full report and all prior handover topics.
- Shared package changed: no. No account configuration, tool installation, Toolbox admission, runtime, version or hosted release change.

Verification:

- Pinned source reads: both Matt Pocock skill files, Agent Browser README and Vercel Find Skills instructions; source pins and read-only evidence limits recorded in the handover. The prior review checked the organizer's account of the talk, not the complete video.
- Focused links, scope, preservation, report integrity and git diff checks: PASS. Removing only the new subsection and reverting its header update reproduces the previous handover exactly; the original report SHA-256 is unchanged. Only the handover and this ledger changed.
- Canonical Studio validator and full scripts/check_all.sh: PASS (exit 0), with a workspace TMPDIR and OPENBLAS_NUM_THREADS=1, OMP_NUM_THREADS=1, MKL_NUM_THREADS=1 for the test process only. Optional unavailable checks remained SKIP, not verified host behavior. No runtime or test source was changed.
- Personal account inspection, installation, workspace pilot, savings measurement and host activation: NOT_RUN.

Cross-host state:

- GitHub: the commit carrying this entry is prepared for guarded main publication; publication and readback results are reported by the saving session.
- ChatGPT Work: not_run (shared package unchanged; no hosted update required).
- Codex: not_run.

## CW-20261110-09

- Origin: chatgpt-work
- Branch: main
- Baseline: `2942af902909b83441fc4c428d9debd532500c5a`
- Result: the commit carrying this entry (documentation only)
- Package version: 1.174.1 (unchanged)
- Trigger: owner supplies sarpstar/cinecode for both Toolbox and Crème de la Crème in the ongoing handover task.
- Scope: append section 12 with separate Toolbox qualification and Studio knowledge-extraction tasks; record the upstream pin, initial reject-gate findings, Lemo overlap and evidence limits; align the current research queue to nine while preserving historical screening and all other topics.
- Shared package changed: no. No Toolbox admission, source-pack import, account configuration, upstream installation, runtime, version or hosted release change.

Verification:

- Read-only upstream and Toolbox checks are recorded in section 12. Cinecode source pin: `67f9807112b97ae253d4a5f0eccaccc46c3b2633`. The moving-branch install/update and home-cache hook findings are initial source evidence, not an executed-host assessment.
- Focused scope, preservation, local links, unchanged report/source-pack integrity and git diff checks: PASS. Only the new section and nine queue/header/workflow lines change the prior handover; all earlier ledger entries and supporting files are preserved. Only the handover and this ledger changed.
- Canonical Studio validator and full scripts/check_all.sh: PASS (exit 0), with a workspace TMPDIR and OPENBLAS_NUM_THREADS=1, OMP_NUM_THREADS=1, MKL_NUM_THREADS=1 for the test process only. Optional unavailable checks remained SKIP, not verified host behavior. No runtime or test source was changed.
- Upstream installers/scripts/hooks/tests, rendering, full security review, actual host behavior and measured production benefit: NOT_RUN.

Cross-host state:

- GitHub: the commit carrying this entry is prepared for guarded main publication; publication and readback results are reported by the saving session.
- ChatGPT Work: not_run (shared package unchanged; no hosted update required).
- Codex: not_run.

## CW-20261110-10

- Origin: chatgpt-work
- Branch: main
- Baseline: `ee0bae6ae2d6d0db0cff03396a67f18267794e79`
- Result: the commit carrying this entry (documentation only)
- Package version: 1.174.1 (unchanged)
- Trigger: owner supplies Higgsfield's Bombay bazaar case study and requests a Motion Graphics development proposal that also accommodates Opus 5.5, GPT Astra and suitable future models.
- Scope: append section 13 to the existing handover, add the primary source link, distinguish reference-guided procedural reconstruction from a possible hybrid asset workflow, correct the unverified Three.js attribution, and request a model-independent comparison and bounded pilot plan. Update only the handover's header and status outside the new section.
- Shared package changed: no. No Toolbox admission, model/provider setup, runtime, version or hosted release change; the offline-app proposal remains withdrawn.

Verification:

- Primary article read in the browser; process details and limits remain publisher claims. Existing Motion Graphics ownership and render/asset guidance inspected. Search did not expose the article body; the browser page supplied the evidence.
- Focused scope, preservation, local links, source-pack integrity and git diff checks: PASS. Removing section 13 and restoring the two header/status lines reproduces the previous handover exactly; previous ledger entries and supporting files remain unchanged. Only the handover and this ledger changed.
- Canonical Studio validator and full scripts/check_all.sh: PASS (exit 0), with a workspace TMPDIR and OPENBLAS_NUM_THREADS=1, OMP_NUM_THREADS=1, MKL_NUM_THREADS=1 for the test process only. Optional unavailable checks remained SKIP, not verified host behavior. No runtime or test source was changed.
- Full video/audio review, source-code inspection, asset generation, render reproduction, model evaluation and GPU/cost benchmark: NOT_RUN.

Cross-host state:

- GitHub: the commit carrying this entry is prepared for guarded main publication; publication and readback results are reported by the saving session.
- ChatGPT Work: not_run (shared package unchanged; no hosted update required).
- Codex: not_run.

## CW-20261111-01

- Origin: chatgpt-work
- Branch: main
- Baseline: `46f37c15bfd1c7622f8f23e534d8b07eb0e0e848`
- Result: the commit carrying this entry (documentation only)
- Package version: 1.174.1 (unchanged)
- Trigger: owner supplies Generative Icons/useAnimations test results, questions the advantage over model-authored motion using Studio's current engines, and asks to add the assessment to the handover.
- Scope: append section 14 to the existing Crème de la Crème handover; retain reported pins, results, failures and host limits; identify existing Lottie/asset ownership; propose an equal-brief comparison and separate asset/knowledge/tool decisions. Update only the header/status outside the new section.
- Shared package changed: no. No assets, source packs, Toolbox/Open Assets entries, dependencies, MCP configuration, runtime, version or hosted release changed.

Verification:

- Both complete owner test reports were read. Their results remain PASS_REPORTED/FAIL_REPORTED, not fresh execution or independent media inspection. A comparative production advantage remains untested; no cross-library speed ranking is inferred.
- Focused scope, preservation, local-link and diff checks: PASS. Existing handover content is retained except its two header/status lines; this ledger entry is append-only.
- Canonical Studio validator: PASS (exit 0; existing skill-description budget warning). Full `bash scripts/check_all.sh`: PASS (exit 0). Optional/skipped checks remain unexecuted, including the unavailable Claude CLI, opt-in browser/media cases and optional GEPA dependency; this does not certify live hosts or the icon integrations.
- New icon/media tests, model/token benchmark, runtime integration and host activation: NOT_RUN.

Cross-host state:

- GitHub: the commit carrying this entry is prepared for guarded main publication; publication and exact readback results are reported by the saving session.
- ChatGPT Work: not_run (shared package unchanged; no hosted update required).
- Codex: not_run.


## CW-20261111-02

- Origin: chatgpt-work
- Branch: main
- Baseline: `4611c9c4ed44579b8a2c0224c9276d955fccd8d6`
- Result: the commit carrying this entry (documentation only)
- Package version: 1.174.1 (unchanged)
- Trigger: owner explicitly asks that Claude make the Generative Icons/useAnimations assessment decision independently.
- Scope: clarify delegated assessment authority in handover section 14; replace the preliminary library priority and NO ADD recommendation with open assessment questions; make the A/B outline an option Claude can adapt or decline with reasons. Preserve the reported findings, evidence limits and implementation authorization boundary.
- Shared package changed: no. No runtime, assets, Toolbox entries, dependency, configuration, version or hosted release changed.

Verification:

- Focused two-file scope, preservation and diff checks: PASS. Earlier handover sections and reported test evidence are unchanged; this ledger entry is append-only.
- Canonical Studio validator and full `bash scripts/check_all.sh`: PASS (exit 0). The existing skill-description budget warning and optional skipped checks remain; these checks do not certify live hosts or icon integrations.
- New icon tests, comparative benchmark, integration and hosted-client activation: NOT_RUN.

Cross-host state:

- GitHub: prepared for guarded main publication; publication and exact readback are reported by the saving session.
- ChatGPT Work: not_run (shared package unchanged; no hosted update required).
- Codex: not_run.

## CX-20261111-01

- Origin: codex
- Branch: main
- Baseline: `de4c70fb3f372492b75f50ae831cfd7973de8bf7`
- Result: the commit carrying this entry (documentation/research transfer only)
- Package version: 1.174.1 (unchanged)
- Trigger: owner asks to put the FrameCut/FrameMotion research handover in the repository for Claude, clarifies the read/applicability/warranted implementation/cleanup workflow, adds complete YouTube animation/VideoLyrics as a separate capability direction, and asks to add billion-context to the existing Claude workspace-efficiency handover.
- Scope: temporary English handover, portable original research/planning packet, public owner inventory and roadmap clarification; a separately labelled YouTube/VideoLyrics scope; and a pinned, read-only billion-context review linked from section 11 of the existing handover. The independent Deep Research tasks remain separate and unpublished. Private path maps, manuals, archives, client assets and overlay files are excluded. The packet holds 58 cards,18 examples/studies and76 source records of explicitly different access depth, including seven analytically checked specialist sections.
- Shared package changed: no. No plugin version, runtime, installation, hosted release, provider call or new implementation repository.

Verification:

- Concurrent work preserved: CW-20261111-01 icon assessment, its header updates and CW-20261111-02 delegated assessment clarification retained exactly. Only the two documentation files changed between tested baseline and integration parent; executable source/tests are byte-identical.
- Portable packet independent review: PASS within documentation/provenance scope, not architecture or native/perceptual approval. Export hashes, local links, counts and private exclusions checked.
- Canonical validator: PASS. `bash scripts/check_all.sh`: exit 0, with optional skips retained. Node: 233 passed, 11 skipped, zero failed; Python suite totals are recorded in the verification receipt. Environment: workspace TMPDIR, approved host execution for browser fixtures, and a temporary no-space FFmpeg wrapper forwarding to the existing installation. Earlier ENOSPC, sandbox browser and unquoted-path fixture failures are retained in local logs; no product source or test was changed to obtain this result.
- billion-context: selected code/license/benchmark sources inspected at `dc041dd1ab1a014efa352ba47a6f31fc47f55284`; installation, integration and model evaluation NOT_RUN. Candidate-only, no token-saving claim for Claude.
- Research/native distinction: no new native-editor operation, rendered study, listening or audience assessment. Existing source tests do not validate the new craft studies.

Cross-host state:

- GitHub: prepared for guarded main publication; the saving session records remote readback.
- ChatGPT Work: not_run (shared package unchanged; no hosted update needed).
- Codex: not_run for new plugin/creative behavior; documentation checks only.

## CX-20261111-02

- Origin: codex
- Branch: main
- Baseline: `a0375f5a4ce31e36a1f179307db22a1dd77331ca`
- Result: the commit carrying this entry (research/documentation transfer)
- Package version: 1.174.1 (unchanged)
- Trigger: owner explicitly asks to monitor completed Deep Research tasks and put full results/handoffs in the repository for Claude; owner also supplies three Anthropic repositories for workspace-wide assessment and classifies DR-05 as a duplicate.
- Scope: separate complete portable DR-01, DR-02, DR-03 and DR-04 packets, a research intake/status handover, roadmap pointer and a pinned Anthropic source intake in existing workspace handover section 11. Original research task directories remain read-only. No product/runtime/configuration/hosted release changes.
- Evidence: DR-01 Hipson T-0005, DR-02 T-0004, DR-03 T-0006 and DR-04 T-0007 done; independent reviews completed, with per-pack outcomes and limitations preserved. Their source/analytical controls do not certify native execution, viewing, listening or professional output quality.
- Verification: export integrity PASS for 273 original files / 184 research export files, with exact replay of 18 disclosed portability transformations and 208 local links. Canonical validator PASS; full check_all.sh exit 0: 1107 passed, 26 skipped, zero failed. Focused independent publication review PASS_WITH_LIMITATIONS with no open findings. [Verification receipt](../verification/deep-research-2026-11-11-batch1.json) retains scope and limits. The saving session records guarded publication and exact remote readback.
- Open work: DR-06 remains a distinct active study. DR-05 is a confirmed duplicate, not a completed second study. Anthropic intake is representative source inspection, not exhaustive plugin or host testing.
- Cross-host: GitHub prepared for guarded main publication; ChatGPT Work and Codex creative behavior NOT_RUN, shared package unchanged.

## CX-20261111-03

- Origin: codex
- Branch: main
- Baseline: `869ef9aa4aaec6c2270d77844c4ebaf9733eb0d0`
- Result: the commit carrying this entry (research/documentation transfer)
- Package version: 1.174.1 (unchanged)
- Trigger: owner asks to monitor and transfer every completed independent research packet, followed by short summaries of findings and value.
- Scope: full portable DR-06 YouTube episodes/series corpus and an updated research handover. Preserve the four previously published packs, their evidence and the confirmed DR-05 duplicate disposition. No product/runtime/configuration/hosted release changes.
- Evidence: DR-06 Hipson T-0008 done with current passing verification and independent PASS WITH LIMITATIONS. Main sample 44 publications/23 channels; 12 bounded deep-dive cards. Static frames from 11 films and 7 transcripts; zero complete viewings and zero listening. Full audiovisual coverage remains incomplete. Production fixtures and illustrative cost scenarios are NOT_RUN/unmeasured.
- Verification: all-five export integrity PASS: 347 original files unchanged, 226 public research files, 18 reviewed portability transformations, 274 local links. DR-06 alone retains all 38 final source files byte-identically in 42 exported files; original checker PASS and export checker 16/16 PASS. Canonical validator PASS; full check_all.sh exit 0: 1107 passed, 26 skipped, zero failed. Focused independent publication review PASS_WITH_LIMITATIONS, no open findings. [Receipt](../verification/deep-research-2026-11-11-batch2.json); exact remote readback by saving session.
- Cross-host: guarded GitHub publication and readback by saving session; ChatGPT Work and Codex creative behavior NOT_RUN, shared package unchanged.

## CC-20261111-01

- Origin: cloud-code
- Branch: main
- Baseline: `0924a098848850eb43ba8d39bcb2db1209d31b52`
- Result: the commit carrying this entry (documentation only)
- Package version: 1.174.1 (unchanged)
- Trigger: owner asks Claude to analyze the proposals ChatGPT Work and Codex pushed on 2026-11-09…11 and prepare everything for implementation by a Fable 5.2 session.
- Scope: one temporary handover with a verdict per proposal (implement, change, defer, reject), owner decisions, a phased plan with files, checks and risks; one roadmap pointer. Nothing implemented; no handover or source pack removed yet.
- Shared package changed: no.

Verification:

- Upstream spot checks (HEAD via git ls-remote, files via raw GitHub): Vork licence is non-open and HEAD moved; Cinecode installs an unpinned clone and declares three hooks; Design Canvas has no licence file; TasteSkill 2.5.1 declares a Stop hook; Shader Skills ships plugin and marketplace manifests under MIT; Lemo now ships a marketplace install; Generative Icons is MIT. No upstream code executed.
- Canonical Studio validator and full `bash scripts/check_all.sh`: see the commit's verification note.
- Implementation, renders, installs and host tests: NOT_RUN.

Cross-host state:

- GitHub: published by this session after checks.
- ChatGPT Work: not_run (shared package unchanged).
- Codex: not_run.

## CC-20261111-02

- Origin: cloud-code
- Branch: `main`, fast-forwarded into `main` under the owner's standing rule
- Baseline: `a925c20` (main, package 1.174.1); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.175.0)
- Package version: 1.174.1 -> 1.175.0
- Scope: Studio 1.175.0 stops the Python motion renderer on characters the font cannot draw, adds regression tests for FrameCut interchange, seek order and NTSC duration, and records short craft decisions from the 2026-11-11 research intake in existing references. Checks pass; host behaviour and ChatGPT Work: NOT_RUN.
- Shared package changed: yes; 18 changed, 0 added, 0 removed ([scope](../verification/scope-1.175.0.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 244 Node tests (233 passing, 11 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 5 suite 3, 6 suite 4, 6 suite 5, 13 suite 6, 14 suite 7 (1 skipped; see the suite log for reasons), 2 suite 8, 13 suite 9, 6 suite 10, 7 suite 11, 8 suite 12 (3 skipped; see the suite log for reasons), 23 suite 13, 20 suite 14, 24 suite 15, 22 suite 16, 42 suite 17, 6 suite 18, 16 suite 19, 10 suite 20, 14 suite 21, 36 suite 22, 11 suite 23, 5 suite 24 (1 skipped; see the suite log for reasons), 17 suite 25, 12 suite 26, 2 suite 27, 8 suite 28, 8 suite 29, 16 suite 30, 17 suite 31 (1 skipped; see the suite log for reasons), 12 suite 32, 6 suite 33, 4 suite 34, 46 suite 35, 21 suite 36, 27 suite 37, 17 suite 38, 10 suite 39, 8 suite 40, 6 suite 41, 4 suite 42, 2 suite 43, 2 suite 44, 3 suite 45, 6 suite 46, 6 suite 47, 4 suite 48, 6 suite 49, 8 suite 50, 8 suite 51, 11 suite 52, 6 suite 53, 7 suite 54, 15 suite 55, 13 suite 56, 3 suite 57, 20 suite 58, 3 suite 59, 8 suite 60, 4 suite 61, 9 suite 62, 2 suite 63, 2 suite 64, 17 suite 65, 57 suite 66, 7 suite 67, 17 suite 68, 17 suite 69, 6 suite 70, 10 suite 71, 7 suite 72, 41 suite 73: PASS ([record](../verification/release-1.175.0.json))

Cross-host state:

- GitHub: synchronized. `main` at `8e3d381`; workflows Refresh current release notes 43093761894, Publish verified Studio release 43093761778, Check Studio sources 43093761721: success; [v1.175.0](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.175.0) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (1620 of 1620) ([record](../verification/github-publication-1.175.0.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261111-03

- Origin: cloud-code
- Branch: `main`, fast-forwarded into `main` under the owner's standing rule
- Baseline: `8e3d381` (main, package 1.175.0); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.176.0)
- Package version: 1.175.0 -> 1.176.0
- Scope: Studio 1.176.0 adds three HyperFrames reel starters (Frame Break, Headlines, Device showcase), links them from the brief index and pins Toolbox 1.13.0 and Open Assets 0.6.0. Starters were linted and checked in a browser every 0.5 s for safe-area copy and holds; rendered video, client material and ChatGPT Work: NOT_RUN.
- Shared package changed: yes; 14 changed, 3 added, 0 removed ([scope](../verification/scope-1.176.0.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 244 Node tests (233 passing, 11 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 5 suite 3, 6 suite 4, 6 suite 5, 13 suite 6, 14 suite 7 (1 skipped; see the suite log for reasons), 2 suite 8, 13 suite 9, 6 suite 10, 7 suite 11, 8 suite 12 (3 skipped; see the suite log for reasons), 23 suite 13, 20 suite 14, 24 suite 15, 22 suite 16, 42 suite 17, 6 suite 18, 16 suite 19, 10 suite 20, 14 suite 21, 36 suite 22, 11 suite 23, 5 suite 24 (1 skipped; see the suite log for reasons), 17 suite 25, 12 suite 26, 2 suite 27, 8 suite 28, 8 suite 29, 16 suite 30, 17 suite 31 (1 skipped; see the suite log for reasons), 12 suite 32, 6 suite 33, 4 suite 34, 46 suite 35, 21 suite 36, 27 suite 37, 17 suite 38, 10 suite 39, 8 suite 40, 6 suite 41, 4 suite 42, 2 suite 43, 2 suite 44, 3 suite 45, 6 suite 46, 6 suite 47, 4 suite 48, 6 suite 49, 8 suite 50, 8 suite 51, 11 suite 52, 6 suite 53, 7 suite 54, 15 suite 55, 13 suite 56, 3 suite 57, 20 suite 58, 3 suite 59, 8 suite 60, 4 suite 61, 9 suite 62, 2 suite 63, 2 suite 64, 17 suite 65, 57 suite 66, 7 suite 67, 17 suite 68, 17 suite 69, 6 suite 70, 10 suite 71, 7 suite 72, 41 suite 73: PASS ([record](../verification/release-1.176.0.json))

Cross-host state:

- GitHub: release commit `d7278ed` is on `main`; tag and release assets: not published. Its three workflow runs (43096555699, 43096555728, 43096555780) were created on 2026-11-11 20:31 UTC and never started (still "queued" with no jobs on 2026-11-12 00:40 UTC, while later pushes ran normally; a cancel request answered "has not been queued yet"). No `v1.176.0` tag or release exists, so there is no readback and no publication record; 1.176.1 (`fc595eb`, published and read back) supersedes it.
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261111-04

- Origin: cloud-code
- Branch: main
- Baseline: `d7278ed8ecc47fdf58002340abb38796f921c6a3`
- Result: the commit carrying this entry (documentation only)
- Package version: 1.176.0 (unchanged)
- Trigger: owner instruction 2026-11-10 and decision 2026-11-11 ("cleanup: yes, copy research packs to the Mac mirror first"), Phase D of the implementation handover.
- Scope: removed all development handovers (`handover-creme-de-la-creme-2026-11-09.md`, `handover-map-motion-companion-2026-11-09.md`, `handover-framecut-framemotion-2026-11-11.md`, `handover-deep-research-2026-11-11.md`, `handover-claude-code-2026-10-27.md`, `handover-fable-implementation-2026-11-11.md`, `audit-repairs-and-handover-2026-10-24.md`) and all of `docs/source-packs/` (11 packs). Decisions, deferrals and rejections moved into `docs/roadmap.md`; links in the roadmap, CHANGELOG and research notes now point at commit `d7278ed`, the last commit that has these files. Shared-package files are unchanged; the one package link in `docs/release-history.md` that points at `main` stays until the next release.
- Shared package changed: no.

Verification:

- Copy before deletion: 271 files (handovers and packs) copied to the owner's Mac knowledge mirror; the md5 over all files matches the repository (`83e34741f92dd72a1774fa459bde54e7`).
- Canonical validator and full `scripts/check_all.sh`: PASS (run with HOME pointed at an empty folder, as for the 1.175.0 and 1.176.0 releases, because the session sandbox cannot start the user's Playwright headless shell).

Cross-host state:

- GitHub: published by this session after checks.
- ChatGPT Work: not_run (shared package unchanged).
- Codex: not_run.

## CC-20261112-01

- Origin: cloud-code
- Branch: `main`, fast-forwarded into `main` under the owner's standing rule
- Baseline: `0b4608b` (main, package 1.176.0); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.176.1)
- Package version: 1.176.0 -> 1.176.1
- Scope: Studio 1.176.1 fixes the Frame Break reel starter, whose first render failed motion activity (62 % still, longest still 2.33 s): a steady camera push, a breathing and swaying character and a slowly scaling end line bring it to 18 % still, longest 1.33 s (PASS). The three new starters now carry render evidence (four films, 1080 x 1920, 30 fps, ffprobe, contact sheets every 0.5 s, motion activity PASS). A client's material, sound and ChatGPT Work: NOT_RUN.
- Shared package changed: yes; 9 changed, 0 added, 0 removed ([scope](../verification/scope-1.176.1.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 244 Node tests (233 passing, 11 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 5 suite 3, 6 suite 4, 6 suite 5, 13 suite 6, 14 suite 7, 2 suite 8, 13 suite 9, 6 suite 10, 7 suite 11, 8 suite 12 (3 skipped; see the suite log for reasons), 23 suite 13, 20 suite 14, 24 suite 15, 22 suite 16, 42 suite 17, 6 suite 18, 16 suite 19, 10 suite 20, 14 suite 21, 36 suite 22, 11 suite 23, 5 suite 24, 17 suite 25, 12 suite 26 (12 skipped; see the suite log for reasons), 2 suite 27, 8 suite 28, 8 suite 29, 16 suite 30, 17 suite 31, 12 suite 32, 6 suite 33, 4 suite 34, 46 suite 35, 21 suite 36, 27 suite 37, 17 suite 38, 10 suite 39, 8 suite 40, 6 suite 41, 4 suite 42, 2 suite 43, 2 suite 44, 3 suite 45, 6 suite 46, 6 suite 47, 4 suite 48, 6 suite 49, 8 suite 50, 8 suite 51, 11 suite 52, 6 suite 53, 7 suite 54, 15 suite 55, 13 suite 56, 3 suite 57, 20 suite 58, 3 suite 59, 8 suite 60, 4 suite 61, 9 suite 62, 2 suite 63, 2 suite 64, 17 suite 65, 57 suite 66, 7 suite 67, 17 suite 68, 17 suite 69, 6 suite 70, 10 suite 71, 7 suite 72, 41 suite 73: PASS ([record](../verification/release-1.176.1.json))

Cross-host state:

- GitHub: synchronized. `main` at `fc595eb`; workflows Check Studio sources 43126092039, Refresh current release notes 43126092200, Publish verified Studio release 43126092284: success; [v1.176.1](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.176.1) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (1623 of 1623) ([record](../verification/github-publication-1.176.1.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261112-02

- Origin: cloud-code
- Branch: `main`, fast-forwarded into `main` under the owner's standing rule
- Baseline: `a4f7923` (main, package 1.176.1); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.177.0)
- Package version: 1.176.1 -> 1.177.0
- Scope: Studio 1.177.0, a bounded task opened by the owner on 2026-11-12: the welcome has six options (creative mode, FrameMotion, FrameCut, learning mode, skill finder, recommended repositories), with FrameMotion as the name of the existing Motion Graphics owner and FrameCut moved up from last place; `workflow-orchestrator/SKILL.md` went from 31,994 to 30,655 bytes by moving menu details to the startup reference, dropping the Polish-cues column of the owner table and shortening the language policy. Before: five options, six bytes of headroom. Five headless Claude Code cases on this build (served by claude-opus-5-5, 12 turns counting two reruns, about 2.35 M input tokens mostly cached and 16 k output tokens, about 4 minutes): Polish and English welcome byte-identical to the assets (5 of 5 first turns), `2` loads Motion Graphics and asks the first brief question, `3` loads FrameCut, `1` shows the eight areas and both paces, a Polish caption request routes to Caption Studio without the removed cues column, `6` lists the recommended repositories. Two cases were rerun with read access to the plugin folder because a headless run cannot approve reading a reference file; without that access `1` still showed the right menu from the skill text and `6` reported that it could not read the list. ChatGPT Work and Codex: NOT_RUN.
- Shared package changed: yes; 16 changed, 0 added, 0 removed ([scope](../verification/scope-1.177.0.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 244 Node tests (233 passing, 11 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 5 suite 3, 6 suite 4, 6 suite 5, 13 suite 6, 14 suite 7, 2 suite 8, 13 suite 9, 6 suite 10, 7 suite 11, 8 suite 12 (3 skipped; see the suite log for reasons), 23 suite 13, 20 suite 14, 24 suite 15, 22 suite 16, 42 suite 17, 6 suite 18, 16 suite 19, 10 suite 20, 14 suite 21, 36 suite 22, 11 suite 23, 5 suite 24, 17 suite 25, 12 suite 26 (12 skipped; see the suite log for reasons), 2 suite 27, 8 suite 28, 8 suite 29, 16 suite 30, 17 suite 31, 12 suite 32, 6 suite 33, 4 suite 34, 46 suite 35, 21 suite 36, 27 suite 37, 17 suite 38, 10 suite 39, 8 suite 40, 6 suite 41, 4 suite 42, 2 suite 43, 2 suite 44, 3 suite 45, 6 suite 46, 6 suite 47, 4 suite 48, 6 suite 49, 8 suite 50, 8 suite 51, 11 suite 52, 6 suite 53, 7 suite 54, 15 suite 55, 13 suite 56, 3 suite 57, 20 suite 58, 3 suite 59, 8 suite 60, 4 suite 61, 9 suite 62, 2 suite 63, 2 suite 64, 17 suite 65, 57 suite 66, 7 suite 67, 17 suite 68, 17 suite 69, 6 suite 70, 10 suite 71, 7 suite 72, 41 suite 73: PASS ([record](../verification/release-1.177.0.json))

Cross-host state:

- GitHub: synchronized. `main` at `4777212`; workflows Refresh current release notes 43178813880, Publish verified Studio release 43178813745, Check Studio sources 43178813750: success; [v1.177.0](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.177.0) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (1623 of 1623) ([record](../verification/github-publication-1.177.0.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261112-03

- Origin: cloud-code
- Branch: `main`, fast-forwarded into `main` under the owner's standing rule
- Baseline: `9841769` (main, package 1.177.0); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.178.0)
- Package version: 1.177.0 -> 1.178.0
- Scope: Studio's Motion Graphics module moved to the standalone FrameMotion plugin (FrameCoreWorks/framemotion 0.1.0 at 45091f4); Studio routes every motion request there, brings it as a Claude Code dependency and offers it at first setup on other hosts, and the 485 old motion package paths were deleted by the owner's decision of 2026-11-12. Caption burn-in and the delivery gate keep byte-identical copies of the renderer and two checks. 35 skills.
- Shared package changed: yes; 74 changed, 5 added, 0 removed ([scope](../verification/scope-1.178.0.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 14 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 19 suite 14, 22 suite 15, 14 suite 16, 35 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 16 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 4 suite 26, 46 suite 27, 21 suite 28, 27 suite 29, 17 suite 30, 10 suite 31, 8 suite 32, 6 suite 33, 4 suite 34, 2 suite 35, 2 suite 36, 3 suite 37, 6 suite 38, 6 suite 39, 13 suite 40, 20 suite 41, 3 suite 42, 8 suite 43, 2 suite 44, 17 suite 45, 57 suite 46, 7 suite 47, 17 suite 48, 17 suite 49, 6 suite 50, 10 suite 51, 7 suite 52, 41 suite 53: PASS ([record](../verification/release-1.178.0.json))

Cross-host state:

- GitHub: synchronized. `main` at `eacf1b4`; workflows Check Studio sources 43269588080, Refresh current release notes 43269548354, Publish verified Studio release 43269548301, Check Studio sources 43269548656: success; [v1.178.0](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.178.0) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (1143 of 1143) ([record](../verification/github-publication-1.178.0.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261112-05

- Origin: cloud-code
- Branch: `main`, fast-forwarded into `main` under the owner's standing rule
- Baseline: `4ab0322` (main, package 1.178.0); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.178.1)
- Package version: 1.178.0 -> 1.178.1
- Scope: Studio pins FrameMotion 0.1.1 (e51fc8a), a standalone plugin it orchestrates as its motion companion: companion registry entry, routing row and registry/marketplace descriptions; owner requests of 2026-11-12.
- Shared package changed: yes; 11 changed, 0 added, 0 removed ([scope](../verification/scope-1.178.1.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 14 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 19 suite 14, 22 suite 15, 14 suite 16, 36 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 16 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 4 suite 26, 46 suite 27, 21 suite 28, 27 suite 29, 17 suite 30, 10 suite 31, 8 suite 32, 6 suite 33, 4 suite 34, 2 suite 35, 2 suite 36, 3 suite 37, 6 suite 38, 6 suite 39, 13 suite 40, 20 suite 41, 3 suite 42, 8 suite 43, 2 suite 44, 17 suite 45, 57 suite 46, 7 suite 47, 17 suite 48, 17 suite 49, 6 suite 50, 10 suite 51, 7 suite 52, 41 suite 53: PASS ([record](../verification/release-1.178.1.json))

Cross-host state:

- GitHub: synchronized. `main` at `4374737`; workflows Check Studio sources 43297694131, Refresh current release notes 43297665457, Check Studio sources 43297665345, Publish verified Studio release 43297665339: success; [v1.178.1](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.178.1) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (1143 of 1143) ([record](../verification/github-publication-1.178.1.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261112-06

- Origin: cloud-code
- Branch: `fc-split`, fast-forwarded into `main` under the owner's standing rule
- Baseline: `bc3724e` (main, package 1.178.1); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.179.0)
- Package version: 1.178.1 -> 1.179.0
- Scope: Studio 1.179.0: the editing owner and the whole captions skill move to the standalone FrameCut plugin (FrameCoreWorks/framecut 0.1.0 at 30976fc); Studio routes welcome option 3, footage and captions there, pins it in its registries and marketplace (a Claude Code dependency), offers it at first setup with FrameMotion, and deletes the 54 old package paths under the owner's exception. Brand Kit 1.0.4.
- Shared package changed: yes; 64 changed, 0 added, 0 removed ([scope](../verification/scope-1.179.0.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 14 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 17 suite 17, 12 suite 18 (12 skipped; see the suite log for reasons), 8 suite 19, 8 suite 20, 16 suite 21, 17 suite 22, 12 suite 23, 6 suite 24, 6 suite 25, 4 suite 26, 2 suite 27, 2 suite 28, 3 suite 29, 6 suite 30, 6 suite 31, 13 suite 32, 20 suite 33, 3 suite 34, 8 suite 35, 2 suite 36, 17 suite 37, 57 suite 38, 7 suite 39, 17 suite 40, 17 suite 41, 6 suite 42, 10 suite 43, 7 suite 44, 41 suite 45: PASS ([record](../verification/release-1.179.0.json))

Cross-host state:

- GitHub: synchronized. `main` at `94225c9`; workflows Check Studio sources 43313638929, Refresh current release notes 43313615441, Publish verified Studio release 43313615330, Check Studio sources 43313615361: success; [v1.179.0](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.179.0) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (1089 of 1089) ([record](../verification/github-publication-1.179.0.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261113-01

- Origin: cloud-code
- Branch: `main`, fast-forwarded into `main` under the owner's standing rule
- Baseline: `1ceceac` (main, package 1.179.0); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.180.0)
- Package version: 1.179.0 -> 1.180.0
- Scope: Repair release after the 2026-11-13 dependency review: FrameMotion and FrameCut only in their own marketplaces as cross-marketplace dependencies (no second copy), whole package from the terminal, safe cleanup of old module files after an update, routing without the deleted skills, reel workflow and sound for reels, pins FrameMotion 0.1.2, FrameCut 0.1.1, Toolbox 1.15.0, Open Assets 0.8.0.
- Shared package changed: yes; 19 changed, 3 added, 0 removed ([scope](../verification/scope-1.180.0.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 14 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 5 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 16 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 3 suite 30, 6 suite 31, 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 2 suite 37, 17 suite 38, 57 suite 39, 7 suite 40, 17 suite 41, 17 suite 42, 6 suite 43, 10 suite 44, 7 suite 45, 41 suite 46: PASS ([record](../verification/release-1.180.0.json))

Cross-host state:

- GitHub: synchronized. `main` at `807419e`; workflows Publish verified Studio release 43491488004, Check Studio sources 43491487751, Refresh current release notes 43491487763: success; [v1.180.0](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.180.0) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (1092 of 1092) ([record](../verification/github-publication-1.180.0.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261113-02

- Origin: cloud-code
- Branch: `main`, fast-forwarded into `main` under the owner's standing rule
- Baseline: `8c8e3ba` (main, package 1.180.0); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.180.1)
- Package version: 1.180.0 -> 1.180.1
- Scope: pipeline-core routes coded motion to FrameMotion instead of the deleted hyperframes-workflow skill; NOTICE and integration notes drop the motion components that moved to FrameMotion; a test guards skill text against deleted skill names.
- Shared package changed: yes; 13 changed, 0 added, 0 removed ([scope](../verification/scope-1.180.1.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 14 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 16 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 3 suite 30, 6 suite 31, 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 2 suite 37, 17 suite 38, 57 suite 39, 7 suite 40, 17 suite 41, 17 suite 42, 6 suite 43, 10 suite 44, 7 suite 45, 41 suite 46: PASS ([record](../verification/release-1.180.1.json))

Cross-host state:

- GitHub: synchronized. `main` at `3394725`; workflows Refresh current release notes 43496265258, Check Studio sources 43496265267, Publish verified Studio release 43496265346: success; [v1.180.1](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.180.1) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (1092 of 1092) ([record](../verification/github-publication-1.180.1.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261113-04

- Origin: cloud-code
- Branch: `main`, fast-forwarded into `main` under the owner's standing rule
- Baseline: `fd67083` (main, package 1.180.1); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.180.2)
- Package version: 1.180.1 -> 1.180.2
- Scope: Pins FrameMotion 0.1.3 and FrameCut 0.1.2 after the owner's end-to-end test; the Codex guide keeps one copy per plugin when Work already provides it.
- Shared package changed: yes; 9 changed, 0 added, 0 removed ([scope](../verification/scope-1.180.2.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 14 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 16 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 3 suite 30, 6 suite 31, 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 2 suite 37, 17 suite 38, 57 suite 39, 7 suite 40, 17 suite 41, 17 suite 42, 6 suite 43, 10 suite 44, 7 suite 45, 41 suite 46: PASS ([record](../verification/release-1.180.2.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261114-02

- Origin: cloud-code
- Branch: `main`, fast-forwarded into `main` under the owner's standing rule
- Baseline: `faaeecb` (main, package 1.180.2); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.180.3)
- Package version: 1.180.2 -> 1.180.3
- Scope: Pins Open Assets 0.8.1 (a platform mute/claim warning on every music record) after the owner's 2026-11-13 test; AGENTS.md keeps one installation route per plugin and host.
- Shared package changed: yes; 9 changed, 0 added, 0 removed ([scope](../verification/scope-1.180.3.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 14 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 16 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 3 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 2 suite 37, 17 suite 38, 57 suite 39, 7 suite 40, 17 suite 41, 17 suite 42, 6 suite 43, 10 suite 44, 7 suite 45, 41 suite 46: PASS ([record](../verification/release-1.180.3.json))

Cross-host state:

- GitHub: synchronized. `main` at `f8d9ee7`; workflows Refresh current release notes 43601428050, Check Studio sources 43601427995, Publish verified Studio release 43601427971: success; [v1.180.3](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.180.3) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (1092 of 1092) ([record](../verification/github-publication-1.180.3.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261114-04

- Origin: cloud-code
- Branch: `main`, fast-forwarded into `main` under the owner's standing rule
- Baseline: `e00be7f` (main, package 1.180.3); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.180.4)
- Package version: 1.180.3 -> 1.180.4
- Scope: Pins Open Assets 0.8.3, Toolbox 1.15.1, FrameMotion 0.1.4 and FrameCut 0.1.3, which answer a bare invocation with a fixed, owner-approved welcome (owner request and approval 2026-11-14).
- Shared package changed: yes; 10 changed, 0 added, 0 removed ([scope](../verification/scope-1.180.4.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 14 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 16 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 3 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 2 suite 37, 17 suite 38, 57 suite 39, 7 suite 40, 17 suite 41, 17 suite 42, 6 suite 43, 10 suite 44, 7 suite 45, 41 suite 46: PASS ([record](../verification/release-1.180.4.json))

Cross-host state:

- GitHub: synchronized. `main` at `5ae0020`; workflows Refresh current release notes 43619245820, Check Studio sources 43619245811, Publish verified Studio release 43619245773: success; [v1.180.4](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.180.4) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (1092 of 1092) ([record](../verification/github-publication-1.180.4.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261117-04

- Origin: cloud-code
- Branch: `main`, fast-forwarded into `main` under the owner's standing rule
- Baseline: `a443e61` (main, package 1.180.4); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.180.5)
- Package version: 1.180.4 -> 1.180.5
- Scope: Pins FrameMotion 0.3.1 and FrameCut 0.1.4; Creative Video Producer offers a missing FrameCut or FrameMotion once instead of editing or animating in Studio, and Audio Production sends sound checks to Earshot through Toolbox or FrameMotion (owner tests and approval 2026-11-17).
- Shared package changed: yes; 12 changed, 0 added, 0 removed ([scope](../verification/scope-1.180.5.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 14 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 16 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 3 suite 30, 6 suite 31, 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 2 suite 37, 17 suite 38, 57 suite 39, 7 suite 40, 17 suite 41, 17 suite 42, 6 suite 43, 10 suite 44, 7 suite 45, 41 suite 46: PASS ([record](../verification/release-1.180.5.json))

Cross-host state:

- GitHub: synchronized. `main` at `d63408b`; workflows Refresh current release notes 44034407529, Check Studio sources 44034407534, Publish verified Studio release 44034407738: success; [v1.180.5](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.180.5) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (1092 of 1092) ([record](../verification/github-publication-1.180.5.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261117-08

- Origin: cloud-code
- Branch: `main`, fast-forwarded into `main` under the owner's standing rule
- Baseline: `707b6c5` (main, package 1.180.5); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.180.6)
- Package version: 1.180.5 -> 1.180.6
- Scope: Pins FrameMotion 0.4.0 (every motion graphics source from Toolbox bundled 1:1, bang-motion merged into motion craft) and Toolbox 1.17.0, and removes Studio's stale examples that named motion tools as Toolbox entries (owner request 2026-11-17).
- Shared package changed: yes; 16 changed, 0 added, 0 removed ([scope](../verification/scope-1.180.6.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 14 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 16 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 3 suite 30, 6 suite 31, 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 2 suite 37, 17 suite 38, 57 suite 39, 7 suite 40, 17 suite 41, 17 suite 42, 6 suite 43, 10 suite 44, 7 suite 45, 41 suite 46: PASS ([record](../verification/release-1.180.6.json))

Cross-host state:

- GitHub: synchronized. `main` at `2189c4a`; workflows Refresh current release notes 44051274358, Publish verified Studio release 44051274317, Check Studio sources 44051274343: success; [v1.180.6](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.180.6) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (1092 of 1092) ([record](../verification/github-publication-1.180.6.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261118-01

- Origin: cloud-code
- Branch: `main`, fast-forwarded into `main` under the owner's standing rule
- Baseline: `31037b4` (main, package 1.180.6); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.180.7)
- Package version: 1.180.6 -> 1.180.7
- Scope: One marketplace for five plugins: Studio's marketplace lists Toolbox, FrameMotion and FrameCut from their own repositories (unpinned) and Open Assets (pinned); dependencies name them in the same marketplace (owner test 2026-11-18). Only package tests changed.
- Shared package changed: yes; 8 changed, 0 added, 0 removed ([scope](../verification/scope-1.180.7.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 14 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 16 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 3 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 2 suite 37, 17 suite 38, 57 suite 39, 7 suite 40, 17 suite 41, 17 suite 42, 6 suite 43, 10 suite 44, 7 suite 45, 41 suite 46: PASS ([record](../verification/release-1.180.7.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261118-02

- Origin: cloud-code
- Branch: `main`, fast-forwarded into `main` under the owner's standing rule
- Baseline: `661a20f` (main, package 1.180.7); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.180.8)
- Package version: 1.180.7 -> 1.180.8
- Scope: Voice And Narration (under Audio Production) and Brand Kit (under Marketing) are built into Studio without new skills; the separate plugins and their marketplace and registry entries are removed (owner decision 2026-11-18).
- Shared package changed: yes; 16 changed, 25 added, 0 removed ([scope](../verification/scope-1.180.8.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 14 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 16 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 3 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 2 suite 37, 17 suite 38, 57 suite 39, 17 suite 40, 17 suite 41, 6 suite 42, 10 suite 43, 41 suite 44: PASS ([record](../verification/release-1.180.8.json))

Cross-host state:

- GitHub: synchronized. `main` at `4bb9963`; workflows Refresh current release notes 44272584241, Publish verified Studio release 44272584195, Check Studio sources 44272584201: success; [v1.180.8](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.180.8) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (1117 of 1117) ([record](../verification/github-publication-1.180.8.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261118-03

- Origin: cloud-code
- Branch: `claude/project-thread-ubaggy`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `e6c9837` (main, package 1.180.8)
- Result: repository maintenance only; the shared package is unchanged (1.180.8)
- Trigger: owner review of the day's work (2026-11-18): the branch and pull request rule replaced the main-only rule, but the hookify guard, `scripts/release.py --push` and parts of AGENTS.md and CLAUDE.md still enforced pushing straight to `main`.
- Scope: `.claude/hookify.block-push-other-than-main.local.md` replaced by `hookify.block-push-to-main.local.md` (blocks a direct push to `main`, hand-pushed tags, deletions and a bare push; branch pushes pass); `release.py --push` pushes the current branch for a pull request and refuses `main`; AGENTS.md (current rule 2, development provenance), CLAUDE.md and `tests/test_hookify_rules.py` follow.
- Shared package changed: no

Verification:

- `tests/test_hookify_rules.py`, `tests/test_release.py`, `tests/test_publish_release.py`: see the pull request checks
- Before: `git push -u origin claude/x` was blocked and `release.py --push` pushed `HEAD:main`, which the 2026-11-18 ruleset rejects. After: the branch push passes, `main` is refused.

Cross-host state:

- GitHub: pending (pull request)
- ChatGPT Work: not_run (repository-only change)
- Codex: not_run

## CC-20261118-04

- Origin: cloud-code
- Branch: `claude/project-thread-qqt5kh`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `ca5e15b` (main, package 1.180.8); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.180.9)
- Package version: 1.180.8 -> 1.180.9
- Scope: Studio 1.180.9 pins Open Assets 0.9.0 (abee722) in the marketplace, the extension registry and the companion registry, after Open Assets added the Kenney, SFX Kit and Adbertiser SFX providers (owner request 2026-11-18, "podbij pin"). No other Studio change.
- Shared package changed: yes; 9 changed, 0 added, 0 removed ([scope](../verification/scope-1.180.9.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 14 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 16 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 3 suite 30, 6 suite 31, 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 2 suite 37, 17 suite 38, 57 suite 39, 17 suite 40, 17 suite 41, 6 suite 42, 10 suite 43, 41 suite 44: PASS ([record](../verification/release-1.180.9.json))

Cross-host state:

- GitHub: synchronized. `main` at `55b492f`; workflows Refresh current release notes 44410809045, Publish verified Studio release 44410809035, Check Studio sources 44410808994: success; [v1.180.9](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.180.9) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (1117 of 1117) ([record](../verification/github-publication-1.180.9.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261119-01

- Origin: cloud-code
- Branch: `feat/reel-workflow-v2-routing`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `ad85711` (main, package 1.180.9); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.180.10)
- Package version: 1.180.9 -> 1.180.10
- Scope: Studio 1.180.10 updates the reel routing text to FrameMotion's reel workflow version 2 (owner 2026-11-19): studio-contract.md and one clause in workflow-orchestrator/SKILL.md. No new skill, no behaviour change outside routing text.
- Shared package changed: yes; 8 changed, 0 added, 0 removed ([scope](../verification/scope-1.180.10.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 14 suite 6 (1 skipped; see the suite log for reasons), 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 16 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 3 suite 30, 6 suite 31, 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 2 suite 37, 17 suite 38, 57 suite 39, 17 suite 40, 17 suite 41, 6 suite 42, 10 suite 43, 41 suite 44: PASS ([record](../verification/release-1.180.10.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261127-01

- Origin: cloud-code
- Branch: `claude/project-thread-m0zc6z`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `3b1804f` (main, package 1.180.10); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.180.11)
- Package version: 1.180.10 -> 1.180.11
- Scope: Studio 1.180.11 routes smoother footage and slow motion to Toolbox's new RIFE entry rife-interpolate (owner 2026-11-27): one paragraph in workflow-orchestrator/references/extensions.md. No new skill, no behaviour change outside routing text.
- Shared package changed: yes; 8 changed, 0 added, 0 removed ([scope](../verification/scope-1.180.11.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 14 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 16 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 3 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 2 suite 37, 17 suite 38, 57 suite 39, 17 suite 40, 17 suite 41, 6 suite 42, 10 suite 43, 41 suite 44: PASS ([record](../verification/release-1.180.11.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261127-02

- Origin: cloud-code
- Branch: `claude/project-thread-xnwxza`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `14cb865` (main, package 1.180.11); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.180.12)
- Package version: 1.180.11 -> 1.180.12
- Scope: Studio 1.180.12 routes a client's 1:1 reel rebuild from a reference to FrameCut's new page, with its limits (owner 2026-11-27): one paragraph in workflow-orchestrator/references/routing-boundaries.md. No new skill, no behaviour change outside routing text.
- Shared package changed: yes; 8 changed, 0 added, 0 removed ([scope](../verification/scope-1.180.12.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 14 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 16 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 3 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 2 suite 37, 17 suite 38, 57 suite 39, 17 suite 40, 17 suite 41, 6 suite 42, 10 suite 43, 41 suite 44: PASS ([record](../verification/release-1.180.12.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261127-03

- Origin: cloud-code
- Branch: `claude/project-thread-xnwxza`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `b7fb84c` (main, package 1.180.12); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.180.13)
- Package version: 1.180.12 -> 1.180.13
- Scope: Studio 1.180.13 adds the route choice and the voice-clone limit to the 1:1 reel-rebuild routing (owner 2026-11-27): one sentence in workflow-orchestrator/references/routing-boundaries.md. No new skill, no behaviour change outside routing text.
- Shared package changed: yes; 8 changed, 0 added, 0 removed ([scope](../verification/scope-1.180.13.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 14 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 16 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 3 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 2 suite 37, 17 suite 38, 57 suite 39, 17 suite 40, 17 suite 41, 6 suite 42, 10 suite 43, 41 suite 44: PASS ([record](../verification/release-1.180.13.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261129-03

- Origin: cloud-code
- Branch: `claude/framemotion-papercraft-excalidraw`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `c8ef023` (main, package 1.180.13); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.180.14)
- Package version: 1.180.13 -> 1.180.14
- Scope: Studio 1.180.14 routes FrameMotion 0.10.0's pop-up paper worlds (papercraft) and the user's own Excalidraw drawings drawn by hand (excalidraw-sketch) (owner 2026-11-29): one row of pipeline-core/references/companion-routing.md. No new skill, no behaviour change outside routing text.
- Shared package changed: yes; 8 changed, 0 added, 0 removed ([scope](../verification/scope-1.180.14.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 14 suite 6 (1 skipped; see the suite log for reasons), 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 16 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 3 suite 30, 6 suite 31, 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 2 suite 37, 17 suite 38, 57 suite 39, 17 suite 40, 17 suite 41, 6 suite 42, 10 suite 43, 41 suite 44: PASS ([record](../verification/release-1.180.14.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261129-04

- Origin: cloud-code
- Branch: `claude/project-thread-36f247`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `da045d4` (main, package 1.180.14); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.180.15)
- Package version: 1.180.14 -> 1.180.15
- Scope: Studio 1.180.15 fixes the confirmed findings of the 2026-11-29 Fable and Gemini audits: install guides for the single marketplace, one set of companion versions (Toolbox 1.18.2, FrameMotion 0.10.0, FrameCut 0.1.15), FrameMotion's bundled Earshot registered for intake, dead references to removed sound scripts, a delivery-gate hook that counts only media without a Studio marker, root NOTICE and CI PDF tests. No new skill.
- Shared package changed: yes; 20 changed, 0 added, 0 removed ([scope](../verification/scope-1.180.15.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 18 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 3 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 2 suite 37, 18 suite 38, 57 suite 39, 17 suite 40, 17 suite 41, 6 suite 42, 10 suite 43, 41 suite 44: PASS ([record](../verification/release-1.180.15.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261129-05

- Origin: cloud-code
- Branch: `claude/project-thread-36f247`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `c8517c4` (main, package 1.180.15); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.180.16)
- Package version: 1.180.15 -> 1.180.16
- Scope: Studio 1.180.16 moves the companion versions to the 2026-11-29 audit-fix releases: Open Assets 0.9.1 pinned at d75fa88, Toolbox 1.18.3 and FrameCut 0.1.16 in both registries and the README. No new skill, no routing change.
- Shared package changed: yes; 10 changed, 0 added, 0 removed ([scope](../verification/scope-1.180.16.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 18 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 3 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 2 suite 37, 18 suite 38, 57 suite 39, 17 suite 40, 17 suite 41, 6 suite 42, 10 suite 43, 41 suite 44: PASS ([record](../verification/release-1.180.16.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261129-06

- Origin: cloud-code
- Branch: `claude/project-thread-36f247`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `5176b93` (main, package 1.180.16); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.181.0)
- Package version: 1.180.16 -> 1.181.0
- Scope: Studio 1.181.0 removes 336 unused workflow-kit files (pinned archive, SKILL.source.md copies, upstream .github assets and mirror; about 7.4 MB) on the owner's 2026-11-29 decision (audit F-006), keeping the source manifest with every hash, the 35 stubs, the cited examples and the licence, and moves changelog and ledger entries up to 1.169.1 to docs/archive/ (audit F-009). Hosted plugin pending; host behavior NOT_RUN.
- Shared package changed: yes; 17 changed, 0 added, 336 removed ([scope](../verification/scope-1.181.0.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 18 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 3 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 2 suite 37, 18 suite 38, 57 suite 39, 17 suite 40, 17 suite 41, 6 suite 42, 10 suite 43, 41 suite 44: PASS ([record](../verification/release-1.181.0.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261202-01

- Origin: cloud-code
- Branch: `claude/project-thread-yvs31t`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `b1f2ff0` (main, package 1.181.0); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.181.1)
- Package version: 1.181.0 -> 1.181.1
- Scope: Studio 1.181.1 refuses a companion result that reports succeeded or partial while its own evidence shows a failed check (K-1, deep review 2026-12-02); FrameMotion 0.10.3 fixes the source. No new skill, no routing change.
- Shared package changed: yes; 10 changed, 0 added, 0 removed ([scope](../verification/scope-1.181.1.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 18 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 3 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 2 suite 37, 19 suite 38, 57 suite 39, 17 suite 40, 17 suite 41, 6 suite 42, 10 suite 43, 41 suite 44: PASS ([record](../verification/release-1.181.1.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261202-01

- Origin: cloud-code
- Branch: `claude/project-thread-c3pe49`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `cde632c` (main, package 1.181.1); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.181.2)
- Package version: 1.181.1 -> 1.181.2
- Scope: Studio 1.181.2 records FrameMotion 0.10.2 (eec9555) in both registries and the README, lists the Open Assets operations domains and reach in the companion registry, and corrects the package README's canonical-root count (33). No new skill, no routing change. Hosted plugin pending; host behavior NOT_RUN.
- Shared package changed: yes; 10 changed, 0 added, 0 removed ([scope](../verification/scope-1.181.2.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19, 8 suite 20, 8 suite 21, 18 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 3 suite 30, 6 suite 31, 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 2 suite 37, 19 suite 38, 57 suite 39, 17 suite 40, 17 suite 41, 6 suite 42, 10 suite 43, 41 suite 44: PASS ([record](../verification/release-1.181.2.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261202-02

- Origin: cloud-code
- Branch: `claude/project-thread-c3pe49`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `e27730e` (main, package 1.181.2); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.181.3)
- Package version: 1.181.2 -> 1.181.3
- Scope: Studio 1.181.3 records FrameMotion 0.11.0 (6134c50) in both registries and the README. No new skill, no routing change. Hosted plugin pending; host behavior NOT_RUN.
- Shared package changed: yes; 9 changed, 0 added, 0 removed ([scope](../verification/scope-1.181.3.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19, 8 suite 20, 8 suite 21, 18 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 3 suite 30, 6 suite 31, 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 2 suite 37, 19 suite 38, 57 suite 39, 17 suite 40, 17 suite 41, 6 suite 42, 10 suite 43, 41 suite 44: PASS ([record](../verification/release-1.181.3.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261202-03

- Origin: cloud-code
- Branch: `claude/project-thread-ju15f9`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `e0ac098` (main, package 1.181.3); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.181.4)
- Package version: 1.181.3 -> 1.181.4
- Scope: Studio 1.181.4 records FrameMotion 0.11.1 (dac1d54) and FrameCut 0.1.17 (bd2d278) in both registries and the README. No new skill, no routing change. Hosted plugin pending; host behavior NOT_RUN.
- Shared package changed: yes; 9 changed, 0 added, 0 removed ([scope](../verification/scope-1.181.4.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 18 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 3 suite 30, 6 suite 31, 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 2 suite 37, 19 suite 38, 57 suite 39, 17 suite 40, 17 suite 41, 6 suite 42, 10 suite 43, 41 suite 44: PASS ([record](../verification/release-1.181.4.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261203-01

- Origin: cloud-code
- Branch: `claude/project-thread-aac5ov`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `65ef7b3` (main, package 1.181.4); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.181.5)
- Package version: 1.181.4 -> 1.181.5
- Scope: Studio 1.181.5 records FrameCut 0.1.18 (c1bfa85) in both registries and the README and corrects the skill counts to 33. No new skill, no routing change. Hosted plugin pending; host behavior NOT_RUN.
- Shared package changed: yes; 9 changed, 0 added, 0 removed ([scope](../verification/scope-1.181.5.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 18 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 3 suite 30, 6 suite 31, 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 2 suite 37, 19 suite 38, 57 suite 39, 17 suite 40, 17 suite 41, 6 suite 42, 10 suite 43, 41 suite 44: PASS ([record](../verification/release-1.181.5.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261203-02

- Origin: cloud-code
- Branch: `claude/project-thread-c1dmro`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `4504bd7` (main, package 1.181.5); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.181.6)
- Package version: 1.181.5 -> 1.181.6
- Scope: Studio 1.181.6 finishes audit F-009: the entry skill regains headroom (three rare-path blocks moved to their references, a stale Motion Graphics sentence names FrameMotion) and verification evidence up to 1.169.1 moves to docs/archive/. No new skill, no routing change. Hosted plugin pending; host behavior NOT_RUN.
- Shared package changed: yes; 10 changed, 0 added, 0 removed ([scope](../verification/scope-1.181.6.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 18 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 3 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 2 suite 37, 19 suite 38, 57 suite 39, 17 suite 40, 17 suite 41, 6 suite 42, 10 suite 43, 41 suite 44: PASS ([record](../verification/release-1.181.6.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261203-03

- Origin: cloud-code
- Branch: `claude/project-thread-oxnnoc`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `2b20aed` (main, package 1.181.6); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.181.7)
- Package version: 1.181.6 -> 1.181.7
- Scope: Studio 1.181.7 names FrameCut 0.1.20 (5340847: dense QA frames, back-timed music; 0.1.19 loudnorm mode) and Toolbox 1.19.0 (ffeec36: master audio gate) in its companion and extensions registries and README. No skill or routing change. Hosted plugin pending; host behavior NOT_RUN.
- Shared package changed: yes; 9 changed, 0 added, 0 removed ([scope](../verification/scope-1.181.7.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 18 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 3 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 2 suite 37, 19 suite 38, 57 suite 39, 17 suite 40, 17 suite 41, 6 suite 42, 10 suite 43, 41 suite 44: PASS ([record](../verification/release-1.181.7.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261203-04

- Origin: cloud-code
- Branch: `claude/project-thread-0ma1am`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `cb86aab` (main, package 1.181.7); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.181.8)
- Package version: 1.181.7 -> 1.181.8
- Scope: Studio 1.181.8 names FrameMotion 0.13.0 (f56d35a: blind critic and verifier from 0.12.0, lyric-sync engine) in its companion and extensions registries and README. No skill or routing change. Hosted plugin pending; host behavior NOT_RUN.
- Shared package changed: yes; 9 changed, 0 added, 0 removed ([scope](../verification/scope-1.181.8.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 18 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 3 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 2 suite 37, 19 suite 38, 57 suite 39, 17 suite 40, 17 suite 41, 6 suite 42, 10 suite 43, 41 suite 44: PASS ([record](../verification/release-1.181.8.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261203-05

- Origin: cloud-code
- Branch: `claude/project-thread-gy67mz`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `127a73f` (main, package 1.181.8); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.182.0)
- Package version: 1.181.8 -> 1.182.0
- Scope: Studio 1.182.0 removes the legacy alias skill producer-ai-task-builder (5 package paths) on the owner's 2026-12-03 decision (audit F-006); audio work routes to audio-production-director, Studio has 32 skills, and Audio Production links its own arrangement, VO and mix workbook. Hosted plugin pending; host behavior NOT_RUN.
- Shared package changed: yes; 15 changed, 0 added, 5 removed ([scope](../verification/scope-1.182.0.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 18 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 3 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 2 suite 37, 19 suite 38, 57 suite 39, 17 suite 40, 17 suite 41, 6 suite 42, 10 suite 43, 41 suite 44: PASS ([record](../verification/release-1.182.0.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261204-01

- Origin: cloud-code
- Branch: `claude/project-thread-qypiki`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `a389f89` (main, package 1.182.0); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.182.1)
- Package version: 1.182.0 -> 1.182.1
- Scope: Studio 1.182.1 names FrameMotion 0.14.0 (ee1477f: make-the-film method, film_gate.py) in its companion and extensions registries and README. No skill or routing change. Hosted plugin pending; host behavior NOT_RUN.
- Shared package changed: yes; 9 changed, 0 added, 0 removed ([scope](../verification/scope-1.182.1.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 18 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 3 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 2 suite 37, 19 suite 38, 57 suite 39, 17 suite 40, 17 suite 41, 6 suite 42, 10 suite 43, 41 suite 44: PASS ([record](../verification/release-1.182.1.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261205-01

- Origin: cloud-code
- Branch: `claude/project-thread-64ujx1`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `7383fa9` (main, package 1.182.1); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.182.2)
- Package version: 1.182.1 -> 1.182.2
- Scope: Studio 1.182.2 names FrameMotion 0.15.0 (bfa0851: photoreal scenes in Blender, layer by layer) in its companion and extensions registries and README. No skill or routing change. Hosted plugin pending; host behavior NOT_RUN.
- Shared package changed: yes; 9 changed, 0 added, 0 removed ([scope](../verification/scope-1.182.2.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 18 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 3 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 2 suite 37, 19 suite 38, 57 suite 39, 17 suite 40, 17 suite 41, 6 suite 42, 10 suite 43, 41 suite 44: PASS ([record](../verification/release-1.182.2.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261205-02

- Origin: cloud-code
- Branch: `claude/project-thread-cr0myz`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `9dcb06a` (main, package 1.182.2); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.182.3)
- Package version: 1.182.2 -> 1.182.3
- Scope: Studio 1.182.3 names FrameMotion 0.16.0 (4e2221e: Rapier physics impact starter, physics notes in the 3D workshop) in its companion and extensions registries and README. No skill or routing change. Hosted plugin pending; host behavior NOT_RUN.
- Shared package changed: yes; 9 changed, 0 added, 0 removed ([scope](../verification/scope-1.182.3.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 18 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 3 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 2 suite 37, 19 suite 38, 57 suite 39, 17 suite 40, 17 suite 41, 6 suite 42, 10 suite 43, 41 suite 44: PASS ([record](../verification/release-1.182.3.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261207-01

- Origin: cloud-code
- Branch: `claude/project-thread-oescvo`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `4cbcf27` (main, package 1.182.3); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.182.4)
- Package version: 1.182.3 -> 1.182.4
- Scope: Studio 1.182.4 pins and names Open Assets 0.10.0 (92aefa1: Button Sounds provider, sprite slicing) in its marketplace, companion and extensions registries and README. No skill or routing change. Hosted plugin pending; host behavior NOT_RUN.
- Shared package changed: yes; 9 changed, 0 added, 0 removed ([scope](../verification/scope-1.182.4.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 18 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 3 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 2 suite 37, 19 suite 38, 57 suite 39, 17 suite 40, 17 suite 41, 6 suite 42, 10 suite 43, 41 suite 44: PASS ([record](../verification/release-1.182.4.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261207-02

- Origin: cloud-code
- Branch: `claude/project-thread-5km4ao`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `16220e4` (main, package 1.182.4); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.182.5)
- Package version: 1.182.4 -> 1.182.5
- Scope: Studio 1.182.5 names FrameMotion 0.16.1 (a812995) and FrameCut 0.1.21 (5082895) in its companion and extensions registries and README after the 2026-12-07 orchestration audit, and its Earshot route table names FrameMotion and FrameCut instead of the removed Motion Graphics owner. Hosted plugin pending; host behavior NOT_RUN.
- Shared package changed: yes; 10 changed, 0 added, 0 removed ([scope](../verification/scope-1.182.5.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 18 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 3 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 2 suite 37, 19 suite 38, 57 suite 39, 17 suite 40, 17 suite 41, 6 suite 42, 10 suite 43, 41 suite 44: PASS ([record](../verification/release-1.182.5.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261207-03

- Origin: cloud-code
- Branch: `claude/project-thread-5km4ao`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `bf724e4` (main, package 1.182.5); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.182.6)
- Package version: 1.182.5 -> 1.182.6
- Scope: Studio 1.182.6 names Toolbox (Earshot) and FrameMotion for sound effect files in the Audio Production description (it named the removed Motion Graphics owner) and FrameMotion 0.16.2 (68f68a6) and FrameCut 0.1.22 (f88318a), whose descriptions now name each other, after an isolated collaboration test in Claude. Hosted plugin pending; host behavior NOT_RUN.
- Shared package changed: yes; 10 changed, 0 added, 0 removed ([scope](../verification/scope-1.182.6.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 18 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 3 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 2 suite 37, 19 suite 38, 57 suite 39, 17 suite 40, 17 suite 41, 6 suite 42, 10 suite 43, 41 suite 44: PASS ([record](../verification/release-1.182.6.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261208-01

- Origin: cloud-code
- Branch: `claude/project-thread-ngk70j`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `b201f01` (main, package 1.182.6); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.183.0)
- Package version: 1.182.6 -> 1.183.0
- Scope: Studio 1.183.0 adds the music-video editing compendium as a reference of creative-music-video-director (byte-identical with FrameCut 0.1.23, which it now names), with Vidmoat Skills CC-BY-4.0 attribution for the rules in section 13b. No new skill. Hosted plugin pending; host behavior NOT_RUN.
- Shared package changed: yes; 11 changed, 1 added, 0 removed ([scope](../verification/scope-1.183.0.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 18 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 3 suite 30, 6 suite 31, 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 2 suite 37, 19 suite 38, 57 suite 39, 17 suite 40, 17 suite 41, 6 suite 42, 10 suite 43, 41 suite 44: PASS ([record](../verification/release-1.183.0.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261208-02

- Origin: cloud-code
- Branch: `claude/project-thread-3hafy5`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `63f91bb` (main, package 1.183.0); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.183.1)
- Package version: 1.183.0 -> 1.183.1
- Scope: Studio 1.183.1 names FrameMotion 0.17.0 (867d9b6), whose visible-text audit reports missing glyphs and media and whose film_gate.py measures sound per scene, in the companion and extensions registries and the README. No skill text changed. Hosted plugin pending; host behavior NOT_RUN.
- Shared package changed: yes; 9 changed, 0 added, 0 removed ([scope](../verification/scope-1.183.1.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 18 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 3 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 2 suite 37, 19 suite 38, 57 suite 39, 17 suite 40, 17 suite 41, 6 suite 42, 10 suite 43, 41 suite 44: PASS ([record](../verification/release-1.183.1.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261208-03

- Origin: cloud-code
- Branch: `claude/project-thread-s2j7t7`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `1be6ab2` (main, package 1.183.1); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.184.0)
- Package version: 1.183.1 -> 1.184.0
- Scope: Studio 1.184.0 routes meme and reaction beats to FrameCut and FrameMotion's new meme-inserts engine, adds one rule for famous reaction clips (only from the user or Vlipsy's official MCP, offered once at the moment of need, never at installation, one licence sentence for client work), and names FrameMotion 0.18.0 (2ee6f99) and FrameCut 0.1.24 (27f3bcc). No new skill. Hosted plugin pending; host behavior NOT_RUN.
- Shared package changed: yes; 10 changed, 0 added, 0 removed ([scope](../verification/scope-1.184.0.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 18 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 3 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 2 suite 37, 19 suite 38, 57 suite 39, 17 suite 40, 17 suite 41, 6 suite 42, 10 suite 43, 41 suite 44: PASS ([record](../verification/release-1.184.0.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261209-01

- Origin: cloud-code
- Branch: `claude/project-thread-9eyh0r`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `5ad5068` (main, package 1.184.0); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.185.0)
- Package version: 1.184.0 -> 1.185.0
- Scope: Studio 1.185.0 routes a filmed-looking three.js scene or trailer to FrameMotion and names FrameMotion 0.19.0 (acd636c), which bundles the three.js cinematic scenes skill (MIT) byte for byte. No new skill. Hosted plugin pending; host behavior NOT_RUN.
- Shared package changed: yes; 9 changed, 0 added, 0 removed ([scope](../verification/scope-1.185.0.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 18 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 3 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 2 suite 37, 19 suite 38, 57 suite 39, 17 suite 40, 17 suite 41, 6 suite 42, 10 suite 43, 41 suite 44: PASS ([record](../verification/release-1.185.0.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261211-01

- Origin: cloud-code
- Branch: `claude/project-thread-64hetv`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `49dfa0e` (main, package 1.185.0); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.186.0)
- Package version: 1.185.0 -> 1.186.0
- Scope: Studio 1.186.0 routes anime hit effects, fluid looks and turning pixel objects to FrameMotion and names FrameMotion 0.20.0 (875d817), which bundles the Sakuga, Sprite-stack and Fluid engines and cinetic 2 (MIT). No new skill. Hosted plugin pending; host behavior NOT_RUN.
- Shared package changed: yes; 9 changed, 0 added, 0 removed ([scope](../verification/scope-1.186.0.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 18 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 3 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 2 suite 37, 19 suite 38, 57 suite 39, 17 suite 40, 17 suite 41, 6 suite 42, 10 suite 43, 41 suite 44: PASS ([record](../verification/release-1.186.0.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261211-02

- Origin: cloud-code
- Branch: `claude/project-thread-p1ird2`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `46d54a6` (main, package 1.186.0); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.186.1)
- Package version: 1.186.0 -> 1.186.1
- Scope: Studio 1.186.1 names FrameMotion 0.20.1 (98b1d08), which keeps one copy of the launch engine's shared files (148 byte-identical synced copies left out; 4,996 to 4,848 files, under Claude's 5,000-file limit). No routing change and no new skill. Hosted plugin pending; host behavior NOT_RUN.
- Shared package changed: yes; 9 changed, 0 added, 0 removed ([scope](../verification/scope-1.186.1.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 18 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 3 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 2 suite 37, 19 suite 38, 57 suite 39, 17 suite 40, 17 suite 41, 6 suite 42, 10 suite 43, 41 suite 44: PASS ([record](../verification/release-1.186.1.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261211-03

- Origin: cloud-code
- Branch: `claude/project-thread-3gztxx`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `31a662e` (main, package 1.186.1); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.187.0)
- Package version: 1.186.1 -> 1.187.0
- Scope: Studio 1.187.0 routes mascots and agent faces with eyes (also a site bot) to FrameMotion and names FrameMotion 0.21.0 (2628f0f), which adds the Bot Avatar engine built on open-bot-avatar (MIT). No new skill. Hosted plugin pending; host behavior NOT_RUN.
- Shared package changed: yes; 9 changed, 0 added, 0 removed ([scope](../verification/scope-1.187.0.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 18 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 3 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 2 suite 37, 19 suite 38, 57 suite 39, 17 suite 40, 17 suite 41, 6 suite 42, 10 suite 43, 41 suite 44: PASS ([record](../verification/release-1.187.0.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261211-04

- Origin: cloud-code
- Branch: `claude/project-thread-ghgrsh`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `7e443ee` (main, package 1.187.0); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.187.1)
- Package version: 1.187.0 -> 1.187.1
- Scope: Studio 1.187.1 names FrameMotion 0.22.0 (fa8f99f) and FrameCut 0.1.25 (9482eb0), which add CTC forced alignment of word times (adapted from WhisperX, BSD-2-Clause, without pyannote). No routing change and no new skill. Hosted plugin pending; host behavior NOT_RUN.
- Shared package changed: yes; 9 changed, 0 added, 0 removed ([scope](../verification/scope-1.187.1.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 18 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 3 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 2 suite 37, 19 suite 38, 57 suite 39, 17 suite 40, 17 suite 41, 6 suite 42, 10 suite 43, 41 suite 44: PASS ([record](../verification/release-1.187.1.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261213-01

- Origin: cloud-code
- Branch: `claude/project-thread-e0pfx6`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `32ce3e6` (main, package 1.187.1); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.187.2)
- Package version: 1.187.1 -> 1.187.2
- Scope: Studio 1.187.2 names FrameMotion 0.24.0 (13f5437), which adds Takumi still plates (0.23.0) and the iart motion skills with a sync check (0.24.0). No routing change and no new skill. Hosted plugin pending; host behavior NOT_RUN.
- Shared package changed: yes; 9 changed, 0 added, 0 removed ([scope](../verification/scope-1.187.2.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 18 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 3 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 2 suite 37, 19 suite 38, 57 suite 39, 17 suite 40, 17 suite 41, 6 suite 42, 10 suite 43, 41 suite 44: PASS ([record](../verification/release-1.187.2.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261213-04

- Origin: cloud-code
- Branch: `claude/project-thread-usi7s2`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `69e5c9f` (main, package 1.187.2); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.187.3)
- Package version: 1.187.2 -> 1.187.3
- Scope: Studio 1.187.3 names FrameMotion 0.25.0 (b80a429), which adds the style finder (630 C++ 3D styles and FrameMotion's engines, three directions with control frames). No routing change and no new skill. Hosted plugin pending; host behavior NOT_RUN.
- Shared package changed: yes; 9 changed, 0 added, 0 removed ([scope](../verification/scope-1.187.3.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 18 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 3 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 2 suite 37, 19 suite 38, 57 suite 39, 17 suite 40, 17 suite 41, 6 suite 42, 10 suite 43, 41 suite 44: PASS ([record](../verification/release-1.187.3.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261215-02

- Origin: cloud-code
- Branch: `claude/project-thread-4ax1dq`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `95d5e56` (main, package 1.187.3); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.188.0)
- Package version: 1.187.3 -> 1.188.0
- Scope: Studio 1.188.0 publishes version 3 of the music-video editing page (shared with FrameCut 0.1.30) from the owner's production lessons: precise tempo with a drift test, accent map, measured dance tempo, AI-clip joins and repairs, colour lessons, client notes and file checks; the page's hash is pinned in both repositories. No routing change and no new skill. Hosted plugin pending; host behavior NOT_RUN.
- Shared package changed: yes; 9 changed, 0 added, 0 removed ([scope](../verification/scope-1.188.0.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 18 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 3 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 3 suite 37, 19 suite 38, 57 suite 39, 17 suite 40, 17 suite 41, 6 suite 42, 10 suite 43, 41 suite 44: PASS ([record](../verification/release-1.188.0.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261215-04

- Origin: cloud-code
- Branch: `claude/project-thread-4ax1dq`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `b56a866` (main, package 1.188.0); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.189.0)
- Package version: 1.188.0 -> 1.189.0
- Scope: Studio 1.189.0 adds the generative music-video production method (stages 0-9 with approvals, song measured first, shots on bars, cards with control points, look test, start and end frames, asynchronous dance and crowd prompts, clip intake, checklists) as a reference of the music-video owner, a generative branch in the Artist-led Music Video blueprint, a routing sentence, producer gates, an intake question and links from every stage owner kept by the knowledge wiring test. No new skill; orchestrator SKILL.md unchanged. Hosted plugin pending; host behavior NOT_RUN.
- Shared package changed: yes; 22 changed, 1 added, 0 removed ([scope](../verification/scope-1.189.0.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 18 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 3 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 3 suite 37, 19 suite 38, 57 suite 39, 17 suite 40, 17 suite 41, 6 suite 42, 10 suite 43, 41 suite 44: PASS ([record](../verification/release-1.189.0.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261215-07

- Origin: cloud-code
- Branch: `claude/project-thread-4ax1dq`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `436d7b5` (main, package 1.189.0); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.190.0)
- Package version: 1.189.0 -> 1.190.0
- Scope: Studio 1.190.0 adds clip intake checks (pixel format, generator sound, hazy or dark start, first frame against the approved start frame), two delivery-gate checks (4:2:0 for H.264/HEVC, audio and picture duration), generator facts dated 2026-12-15 (Meta Muse Video, MiniMax H3 Max, Seedream 5.5) and practitioner notes from music-video productions. No new skill; orchestrator SKILL.md unchanged. Hosted plugin pending; host behavior NOT_RUN.
- Shared package changed: yes; 17 changed, 0 added, 0 removed ([scope](../verification/scope-1.190.0.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 147 Node tests (146 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 19 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 4 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 3 suite 37, 19 suite 38, 57 suite 39, 17 suite 40, 17 suite 41, 6 suite 42, 10 suite 43, 41 suite 44: PASS ([record](../verification/release-1.190.0.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261217-02

- Origin: cloud-code
- Branch: `claude/project-thread-pvp2em`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `fed48e3` (main, package 1.190.0); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.191.0)
- Package version: 1.190.0 -> 1.191.0
- Scope: Studio 1.191.0 merges image and video generator releases to mid-December 2026 into the snapshots and the dialects card (names and releases rechecked 2026-12-17), adds the generator notes cache (30-day reuse, saved where the host can write a file) and a validator warning for generator cards older than 60 days. No new skill; orchestrator SKILL.md unchanged. Hosted plugin pending; host behavior NOT_RUN.
- Shared package changed: yes; 15 changed, 1 added, 0 removed ([scope](../verification/scope-1.191.0.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 148 Node tests (147 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 19 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 4 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 3 suite 37, 19 suite 38, 57 suite 39, 17 suite 40, 17 suite 41, 6 suite 42, 10 suite 43, 41 suite 44: PASS ([record](../verification/release-1.191.0.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261222-02

- Origin: cloud-code
- Branch: `claude/project-thread-yy59a0`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `578cde1` (main, package 1.191.0); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.191.1)
- Package version: 1.191.0 -> 1.191.1
- Scope: Studio 1.191.1 names FrameMotion 0.26.0 (3cc00b3) and replaces the stale PR #43. Repository community files, handover and CI action versions are tidied. No new skill. Hosted plugin pending; host behavior NOT_RUN.
- Shared package changed: yes; 9 changed, 0 added, 0 removed ([scope](../verification/scope-1.191.1.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 148 Node tests (147 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 19 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 4 suite 30, 6 suite 31, 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 3 suite 37, 19 suite 38, 57 suite 39, 17 suite 40, 17 suite 41, 6 suite 42, 10 suite 43, 41 suite 44: PASS ([record](../verification/release-1.191.1.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261222-03

- Origin: cloud-code
- Branch: `claude/project-thread-kp79dv`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `23e5c7d` (main, package 1.191.1); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.191.2)
- Package version: 1.191.1 -> 1.191.2
- Scope: Studio 1.191.2 pins and names Open Assets 0.11.0 (6f439cb: USC, National Park Service and VCSL sound sources). No skill or routing change.
- Shared package changed: yes; 9 changed, 0 added, 0 removed ([scope](../verification/scope-1.191.2.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 148 Node tests (147 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 19 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 4 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 3 suite 37, 19 suite 38, 57 suite 39, 17 suite 40, 17 suite 41, 6 suite 42, 10 suite 43, 41 suite 44: PASS ([record](../verification/release-1.191.2.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261222-04

- Origin: cloud-code
- Branch: `claude/project-thread-xdwz6i`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `cfb4158` (main, package 1.191.2); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.191.3)
- Package version: 1.191.2 -> 1.191.3
- Scope: Studio 1.191.3 knows that Claude can use, rebuild or write an engine for one film and leaves the build to FrameMotion; it names FrameMotion 0.28.0 and FrameCut 0.4.0. Host runs keep the account's plugins out. No new skill. Hosted plugin pending; the Claude apps, ChatGPT Work and Codex NOT_RUN.
- Shared package changed: yes; 10 changed, 0 added, 0 removed ([scope](../verification/scope-1.191.3.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 148 Node tests (147 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 19 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 4 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 3 suite 37, 19 suite 38, 57 suite 39, 17 suite 40, 17 suite 41, 6 suite 42, 10 suite 43, 43 suite 44: PASS ([record](../verification/release-1.191.3.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261222-05

- Origin: cloud-code
- Branch: `claude/project-thread-xdwz6i`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `b639df4` (main, package 1.191.3); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.191.4)
- Package version: 1.191.3 -> 1.191.4
- Scope: Studio 1.191.4 names FrameMotion 0.33.2, FrameCut 0.4.3 and Toolbox 1.22.0, pins Open Assets 0.12.0, and its audio skill points to FrameMotion's guide for music and effects written in code. No new skill. Hosted plugin pending; the Claude apps, ChatGPT Work and Codex NOT_RUN.
- Shared package changed: yes; 10 changed, 0 added, 0 removed ([scope](../verification/scope-1.191.4.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 148 Node tests (147 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 19 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 4 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 3 suite 37, 19 suite 38, 57 suite 39, 17 suite 40, 17 suite 41, 6 suite 42, 10 suite 43, 43 suite 44: PASS ([record](../verification/release-1.191.4.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261222-06

- Origin: cloud-code
- Branch: `claude/project-thread-vb0q2r`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `bb66826` (main, package 1.191.4); full SHA in the commit trailer
- Result: the commit carrying this entry; repository instructions only, no release
- Package version: 1.191.4 (unchanged)
- Scope: the owner asked for an audit of the agent instructions and approved its edits. The force-push hook no longer recommends a push to `main`; `AGENTS.md` names FrameMotion as the motion graphics owner, drops the superseded extension-registry rule and asks for the newest records instead of the complete ledger and changelog before writing.
- Shared package changed: no

Verification:

- `scripts/check_all.sh`: result in the pull request

Cross-host state:

- GitHub: pull request to `main`
- ChatGPT Work: not affected (shared package unchanged)
- Codex: not_run

## CC-20261222-07

- Origin: cloud-code
- Branch: `claude/project-thread-vb0q2r`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `78ded4c` (main, package 1.191.4); full SHA in the commit trailer
- Result: the commit carrying this entry; repository instructions only, no release
- Package version: 1.191.4 (unchanged)
- Scope: the owner approved the audit's remaining notes. `AGENTS.md` rule 3 says that the owner updates the hosted ChatGPT plugin from `main`, without update prompts or client tests unless asked; rule 5 keeps the path ban and points to the records of past exceptions instead of retelling them; Claude Code has its right name.
- Shared package changed: no

Verification:

- `scripts/check_all.sh`: result in the pull request

Cross-host state:

- GitHub: pull request to `main`
- ChatGPT Work: not affected (shared package unchanged)
- Codex: not_run

## CC-20261223-01

- Origin: cloud-code
- Branch: `claude/project-thread-bflnna`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `4e17c5e` (main, package 1.191.4); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.192.0)
- Package version: 1.191.4 -> 1.192.0
- Scope: Studio 1.192.0 adds a Video Prompt guide for driving a character's facial expressions from a filmed face or an animated 3D head in any generator that accepts a video reference, compiled from the makers' pages and marked untested. No new skill. Hosted plugin pending; the Claude apps, ChatGPT Work and Codex NOT_RUN.
- Shared package changed: yes; 11 changed, 1 added, 0 removed ([scope](../verification/scope-1.192.0.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 148 Node tests (147 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 19 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 4 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 3 suite 37, 19 suite 38, 57 suite 39, 17 suite 40, 17 suite 41, 6 suite 42, 10 suite 43, 43 suite 44: PASS ([record](../verification/release-1.192.0.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261223-02

- Origin: cloud-code
- Branch: `claude/project-thread-uk8j8z`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `ebd304a` (main, package 1.192.0); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.193.0)
- Package version: 1.192.0 -> 1.193.0
- Scope: Studio 1.193.0 helps to find ideas: it sets aside the model's own repeated first ideas, draws random seeds, helps a person who combines, and looks at an existing idea from the side. A named artist, song, brand, product, venue or event is researched before the concepts. Learning mode gains the area of finding ideas. Measured in 127 Claude Code trials with a second model as judge: ideas repeat less, at about equal quality on briefs not used for tuning. No new skill. Hosted plugin pending; the Claude apps, ChatGPT Work and Codex NOT_RUN.
- Shared package changed: yes; 27 changed, 5 added, 0 removed ([scope](../verification/scope-1.193.0.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 148 Node tests (147 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 19 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 4 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 3 suite 37, 19 suite 38, 4 suite 39, 57 suite 40, 17 suite 41, 17 suite 42, 6 suite 43, 10 suite 44, 43 suite 45: PASS ([record](../verification/release-1.193.0.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261223-03

- Origin: cloud-code
- Branch: `claude/project-thread-0zdz4a`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `f9b5c12` (main, package 1.193.0); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.193.1)
- Package version: 1.193.0 -> 1.193.1
- Scope: Studio 1.193.1 names FrameMotion 0.34.0, FrameCut 0.7.0 and Toolbox 1.23.0 and pins Open Assets 0.13.0, whose Met downloads work again and which shows a numbered contact sheet to choose from. No new skill. Hosted plugin pending; the Claude apps, ChatGPT and Codex NOT_RUN.
- Shared package changed: yes; 10 changed, 0 added, 0 removed ([scope](../verification/scope-1.193.1.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 148 Node tests (147 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 19 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 4 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 3 suite 37, 19 suite 38, 4 suite 39, 57 suite 40, 17 suite 41, 17 suite 42, 6 suite 43, 10 suite 44, 43 suite 45: PASS ([record](../verification/release-1.193.1.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261223-04

- Origin: cloud-code
- Branch: `claude/project-thread-uk8j8z`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `2bd4608` (main, package 1.193.1); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.194.0)
- Package version: 1.193.1 -> 1.194.0
- Scope: Studio 1.194.0 adds the project passport: one file in the project's folder with the idea, look, exact words, assets and the user's decisions, read by all FrameCore plugins. In three Claude Code trial projects Studio wrote it unasked and FrameMotion and FrameCut took the same colours, font and end line in six of six plans; no film was rendered. No new skill. Hosted plugin pending; the Claude apps, ChatGPT Work and Codex NOT_RUN.
- Shared package changed: yes; 22 changed, 4 added, 0 removed ([scope](../verification/scope-1.194.0.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 148 Node tests (147 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 19 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 4 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 3 suite 37, 19 suite 38, 4 suite 39, 8 suite 40, 57 suite 41, 17 suite 42, 17 suite 43, 6 suite 44, 10 suite 45, 43 suite 46: PASS ([record](../verification/release-1.194.0.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261223-05

- Origin: cloud-code
- Branch: `claude/project-thread-uk8j8z`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `0e49206` (main, package 1.194.0); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.195.0)
- Package version: 1.194.0 -> 1.195.0
- Scope: Studio 1.195.0 adds the production team: a map of 48 roles with their owners, new guides for the shooting day, production design and publicity, and an optional team mode (welcome option 7) that starts several agents only after the user's yes to a crew card with the cost; one agent stays the default. Blind comparison on four new briefs: team idea chosen 52 to 12 at about 4.6 times the usage; judges were models. No new skill. Hosted plugin pending; the Claude apps, ChatGPT Work and Codex NOT_RUN.
- Shared package changed: yes; 23 changed, 7 added, 0 removed ([scope](../verification/scope-1.195.0.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 148 Node tests (147 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 19 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 4 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 3 suite 37, 19 suite 38, 4 suite 39, 8 suite 40, 5 suite 41, 57 suite 42, 17 suite 43, 17 suite 44, 6 suite 45, 10 suite 46, 43 suite 47: PASS ([record](../verification/release-1.195.0.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261223-06

- Origin: cloud-code
- Branch: `claude/project-thread-tmsvnj`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `a7b2a34` (main, package 1.195.0); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.195.1)
- Package version: 1.195.0 -> 1.195.1
- Scope: Studio 1.195.1 is a fresh-eyes check of 1.193.0 to 1.195.0 from a clean install: one consistent set of descriptions for the five plugins, a rewritten package README, fixes to the project passport tool, one privacy-safe rule for looking up a business by name, and current companion versions.
- Shared package changed: yes; 19 changed, 0 added, 0 removed ([scope](../verification/scope-1.195.1.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 148 Node tests (147 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 19 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 4 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 3 suite 37, 19 suite 38, 4 suite 39, 10 suite 40, 6 suite 41, 57 suite 42, 17 suite 43, 17 suite 44, 6 suite 45, 10 suite 46, 43 suite 47: PASS ([record](../verification/release-1.195.1.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261223-07

- Origin: cloud-code
- Branch: `claude/project-thread-yufs2v`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `c325b8e` (main, package 1.195.1); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.195.2)
- Package version: 1.195.1 -> 1.195.2
- Scope: Studio 1.195.2 rechecks two dated knowledge cards at the source: platform copy limits, and Polish and EU marketing rules (alcohol advertising ban, AI labels in advertising, environmental claims, consumer credit, pharmacies and medicines).
- Shared package changed: yes; 13 changed, 0 added, 0 removed ([scope](../verification/scope-1.195.2.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 148 Node tests (147 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 19 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 4 suite 30, 6 suite 31, 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 3 suite 37, 19 suite 38, 4 suite 39, 10 suite 40, 6 suite 41, 57 suite 42, 17 suite 43, 17 suite 44, 6 suite 45, 10 suite 46, 43 suite 47: PASS ([record](../verification/release-1.195.2.json))

Cross-host state:

- GitHub: synchronized. `main` at `e81f843`; workflows Refresh current release notes 51325332383, Check Studio sources 51325332248, Publish verified Studio release 51325332239: success; [v1.195.2](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.195.2) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (796 of 796) ([record](../verification/github-publication-1.195.2.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261223-08

- Origin: cloud-code
- Branch: `claude/project-thread-yufs2v`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `e81f843` (main, package 1.195.2); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.195.3)
- Package version: 1.195.2 -> 1.195.3
- Scope: Studio 1.195.3 rereads the image generator map, the video generator map and the prompt dialects at the makers' pages: Gemini Omni 1.2 without input tags, Kling 4.0 and 4.5, FLUX 3.1 Video, Muse Video 2, Nano Banana 3, Krea 3 and others.
- Shared package changed: yes; 16 changed, 0 added, 0 removed ([scope](../verification/scope-1.195.3.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 148 Node tests (147 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 19 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 4 suite 30, 6 suite 31, 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 3 suite 37, 19 suite 38, 4 suite 39, 10 suite 40, 6 suite 41, 57 suite 42, 17 suite 43, 17 suite 44, 6 suite 45, 10 suite 46, 43 suite 47: PASS ([record](../verification/release-1.195.3.json))

Cross-host state:

- GitHub: synchronized. `main` at `c0c97e6`; workflows Refresh current release notes 51329505723, Check Studio sources 51329505410, Publish verified Studio release 51329505562: success; [v1.195.3](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.195.3) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (796 of 796) ([record](../verification/github-publication-1.195.3.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261223-09

- Origin: cloud-code
- Branch: `claude/project-thread-n5cm1p`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `c3db976` (main, package 1.195.3); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.195.4)
- Package version: 1.195.3 -> 1.195.4
- Scope: Studio 1.195.4 rereads the music, voice and sound-effect generators at the makers' pages: Suno v6.1 with its download-based rights, Eleven Music v2.5 and its plan table, Lyria 4, Eleven v4, sound for finished films, and how to write a script that is read correctly in Polish.
- Shared package changed: yes; 19 changed, 0 added, 0 removed ([scope](../verification/scope-1.195.4.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 148 Node tests (147 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 19 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 4 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 3 suite 37, 19 suite 38, 4 suite 39, 10 suite 40, 6 suite 41, 57 suite 42, 17 suite 43, 17 suite 44, 6 suite 45, 10 suite 46, 43 suite 47: PASS ([record](../verification/release-1.195.4.json))

Cross-host state:

- GitHub: synchronized. `main` at `2e188ed`; workflows Refresh current release notes 51334508205, Publish verified Studio release 51334508278, Check Studio sources 51334508244: success; [v1.195.4](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.195.4) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (796 of 796) ([record](../verification/github-publication-1.195.4.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261223-10

- Origin: cloud-code
- Branch: `claude/project-thread-rr7jz0`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `5947d08` (main, package 1.195.4); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.195.5)
- Package version: 1.195.4 -> 1.195.5
- Scope: Studio 1.195.5 names FrameMotion 0.38.1 and FrameCut 0.13.1 and describes FrameMotion in the same form as the other companions.
- Shared package changed: yes; 9 changed, 0 added, 0 removed ([scope](../verification/scope-1.195.5.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 148 Node tests (147 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 19 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 4 suite 30, 6 suite 31, 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 3 suite 37, 19 suite 38, 4 suite 39, 10 suite 40, 6 suite 41, 57 suite 42, 17 suite 43, 17 suite 44, 6 suite 45, 10 suite 46, 43 suite 47: PASS ([record](../verification/release-1.195.5.json))

Cross-host state:

- GitHub: synchronized. `main` at `7b6f7dd`; workflows Refresh current release notes 51359870802, Publish verified Studio release 51359870824, Check Studio sources 51359870826: success; [v1.195.5](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.195.5) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (796 of 796) ([record](../verification/github-publication-1.195.5.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261223-11

- Origin: cloud-code
- Branch: `claude/project-thread-n5cm1p`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `ade459c` (main, package 1.195.5); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.195.6)
- Package version: 1.195.5 -> 1.195.6
- Scope: Studio 1.195.6 says what music and effects FrameMotion 0.40.0 writes in code and how an edit in FrameCut gets its own, and names the current companion versions.
- Shared package changed: yes; 10 changed, 0 added, 0 removed ([scope](../verification/scope-1.195.6.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 148 Node tests (147 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 19 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 4 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 3 suite 37, 19 suite 38, 4 suite 39, 10 suite 40, 6 suite 41, 57 suite 42, 17 suite 43, 17 suite 44, 6 suite 45, 10 suite 46, 43 suite 47: PASS ([record](../verification/release-1.195.6.json))

Cross-host state:

- GitHub: synchronized. `main` at `c8ca14c`; workflows Refresh current release notes 51375670408, Check Studio sources 51375670437, Publish verified Studio release 51375670431: success; [v1.195.6](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.195.6) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (796 of 796) ([record](../verification/github-publication-1.195.6.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261223-12

- Origin: cloud-code
- Branch: `claude/project-thread-tmsvnj`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `6eca94e` (main, package 1.195.6); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.195.7)
- Package version: 1.195.6 -> 1.195.7
- Scope: Studio 1.195.7 says what FrameCut does with interviews and people talking to the camera, and names FrameMotion 0.42.0 and FrameCut 0.17.2.
- Shared package changed: yes; 9 changed, 0 added, 0 removed ([scope](../verification/scope-1.195.7.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 148 Node tests (147 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 19 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 4 suite 30, 6 suite 31, 6 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 3 suite 37, 19 suite 38, 4 suite 39, 10 suite 40, 6 suite 41, 57 suite 42, 17 suite 43, 17 suite 44, 6 suite 45, 10 suite 46, 43 suite 47: PASS ([record](../verification/release-1.195.7.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261224-01

- Origin: cloud-code
- Branch: `claude/project-thread-awzyfw`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `1274341` (main, package 1.195.7); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.196.0)
- Package version: 1.195.7 -> 1.196.0
- Scope: Studio 1.196.0 adds taste memory (what the user chose and rejected, kept on their own computer after a yes) and brand DNA (a brand's passport inside its brand kit that starts projects and packs into one ZIP). No new skill.
- Shared package changed: yes; 29 changed, 7 added, 0 removed ([scope](../verification/scope-1.196.0.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 148 Node tests (147 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 19 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 4 suite 30, 6 suite 31, 7 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 3 suite 37, 19 suite 38, 4 suite 39, 10 suite 40, 6 suite 41, 14 suite 42, 57 suite 43, 17 suite 44, 17 suite 45, 6 suite 46, 10 suite 47, 11 suite 48, 43 suite 49: PASS ([record](../verification/release-1.196.0.json))

Cross-host state:

- GitHub: synchronized. `main` at `7978aa9`; workflows Refresh current release notes 51543958670, Check Studio sources 51543958675, Publish verified Studio release 51543958700: success; [v1.196.0](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.196.0) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (803 of 803) ([record](../verification/github-publication-1.196.0.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261224-02

- Origin: cloud-code
- Branch: `claude/project-thread-awzyfw`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `7978aa9` (main, package 1.196.0); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.197.0)
- Package version: 1.196.0 -> 1.197.0
- Scope: Studio 1.197.0 draws one picture per direction, each at its named wow moment, on one sheet before the user chooses. No new skill.
- Shared package changed: yes; 18 changed, 3 added, 0 removed ([scope](../verification/scope-1.197.0.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 148 Node tests (147 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 19 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 4 suite 30, 6 suite 31, 7 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 3 suite 37, 19 suite 38, 4 suite 39, 10 suite 40, 6 suite 41, 14 suite 42, 6 suite 43, 57 suite 44, 17 suite 45, 17 suite 46, 6 suite 47, 10 suite 48, 11 suite 49, 43 suite 50: PASS ([record](../verification/release-1.197.0.json))

Cross-host state:

- GitHub: synchronized. `main` at `f8064a9`; workflows Refresh current release notes 51546658177, Publish verified Studio release 51546658179, Check Studio sources 51546658131: success; [v1.197.0](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.197.0) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (806 of 806) ([record](../verification/github-publication-1.197.0.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261224-03

- Origin: cloud-code
- Branch: `claude/project-thread-awzyfw`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `bab5ea0` (main, package 1.197.0); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.198.0)
- Package version: 1.197.0 -> 1.198.0
- Scope: Studio 1.198.0 always includes one wild direction that breaks a named rule of its category, and replaces ideas a competitor could sign unchanged. No new skill.
- Shared package changed: yes; 17 changed, 0 added, 0 removed ([scope](../verification/scope-1.198.0.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 148 Node tests (147 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 19 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 4 suite 30, 6 suite 31, 7 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 3 suite 37, 19 suite 38, 4 suite 39, 10 suite 40, 6 suite 41, 14 suite 42, 8 suite 43, 57 suite 44, 17 suite 45, 17 suite 46, 6 suite 47, 10 suite 48, 11 suite 49, 43 suite 50: PASS ([record](../verification/release-1.198.0.json))

Cross-host state:

- GitHub: synchronized. `main` at `de40983`; workflows Check Studio sources 51556640706, Publish verified Studio release 51556640661, Refresh current release notes 51556640650: success; [v1.198.0](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.198.0) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (806 of 806) ([record](../verification/github-publication-1.198.0.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261224-04

- Origin: cloud-code
- Branch: `claude/project-thread-awzyfw`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `eb72771` (main, package 1.198.0); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.199.0)
- Package version: 1.198.0 -> 1.199.0
- Scope: Studio 1.199.0 shows a finished film to a fresh agent that was told nothing, and holds new directions to finished work that amazed the user. No new skill.
- Shared package changed: yes; 22 changed, 3 added, 0 removed ([scope](../verification/scope-1.199.0.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 148 Node tests (147 passing, 1 opt-in browser tests skipped there), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 13 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 22 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 19 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 4 suite 30, 6 suite 31, 7 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 3 suite 37, 19 suite 38, 4 suite 39, 10 suite 40, 6 suite 41, 16 suite 42, 8 suite 43, 57 suite 44, 17 suite 45, 17 suite 46, 6 suite 47, 10 suite 48, 11 suite 49, 43 suite 50: PASS ([record](../verification/release-1.199.0.json))

Cross-host state:

- GitHub: synchronized. `main` at `64f5551`; workflows Refresh current release notes 51614130967, Check Studio sources 51614130930, Publish verified Studio release 51614130947: success; [v1.199.0](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.199.0) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (809 of 809) ([record](../verification/github-publication-1.199.0.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CX-20261225-01

- Origin codex, local integration review. Baseline `2f260835a98fac2e552fd8dd0b3973bae9335c18`. Result is the commit carrying this entry.
- Studio 1.199.0 unchanged. Shared package changed yes.
- Clip review rejected fractional rate inputs. Compare explicit fractions exactly and keep decimal tolerance.
- Verification passed the canonical validator and the clip review suite. GitHub and hosted Work pending. Client behavior on Claude, ChatGPT, Work and Codex not_run.

## CX-20261225-02

- Origin codex, local integration review. Baseline `c0b12992c96d50442dc08cfe4efee65426bc6016`. Result is the commit carrying this entry.
- Studio 1.199.0 unchanged. Shared package changed yes.
- The delivery check tried to convert rational frame rates directly to floats. Accept fractions and numerator and denominator pairs, and report invalid specifications.
- Verification passed the canonical validator and the Studio gate suite. GitHub and hosted Work pending. Client behavior on Claude, ChatGPT, Work and Codex not_run.

## CX-20261225-03

- Origin codex, local integration review. Baseline `a6fa472d26c4a454e596ea5bd9765f741f038ea7`. Result is the commit carrying this entry.
- Studio 1.199.0 unchanged. Shared package changed no.
- The native installer checked individual skill names but missed its own wrapper name. Check both before writing.
- Verification passed the canonical validator and the native installation suite. GitHub and hosted Work pending. Client behavior on Claude, ChatGPT, Work and Codex not_run.

## CX-20261225-04

- Origin codex, local integration review. Baseline `6309653b0b666507653090b9b7132e27ec12796d`. Result is the commit carrying this entry.
- Studio 1.199.0 unchanged. Shared package changed no.
- The driver omitted outside viewer tests and the release runner could call an absent motion suite. Cover the active suites exactly once and report actual skips.
- Verification passed the canonical validator and the release suite. GitHub and hosted Work pending. Client behavior on Claude, ChatGPT, Work and Codex not_run.

## CX-20261225-05

- Origin codex, local integration review. Baseline `96b786a680905ff6c2bc5f4dab8d7a2a3767c9ae`. Result is the commit carrying this entry.
- Studio 1.199.0 unchanged. Shared package changed yes.
- A list replacement could discard approved words and an append could shadow them. Require a recorded user instruction for changes and refuse conflicting IDs.
- Verification passed the canonical validator and the passport suite. GitHub and hosted Work pending. Client behavior on Claude, ChatGPT, Work and Codex not_run.

## CX-20261225-06

- Origin codex, local integration review. Baseline `cc66587d52618136c8c2e5819609ce3840b85d51`. Result is the commit carrying this entry.
- Studio 1.199.0 unchanged. Shared package changed yes.
- References still assigned learning to option 2 or listed five choices. Defer to the active menu and restrict the optional one-line reply to a bare invocation.
- Verification passed the canonical validator and the knowledge wiring suite. GitHub and hosted Work pending. Client behavior on Claude, ChatGPT, Work and Codex not_run.

## CX-20261225-07

- Origin codex, local integration review. Baseline `e1dab5cd99c38e9319da86ab8c3fa34f04cf0ae1`. Result is the commit carrying this entry.
- Studio 1.199.0 unchanged. Shared package changed yes.
- The environment check only ran the browser version command. Say what was verified and require an actual picture before promising images.
- Verification passed the canonical validator and the runtime inventory suite. GitHub and hosted Work pending. Client behavior on Claude, ChatGPT, Work and Codex not_run.

## CX-20261225-08

- Origin codex, local integration review. Baseline `ef7409e11840573aecfb3efdda2b68d50c5dc890`. Result is the commit carrying this entry.
- Studio 1.199.0 unchanged. Shared package changed yes.
- The scout was asked for multiple downloads despite a one-file brief. Keep downloads with the lead and require approval for all helpers at each stage.
- Verification passed the canonical validator and the team suite. GitHub and hosted Work pending. Client behavior on Claude, ChatGPT, Work and Codex not_run.

## CX-20261225-09

- Origin codex, local integration review. Baseline `ee613bca2e222ad78b12992b3ff0cff98f49ce12`. Result is the commit carrying this entry.
- Studio 1.199.0 unchanged. Shared package changed yes.
- Stale inputs, a search list and technical-only downloads could count as usable. Check request bytes, a matching asset pair and reported render evidence while retaining receipts for inspection.
- Verification passed the canonical validator and the intake suite plus offline Open Assets handoff cases. GitHub and hosted Work pending. Client behavior on Claude, ChatGPT, Work and Codex not_run.

## CX-20261225-10

- Origin codex, local integration review. Baseline `c2681dc2cc2dde13af0d0b33f6ba3ad3afc40243`. Result is the commit carrying this entry.
- Studio 1.199.0 unchanged. Shared package changed no.
- Retrying a Studio install could leave a companion missing or disabled. Check the original scope after every attempt and preserve existing choices.
- Verification passed the canonical validator and the applicable installation guide tests. The external Claude validator could not start on the baseline or this branch. GitHub and hosted Work pending. Client behavior on Claude, ChatGPT, Work and Codex not_run.

## CX-20261225-11

- Origin codex, local integration review. Baseline `454ef03f2249379106f7392aa3eab9d1ed868c37`. Result is the commit carrying this entry.
- Studio 1.199.0 unchanged. Shared package changed yes.
- The trial sheet accepted a rule-breaking idea even with wild set to false. Refuse that contradiction and clarify the existing opt-out.
- Verification passed the canonical validator and the safe and wild direction test. GitHub and hosted Work pending. Client behavior on Claude, ChatGPT, Work and Codex not_run.

## CX-20261225-12

- Origin codex, local integration review. Baseline `349336aa4d28005094756b38c906e761573ac421`. Result is the commit carrying this entry.
- Studio 1.199.0 unchanged. Shared package changed yes.
- Several film instructions and the viewer command requested a helper automatically. Label the default self-check and require explicit crew and cost approval for a cold viewer.
- Verification passed the canonical validator and the outside viewer suite. GitHub and hosted Work pending. Client behavior on Claude, ChatGPT, Work and Codex not_run.

## CX-20261225-13

- Origin codex, local integration review. Baseline `e458024abbe502d9687aff39f2fef2e6b9c79b6b`. Result is the commit carrying this entry.
- Studio 1.199.0 unchanged. Shared package changed yes.
- A stale answer could be reused after the film or materials changed. Bind the reading to its viewing ID and file hashes and allow honest uncertainty.
- Verification passed the canonical validator and the outside viewer suite. GitHub and hosted Work pending. Client behavior on Claude, ChatGPT, Work and Codex not_run.

## CC-20261225-01

- Origin: cloud-code
- Branch: `claude/project-thread-9d9bx3`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `2f26083` (main, package 1.199.0); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.199.1)
- Package version: 1.199.0 -> 1.199.1
- Scope: Fixes from the owner's full plugin audit: fractional frame rates, locked copy, outside viewer, companion intake, install detection; newer companion versions.
- Shared package changed: yes; 43 changed, 0 added, 0 removed ([scope](../verification/scope-1.199.1.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 148 Node tests (147 passing, 1 skipped), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 15 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 23 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 20 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 5 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 7 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 4 suite 37, 25 suite 38, 4 suite 39, 12 suite 40, 8 suite 41, 16 suite 42, 4 suite 43, 8 suite 44, 57 suite 45, 17 suite 46, 17 suite 47, 6 suite 48, 10 suite 49, 11 suite 50, 43 suite 51: PASS ([record](../verification/release-1.199.1.json))

Cross-host state:

- GitHub: synchronized. `main` at `d3d02be`; workflows Refresh current release notes 51698154857, Check Studio sources 51698154839, Publish verified Studio release 51698154891: success; [v1.199.1](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.199.1) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (809 of 809) ([record](../verification/github-publication-1.199.1.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261225-04

- Origin: cloud-code
- Branch: `claude/project-thread-9d9bx3`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `7f57021` (main, package 1.199.1); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.199.2)
- Package version: 1.199.1 -> 1.199.2
- Scope: Studio 1.199.2 places an Open Assets result only when its credit matches the source record, and pins Open Assets 0.15.3.
- Shared package changed: yes; 11 changed, 0 added, 0 removed ([scope](../verification/scope-1.199.2.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 148 Node tests (147 passing, 1 skipped), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 15 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 23 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 20 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 5 suite 30, 6 suite 31, 7 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 4 suite 37, 26 suite 38, 4 suite 39, 12 suite 40, 8 suite 41, 16 suite 42, 4 suite 43, 8 suite 44, 57 suite 45, 17 suite 46, 17 suite 47, 6 suite 48, 10 suite 49, 11 suite 50, 43 suite 51: PASS ([record](../verification/release-1.199.2.json))

Cross-host state:

- GitHub: synchronized. `main` at `e05eb8a`; workflows Refresh current release notes 51711563809, Publish verified Studio release 51711563820, Check Studio sources 51711563821: success; [v1.199.2](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.199.2) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (809 of 809) ([record](../verification/github-publication-1.199.2.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261225-05

- Origin: cloud-code
- Branch: `claude/project-thread-9d9bx3`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `f1cb351` (main, package 1.199.2); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.199.3)
- Package version: 1.199.2 -> 1.199.3
- Scope: Studio 1.199.3 deletes only its own saved taste pictures and names the current companions.
- Shared package changed: yes; 12 changed, 0 added, 0 removed ([scope](../verification/scope-1.199.3.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 148 Node tests (147 passing, 1 skipped), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 15 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 23 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 20 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 5 suite 30, 6 suite 31, 7 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 4 suite 37, 26 suite 38, 4 suite 39, 12 suite 40, 8 suite 41, 27 suite 42, 4 suite 43, 8 suite 44, 57 suite 45, 17 suite 46, 17 suite 47, 6 suite 48, 10 suite 49, 11 suite 50, 43 suite 51: PASS ([record](../verification/release-1.199.3.json))

Cross-host state:

- GitHub: synchronized. `main` at `91c2057`; workflows Refresh current release notes 51732041524, Check Studio sources 51732041504, Publish verified Studio release 51732041570: success; [v1.199.3](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.199.3) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (809 of 809) ([record](../verification/github-publication-1.199.3.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261225-09

- Origin: cloud-code
- Branch: `claude/project-thread-9d9bx3`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `99e71e4` (main, package 1.199.3); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.199.4)
- Package version: 1.199.3 -> 1.199.4
- Scope: Studio keeps the list of ideas already shown and does not offer them again; stills and product shots may get one sketch where a detail does two jobs.
- Shared package changed: yes; 10 changed, 0 added, 0 removed ([scope](../verification/scope-1.199.4.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 148 Node tests (147 passing, 1 skipped), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 15 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 23 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 20 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 5 suite 30, 6 suite 31, 7 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 4 suite 37, 26 suite 38, 4 suite 39, 12 suite 40, 8 suite 41, 27 suite 42, 4 suite 43, 8 suite 44, 57 suite 45, 17 suite 46, 17 suite 47, 6 suite 48, 10 suite 49, 11 suite 50, 43 suite 51: PASS ([record](../verification/release-1.199.4.json))

Cross-host state:

- GitHub: synchronized. `main` at `99fedab`; workflows Refresh current release notes 51750863451, Check Studio sources 51750863453, Publish verified Studio release 51750863456: success; [v1.199.4](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.199.4) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (809 of 809) ([record](../verification/github-publication-1.199.4.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261225-10

- Origin: cloud-code
- Branch: `claude/project-thread-a40z2q`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `e66011d` (main, package 1.199.4); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.199.5)
- Package version: 1.199.4 -> 1.199.5
- Scope: Studio names the film's frame rate in the plan, with the reason and the other option; FrameCut and FrameMotion make the same choice.
- Shared package changed: yes; 14 changed, 0 added, 0 removed ([scope](../verification/scope-1.199.5.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 148 Node tests (147 passing, 1 skipped), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 15 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 23 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 20 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 5 suite 30, 6 suite 31, 7 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 4 suite 37, 26 suite 38, 4 suite 39, 12 suite 40, 8 suite 41, 27 suite 42, 4 suite 43, 8 suite 44, 57 suite 45, 17 suite 46, 17 suite 47, 6 suite 48, 10 suite 49, 11 suite 50, 43 suite 51: PASS ([record](../verification/release-1.199.5.json))

Cross-host state:

- GitHub: synchronized. `main` at `adc042e`; workflows Refresh current release notes 51763041792, Check Studio sources 51763041762, Publish verified Studio release 51763041760: success; [v1.199.5](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.199.5) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (809 of 809) ([record](../verification/github-publication-1.199.5.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261225-11

- Origin: cloud-code
- Branch: `studio-fix`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `e49cdb9` (main, package 1.199.5); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.199.6)
- Package version: 1.199.5 -> 1.199.6
- Scope: Studio 1.199.6 answers a fresh-install test: the message after installation is written for someone who has never seen a plugin, a wish sent with the installation is made with the installed plugins, and logo directions are one compact mark in which two things share a shape. Open Assets is pinned at 0.15.4. Hosted plugin pending; the Claude apps, ChatGPT and Codex NOT_RUN.
- Shared package changed: yes; 11 changed, 0 added, 0 removed ([scope](../verification/scope-1.199.6.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 148 Node tests (147 passing, 1 skipped), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 15 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 23 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 20 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 5 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 7 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 4 suite 37, 26 suite 38, 4 suite 39, 12 suite 40, 8 suite 41, 27 suite 42, 4 suite 43, 8 suite 44, 57 suite 45, 17 suite 46, 17 suite 47, 6 suite 48, 10 suite 49, 11 suite 50, 43 suite 51: PASS ([record](../verification/release-1.199.6.json))

Cross-host state:

- GitHub: synchronized. `main` at `2c86bc6`; workflows Refresh current release notes 51771089840, Publish verified Studio release 51771089681, Check Studio sources 51771089768: success; [v1.199.6](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.199.6) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (809 of 809) ([record](../verification/github-publication-1.199.6.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261225-12

- Origin: cloud-code
- Branch: `claude/project-thread-6oiiqo`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: main after the 1.199.6 publication record; full SHA in the commit trailer
- Result: the commit carrying this entry (package unchanged)
- Package version: unchanged (1.199.6)
- Scope: trigger: the fresh-install repeat on the released 1.199.6. The message after installation stayed technical in 5 of 5 runs, although the assistant had read the new rule: it treats a cloned guide as information, not as the user's wish. The sentence the user pastes now asks for five plain sentences and what to write first; 3 of 3 runs then closed in plain words. Step 3 no longer asks for the technical list that step 4 leaves out. Installation guides, README and one test phrase only.
- Shared package changed: no

Verification:

- canonical validator: PASS; `scripts/check_all.sh`: PASS (full run, cloud container)
- Claude Code on Linux with simulated users only. The Claude apps, ChatGPT and Codex: `NOT_RUN`

Cross-host state:

- GitHub: pending until merge
- ChatGPT Work: not_run (no package change)
- Codex: not_run

## CC-20261225-13

- Origin: cloud-code
- Branch: `claude/project-thread-pt8mmw`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `1fc19c4` (main, package 1.199.6); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.200.0)
- Package version: 1.199.6 -> 1.200.0
- Scope: Studio 1.200.0 marks words that name an action in a coded film as word gestures and hands them to FrameMotion's kit of a hundred gestures, which joins them with scenes of its other engines. No new skill.
- Shared package changed: yes; 12 changed, 0 added, 0 removed ([scope](../verification/scope-1.200.0.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 148 Node tests (147 passing, 1 skipped), 13 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 15 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 23 suite 14, 14 suite 15, 37 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 20 suite 22, 17 suite 23, 12 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 5 suite 30, 6 suite 31 (6 skipped; see the suite log for reasons), 7 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 4 suite 37, 26 suite 38, 4 suite 39, 12 suite 40, 8 suite 41, 27 suite 42, 4 suite 43, 8 suite 44, 57 suite 45, 17 suite 46, 17 suite 47, 6 suite 48, 10 suite 49, 11 suite 50, 43 suite 51: PASS ([record](../verification/release-1.200.0.json))

Cross-host state:

- GitHub: synchronized. `main` at `a403519`; workflows Refresh current release notes 51793451362, Check Studio sources 51793451259, Publish verified Studio release 51793451267: success; [v1.200.0](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.200.0) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (809 of 809) ([record](../verification/github-publication-1.200.0.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261227-01

- Origin: cloud-code
- Branch: `claude/project-thread-vxhmiw-studio`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `45ffd7a` (main, package 1.200.0); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.201.0)
- Package version: 1.200.0 -> 1.201.0
- Scope: Studio 1.201.0 improves client conversations, project start and return, learning mode and companion orchestration after an audit that replayed such conversations against 1.200.0. No new skill, no welcome change.
- Shared package changed: yes; 40 changed, 0 added, 0 removed ([scope](../verification/scope-1.201.0.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 156 Node tests (155 passing, 1 skipped), 14 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 15 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 23 suite 14, 14 suite 15, 39 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 20 suite 22, 17 suite 23, 14 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 2 suite 29, 5 suite 30, 6 suite 31, 7 suite 32, 13 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 4 suite 37, 28 suite 38, 4 suite 39, 21 suite 40, 8 suite 41, 27 suite 42, 4 suite 43, 8 suite 44, 57 suite 45, 17 suite 46, 17 suite 47, 6 suite 48, 10 suite 49, 11 suite 50, 43 suite 51: PASS ([record](../verification/release-1.201.0.json))

Cross-host state:

- GitHub: synchronized. `main` at `81c2bb3`; workflows Refresh current release notes 52085678996, Check Studio sources 52085678988, Publish verified Studio release 52085679016: success; [v1.201.0](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.201.0) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (809 of 809) ([record](../verification/github-publication-1.201.0.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261227-03

- Origin: cloud-code
- Branch: `claude/project-thread-vxhmiw-studio`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `81c2bb3` (main, package 1.201.0); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.202.0)
- Package version: 1.201.0 -> 1.202.0
- Scope: Studio 1.202.0 rewrites image and video prompting around the one fact a viewer must see, refreshes the generator maps to 2026-12-27, extends the prompt tools and keeps already offered ideas from returning. No new skill, no welcome change.
- Shared package changed: yes; 58 changed, 0 added, 0 removed ([scope](../verification/scope-1.202.0.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 157 Node tests (156 passing, 1 skipped), 14 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 15 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 23 suite 14, 14 suite 15, 39 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 20 suite 22, 17 suite 23, 14 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 15 suite 29, 5 suite 30, 6 suite 31, 7 suite 32, 50 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 4 suite 37, 28 suite 38, 4 suite 39, 23 suite 40, 8 suite 41, 35 suite 42, 4 suite 43, 8 suite 44, 57 suite 45, 17 suite 46, 17 suite 47, 6 suite 48, 10 suite 49, 11 suite 50, 43 suite 51: PASS ([record](../verification/release-1.202.0.json))

Cross-host state:

- GitHub: synchronized. `main` at `337707e`; workflows Refresh current release notes 52102704099, Publish verified Studio release 52102704105, Check Studio sources 52102704139: success; [v1.202.0](https://github.com/FrameCoreWorks/framecore-works-creative-studio/releases/tag/v1.202.0) assets read back: plugin ZIP, inventory and player match the local build, ZIP byte-identical to the tag tree (809 of 809) ([record](../verification/github-publication-1.202.0.json))
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run

## CC-20261227-04

- Origin: cloud-code
- Branch: `claude/project-thread-vxhmiw-studio`, merged into `main` through a pull request on green CI (owner 2026-11-18)
- Baseline: `337707e` (main, package 1.202.0); full SHA in the commit trailer
- Result: the release commit carrying this entry (package 1.202.1)
- Package version: 1.202.0 -> 1.202.1
- Scope: Studio 1.202.1 corrects the operations and limits of seven generator families, keeps file data out of pasted prompts and separates a new image commission from an earlier edit. No new skill, no welcome change.
- Shared package changed: yes; 22 changed, 0 added, 0 removed ([scope](../verification/scope-1.202.1.json))

Verification:

- canonical validator: PASS; `claude plugin validate --strict`: PASS
- `scripts/check_all.sh`: 157 Node tests (156 passing, 1 skipped), 14 suite 1, 4 suite 2, 6 suite 3, 6 suite 4, 13 suite 5, 16 suite 6, 2 suite 7, 15 suite 8, 6 suite 9, 7 suite 10, 8 suite 11 (3 skipped; see the suite log for reasons), 23 suite 12, 19 suite 13, 23 suite 14, 14 suite 15, 39 suite 16, 6 suite 17, 17 suite 18, 12 suite 19 (12 skipped; see the suite log for reasons), 8 suite 20, 8 suite 21, 20 suite 22, 17 suite 23, 14 suite 24, 6 suite 25, 6 suite 26, 4 suite 27, 2 suite 28, 16 suite 29, 5 suite 30, 6 suite 31, 7 suite 32, 59 suite 33, 20 suite 34, 3 suite 35, 8 suite 36, 4 suite 37, 28 suite 38, 4 suite 39, 23 suite 40, 8 suite 41, 35 suite 42, 4 suite 43, 8 suite 44, 57 suite 45, 17 suite 46, 17 suite 47, 6 suite 48, 10 suite 49, 11 suite 50, 43 suite 51: PASS ([record](../verification/release-1.202.1.json))

Cross-host state:

- GitHub: pending (release commit, tag workflow and readback follow)
- ChatGPT Work: pending (guarded hosted update and affected-file readback required)
- Codex: not_run
