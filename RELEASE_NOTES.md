# Creative Studio 1.194.0

Trigger: owner request 2026-12-23 ("Tak, zrób paszport projektu"). Before: a project that moved from Studio to FrameMotion or FrameCut had its idea, colours, fonts and words explained again, and each plugin kept its own notes.

- **Project passport:** one small file in the project's folder, `framecore-passport.json`, holds the idea, the portrait of the artist or brand, colours, fonts, exact words, assets with licences, and what the user decided. Studio starts it when a direction is chosen and work goes on, and gives the companions its path ([guide](plugins/framecore-work-creative-studio/skills/pipeline-core/assets/passport/README.md)).
- **Decisions stay the user's:** a field locked by the user's choice changes only with the user's own words, and the change is recorded.
- **A tool** (Python standard library, no network) shows the passport, records a decision, prints the colours in the form FrameMotion takes, and compares a finished file with the passport: colours outside the palette and approved words that are missing.
- **Measured** ([trial](verification/host-evals/2026-12-23-1.194.0-passport-trial.json)): in three separate projects Studio wrote the file unasked, and FrameMotion and FrameCut, in new conversations and without any change on their side, took the same colours, font and end line in six of six plans. Plans only; no film was rendered.
- No new skill. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).
