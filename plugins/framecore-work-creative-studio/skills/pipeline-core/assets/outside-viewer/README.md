# Outside viewer

Whoever made the film cannot see it for the first time any more. This step shows the finished film to somebody who was told nothing and asks three things: what was it, where did your thumb move on, what is left tomorrow.

## When

- **Once per finished film**, after your own frame check and before you hand it over, wherever code runs and the host can start a fresh agent. It is one short helper (about 30,000 tokens read, a quarter of a minute), not the [production team](../../../workflow-orchestrator/references/production-team.md); say in the reply that it ran. Skip it for a sketch, a repair the user dictated, or when the user does not want it.
- **When the user asks** how a stranger sees a film, whether it is clear, or where people would scroll away, also for a film made elsewhere.
- FrameMotion and FrameCut have their own check with fresh eyes. When it already ran on this version, use its answer and do not run a second one.

## How

1. `python3 viewer.py look film.mp4 --meant "what a viewer should understand and do" --language Polish`. Write the sentence before anybody looks: from the brief, or ask the user when the film is theirs. With speech add `--words film.srt`; the viewer cannot hear.
2. Start **one fresh agent** with only the line the tool prints. No film name, no client, no "be critical", and never a fork of this conversation: each hint makes the viewer agree with you. Without fresh agents, the user can open the folder's sheets and `task.txt` in a new, empty chat. Doing it yourself is a self-check; call it that.
3. `python3 viewer.py report viewing-film.json` puts Meant beside Understood.
4. **Decide, do not obey.** A different message is the first fault. Then look at the second of leaving: the cause is there or just before it (the same picture for two seconds, the point already guessed, nobody knows yet whose film it is). Propose at most two changes. Give the user the viewer's words in a few lines, what you would change, and let them choose; never recut an approved film on this alone.
5. After a change that touched the meaning, a **new** viewer sees the new version. Two rounds at most.

## What it can and cannot say

- Understanding is the strong part: two viewers of the same film told the same story in all eight films of the trial of 2026-12-24.
- The second of leaving is a place to look, not a forecast. All sixteen viewers left somewhere, in good films too; compare the reason and what was remembered, not the number. Never report it as retention or as an opinion of the audience.
- It sees two frames a second (four in the opening) and hears nothing. Rhythm, smooth movement, music and jokes in the timing need a person.
