# Creative Studio 1.195.1

Trigger: owner request 2026-12-23 for a fresh look at the day's releases and one consistent set of descriptions for the five plugins. Studio was installed from scratch in an empty Claude Code setup and used in ten conversations as a new user would. Before: five plugins described themselves in five ways, the package README still described an older welcome, and the passport tool reported false errors.

- **Descriptions:** Studio, Toolbox, Open Assets, FrameMotion and FrameCut now say in plain words what the user gets; the companions share one sentence about working alone or with Studio. The main README names ideas, the project passport and the production team, says what gets installed (about 260 MB on disk, nothing running in the background) and that the Claude apps need each plugin turned on by hand.
- **Package README** rewritten: it described a five-option welcome and 14 learning areas.
- **Project passport, fixed:** words with `&` in a web page were reported as missing, colours written as `rgb()` were not compared, a hand-edited file could end in a crash. Colours the tool cannot read are now named instead of passing silently.
- **Production team:** the list of roles shows English names first.
- **Research and privacy:** two rules contradicted each other. A business that is already open is looked up by its public name; the name of one that has not opened yet is not searched unasked: Studio says the name is unchecked and offers the check.
- **Small corrections:** a "six-option menu" that has seven, a garbled sentence about the shooting day, links to files that moved to FrameCut, rows for folders that no longer exist.
- Names FrameCut 0.13.0 and Toolbox 1.25.1, and pins Open Assets 0.15.1; FrameMotion stays at 0.35.0.
- No new skill. Untested in the Claude apps, ChatGPT and Codex (`NOT_RUN`).
