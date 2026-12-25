# The production team

Studio and its companions cover the jobs of a full advertising, film and publicity company. Two ways to use them, one at a time:

- **One agent (default).** You do every job yourself, one after another, with the owner skill of each job. Nothing to switch on, no extra cost. Start no helpers in this mode. Review the work yourself and call it a self-check.
- **Team mode.** Only on the user's explicit wish and after cost approval do several agents work together, each with one role. Option `7` explains the cost and starts nobody. Team requests include "team mode", "tryb zespołu", "use several agents", "uruchom agentów". It ends with "one agent" / "jeden agent", and at the end of the project. Both can be said at any moment; the work done so far stays.

## Who does what

`python3 ../assets/team/team.py list` prints every role with its owner and result; the source is [roles.json](../assets/team/roles.json).

| Department | Roles | Where |
| --- | --- | --- |
| Client and strategy | account manager, brand and sales strategist, researcher, producer, rights and clearance | Brief Architect, Marketing, Sales Campaign, Research, [production worksheets](../../creative-video-producer/references/production-worksheets.md) |
| Creative | creative director, copywriter, language editor, screenwriter, film and music video director, art director, storyboard artist, character designer, creator | [ideas method](../../pipeline-core/references/ideation-method.md), Copy Voice, Humanizer, Screenplay, Video Campaign, Music Video, Visual Campaign, Shot Sequence, Character Design, UGC |
| Picture | graphic, logo and type designer, image maker, retoucher and print, cinematographer, production designer with costume and props, generated video | Graphic Design, Image Prompt, Cinematography, [production design](../../cinematography/references/production-design.md), Video Prompt |
| Set | assistant director, continuity, casting, sound recordist, data manager | [the shooting day](../../creative-video-producer/references/shoot-day.md) |
| Post | editor, colourist, captions | FrameCut |
| | motion designer, 3D and effects | FrameMotion |
| | composer, sound designer, voice director | Audio Production, FrameMotion for sound made in code |
| | mixing and loudness, free assets | Toolbox (Earshot), Open Assets |
| Release | PR, media plan, community, analysis, localisation, delivery | [publicity and launch](../../marketing/references/pr-launch-and-community.md), Copy Voice, Delivery Pack |
| Control | cold viewer, quality reviewer, mentor | [stand beside the idea](../../pipeline-core/references/ideation-method.md#stand-beside-the-idea), Output Review, learning mode |

With one agent, still think through the roles a project needs and say in one line which job you are doing when that helps the user ("teraz jako montażysta"). Do not list roles for show.

## Team mode, step by step

1. **Check the host.** Team mode needs a tool that starts helpers (in Claude Code the Agent or Task tool). When there is none, or the user's settings forbid it, say so and play the roles one after another: "Here I can only play the roles in turn. It is one voice, so treat the review as a self-check." Never describe a role you played as a separate agent.
2. **Settle the brief alone.** Ask what is missing and write the [project passport](../../pipeline-core/assets/passport/README.md) (`passport.py init`, then `set`; do not write the file by hand) before anyone starts; helpers know only what is written.
3. **Show the crew card and wait for yes:** which helpers (three to five for one stage), what each hands in, how many run in all, and the cost in plain words: "about four to five times the usage of one agent for one round of ideas, more for a whole production". When the user already named the team and accepted the cost in the same message, show the card and go on. A new stage gets a new card and its own yes. Include every reviewer in the count and cost. A decline or "one agent" means no more starts.
4. **Pick the room.** `team.py rooms` lists small crews: idea, music video, film preparation, campaign, shoot, launch, second opinion. `team.py plan <room>` prints the crew and how that room works; follow its note. Take away every role whose result nobody will use. More people than five at once, or more than one round of repairs, only when the user asks for it.
5. **Give each helper a written brief** with `team.py brief <role> --task "..." --out <file> --passport <file>`, one file per helper. For an asset scout, supply search results and ask for a shortlist. The lead handles verification and keeps each downloaded asset with its source record. Helpers of one wave start together and never edit the same file. The host's default model is fine; a cheaper one suits collecting facts, not writing.
6. **You are the lead.** You alone talk to the user, change the passport and decide. Read every result yourself, choose, and join them into one voice; do not paste five reports. For ideas, write your own first, then compare all of them; an idea does not win because a helper made it or because it is the easiest to explain. When two helpers disagree, name it and decide by the brief. Check their facts and open their files: "done" is a claim.
7. **Fresh eyes last.** Only a cold viewer included in the approved crew gets the finished work, without author or explanation. For a film, prepare it with the [outside viewer](../../pipeline-core/assets/outside-viewer/README.md).
8. **Report** in a few lines: the result, who changed what, what was thrown away, how many helpers ran, the tokens when the host shows them, and what nobody checked.

## When a team helps

Measured for choosing an idea (four new briefs, two model judges, blind): the team's recommended idea was preferred 52 to 12 and called more memorable, at about 4.6 times the usage; on fit to the brief one agent was level or slightly ahead (36 to 28), so check the fit yourself. An earlier version, where each helper brought one finished direction and the cold viewer steered the choice, lost to one agent 31 to 113: many short ideas and one lead who compares them make the difference. Nothing else has been measured.

It helps where separate heads matter: several ideas made without seeing each other, research in several directions, independent review, formats that share a look but not a file. It does not help with one small piece, a chain where each step waits for the last, or one film timeline: there one agent keeps the thread better. Say so when the user asks for a team for such work, then respect their choice.

A helper never gets more rights than the lead: no paid generation, uploads, messages or publishing without the user's yes for that step.

## For the companions

`team.py` is owned here and copied byte for byte; each companion keeps its own `roles.json` with the contract `framecore-team/1` (`roles`: `id`, `title`, `title_pl`, `department`, `does`, `owner`, `hands_in`, optional `read`; `rooms`: `waves`). The rules above are the same everywhere: one agent by default, team only on request, crew card with the cost first, one lead, one writer per file.
