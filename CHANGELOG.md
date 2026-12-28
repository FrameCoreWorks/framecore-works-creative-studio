# Changelog

## 1.202.1, 2026-12-27

Trigger: the second half of the owner's 2026-12-27 request on image and video prompting. Prompts and records made with 1.202.0 were replayed against the generators' current documentation and what failed was fixed.

- **Editing without old traces:** a new commission no longer carries IDs or state from a previous GPT Image edit, and a client's ban on storing material is checked before anything is uploaded.
- **Right operation, right limits:** HappyWan, Runway Seedance, Grok, Kling, Bria, Seedream and Krea notes separate generation, edit and extension, with the settings each one accepts and a small worked example where one was missing.
- **Exact marks:** when a logo or text returns in the edit, the prompt asks for blank material under it, and a local repair names what must stay inside the marked box.
- **Prompt records:** file paths, licence data and unfinished project entries can no longer slip into a pasted prompt; empty reference links are reported before a job is submitted; exports carry the planned operation. The examples run in the project folder.
- **Boards:** wrapper quotes from a prompt no longer appear inside the text on a storyboard.
- Companion versions checked with: FrameMotion 0.57.1, FrameCut 0.29.1, Toolbox 1.25.4, Open Assets 0.15.4.
- No new skill, no welcome change. No image or video was generated and no person judged the prompts. The Claude apps, ChatGPT and Codex: `NOT_RUN`.

## 1.202.0, 2026-12-27

Trigger: owner request 2026-12-27 to bring image and video prompting up to the newest generators and to keep ideas fresh. An audit replayed prompt and idea requests against 1.201.0 and fixed what failed.

- **Prompts start from what must be seen:** image, video, graphic design, camera, board and shot skills first name the one visible fact that carries the idea, then where the camera stands to show it, and stop there. Stock style words, unearned camera moves and general quality checklists are gone. A held, fixed frame counts as a full choice.
- **Generators checked on 2026-12-27:** 25 image families and 22 video families, each by operation (new image, edit, mask, layers, first frame, both endpoints, extension, sound) with its own limits, opposite mask conventions and a small worked example. The image map went from 63 KB to 24 KB.
- **Structured prompts:** `prompt_record.py` compiles the current Kling 3.0 request and Ideogram captions, and keeps settings outside the pasted words. A request for bare JSON returns only JSON.
- **Prompt packs:** one job can cover several consecutive shots; unbound references, gaps, double coverage and missing durations are reported before credits are spent.
- **Exact text and series:** each string is tied to its place and product; a strict match without an approved picture stays pending instead of being promised.
- **"Show me something else":** offered ideas are stored in the project passport (`passport.py shown`), so a rejected pitch does not return. The taste card separates media and brands, and new slogans are checked against it after drafting.
- Companion versions checked with: FrameMotion 0.56.0, FrameCut 0.28.0, Toolbox 1.25.4, Open Assets 0.15.4.
- No new skill, no welcome change. The comparisons of prompts and ideas were read by models, not by people, and no image or video was generated. The Claude apps, ChatGPT and Codex: `NOT_RUN`.

## 1.201.0, 2026-12-27

Trigger: owner request 2026-12-27 to develop Studio for real creative work: client conversations, project starts, learning mode and orchestration. An audit replayed such conversations against 1.200.0 and fixed what failed.

- **Client talks:** a first letter to a client asks what is planned and only what is unknown, without promising a quote or a date in advance. A vague complaint becomes one question and a small paid or free next step. Quotes keep each rate with its own unit and currency.
- **Project start and return:** a project opened inside another project's folder names the inherited passport instead of passing it off as its own. One approved line can be corrected without resubmitting the whole text, two different texts can no longer share one ID, and a changed request is no longer taken for an interrupted one.
- **Learning mode:** a short lesson starts on the learner's own work with one action, not a timetable. Editing, animation and sound lessons go to their own teachers. The method is 30% shorter.
- **Orchestration:** a film made of footage and graphics has one editor (FrameCut) and one sound route. The entry skill is 2.8 KB lighter and the welcome is unchanged.
- **Plain words:** a search for free assets that cannot go online says so in everyday language and names the next step.
- Companion versions checked with: FrameMotion 0.56.0, FrameCut 0.28.0, Toolbox 1.25.4, Open Assets 0.15.4.
- No new skill, no welcome change. Six before-and-after conversations in Claude Code on Linux showed no regression; the comparison was read by one model, not by people. The Claude apps, ChatGPT and Codex: `NOT_RUN`.

## 1.200.0, 2026-12-25

Trigger: owner request 2026-12-24 that the new FrameMotion gesture kit also works from Studio. Before: Studio did not know the kit, so a storyboard kept such words as captions.

- **A word that acts:** in a reel, ad or launch film made from code, a verb, a choice, a price or a "before and after" no longer has to be a caption. Studio marks such words in the storyboard, and FrameMotion 0.54.0 acts each one out with one of a hundred gestures: a key is pressed, a bar is pushed from old to new, a padlock springs open, scissors cut the ribbon. They run on the film's colours or on plain white.
- **The touch joins the scenes:** the same gesture opens the next scene, which may come from any other FrameMotion engine or be your own clip or photo.
- **When it stays out:** when no word names an action. Studio proposes it unasked only with two or more such words, or when the look changes between scenes and needs a reason.
- Companion versions checked with: FrameMotion 0.54.0, FrameCut 0.28.0, Toolbox 1.25.4, Open Assets 0.15.4.
- No new skill, no welcome change. The Claude apps, ChatGPT and Codex: `NOT_RUN`.

## 1.199.6, 2026-12-25

Trigger: a fresh-install test (48 runs from an empty home folder, simulated lay users) in which the plugins stayed silent for everyday requests, the message after installation was too technical, and logos lost blind comparisons to plain Claude.

- **After installation:** a short message for someone who has never seen a plugin: what to do now, one example, what is optional and what happens with their files. The technical list comes only when asked for. A wish sent together with the installation is made with the installed plugins at once, not without them.
- **Logos:** every direction is one compact mark in which two things from different worlds share a shape, chosen from ten such pairs and looked at in 48 pixels before it is shown. In a blind comparison by another model the new method beat the old one in both pairs (two orders each); against plain Claude it won one pair, split one and lost two. The line about showing the service, not only its subject, was added after that comparison.
- Companion versions checked with: FrameMotion 0.53.8, FrameCut 0.28.0, Toolbox 1.25.4, Open Assets 0.15.4. All three editing, motion and asset companions now start for small everyday requests.
- No new skill, no welcome change. Tried in Claude Code on Linux only. The Claude apps, ChatGPT and Codex: `NOT_RUN`.

## 1.199.5, 2026-12-25

Trigger: the owner's request to put the frame-rate research into the plugins.

- **Frame rate chosen for you:** Studio names the film's frame rate in the plan, in one sentence with the reason and the other option. A recording keeps its own rate or exactly twice it under fast graphics; quiet graphics run at 30, fast movement at 60, Instagram at 30 or more. The user's own choice wins and an accepted film keeps its rate.
- FrameCut and FrameMotion make the same choice themselves (FrameCut 0.27.0, FrameMotion 0.53.7). Published platform limits were read at the source on 2026-12-25.
- Companion versions checked with: FrameMotion 0.53.7, FrameCut 0.27.0, Toolbox 1.25.4, Open Assets 0.15.3.
- No new skill, no welcome change. No host behaviour test of the new text yet. The Claude apps, ChatGPT and Codex: `NOT_RUN`.

## 1.199.4, 2026-12-25

Trigger: the owner's blind taste test (six pairs, 3:3 between the old and the new method) and a repeat study where 16 runs of one brief recommended 8 different ideas.

- **No repeats:** asked for more, Studio compares what happens, not the words, with everything already shown, keeps the list in the project passport and shows fewer rather than pass a repeat off as new.
- **One detail, two jobs:** for posters, graphics and product shots, one of the sketches may give a detail a second meaning; stories, music videos and slogans are unchanged.
- Companion versions checked with: FrameMotion 0.53.6, FrameCut 0.26.5, Toolbox 1.25.4, Open Assets 0.15.3.
- No new skill, no welcome change. No host behaviour test of the new text yet. The Claude apps, ChatGPT and Codex: `NOT_RUN`.

## 1.199.3, 2026-12-25

Trigger: item A10 of the plugin audit.

- **Taste memory:** forgetting or removing a note deletes only the picture Studio saved for it, never a neighbouring file, and picture paths are no longer exported or imported.
- Companion versions checked with: FrameMotion 0.53.6, FrameCut 0.26.5, Toolbox 1.25.4, Open Assets 0.15.3.
- No new skill, no welcome change. The Claude apps, ChatGPT and Codex: `NOT_RUN`.

## 1.199.2, 2026-12-25

Trigger: hostile post-release review of 1.199.1.

- **Asset credit:** an Open Assets result is placed only when its credit line, source and rendition match the saved source record.
- Companion versions checked with: FrameMotion 0.53.5, Toolbox 1.25.4, Open Assets 0.15.3 (pin moved), FrameCut 0.26.2.
- No new skill, no welcome change. The Claude apps, ChatGPT and Codex: `NOT_RUN`.

## 1.199.1, 2026-12-25

Trigger: the owner's full review of the plugins (Codex GPT-6.3 Astra analysis, reviewed patch by patch).

- **Frame rates:** clip review and delivery checks handle fractional rates such as 29.97 and flag invalid specifications.
- **Locked words stay:** editing project text keeps approved lines unless you ask to change them.
- **Outside viewer:** Studio reviews by itself by default and asks before starting a helper; a fresh reading is tied to the film it saw.
- **Intake and setup:** a companion result is placed only with its matching source record, and the installer finds a renamed copy of Studio.
- Open Assets pin moved to 0.15.2.
- No new skill, no welcome change. The Claude apps, ChatGPT and Codex: `NOT_RUN`.

## 1.199.0, 2026-12-24

Trigger: owner request 2026-12-24 to add the outside viewer and the quality bar that were set aside earlier that day. Before: a cold viewer existed only as a role of the production team, and praise for finished work was one line among other choices.

- **Outside viewer:** when a film is finished, or when you ask how strangers will see it, Studio shows it to a fresh agent that was told nothing: no title, no brief, only timed frames. You get what it understood, the second at which it would scroll on and why, and what it remembers, beside what you meant. Then at most two proposed changes; you decide.
- **The bar:** tell Studio that a finished piece amazed you and it keeps it in taste memory as the level, with your reason and a picture. Before you see new directions, each is held beside it: the level is taken, never the subject or the look. Work that disappointed you can mark the other end. All of it stays on your own computer, after your yes.
- **The cost:** one viewer reads about 30,000 tokens in a quarter of a minute. Ideas made against a bar took about 1.6 times the output tokens and nearly twice the time.
- **Tried** ([trial](verification/host-evals/2026-12-24-1.199.0-outside-viewer-and-bar-trial.json)): eight films with two viewers each, who told the same story every time; the second of leaving is a place to look, not a forecast. In a blind comparison on four invented briefs a model judge would present the set made with the bar in 15 of 16 judgements; on fit to the brief the sets were level (7 of 16). No people judged the ideas.
- No new skill, no welcome change. The Claude apps, ChatGPT and Codex: `NOT_RUN`.

## 1.198.0, 2026-12-24

Trigger: owner request 2026-12-24 for one obligatory wild direction and a logo-swap test. Before: the swap was a line in the method that nothing enforced, and no direction had to break a rule of its category.

- **One wild direction, every time:** when Studio proposes directions for a graphic, campaign, film, reel or music video, one of them breaks a named rule that every piece in the category obeys, and says which. The others stay the clearest answers to the brief. Ask for safe work and it is left out.
- **The logo swap:** before showing ideas, Studio puts a competitor's logo on each one. If the idea would still work, it is replaced. Each direction says which words of your brief it grows from. When the brief says nothing a competitor could not say, Studio tells you so and asks for one fact.
- **The tool checks it:** the trial-frames sheet is not made without exactly one wild direction and an answer to the swap.
- **Tried** ([trial](verification/host-evals/2026-12-24-1.198.0-wild-and-swap-trial.json)): 36 conversations with invented briefs, compared blind with 1.197.0 by a model. The wild direction came every time. An overall gain was not shown: the judge preferred the new set in 15 of 32 for surprise, 18 of 32 for fit and 13 of 32 for "would present". An earlier wording that fitted the brief worse was dropped. No people judged the ideas.
- No new skill, no welcome change. The Claude apps, ChatGPT and Codex: `NOT_RUN`.

## 1.197.0, 2026-12-24

Trigger: owner request 2026-12-24 to choose a direction by eye, with a named "wow" moment, before anything is built. Before: Studio described its directions in words; pictures came only for the direction already chosen.

- **Trial frames:** with an open brief for a film, reel, ad, music video, poster or campaign, Studio now draws one picture of each direction and puts them side by side on one sheet. Each picture is the wow moment, the second people will retell, named in one sentence. You choose, or mix: "the picture of 2 with the ending of 3".
- **A check before you see them:** a new small tool refuses a direction without a concrete moment, two directions with the same moment, empty or repeated pictures and pages that load from the network. Studio looks at the sheet and corrects it before showing it.
- **When it stays with words:** a quick list of ideas, a direction already chosen, a precise brief, a story to read, or a place without a browser.
- **The cost:** in the trial, directions with pictures took 1.5 to 2.5 minutes and three to six times the output tokens of directions in words. The pictures are drawn in code, so no paid generator is used without your yes.
- **Scripts and short films** now also read taste memory before ideas; 1.196.0 had left that owner out.
- **Tried** ([trial](verification/host-evals/2026-12-24-1.197.0-trial-frames-trial.json)): nine conversations with invented briefs. The first wording was skipped for a reel; after the fix pictures came in three of three open briefs. One model, small numbers, no judgement of quality by people.
- No new skill, no welcome change. The Claude apps, ChatGPT and Codex: `NOT_RUN`.

## 1.196.0, 2026-12-24

Trigger: owner request 2026-12-24 for a memory of the user's taste and a DNA passport for brands, for every user of the plugin. Before: Studio had rules for reading taste but nowhere to keep it, so a new conversation offered again what the user had turned down; a brand kit held colours, fonts and claims, but not what makes the brand recognisable or which ideas it had already used.

- **Taste memory:** after the first real choice Studio asks once whether it may remember. With a yes, it keeps what you chose and rejected, with your reasons, rules you stated and ideas already made, in one file on your own computer. The next ideas leave those out, and at least one stays outside your usual. "Taste off" stops it; every note can be listed, corrected, exported or deleted. One rejection is never treated as a habit, and a note about one brand never shows in work for another.
- **Brand DNA:** a brand kit can now also hold who the brand is, what only it can say, how it is recognised with the logo covered, how it moves, sounds and speaks, what it never does, ideas already used and the client's decisions. It grows from a website, from materials or from a short conversation, and marks what you have not confirmed.
- **What the DNA does:** a check of gaps and of words every competitor uses, a one-page card in English or Polish, a page in the brand guide, a project passport started from the brand (so FrameMotion, FrameCut, Open Assets and Toolbox work in it at once), and one ZIP to hand over, without fonts whose licence does not allow sharing.
- **Privacy:** both live only on the user's computer (`~/.framecore-studio`), are never sent anywhere and are refused inside a plugin; contacts are refused in taste notes. On a cloud computer Studio says the file will disappear and offers an export.
- **Tried** ([trial](verification/host-evals/2026-12-24-1.196.0-taste-and-brand-trial.json)): ten conversations with invented people and brands. The first wording was skipped in two of five; after the fix the memory was read in four of four, the question came in three of three, and nothing was saved before a yes. Small numbers, one model, no judgement of quality by people.
- No new skill, no welcome change. Older brand kits work unchanged. The Claude apps, ChatGPT and Codex: `NOT_RUN`.

## 1.195.7, 2026-12-23

Trigger: the owner's 2026-12-23 permission to keep improving, a second fresh-eyes check from an empty installation. Before: Studio named FrameCut 0.16.0 and FrameMotion 0.40.0, said nothing of FrameCut's work with people talking to the camera, and the handover listed an open point that was closed.

- **Interviews and people talking to the camera:** the README and the extension registry say what FrameCut does with them: takes of a line side by side, two cameras or a separate sound recorder lined up by their sound, and a vertical crop built around the face.
- **Companion versions:** FrameMotion 0.42.0 and FrameCut 0.17.2.
- No new skill, no routing change. The Claude apps, ChatGPT and Codex: `NOT_RUN`.

## 1.195.6, 2026-12-23

Trigger: owner request 2026-12-23 for better sound effects and music in all plugins. Before: Studio described the written score of FrameMotion 0.33.0 and nothing told the composer where an edit's moments are.

- **Sound Studio makes itself:** names what FrameMotion 0.40.0 can write (103 recorded instruments, a tempo fitted to the film, phrasing and groove, rain, glass, engines and doors) and how an edit gets its own music and effects through FrameCut's `sound-cues`. It also says what still needs a recording: footsteps, big splashes, animals and crowds in live action.
- **Companion versions:** FrameMotion 0.40.0, FrameCut 0.16.0 and Toolbox 1.25.2.
- No new skill, no routing change. Listening by a person, the Claude apps, ChatGPT and Codex: `NOT_RUN`.

## 1.195.5, 2026-12-23

Trigger: a fresh-eyes check of the five repositories on 2026-12-23. Before: the README and both registries named FrameMotion 0.35.0 and FrameCut 0.13.0, three and one releases behind, and FrameMotion's description listed work steps while the other companions say what the user gets.

- **Companion versions:** FrameMotion 0.38.1 (188 fewer files to install, films from several engines keep their full length under short music, a light copy of a film for the phone) and FrameCut 0.13.1.
- **One form of description** for all four companions in the marketplace.
- No routing or skill change. Untested in the Claude apps, ChatGPT and Codex (`NOT_RUN`).

## 1.195.4, 2026-12-23

Trigger: owner request 2026-12-23 to bring the newest know-how in; the sound cards dated from 2026-09-28 and the validator did not watch them. This release rereads music, voice and sound-effect generators at the makers' pages. Before: Studio tied Suno's commercial rights to the subscription (since 3 September they follow a paid download), called Eleven Music cleared for nearly all commercial uses without naming film, TV and radio as excluded, did not know Lyria 4 or Eleven v4, and gave no advice for reading Polish aloud.

- **Music map:** Suno v6.1, Eleven Music v2.5, Google Lyria 4, Flow Music, MiniMax, Stable Audio 3.0 and ACE-Step, each with limits and what to know before writing the prompt. Models about to be switched off are named.
- **Rights:** Suno's download rule, the Eleven Music plan table and its exclusions, TikTok's commercial library pages.
- **Prompts:** current forms for Suno, Eleven Music (text or composition plan built from the cut map) and Lyria, including how to repair one section instead of the whole song.
- **Voice:** how to write a script so numbers, dates and names are read correctly, above all in Polish; which engines list Polish; how to direct Eleven v4; what the ElevenLabs connector in Claude can and cannot do.
- **Sound for a finished film:** Mirelo SFX 2.1 and ElevenLabs effects are described, with a warning about uploading client footage. Studio's own free routes stay first.
- The validator now warns when the music card is older than 60 days.
- Nothing was generated or heard for this release, and no independent comparison of Polish voices was found. Meta's music rules stay unverified (login wall); the Voicebox release was not rechecked.
- No new skill. Untested in the Claude apps, ChatGPT and Codex (`NOT_RUN`).

## 1.195.3, 2026-12-23

Trigger: owner request 2026-12-23 to bring the newest know-how in; the validator reported dated knowledge cards older than 60 days. This release rereads the remaining three: image generators, video generators and the prompt dialects. Before: Studio told users of Gemini Omni to write input tags that the current model no longer accepts, treated Kling 4.0 as a rumour and had no rules for prompting it, FLUX 3.1 Video sound or Muse Video 2 references.

- **Gemini Omni 1.2:** the `<FIRST_FRAME>` and `<IMAGE_REF_0>` tags no longer work; Studio now names each input's job in plain words. Extension goes to 30 seconds, not 40.
- **Kling 4.0:** a full card from the official guide: numbered assets with one job each, timed shots, how to ask for an edit, and what to avoid. Kling 4.5 Preview limits are updated. Neither is confirmed for Polish speech.
- **FLUX 3.1 Video:** how to assign references, reuse or clone a voice, describe sound and voice delivery, and edit a clip.
- **Muse Video 2, HappyWan, PixVerse V7, Vidu Q4, LTX-2.5, Grok Imagine 1.5:** lengths, resolutions, references and sound from the makers' or Runway's pages; Muse Video 2 gives 720p only.
- **Images:** Nano Banana 3 (transparency, layers, masks), GPT Image 2.6 edits, FLUX 3.1 Image, Ideogram 4.6, Recraft V4.1, Muse Image 2 and Kling Image 4.0 updated; Krea 3 and MiniMax H3 Image are new to the map.
- Each card says at the top which families were not reread. No generator was run for this release.
- No new skill. Untested in the Claude apps, ChatGPT and Codex (`NOT_RUN`).

## 1.195.2, 2026-12-23

Trigger: owner request 2026-12-23 to bring the newest know-how in; the validator reported five dated knowledge cards older than 60 days. This release rechecks two of them, platform limits and marketing rules, at the source. Before: Studio said the outcome of the beer advertising bill was unknown, gave the wrong Polish start date for the environmental claim rules, did not know the Allegro title limit and suggested a lighter AI label that commercial work rarely qualifies for.

- **Alcohol advertising:** the ban is law. From 1 June 2027 it covers every alcoholic drink, beer included, and alcohol-free beer under a beer brand; beer ads may run on the old terms until 31 December 2027 at the latest. The card lists the exceptions and fines from the act itself.
- **AI labels in advertising:** the final EU guidelines say a realistic synthetic influencer or "customer", or a generated product that looks better than the real one, needs a full visible label. A real product on a generated background is fine when it does not mislead. The free EU icons are linked.
- **Environmental claims:** the Polish act starts on 27 September 2027, not 2026; what it forbids is now listed.
- **Consumer credit:** the new act did not start on 20 November 2026, although many guides say so.
- **Pharmacies and medicines:** advertising a pharmacy is allowed again within limits since 3 December 2026 (new row); the medicine warning is quoted from the regulation.
- **Platform limits:** Allegro title 75 characters, LinkedIn introductory text up to 3,000 (150 visible) and a new description field, TikTok account name 20. The copy checker knows the new fields.
- Rows that rested on general knowledge now cite the act that was read; what was not reread is named.
- No new skill. Not legal advice. Untested in the Claude apps, ChatGPT and Codex (`NOT_RUN`).

## 1.195.1, 2026-12-23

Trigger: owner request 2026-12-23 for a fresh look at the day's releases and one consistent set of descriptions for the five plugins. Studio was installed from scratch in an empty Claude Code setup and used in ten conversations as a new user would. Before: five plugins described themselves in five ways, the package README still described an older welcome, and the passport tool reported false errors.

- **Descriptions:** Studio, Toolbox, Open Assets, FrameMotion and FrameCut now say in plain words what the user gets; the companions share one sentence about working alone or with Studio. The main README names ideas, the project passport and the production team, says what gets installed (about 260 MB on disk, nothing running in the background) and that the Claude apps need each plugin turned on by hand.
- **Package README** rewritten: it described a five-option welcome and 14 learning areas.
- **Project passport, fixed:** words with `&` in a web page were reported as missing, colours written as `rgb()` were not compared, a hand-edited file could end in a crash. Colours the tool cannot read are now named instead of passing silently.
- **Production team:** the list of roles shows English names first.
- **Research and privacy:** two rules contradicted each other. A business that is already open is looked up by its public name; the name of one that has not opened yet is not searched unasked: Studio says the name is unchecked and offers the check.
- **Small corrections:** a "six-option menu" that has seven, a garbled sentence about the shooting day, links to files that moved to FrameCut, rows for folders that no longer exist.
- Names FrameCut 0.13.0 and Toolbox 1.25.1, and pins Open Assets 0.15.1; FrameMotion stays at 0.35.0.
- No new skill. Untested in the Claude apps, ChatGPT and Codex (`NOT_RUN`).

## 1.195.0, 2026-12-23

Trigger: owner requests 2026-12-23: the plugins should cover every job of a full advertising, film and publicity company, and a team of several agents should be available, but only as an explicitly chosen mode. Before: Studio had no map of these jobs, no guide for the shooting day, production design or publicity, and no way to work as a crew.

- **Map of the team:** 48 roles from account manager to delivery, each with the skill or companion that does it and what it hands in ([guide](plugins/framecore-work-creative-studio/skills/workflow-orchestrator/references/production-team.md)). One agent still does all of them by default, at no extra cost.
- **Team mode, only on request:** option 7 of the welcome or "team mode" at any moment; "one agent" goes back. Studio first shows who would work, what each hands in, how many agents run and the cost, and starts after the user's yes. On a host without helpers it says so and plays the roles in turn.
- **New guides** for jobs that were missing: the shooting day, production design with costume and casting, and publicity with launch, community and other markets.
- **Craft notes:** retell the idea in three sentences without sound, count pages and still states in a storyboard, and tell apart camera moves that look alike.
- **Measured** ([trial](verification/host-evals/2026-12-23-1.195.0-team-trial.json)): in blind comparisons on four new briefs the team's recommended idea was chosen 52 times against 12, at about 4.6 times the usage of one agent; on fit to the brief one agent was slightly ahead (36 to 28). A first version of the idea room lost to one agent (31 to 113) and was rebuilt. The judges were models, not people; only choosing ideas was measured.
- Names FrameCut 0.11.0, Toolbox 1.25.0, FrameMotion 0.35.0 and pins Open Assets 0.15.0 (free 3D models and orchestra samples).
- No new skill. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.194.0, 2026-12-23

Trigger: owner request 2026-12-23 ("Tak, zrób paszport projektu"). Before: a project that moved from Studio to FrameMotion or FrameCut had its idea, colours, fonts and words explained again, and each plugin kept its own notes.

- **Project passport:** one small file in the project's folder, `framecore-passport.json`, holds the idea, the portrait of the artist or brand, colours, fonts, exact words, assets with licences, and what the user decided. Studio starts it when a direction is chosen and work goes on, and gives the companions its path ([guide](plugins/framecore-work-creative-studio/skills/pipeline-core/assets/passport/README.md)).
- **Decisions stay the user's:** a field locked by the user's choice changes only with the user's own words, and the change is recorded.
- **A tool** (Python standard library, no network) shows the passport, records a decision, prints the colours in the form FrameMotion takes, and compares a finished file with the passport: colours outside the palette and approved words that are missing.
- **Measured** ([trial](verification/host-evals/2026-12-23-1.194.0-passport-trial.json)): in three separate projects Studio wrote the file unasked, and FrameMotion and FrameCut, in new conversations and without any change on their side, took the same colours, font and end line in six of six plans. Plans only; no film was rendered.
- No new skill. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.193.1, 2026-12-23

Trigger: owner request 2026-12-23 to review the companions and keep the set consistent; the companions' releases reached their `main`. Before: Studio pinned Open Assets 0.12.0, where every download from The Met failed and "old paper texture in 4K" returned paintings, and named FrameMotion 0.33.2, FrameCut 0.4.3 and Toolbox 1.22.0.

- **Companion versions** in the marketplace, both registries and the README: Open Assets 0.13.0 (`3d5074e`: Met downloads work, better matches for textures, files up to 96 MiB, a numbered contact sheet), FrameMotion 0.34.0 (`8c87f7d`: several engines in one film), FrameCut 0.7.0 (`256d36c`: colour matching, editor's check, edit ideas) and Toolbox 1.23.0 (`980b1cb`: a shorter list, a new README).
- **Choosing pictures:** Studio shows the numbered contact sheet when a person picks pictures. It asks before changing a source only when the user named it, as Open Assets does since 0.12.0.
- No new skill. Untested in the Claude apps, ChatGPT and Codex (`NOT_RUN`).

## 1.193.0, 2026-12-23

Trigger: owner requests 2026-12-23: support for finding ideas on Claude Opus 5.6, and research of the artist and the song before a concept. Before: in separate conversations the model brought the same first idea to the same kind of brief (one bakery film three times out of three), and Studio read about a named song but not about the artist's later videos, profiles and genre.

- **Ideas that do not repeat:** the [ideas method](plugins/framecore-work-creative-studio/skills/pipeline-core/references/ideation-method.md) sets aside the model's own first ideas and draws random [idea seeds](plugins/framecore-work-creative-studio/skills/pipeline-core/assets/idea-seeds/README.md) (a viewpoint, a world, a turn, a limit). An open "make me something" gets one whole authored idea. New parts: help for a person who combines better than invents, and a look from the side at an idea that already exists.
- **Know the subject first:** a named artist, song, brand, product, venue or event is [researched before the concepts](plugins/framecore-work-creative-studio/skills/research-evidence/references/subject-research.md) without being asked: earlier works, how they show themselves, the genre or field, neighbours. The reply opens with a short sourced portrait and ties each direction to it. Unreleased titles and lyrics never go into a search.
- **Learning mode** has a fifteenth area, finding ideas.
- **Generator facts:** Seedance 2.6 and 2.6 Flash, and an update on Hy-Image-3.5.
- **Measured** ([study](verification/host-evals/2026-12-23-1.193.0-ideas-study.json)): on four briefs not used for tuning, 24 different ideas of 30 against 20, at about equal quality in blind judgments by a second model (fit to the brief 12:12, chosen 15:9). A birthday film for a grandfather came back the same three times out of three before, and different each time now. No person judged the ideas and no film was made from them.
- No new skill. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.192.0, 2026-12-23

Trigger: owner request 2026-12-23, from a reel where an animated Blender head drives the expressions of a photorealistic character. Before: Studio named motion transfer only as something that once changed a character's face, and had no method for driving a face from a video.

- **Facial performance transfer:** a new Video Prompt reference ([guide](plugins/framecore-work-creative-studio/skills/video-prompt-architect/references/facial-performance-transfer.md)) for any generator that accepts a video reference: five questions that tell whether a generator fits, three routes (performance tool, reference generation, re-render), a filmed face or a 3D head as the driver, a neutral prompt, and a small test with pass conditions. It lists what the makers document for Runway Act-Two, Kling, Wan, HappyWan, Seedance, MiniMax H3, FLUX 3.1 Video, Muse Video 2 and Gemini Omni (pages read on 2026-12-23).
- **Not tested:** no clip was generated (owner's choice); the guide says so and asks for one short test before a full take.
- No new skill. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.191.4, 2026-12-22

Trigger: owner-opened evaluation of the five repositories on Claude Opus 5.6 (2026-12-22); the companions' releases reached their `main`. Before: Studio named FrameMotion 0.28.0, FrameCut 0.4.0 and Toolbox 1.19.0, pinned Open Assets 0.11.0, and its audio skill did not know that FrameMotion can write music and effects in code.

- **Companion versions** in the marketplace, both registries and the README: FrameMotion 0.33.2 (`1b91c9b`: all 110 engines reviewed, music and effects written in code, films keep the colours of the page), FrameCut 0.4.3 (`7b6e121`: sound map, captions keep the film's colours), Toolbox 1.22.0 (`ddf3394`: sound map, designed PDFs) and Open Assets 0.12.0 (`a7bce22`: modern photographs from the Library of Congress, a provider that refuses is paused).
- **Handwritten sound:** Audio Production names FrameMotion's own-sound guide for music and effects written in code for one film.
- No new skill. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.191.3, 2026-12-22

Trigger: owner request 2026-12-22 (Studio must know that Claude can use its own engine) and the five-repository evaluation on Claude Opus 5.6. Before: Studio sent footage-like coded films to a generator and its text named only ready engines.

- **An engine for one film:** a coded film no ready engine draws is still possible. Claude can use a ready engine, find an open one and rebuild it, or write one for a single film ([routing boundaries](plugins/framecore-work-creative-studio/skills/workflow-orchestrator/references/routing-boundaries.md#an-engine-for-one-film)). FrameMotion owns the choice and the build; Studio builds no engine itself.
- **Companion versions:** FrameMotion 0.28.0 (`084e2ea`: settings for all 110 engines, music map) and FrameCut 0.4.0 (`4e600d5`: shot list, reading of speech, cuts counted in bars and beats) in both registries and the README.
- **Repository only:** `scripts/host_eval.py` keeps the signed-in account's plugins and skills out of its isolated configuration and stops when one gets in; routing case RT22 asks for the FrameCut offer and the new RT26 for a whole production by Video Producer. Claude Opus 5.6 passes 22 of 22 routing cases ([host evals](docs/host-evals.md#results)).
- No new skill. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.191.2, 2026-12-22

Trigger: Open Assets 0.11.0 (three new sound sources; owner request 2026-12-22) reached its `main`.

- **Companion versions:** the marketplace pin, the companion registry, the extensions registry and the README name Open Assets 0.11.0 (`6f439cb`): USC vintage sound effects, National Park Service recordings and VCSL samples; one failing provider no longer discards a search of all providers; NASA SVS is on hold.
- Checks: canonical validator and `scripts/check_all.sh`. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.191.1, 2026-12-22

Trigger: owner-opened bounded task 2026-12-22 (GitHub housekeeping, package 1 of the five-repository evaluation). Before: PR #43 (1.190.1) was stale and conflicting, so Studio still recorded FrameMotion 0.25.0 while 0.26.0 was released.

- **Companion versions:** FrameMotion 0.26.0 (`3cc00b3`, fast native 2D renderer offered at its first setup) in the companion registry, the extensions registry and the README. No routing change and no new skill.
- **Repository only:** contributing guide, code of conduct, pull request template, handover 2026-12-22, one `actions/checkout` version.
- Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.191.0, 2026-12-17

Trigger: owner-opened bounded task 2026-12-17: a research report on image and video prompting (releases from mid-June to mid-December 2026), with the owner's direction to merge it into the existing knowledge rather than add it as a separate file, together with saved generator notes. Before: the generator snapshots stopped at 2026-09-24 (image) and 2026-10-09 (video), and every generator check started from zero.

- **Image-generator snapshot:** cards marked "Update 2026-12-17" for Nano Banana 3 and 2.1, GPT Image, FLUX 3.1 and Klein, Seedream 5.5, Qwen, Midjourney V9 and Niji 8, Ideogram 4.6, Muse Image 2, MAI Image 2.7 and Grok Image 2.0; new families Kling Image and NovelAI Diffusion (21 in all); four cross-model principles (closed text list, HEX colours, no negative field with draft-then-final, Polish diacritics untested). Names and releases were rechecked at the maker's page; unfound names stay on the watchlist.
- **Video-generator snapshot and dialects card:** Muse Video 2, Kling 4.5 Preview, FLUX 3.1 Video, Vidu Q4 Preview, Seedance 2.5, Wan 3.0 and HappyWan, Gemini Omni 1.2 Flash, PixVerse V7, LTX-2.5, MAGI-2, OmniHuman 2.0, Grok Imagine Video 1.5 Lite and the models built on MiniMax H3; Muse Video 2's four-block prompt and phrasing for Kling 4.5, FLUX 3.1 Video and Vidu Q4 in a new dialects section.
- **[Generator notes cache](plugins/framecore-work-creative-studio/skills/research-evidence/references/generator-notes-cache.md):** a check under 30 days old is reused without searching, an older one gets one quick maker-page check, and each check is saved in `~/.framecore/generator-notes.json` where the host can write a file (the user is told once and can opt out); without file access, research each time.
- **Validator:** a warning (never an error) for a dated generator card older than 60 days; test added.
- No new skill; `workflow-orchestrator/SKILL.md` unchanged. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.190.0, 2026-12-15

Trigger: real-use defects from two music-video productions made from generated clips (owner's generative music-video compendium v3; owner decision 2026-12-15, "Tak, wszystkie 4 PR-y"). Before: clips came into the edit with the generator's sound, hazy or dark first frames and first frames that had drifted from the approved start frame; a 4:4:4 H.264 file and a soundtrack shorter than the picture passed the delivery gate; the generator snapshots lacked Meta Muse Video, MiniMax H3 Max at 1080p and Seedream 5.5.

- **Clip intake (`video-prompt-architect/scripts/clip_review.py`):** the sheet shows the pixel format; `--expect-silent` flags a sound track to strip; the first ten frames are compared with the next ten for a hazy or dark start (frames to trim); a shot's `start_frame` in the plan is compared with the clip's first frame.
- **Delivery gate (`studio_gate.py`):** H.264 and HEVC outside 4:2:0 fail, and so does an audio stream that ends more than two frames (at least 0.1 s) before or after the picture.
- **Generator facts (2026-12-15):** Meta Muse Video (no official specification or API; reseller limits only), MiniMax H3 Max 1080p at some providers, Seedream 5.5; practitioner notes from music-video productions in the generator dialects, with pointers from Tool Routing, Video Prompt and the delivery gate.
- Checks: canonical validator and `scripts/check_all.sh` pass. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.189.0, 2026-12-15

Trigger: real-use lessons from two music-video productions made from generated stills and clips (owner's generative music-video compendium v3; owner decision 2026-12-15). Before: Studio routed a music video to its director but had no production method for generated footage, so the costly mistakes of those productions (details swapped sides and caught only at the end, clips from unapproved frames, crowd clones, drill-like or swaying dances, end frames guessed five times) had no stage that prevented them.

- **New reference [generative music-video production](plugins/framecore-work-creative-studio/skills/creative-music-video-director/references/generative-production.md):** stages 0–9 with owners and approvals, the song measured first, story and shots on bars, character, prop and location cards with control points, start and end frames, generator choice and cost rules, asynchronous dance and crowd prompts, performance and lip-sync, clip intake, notes and organisation, checklists and the table of mistakes that already cost us. User-specific values (rounds, preview resolution, dance level) are inputs.
- **Orchestration:** a generative branch in the Artist-led Music Video blueprint, one sentence in the routing boundaries, extra gates in the producer's worksheet, question 14 in the client intake (English and Polish).
- **Stage owners link their section:** Character Design (control points in the QA list), Image Prompt (start and end frames), Output Review (start-frame review before any clip), Cinematography (generated worlds and the look test), Shot Sequence (bars, action on the downbeat, generator and cost on the card), Audio Production (tempo, drift, accents, the artist's master), Music Video handoff (copy around the film through Copy Voice and Humanizer), Video Prompt (dance and crowds). The knowledge wiring test keeps these links. No new skill; `workflow-orchestrator/SKILL.md` unchanged.
- Checks: canonical validator and `scripts/check_all.sh` pass. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.188.0, 2026-12-15

Trigger: real-use defects from two music-video productions made from AI clips, gathered in the owner's generative music-video compendium v3 (owner decision 2026-12-15, "Tak, wszystkie 4 PR-y"). The client caught cuts about 0.2 s off the beat from 2:20 after a 126.15 instead of 126.00 BPM measurement, cuts half a bar beside a bass hit, a character entering 0.33 s after the chorus kick, a dance tempo guessed by eye and an old repeat brought back by a rebuild.

- **[Music-video editing](plugins/framecore-work-creative-studio/skills/creative-music-video-director/references/music-video-editing.md) version 3**, shared byte for byte with FrameCut 0.1.30: precise tempo with a drift test and a tempo map for live songs, the bass-accent map and the measured chorus entry, cutting on accents, a repeated gesture of fixed length, the carry-over move, the ECC join of a zoomed first frame, repairs only with consent, 25 to 24 fps conform, colour and grain lessons, singing in frame, the artist's master kept with one constant gain, measured dance tempo, title and closing frame, flashes, an edit built in code, client notes and a longer delivery checklist.
- **Corrected:** 47.62 frames per bar at 126 BPM and 25 fps (was 47.56), about 0.3 s drift after 20 bars (was 0.4 s), 104 to 126 BPM is ×1.2115 (was ×1.208).
- **Copy pin:** `knowledge_wiring_test.py` pins the page's SHA-256, the same hash FrameCut's `tools/check.py` pins. No routing change and no new skill.
- Checks: canonical validator and `scripts/check_all.sh` pass. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.187.3, 2026-12-13

Trigger: owner decision 2026-12-13 (option A after the review of petergpt/cpp-3d-styles). FrameMotion 0.25.0 adds a style finder: one sentence in, three directions out, from 630 C++ 3D styles (MIT, index only, pinned 839fc73) and FrameMotion's own engines, each with a control frame; code and finished films are downloaded only on request, size first and hash-checked, and heavy renders run on the user's own computer.

- **Companion versions:** FrameMotion 0.25.0 (`b80a429`) in the companion registry, the extensions registry and the README. No routing change and no new skill.
- Checks: canonical validator and `scripts/check_all.sh` pass. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.187.2, 2026-12-13

Trigger: owner decision 2026-12-13. FrameMotion 0.23.0 added Takumi plates (a still from a JSON spec with no browser) and 0.24.0 added the iart motion skills (lower thirds with real alpha, b-roll plans over a talking head, text-message videos, audiograms, a refreshed explainer pack, and a sync check of cuts against sound).

- **Companion versions:** FrameMotion 0.24.0 (`13f5437`) in the companion registry, the extensions registry and the README. No routing change and no new skill.
- Checks: canonical validator and `scripts/check_all.sh` pass. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.187.1, 2026-12-11

Trigger: owner decision 2026-12-11 (decision card "Tak, adaptacja + test" after a review of WhisperX and librosa). FrameCut 0.1.25 adds `align-words` and FrameMotion 0.22.0 adds `lyric_timing.py --align-model`: CTC forced alignment adapted from WhisperX (BSD-2-Clause) without its pyannote dependency, whose telemetry is on by default. On synthetic test speech and songs the median word-start error fell from 240 to 580 ms to about 40 to 100 ms. Before: Studio named FrameMotion 0.21.0 (`2628f0f`) and FrameCut 0.1.24 (`27f3bcc`).

- **Companion versions:** FrameMotion 0.22.0 (`fa8f99f`) and FrameCut 0.1.25 (`9482eb0`) in the companion registry, the extensions registry and the README. No routing change and no new skill.
- Checks: canonical validator and `scripts/check_all.sh` pass. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.187.0, 2026-12-11

Trigger: owner decision 2026-12-11 (card "Tak, wideo + bot WWW" after a source review of Open Bot Avatar). FrameMotion 0.21.0 adds the Bot Avatar engine: eye-only mascot faces from open-bot-avatar (MIT, exact npm pin) as films with states, moods, a mouth on a voice track and glass or fluffy material, and as a self-contained website bot. Before: Studio named FrameMotion 0.20.1 (`98b1d08`) and had no route for an agent face or mascot with eyes.

- **Routing:** `workflow-orchestrator` sends mascots or agent faces with eyes (also a site bot) to FrameMotion. No new skill.
- **Companion versions:** FrameMotion 0.21.0 (`2628f0f`) in the companion registry, the extensions registry and the README.
- Checks: canonical validator and `scripts/check_all.sh` pass. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.186.1, 2026-12-11

Trigger: owner request 2026-12-11 (Kamil: clean up FrameMotion's duplicate files; its archive was at 4,996 of Claude's 5,000-file limit). FrameMotion 0.20.1 keeps one copy of the launch engine's shared files instead of thirteen (148 byte-identical synced copies left out, listed in its source manifest). Before: Studio named FrameMotion 0.20.0 (`875d817`).

- **Companion versions:** FrameMotion 0.20.1 (`98b1d08`) in the companion registry, the extensions registry and the README. No routing change and no new skill.
- Checks: canonical validator and `scripts/check_all.sh` pass. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.186.0, 2026-12-11

Trigger: owner decision 2026-12-11 (card "Wszystkie 4 (z WebGL Fluid)") after a source review of 14 motion repositories: FrameMotion 0.20.0 bundles sakuga-vfx, sprite-stacking, a fluid engine adapted from WebGL Fluid Simulation and cinetic 2 (all MIT), and such requests should reach it at once. Before: the FrameMotion row of the entry table named no anime hit effects, fluid looks or sprite-stacked objects.

- **Routing:** the workflow-orchestrator table's FrameMotion row names anime hit effects on the beat, ink, smoke or fluid looks and turning pixel objects.
- **Companion versions:** FrameMotion 0.20.0 (`875d817`: the Sakuga, Sprite-stack and Fluid engines and cinetic 2.0.0) in the companion registry, the extensions registry and the README. No new skill.
- Checks: canonical validator and `scripts/check_all.sh` pass. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.185.0, 2026-12-09

Trigger: owner decision 2026-12-09 (card "Kopia 1:1 + wywołanie + test") after a review of michaelheina/threejs-cinematic-skill-for-agents (MIT): FrameMotion 0.19.0 bundles the skill, and a three.js request for a filmed-looking scene should reach it at once. Before: the FrameMotion row of the entry table named HTML, SVG, Canvas, GSAP and HyperFrames but not three.js.

- **Routing:** the workflow-orchestrator table's FrameMotion row names three.js, including a filmed-looking three.js scene or trailer (landscape, sky and clouds, golden hour).
- **Companion versions:** FrameMotion 0.19.0 (`acd636c`: the three.js cinematic scenes skill with its 64-second reference trailer as source, byte for byte, in its motion library) in the companion registry, the extensions registry and the README. No new skill.
- Checks: canonical validator and `scripts/check_all.sh` pass. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.184.0, 2026-12-08

Trigger: owner request 2026-12-08 (Kamil: creators drop meme reaction clips into their edits and the FrameCore plugins had none; after a review of Vlipsy the owner chose on a decision card "Vlipsy przez MCP + własne wstawki"), a bounded task under maintenance mode. Before: a meme or reaction request had no route and no rule for famous reaction clips.

- **Routing:** the workflow-orchestrator table sends a meme or reaction beat to FrameCut inside an edit and to FrameMotion for the drawn insert; `routing-boundaries.md` gains [Meme inserts and reaction clips](plugins/framecore-work-creative-studio/skills/workflow-orchestrator/references/routing-boundaries.md#meme-inserts-and-reaction-clips): famous clips only from the user or through Vlipsy's official MCP, never downloaded from the website; the user hears about Vlipsy once at the moment of need, never at installation or in the welcome; a declined offer is not repeated; client and ad work gets one sentence on the missing licence.
- **Companion versions:** FrameMotion 0.18.0 (`2ee6f99`: the `meme-inserts` engine with nine own reaction overlays and the same rule) and FrameCut 0.1.24 (`27f3bcc`: native reaction moves, drawn inserts as overlays, reaction clips recorded with their rights) in the companion registry, the extensions registry and the README. No new skill.
- Checks: canonical validator and `scripts/check_all.sh` pass. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.183.1, 2026-12-08

Trigger: owner decision 2026-12-08 (card "Wzorce QA do FrameMotion") after a review of dmtrKovalenko/fframes: FrameMotion 0.17.0 takes its QA checks as patterns, and Studio names the released companion (AGENTS.md: Studio pins FrameMotion's released commit in its registries).

- **Companion versions:** FrameMotion 0.17.0 (`867d9b6`: the visible-text audit reports characters a web font lacks and pictures or clips that did not load; `film_gate.py sound` measures loudness, peaks, clipping and silence per scene) in the companion registry, the extensions registry and the README. No Studio skill text changed.
- Checks: canonical validator and `scripts/check_all.sh` pass. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.183.0, 2026-12-08

Trigger: owner request 2026-12-08 ("Wprowadź to kompendium do repo i wtyczki Creative Studio (creative-music-video-director i FrameCut). Zachowaj atrybucję vidmoat (CC-BY-4.0) z nagłówka."), a bounded task under maintenance mode.

- **New reference `creative-music-video-director/references/music-video-editing.md`:** the owner's music-video editing compendium (v2, 2026-12-08) in English: beat grid by formula, shot length per section, cut placement, transitions, joins of frame-extended AI clips at the matched frame, colour and grain continuity, sync limits, dance tempo set in the edit rather than the prompt, beginner mistakes, a delivery checklist, research findings and 39 graded sources, with [F]/[P]/[W] evidence markers. Client-specific details removed. Byte-identical with FrameCut 0.1.23's copy, so each plugin works alone.
- **`creative-music-video-director/SKILL.md`:** one paragraph sends the cut plan and its review to the new page and the edit itself to FrameCut. No new skill.
- **Attribution:** section 13b restates rules from Vidmoat Skills (Vidmoat Skills contributors, https://github.com/vidmoat/skills, commit `ec2c2a9`, CC-BY-4.0) in our own words; credited in the file, both `NOTICE` files, `LICENSE_STATUS.md` and the README. No Vidmoat text or code copied; nothing from the reviewed repositories installed.
- **Companion versions:** FrameCut 0.1.23 in the companion registry, the extensions registry and the README.
- Checks: canonical validator and `scripts/check_all.sh` pass. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.182.6, 2026-12-07

Trigger: owner request 2026-12-07 (orchestration between Studio, FrameMotion and FrameCut): an isolated collaboration test in Claude (`claude -p`, account plugins off, plugins under test from `--plugin-dir`) found that a plugin used alone routes by its skill description before reading the skill.

- **Audio Production description:** "Sound for a motion video Studio renders is made in Motion Graphics." named a removed owner; with Studio alone a whoosh request got only a prompt. Now "Sound effect files come from Toolbox (Earshot) or FrameMotion; offer them when missing."; the same request names both and what each adds. Descriptions total 6,789 of 7,800 characters.
- **Companion versions:** FrameMotion 0.16.2 (`68f68a6`: its description sends editing footage to FrameCut; before, FrameMotion alone recommended a third-party cloud editor) and FrameCut 0.1.22 (`f88318a`: its description names FrameMotion for designed motion pieces).
- Checks: canonical validator and `scripts/check_all.sh` pass. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.182.5, 2026-12-07

Trigger: owner request 2026-12-07 ("stwórz prawidłową orkiestrację między głównym pluginem, FrameMotion i FrameCut"): an audit of the Studio, FrameMotion and FrameCut handoffs on `main`, with FrameMotion 0.16.1 and FrameCut 0.1.21 released from it.

- **Companion versions:** the companion registry, the extensions registry and the README name FrameMotion 0.16.1 (`a812995`: BT.709 export from the motion renderer, offers of other plugins install from the marketplace FrameMotion came from) and FrameCut 0.1.21 (`5082895`: renderer copy matching FrameMotion 0.16.1, the same one-marketplace install rule).
- **Sound routing (`pipeline-core/references/companion-routing.md`):** the Earshot route table named the removed Motion Graphics owner and a Studio measurement fallback; it now names FrameMotion and FrameCut as the callers and FrameMotion's `listen.py` as the labelled fallback. Before: "Motion Graphics asks Toolbox…", "clearly labelled Studio measurement fallback"; after: the companions by skill name.
- Checked, unchanged: routing of footage and captions to FrameCut, motion and logos to FrameMotion, sound to Toolbox (or FrameMotion's bundled Earshot); FrameCut's `motion-request`/`attach-motion` handoff with ProRes 4444 for straight alpha.
- Checks: canonical validator and `scripts/check_all.sh` pass. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.182.4, 2026-12-07

Trigger: Open Assets 0.10.0 (Button Sounds, 55 recorded MIT clicks and toggles, and `runtime.py slice`, which cuts a sprite file into single press and release samples; owner request 2026-12-07) reached its `main`.

- **Companion versions:** the marketplace pin, the companion registry, the extensions registry and the README name Open Assets 0.10.0 (`92aefa1`); the companion registry lists the new `slice` operation. No routing or skill change.
- Checks: canonical validator and `scripts/check_all.sh` pass. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.182.3, 2026-12-05

Trigger: FrameMotion 0.16.0 (physics for three.js shots: a Rapier impact starter baked per frame and a physics paragraph in the 3D workshop; owner request 2026-12-05) reached its `main`.

- **Companion versions:** the companion registry, the extensions registry and the README name FrameMotion 0.16.0 (`4e2221e`). No routing or skill change.
- Checks: canonical validator and `scripts/check_all.sh` pass. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.182.2, 2026-12-05

Trigger: FrameMotion 0.15.0 (photoreal scenes in Blender, layer by layer, with a layered `bpy` template; owner request 2026-12-05) reached its `main`.

- **Companion versions:** the companion registry, the extensions registry and the README name FrameMotion 0.15.0 (`bfa0851`). No routing or skill change.
- Checks: canonical validator and `scripts/check_all.sh` pass. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.182.1, 2026-12-04

Trigger: FrameMotion 0.14.0 (make-the-film method in the reel workflow and `film_gate.py`; owner request 2026-12-04) reached its `main`.

- **Companion versions:** the companion registry, the extensions registry and the README name FrameMotion 0.14.0 (`ee1477f`). No routing or skill change.
- Checks: canonical validator and `scripts/check_all.sh` pass. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.182.0, 2026-12-03

Trigger: the owner's 2026-12-03 decision to remove the legacy alias ("Tak, usuń ten producer AI"), the last sentence of audit F-006 left open in 1.181.0 and 1.181.6.

- **Removed:** the legacy alias skill `producer-ai-task-builder` (5 package paths: `skills/producer-ai-task-builder/SKILL.md`, `agents/openai.yaml` and the three pointer references `audio-arrangement-vo-and-mix-workbook.md`, `audio-evidence-and-av-handoff.md` and `production-task-packet.md`). Audio work goes to Audio Production, as it already did. Studio now has 32 skills. AGENTS.md rule 5 records the owner exception.
- **Follow-ups:** the owner registry, the validator (owner count, explicit-only list, route contract), Node and Python tests, the presentation coverage and naming tables, the host-eval coverage note and the skill counts in the README files, `CHATGPT_INSTALL.md`, `CLAUDE_INSTALL.md`, `docs/features.md`, `migration-status.md` and the compact routing reference.
- **Audio Production:** its `SKILL.md` now links its own arrangement, VO and mix workbook, which only the alias's pointer reached before.
- Kept as provenance: the workflow-kit stub and source-manifest entries for the upstream name. Toolbox, Open Assets, FrameMotion and FrameCut never referenced the alias.
- Checks: canonical validator and `scripts/check_all.sh` pass. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.181.8, 2026-12-03

Trigger: FrameMotion 0.12.0 (blind critic and verifier in the reel quality loop; owner's OK 2026-12-03) and FrameMotion 0.13.0 (lyric-sync engine) reached their `main`.

- **Companion versions:** the companion registry, the extensions registry and the README name FrameMotion 0.13.0 (`f56d35a`). No routing or skill change.
- Checks: canonical validator and `scripts/check_all.sh` pass. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.181.7, 2026-12-03

Trigger: FrameCut 0.1.20 (dense QA frames, back-timed music; owner's OK 2026-12-03), FrameCut 0.1.19 (loudnorm mode in the receipt) and Toolbox 1.19.0 (master audio gate) reached their `main`.

- **Companion versions:** the companion registry, the extensions registry and the README name FrameCut 0.1.20 (`5340847`) and Toolbox 1.19.0 (`ffeec36`). No routing or skill change.
- Checks: canonical validator and `scripts/check_all.sh` pass. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.181.6, 2026-12-03

Trigger: the owner's 2026-12-03 go-ahead for the rest of audit F-009 (the 2026-11-29 audit) after 1.181.0 handled F-006 and the changelog and ledger archive.

- **Entry headroom:** `workflow-orchestrator/SKILL.md` drops from 31,224 to about 30,550 bytes of its 32,000-byte budget. Three rare-path blocks moved to the references that own them, unchanged in substance: the reel plan (pictures, first second, big moment) to [routing boundaries](plugins/framecore-work-creative-studio/skills/workflow-orchestrator/references/routing-boundaries.md#reel-plan-from-designed-graphics), FrameCut's order and resume rules to [startup menus](plugins/framecore-work-creative-studio/skills/workflow-orchestrator/references/startup-and-creative-menus.md#framecut), and the learning domain map and progress card to [learning mode](plugins/framecore-work-creative-studio/skills/workflow-orchestrator/references/learning-mode.md). A stale sentence about the old Motion Graphics sound engine now names FrameMotion. No skill, route or welcome change.
- **Verification archive:** evidence for 1.169.1 and older moved from `VERIFICATION.md` (290 KB, now about 54 KB) to [docs/archive/verification-to-1.169.md](docs/archive/verification-to-1.169.md), unchanged except for relative links. The `verification/` records stay where they are because release tooling and tests read them.
- Checks: canonical validator and `scripts/check_all.sh` pass. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.181.5, 2026-12-03

Trigger: the last open items of the 2026-12-02 deep review.

- **Companion versions:** the companion registry, the extensions registry and the README name FrameCut 0.1.18 (`c1bfa85`), whose `capabilities.json` now carries the readiness command the shared contract requires. No routing or skill change.
- **Stale counts:** the package README says 33 display names and `CHATGPT_INSTALL.md` says 33 skill roots (both said 37).
- Checks: canonical validator and `scripts/check_all.sh` pass. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.181.4, 2026-12-02

Trigger: FrameMotion 0.11.1 (K-1: the task result follows the checks) and FrameCut 0.1.17 (2 GB input gate removed) reached their `main`.

- **Companion versions:** the companion registry, the extensions registry and the README name FrameMotion 0.11.1 (`dac1d54`) and FrameCut 0.1.17 (`bd2d278`). No routing or skill change.
- Checks: canonical validator and `scripts/check_all.sh` pass. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.181.3, 2026-12-02

Trigger: FrameMotion 0.11.0 (collage engine) reached its `main` while 1.181.2 was in review.

- **Companion versions:** the companion registry, the extensions registry and the README name FrameMotion 0.11.0 (`6134c50`). No routing or skill change.
- Checks: canonical validator and `scripts/check_all.sh` pass. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.181.2, 2026-12-02

Trigger: a deep review of 2026-12-02; each point was checked against the source and only confirmed items changed.

- **Companion versions:** the companion registry, the extensions registry and the README name FrameMotion 0.10.2 (`eec9555`); they still said 0.10.0.
- **Open Assets operations:** the companion registry lists all six operations Open Assets 0.9.1 declares in its `capabilities.json`; `domains` (the provider hosts for a network allowlist) and `reach` (which providers the environment can connect to) were missing. Both are read-only and write no envelope.
- **Package README:** the Workflow Kit paragraph says 33 canonical roots and points to the kit repository at `55c8bf1` for the full originals (it said 37 roots and archived originals, stale since 1.178.0 to 1.181.0).
- Not changed: the review's other counts were already correct (Open Assets 25 providers, Toolbox 13 entries), and its findings about missing tests, README or changelog files and `__pycache__` came from installed plugin copies, not the repositories. No new skill, no routing change.
- Checks: canonical validator and `scripts/check_all.sh` pass. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.181.1, 2026-12-02

Trigger: defect K-1 from a deep review assessed on 2026-12-02 (whoever builds does not grade).

- **Companion intake:** a companion result that says `succeeded` or `partial` while its own `verification_evidence` holds a failed check is refused (`STATUS_CONTRADICTS_EVIDENCE`) and places nothing; an honest `failed` result is still recorded. Before: FrameMotion's envelope with a failed frame QA and `"status": "succeeded"` passed intake as placeable. After: exit 1. FrameMotion 0.10.3 stops writing such an envelope at the source. Companion routing reference updated; new test.
- No new skill; `workflow-orchestrator/SKILL.md` changes only its version marker. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.181.0, 2026-11-29

Owner decision 2026-11-29 (decision card "Tak, oba (osobny PR)") on two findings of the 2026-11-29 audit.

- **Workflow kit cleanup (audit F-006).** Studio deleted 336 unused files (about 7.4 MB) from `integrations/workflow-kit/`: the pinned source archive, the upstream `.github` banner, preview, templates and workflows, the 35 `SKILL.source.md` copies and the rest of the upstream mirror (scripts, tests, docs, agent templates). Nothing in Studio read them. Kept: `source-manifest.json`, which still records every upstream path, size and SHA-256 (removed files now carry `bundled_path: null` and `removed_in: 1.181.0`), the 35 inert `SKILL.md` stubs, the 23 example artifacts that `pipeline-core/assets/artifact-schemas.json` cites, and the upstream `LICENSE` and `NOTICE`. The complete source is the kit repository at commit `55c8bf1`. `validate-workflow-kit.mjs` checks that removed files stay absent and bundled ones still match their hashes. The exact list is in [scope](verification/scope-1.181.0.json).
- **Records archive (audit F-009).** Changelog entries up to 1.169.1 moved to [docs/archive/changelog-to-1.169.md](docs/archive/changelog-to-1.169.md) and ledger entries up to `CC-20261104` to [docs/archive/development-ledger-to-1.169.md](docs/archive/development-ledger-to-1.169.md), unchanged except for relative links. The mandatory reading in AGENTS.md drops from about 1 MB to about 170 KB. The `verification/` folder and `VERIFICATION.md` stay where they are because release tooling and tests read them.
- **Text.** Project recovery, the integration policy, compact routing, the role map, the workflow-kit integration note and the creative-upgrade note now point to the pinned commit instead of the removed archive. AGENTS.md records the owner exception. The release script's ledger line now counts removed paths.

## 1.180.16, 2026-11-29

Trigger: the companions' audit-fix releases of 2026-11-29.

- **Companion versions:** Studio's marketplace pins Open Assets 0.9.1 (`d75fa88`); the companion registry, the extensions registry and the README name Toolbox 1.18.3, FrameCut 0.1.16 and Open Assets 0.9.1 (FrameMotion stays 0.10.0). No routing or skill change.
- Checks: canonical validator and `scripts/check_all.sh` pass. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.180.15, 2026-11-29

Trigger: two independent audits of the five FrameCore Works repositories on 2026-11-29 (a Fable report and a Gemini report from the owner), each finding checked against the source; only confirmed items are fixed. The full list, with the findings not changed and why, is in `docs/handover-2026-11-29.md`.

- **Install guides:** `CLAUDE_INSTALL.md`, `CODEX_INSTALL.md`, `CODEX_UPDATE.md` and `workflow-orchestrator/references/extensions.md` now describe only the single marketplace of 1.180.7. Toolbox, FrameMotion and FrameCut are `toolbox@framecore-works`, `framemotion@framecore-works` and `framecut@framecore-works`; their own marketplaces are only for use without Studio (and Toolbox's for its third-party catalog entries). Old copies (`toolbox@framecore-works-toolbox`, `framemotion@framemotion`, `framecut@framecut`, `voice-narration`, `brand-kit`) appear only in removal steps, so an existing user ends with one copy of each plugin. A test fails on the old install commands.
- **Companion versions:** the companion registry, the extensions registry and the README agree on Toolbox 1.18.2, FrameMotion 0.10.0 and FrameCut 0.1.15 (they said 1.17.0, 0.4.0 and 0.1.4, and the README other versions again); a test keeps them equal.
- **Sound without Toolbox:** the registry lists the Earshot copy bundled in FrameMotion, so a result from it is accepted instead of refused as an unknown provider. References to Studio's own `listen.py`, `sound.py`, `synth.py` and `footage.py`, removed in 1.178.0, now name FrameMotion's tools.
- **Delivery gate hook:** without a Studio marker (`export/.studio-gate/`, or `gate.json` in or next to `export/`) the Stop hook counts only media files, so a code project's `export/data.json` no longer stops a turn; `gate.json` itself is never a deliverable. The README and install guide now say the plugin has this hook and what it writes.
- **Records:** root `NOTICE` matches the package notice; CI installs pikepdf for the PDF preflight tests (test-only, not shipped); the roadmap records the single-marketplace decision; new handover.
- No new skill; `workflow-orchestrator/SKILL.md` unchanged. Checked in Claude Code 2.1.332 (isolated install from this marketplace: "+ 3 dependencies"). Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.180.14, 2026-11-29

Trigger: the owner's request of 2026-11-29 (four repositories to rewrite as FrameMotion engines, orchestrated from Studio as before).

- **Routing only:** the motion row of `pipeline-core/references/companion-routing.md` names FrameMotion 0.10.0's two new looks: a pop-up paper world (`papercraft`) and a drawing the user made in Excalidraw, drawn on by hand (`excalidraw-sketch`, a way of the whiteboard engine). No new skill; Studio still builds no motion.
- Checks: canonical validator and `scripts/check_all.sh` pass. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.180.13, 2026-11-27

Trigger: the owner's handover section 13 of 2026-11-27 (Recast plus voice replacement, costs and the choice of route for a 1:1 reel rebuild).

- **Routing only:** the 1:1 reel-rebuild paragraph in `workflow-orchestrator/references/routing-boundaries.md` adds the route choice made on FrameCut's page (0.1.15: a Recast person swap with a new voice and lip-sync, or new start frames and clips) and one limit: a voice-cloning dub never on someone else's or a celebrity's footage. No new skill.
- Checks: canonical validator and `scripts/check_all.sh` pass. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.180.12, 2026-11-27

Trigger: the owner's client handover of 2026-11-27 (rebuilding a client's reel 1:1 from a reference: "warto wprowadzić taką wiedzę właśnie do repo i do pluginu ... też w zasadach całego pluginu głównego").

- **Routing only:** `workflow-orchestrator/references/routing-boundaries.md` gains one paragraph under "FrameCut ownership": a client's reel rebuilt 1:1 from a reference is an edit owned by FrameCut (0.1.14, new `reference-reel-rebuild.md`), with FrameMotion (0.9.2) adding only coded title and caption layers. Studio keeps the brief, the dialogue copy lock and review, and states the limits on every route: client's rights, no real likeness or copied logos, a soundtrack licence and Content ID warning, paid steps only after a yes with the cost, no patching of a finished clip. No new skill.
- Checks: canonical validator and `scripts/check_all.sh` pass. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.180.11, 2026-11-27

Trigger: the owner's request of 2026-11-27 (link to nihui/rife-ncnn-vulkan: "kandydat do Toolboxa ... z Creative Studio, Framecutem i Framemotion jako interpolator do upłynnienia nagrań"), then the choice of the TNTwise fork on a decision card.

- **Routing only:** `workflow-orchestrator/references/extensions.md` gains one paragraph after "FrameCut for video editing": smoother footage and slow motion use Toolbox's new `rife-interpolate` entry (Toolbox 1.18.0, pinned TNTwise/rife-ncnn-vulkan release 20250112, downloaded once after the user's yes), run by FrameCut (0.1.12, per shot in the fine cut) or FrameMotion (0.9.1, low-frame-rate renders and supplied footage). Studio routes and offers it once; it runs nothing itself. No new skill.
- Checks: canonical validator and `scripts/check_all.sh` pass. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.180.10, 2026-11-19

Trigger: the owner's messages of 2026-11-19 on how reels are made (five stages with the music before the cut, a picture lock and a quality loop), implemented in FrameMotion 0.5.0.

- **Routing only:** `workflow-orchestrator/references/studio-contract.md` now summarizes FrameMotion's reel workflow version 2 (idea and look with firm times, music as an MP3 composed in code and played by CC0 instruments, contact sheet on the beats as the picture lock, 540p preview with full sound, full render only on request; FrameMotion's quality loop before each stage) and says that music for such a reel is made in FrameMotion, not in Audio Production. One clause in `workflow-orchestrator/SKILL.md` names it at the reel route. No new skill; FrameMotion and FrameCut stay unpinned in the marketplace.
- Checks: canonical validator and `scripts/check_all.sh` pass. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.180.9, 2026-11-18

Trigger: the owner's request of 2026-11-18 ("podbij pin") after Open Assets 0.9.0 added three CC0 sound-effect providers (Kenney, SFX Kit, Adbertiser SFX), so whooshes, risers and cinematic hits are no longer a gap.

- **Marketplace and registry:** the Open Assets entry in `.claude-plugin/marketplace.json`, the extension registry and the companion registry now pin Open Assets 0.9.0 at `abee722b583703ec032a5fd39e139299923b493b` (was 0.8.3 at `d9be15d`). Nothing else in Studio changes.
- Checks: canonical validator and `scripts/check_all.sh` pass. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.180.8, 2026-11-18

Trigger: the owner's decision of 2026-11-18 that everything except Toolbox, Open Assets, FrameMotion and FrameCut is built into Creative Studio.

- **Built in:** Voice And Narration moves under Audio Production (`references/voice-narration.md`, launcher and tests in `skills/audio-production-director/narration/`) and Brand Kit under Marketing (`references/brand-kit-from-website.md`, launcher and tests in `skills/marketing/brand-kit/`). No new skills: Copy Voice, Screenplay, Shot Sequence and Creative Video Producer point to the narration route, Marketing to the brand kit.
- **Removed:** the `voice-narration` and `brand-kit` plugin folders, their marketplace entries and their registry entries. A user who installed either separately removes it.
- Checks: canonical validator and `scripts/check_all.sh` pass. Untested in the Claude apps, ChatGPT Work and Codex (`NOT_RUN`).

## 1.180.7, 2026-11-18

Trigger: the owner's test of 2026-11-18 (one marketplace instead of five in the Claude apps).

- **Marketplace:** `.claude-plugin/marketplace.json` now lists Toolbox, FrameMotion and FrameCut as `git-subdir` entries of their own repositories (no pin: they follow each repository's main) next to the pinned Open Assets. Studio's dependencies name them in the same marketplace and the cross-marketplace allowlist is gone. Installing Studio from a local copy brought all three (Claude Code 2.1.327). Toolbox's third-party catalog stays in its own marketplace.
- **Package:** only the registry tests in `extensions_test.py` follow the new layout. [CLAUDE_INSTALL.md](CLAUDE_INSTALL.md) says to add one marketplace and to remove the old separate ones.
- Untested in the Claude apps' auto-sync, ChatGPT Work and Codex (`NOT_RUN`).

## 1.180.6, 2026-11-17

Trigger: the owner's request of 2026-11-17 to move every motion graphics skill, pack and repository from Toolbox into FrameMotion 1:1 ("przeniósł wszystkie skille lub paczki lub repo, które odpowiadają za motion graphics 1 do 1").

- **Pins:** FrameMotion 0.4.0 (`ca5d4cb`: a motion library that bundles gsap-skills, threejs-skills, manim-skill, papercut-explainer, hairline, bang-motion and the varg, claude-video and iart style packs in full at their reviewed commits; bang-motion merged into motion craft without its paid Higgsfield and After Effects bridge) and Toolbox 1.17.0 (`d9bbd46`: those entries removed, reviews kept).
- **Stale examples removed:** Creative Video Producer, Shot Sequence, companion routing, the extensions reference and the environment check no longer name `huashu-art-motion`, `animate`, `motion-designer` or other motion tools as Toolbox entries; art-style animation, explainers and launch films are FrameMotion's.
- Checks: canonical validator and `scripts/check_all.sh` pass. Untested in ChatGPT Work, Codex and the Claude apps for this release.

## 1.180.5, 2026-11-17

Trigger: the owner's cooperation and dependency tests of 2026-11-17 (FrameMotion with Studio and FrameCut; "czy Creative Studio zaproponuje mu doinstalowanie FrameCuta"), with the owner's approval to fix the findings.

- **Pins:** FrameMotion 0.3.1 (`224ff4f`: ProRes 4444 for alpha returns to FrameCut, a conform recipe from engine frames to a FrameCut motion request, FrameCut offered when a footage edit comes without it) and FrameCut 0.1.4 (`805d37d`: Earshot through FrameMotion's bundled copy when Toolbox is absent, ProRes 4444 motion returns).
- **Missing companions are offered:** a plain editing or motion request that loads Creative Video Producer now says that FrameCut or FrameMotion is needed, offers it once and builds nothing in Studio (seen before the fix: "zrobię to bez niej, zwykłymi narzędziami"). Audio Production sends cut effects, loudness and sync review to Earshot through Toolbox or FrameMotion and reports no measurement that did not run.
- **Stale route removed:** companion routing named Studio's own `listen.py`, `sound.py` and `synth.py`, which left with the motion module in 1.178.0; it now names FrameMotion's tools and its bundled Earshot.
- Checks: canonical validator and `scripts/check_all.sh` pass. ChatGPT Work, Codex and the Claude apps: `NOT_RUN` for this release.

## 1.180.4, 2026-11-14

Trigger: owner request and approval of 2026-11-14 ("Rozpisz lepiej każde powitanie. I nie dawaj odnośnika do głównej wtyczki. Toolbox powitanie też popraw", then "Tak"): the companion plugins answered a bare invocation with an improvised short text.

- **Pins:** Open Assets 0.8.3 (`d9be15d`), Toolbox 1.15.1 (`1e82404`), FrameMotion 0.1.4 (`f8c4403`) and FrameCut 0.1.3 (`2fcc3e0`). Each companion answers a bare invocation with a fixed, owner-approved welcome (what it does, its capabilities, numbered examples and a closing question; Toolbox's welcome opens its catalog), stored in English as `startup-welcome.en.md`, embedded byte-identically in its `SKILL.md`, checked by a test and translated by the model into the user's language. No welcome links to Creative Studio.
- Studio's own welcome is unchanged.
- Checks: canonical validator and `scripts/check_all.sh` pass. ChatGPT Work, Codex and the Claude apps: `NOT_RUN` for this release.

## 1.180.3, 2026-11-14

Trigger: the owner's end-to-end test of 2026-11-13: Kevin MacLeod's CC BY 4.0 "Pixelland" from Incompetech was muted on Pinterest, while Open Assets warned about Content ID only on Incompetech and Internet Archive music.

- **Pins:** Open Assets 0.8.1 (`8f43b7c`): every music record carries one warning that platforms can mute the film or file a claim even under a free licence, so the user hears it before the track goes into a published film.
- **AGENTS.md:** one installation route per plugin and host; in Codex an agent does not install again a plugin that already comes from ChatGPT Work (the [Codex guide](CODEX_INSTALL.md) step 1).
- The four fixes from the same test are confirmed in the pinned companions: caption size floor and Whisper base for non-English speech in FrameCut 0.1.2, the text-cut check on the contact sheet and sound measured on the encoded preview MP4 in FrameMotion 0.1.3.
- Checks: canonical validator and `scripts/check_all.sh` pass. ChatGPT Work, Codex and the Claude apps: `NOT_RUN` for this release.

## 1.180.2, 2026-11-13

Trigger: the owner's end-to-end test of 2026-11-13 on Claude, ChatGPT Work and Codex.

- **Pins:** FrameMotion 0.1.3 (`b951291`: text-cut check on the contact sheet, preview sound measured on the encoded MP4) and FrameCut 0.1.2 (`7523afb`: caption size floor for phone-read films, Whisper base offered for non-English speech).
- **Codex install:** plugins saved in ChatGPT Work reach Codex from the account; the guide says to keep one copy per plugin and how to remove a marketplace copy that duplicates it (Studio 1.174.1 next to 1.180.0, Toolbox and Open Assets twice, seen 2026-11-13).
- Checks: canonical validator and `scripts/check_all.sh` pass. ChatGPT Work, Codex and the Claude apps: `NOT_RUN` for this release.

## 1.180.1, 2026-11-13

Trigger: the owner's check of the installed 1.180.0 on 2026-11-13 found pipeline-core still routing coded motion and explainers to the deleted `hyperframes-workflow` skill (review item 2 was only partly fixed).

- **pipeline-core** routes coded motion and explainers to the FrameMotion plugin; its link to `references/hyperframes-workflow.md` says that the reference explains the hand-over to FrameMotion.
- **NOTICE** no longer lists the motion components that left the package in 1.178.0 (Animate, motion-designer, Motion Designer Studio, technique atlas, motionmaxxing, reference breakdown, iso-glow, Hairline, Anatomy); it points to FrameMotion's NOTICE. The Earshot and Open Design integration notes and an environment-check comment name the current paths.
- A new test keeps every skill file free of the deleted skill names (`hyperframes-workflow`, `remotion-video-production`, `opencut-video-studio`, `caption-studio`).
- Checks: canonical validator and `scripts/check_all.sh` pass. ChatGPT Work, Codex and the Claude apps: `NOT_RUN`.

## 1.180.0, 2026-11-13

Trigger: the owner's dependency review of 2026-11-13 and the repair release approved the same day ("Tak", "I wprowadź naprawy pozostałe na błędy które znalazłeś"), with the owner's rules for terminal installs, ChatGPT Work onboarding, cleanup of old modules, the reel workflow and sound for reels.

- **FrameMotion and FrameCut come from their own marketplaces.** Studio's marketplace no longer lists them; Studio's entry depends on `framemotion@framemotion` and `framecut@framecut` (allowed by `allowCrossMarketplaceDependenciesOn`, like Toolbox). Before, a user who had installed one of them alone and then installed Studio had two enabled copies (reproduced with Claude Code 2.1.322 in an isolated configuration). Installing from the terminal brings the whole package: [Claude Code](CLAUDE_INSTALL.md#4-install) and [Codex](CODEX_INSTALL.md) add the Toolbox, FrameMotion, FrameCut and Studio marketplaces first; ChatGPT Work installs Studio first and asks about the sub-plugins in onboarding.
- **Moving from 1.178.0 or 1.179.0:** an update does not add a dependency that is new in the updated version, and the old `framemotion@framecore-works` / `framecut@framecore-works` copies show `failed to load`; the [inventory](CLAUDE_INSTALL.md#3-take-inventory-before-installing) and [update](CLAUDE_INSTALL.md#6-update-and-remove) steps replace them (checked from 1.177.0 to 1.179.0 to 1.180.0 in an isolated configuration).
- **Cleanup after an update** ([extensions](plugins/framecore-work-creative-studio/skills/workflow-orchestrator/references/extensions.md#cleanup-after-an-update)): `assets/migration/cleanup_old_modules.py` lists the files of the deleted motion, editing, captions, old Earshot and Open Assets modules still in the plugin folder whose bytes equal a version Studio shipped (549 paths, 1487 shipped versions, built by `scripts/build_removed_files.py`), and removes them only with `--apply` after the user's yes, printing the list. Changed files, anything Studio never shipped (such as `motion-runtime`, `engine-runtime`, `media-runtime` or an installed engine) and anything outside the plugin folder are kept. FrameMotion's workspace `~/.framecore-studio/workspace` is never treated as a leftover.
- **Routing:** pipeline-core, creative-video-producer and the workflow kit route motion and React/TypeScript video to the FrameMotion plugin instead of the deleted `hyperframes-workflow` and `remotion-video-production` skills; storyboard-sequence-architect reads the gallery shortlist from the installed FrameMotion instead of a deleted file.
- **Reel workflow** (owner decision 2026-11-13): the control-frames option in the [studio contract](plugins/framecore-work-creative-studio/skills/workflow-orchestrator/references/studio-contract.md#control-frames-or-full-render) is plan, contact sheet in the chat, a 540p preview MP4 (a correction re-renders only the changed part), then the full render.
- **Sound for reels** (owner decision 2026-11-13): music and effects from code, a warning before someone else's track because platforms mute or claim even CC BY music, about -14 LUFS with the peak below -1 dB limited in numpy ([audio production](plugins/framecore-work-creative-studio/skills/audio-production-director/SKILL.md)).
- **Pins:** FrameMotion 0.1.2 (`346f867`), FrameCut 0.1.1 (`865ea35`), Toolbox 1.15.0 (`97570b7`), Open Assets 0.8.0 (`464546d`).
- **Smaller fixes:** the environment check no longer reports a working Animate engine as broken; Verify lists the six welcome options and the companions; first companion setup names FrameMotion and FrameCut in its summary and has Polish copy for their question; README descriptions present FrameMotion and FrameCut as standalone plugins; a note on the Claude Code clone timeout.
- Checks: canonical validator and `scripts/check_all.sh` pass. ChatGPT Work, Codex and the Claude apps: `NOT_RUN`.

## 1.179.0, 2026-11-12

Trigger: a bounded task opened by the owner on 2026-11-12 ("Startujemy" for the FrameCut plan): Studio's editing owner and the whole captions skill move to the standalone FrameCut plugin ([FrameCoreWorks/framecut](https://github.com/FrameCoreWorks/framecut), 0.1.0 at `30976fc`), and Studio keeps only links and orchestration. The old paths are deleted physically under the owner's exception recorded in AGENTS.md (rule 5), listed below. This authorizes nothing else.

- **Editing and captions route to FrameCut.** Welcome option 3, a supplied recording to cut, and captions or subtitles to time, check or burn in now name the FrameCut plugin (`framecut`, in Claude Code `framecut:framecut`). When it is not installed, Studio says so in one line and offers it once ([FrameCut](plugins/framecore-work-creative-studio/skills/workflow-orchestrator/references/extensions.md#framecut-for-video-editing)); it never edits footage or times captions itself. The [companion routing](plugins/framecore-work-creative-studio/skills/pipeline-core/references/companion-routing.md#choosing-a-companion) has a FrameCut row (capability `framecut`, operations `brief`, `analyze`, `transcribe`, `edit`, `captions`, `storyboard`, `render`, `review`, `export`), and the companion registry, extension registry and this repository's marketplace (`framecut@framecore-works`) pin FrameCut 0.1.0 at `30976fc`; a test keeps the three pins equal.
- **FrameCut at first setup on a fresh install:** in Claude Code Studio's marketplace entry names `framecut` as a dependency next to Toolbox and FrameMotion, so `claude plugin install framecore-work-creative-studio@framecore-works` also installs `framecut@framecore-works` (checked in an isolated configuration with Claude Code 2.1.322: "+ 3 dependencies: framecut, framemotion, toolbox"). [First companion setup](plugins/framecore-work-creative-studio/skills/workflow-orchestrator/references/extensions.md#first-companion-setup) asks one question for FrameMotion and FrameCut together (add both, only one, or not now); the Claude, ChatGPT Work and Codex installation guides each have a FrameCut section.
- **Removed from the shared package (physically, 54 files):** `skills/opencut-video-studio/` (35 files) and `skills/caption-studio/` (9 files); the eight editing and caption test files (`captions_test.py`, `edit_export_test.py`, `framecut_test.py`, `framecut_audit_test.py`, `framecut_development_test.py`, `framecut_editor_test.py`, `framecut_pixel_test.py`, `framecut_script_test.py`) and their two fixtures (`tests/fixtures/voice-over.srt`, `tests/fixtures/motion-score.json`). The exact list is in `verification/scope-1.179.0.json`.
- **Registries and checks follow the move:** 33 skills (was 35); the capability card drops `edit_export`, `captions`, `caption_burn_in` and `framecut`, the environment check drops matplotlib (only the caption renderer used it) and keeps imageio-ffmpeg as the bundled FFmpeg fallback; learning domains, presentation coverage, the role map and the workflow-kit mapping (both source skills map to the `framecut` companion) follow; five host-evaluation cases that needed the removed skills are retired (C08, G01, RV01, M24, RT12), F01 now expects FrameCut. The static compositor's Polish non-breaking-space rules are checked against recorded renderer results instead of the removed copy.
- **Brand Kit 1.0.4** names the FrameCut plugin for subtitles.
- File comparison with FrameCut 0.1.0 (`tools/compare_studio.py` against this release's baseline `bc3724ea`): 54 source files, 34 identical, 19 adapted, 1 replaced, 0 missing.
- Checks: canonical validator and `scripts/check_all.sh` pass. ChatGPT Work, Codex and the Claude apps: `NOT_RUN`.

## 1.178.1, 2026-11-12

Trigger: owner requests of 2026-11-12 (evening): FrameMotion is described as a complete standalone plugin, Creative Studio keeps the links to it and orchestrates it, and FrameMotion offers the Toolbox plugins that extend it at its own first setup.

- **FrameMotion 0.1.1 pinned** (`e51fc8a`) in the extension registry, the marketplace and the companion registry; its marketplace and registry descriptions present it as a standalone plugin and Studio's motion companion.
- **Orchestration completed:** the [companion routing](plugins/framecore-work-creative-studio/skills/pipeline-core/references/companion-routing.md#choosing-a-companion) has a FrameMotion row (capability `framemotion`, operations `brief`, `storyboard`, `build`, `render`, `review`, `sound`; Studio keeps the brief, idea, copy locks, board approval and delivery; without it Studio offers it once and builds no motion), its skill name is listed by host, and the companion registry carries its reviewed version and commit. A test keeps the registry, marketplace and companion pins equal.
- Checks: canonical validator and `scripts/check_all.sh` pass. FrameMotion's own first setup and the Studio setup conversation: NOT_RUN on every host.

## 1.178.0, 2026-11-12

Trigger: a bounded task opened by the owner on 2026-11-12 ("startujemy z framemotion"): the whole Motion Graphics module moves to the standalone FrameMotion plugin ([FrameCoreWorks/framemotion](https://github.com/FrameCoreWorks/framemotion), 0.1.0 at `45091f4`), and Studio keeps only a pointer. Owner decision 2026-11-12 (decision card, option A): the old motion paths are deleted physically, listed below. This authorizes nothing else.

- **Motion graphics route to FrameMotion.** Welcome option 2, area `8` and every motion row of the FrameCore Studio Guide now name the FrameMotion plugin (`framemotion`, in Claude Code `framemotion:framemotion`). When it is not installed, Studio says so in one line and offers it once ([FrameMotion](plugins/framecore-work-creative-studio/skills/workflow-orchestrator/references/extensions.md#framemotion-for-motion-graphics)); it never builds motion itself. FrameMotion is in the extension registry and in this repository's marketplace (`framemotion@framecore-works`, pinned to `45091f4`); the installation guides have a FrameMotion section.
- **FrameMotion at first setup on a fresh install** (owner request 2026-11-12): in Claude Code Studio's marketplace entry names `framemotion` as a dependency next to Toolbox, so `claude plugin install framecore-work-creative-studio@framecore-works` also installs `framemotion@framecore-works` at its pinned commit (checked in an isolated configuration with Claude Code 2.1.322: "+ 2 dependencies: framemotion, toolbox"). [First companion setup](plugins/framecore-work-creative-studio/skills/workflow-orchestrator/references/extensions.md#first-companion-setup) gets a FrameMotion step after Open Assets on every host (confirmed in one line when readable, otherwise one yes/no offer with this host's route), the companion check after an update covers it, and the three installation guides and the Claude apps quick start list it.
- **Removed from the shared package (physically, 485 files):** `skills/hyperframes-workflow/` (415 files) and `skills/remotion-video-production/` (30 files); `integrations/animate/`, `integrations/anatomy/`, `integrations/kaventro-motion-designer/`, `integrations/motion-designer-studio/` and `integrations/hairline/`; the 22 motion test files (`anatomy-engine.test.mjs`, `animate_engine_test.py`, `animate_voice_test.py`, `flash_check_test.py`, `hairline_kit_test.py`, `inspect_encode_test.py`, `iso_glow_test.py`, `kinetic_film_test.py`, `lyric_timing_test.py`, `motion-quality.test.mjs`, `motion-toolkit.test.mjs`, `motion_acceptance_test.py`, `motion_activity_test.py`, `motion_assets_test.py`, `motion_fonts_test.py`, `motion_kinds_test.py`, `motion_sound_marked_test.py`, `motion_variants_test.py`, `reel_starters_test.py`, `reference_breakdown_test.py`, `sound_listen_test.py`, `technique_atlas_test.py`); `scripts/validate-motion-toolkit.mjs`, `scripts/validate-motion-quality.mjs` and `evals/motion-sound-cases.json`. All of them continue in FrameMotion.
- **Removed from the repository (outside the package):** `scripts/motion_benchmark.py`, `tests/test_motion_benchmark.py`, `scripts/build_opus_gallery_shard.py`, `scripts/build_technique_atlas.py`, `.github/workflows/pages.yml` (the published motion player on `gh-pages` stays as it is) and the motion player release download; the README's motion reels and renderer examples moved to [FrameMotion's README](https://github.com/FrameCoreWorks/framemotion#watch-it) (owner request 2026-11-12), the trailer stays here.
- **Studio's other tools keep working without FrameMotion:** caption burn-in uses a byte-identical copy of the motion renderer next to `captions.py`, and the delivery gate uses copies of `motion_activity.py` and `flash_check.py` ([renderer copy](plugins/framecore-work-creative-studio/skills/caption-studio/assets/captions/README.md#renderer-copy)). FrameCut's motion requests name `framemotion` as the owner.
- **Registries and checks follow the move:** 35 skills (was 37); the capability card, environment check (13 tools), learning domains, presentation coverage, role map, workflow-kit mapping (the two source skills map to the `framemotion` companion) and host-evaluation sets drop the motion entries (19 host cases moved out: AD07 to AD09, AD13, AD14, C04, G06 to G08, G15, RV02, H01 of the handover set, OG01, RT06, RT20, M01, M03, M04, X03).
- Checks: canonical validator and `scripts/check_all.sh` pass. ChatGPT Work, Codex and the Claude apps: `NOT_RUN`.

## 1.177.0, 2026-11-12

Trigger: a bounded task opened by the owner on 2026-11-12, after an evaluation found `workflow-orchestrator/SKILL.md` six bytes under its 32,000-byte budget and the owner asked for FrameCut and FrameMotion as main welcome options.

- **The welcome has six options** ([Polish](plugins/framecore-work-creative-studio/skills/workflow-orchestrator/assets/startup-welcome.pl.md), [English](plugins/framecore-work-creative-studio/skills/workflow-orchestrator/assets/startup-welcome.en.md)): 1 creative mode, 2 **FrameMotion** (motion graphics from code), 3 **FrameCut** (editing your footage), 4 learning mode, 5 skill finder, 6 recommended repositories. Before: five options with FrameCut last and no direct motion entry. FrameMotion is the name of the existing Motion Graphics owner, the same as work area 8; it opens without the area and pace questions ([FrameMotion](plugins/framecore-work-creative-studio/skills/workflow-orchestrator/references/startup-and-creative-menus.md#framemotion)). Both stay inside Studio; separate plugins remain planned only.
- **Numbers from an older welcome keep their meaning**: an answer to a welcome displayed before 1.177.0 is read against that welcome ([state and numbers](plugins/framecore-work-creative-studio/skills/workflow-orchestrator/references/startup-and-creative-menus.md#state-and-numbers)).
- **The startup file has headroom again**: `workflow-orchestrator/SKILL.md` went from 31,994 to 30,655 bytes. Menu details moved to the startup reference, the Polish-cues column of the owner table was removed (needs are matched in any language) and the language policy was shortened. The capability bullets and the rest of both welcomes are unchanged.
- Checks: canonical validator and `scripts/check_all.sh` pass. Five headless Claude Code cases on this build are recorded in the ledger. ChatGPT Work and Codex: `NOT_RUN`.

## 1.176.1, 2026-11-12

Trigger: a defect seen in the first render of the 1.176.0 reel starters (2026-11-12).

- **Frame Break keeps moving through its holds.** The first render failed [motion activity](plugins/framecore-work-creative-studio/skills/hyperframes-workflow/assets/motion-quality/README.md#motion-activity) (62 % still, longest still 2.33 s). The camera now pushes in steadily, the character breathes and sways after the break and the end line scales slowly: 18 % still, longest 1.33 s, PASS.
- **Render evidence for the three new starters** ([reel starters](plugins/framecore-work-creative-studio/skills/hyperframes-workflow/assets/reel-starters/README.md#evidence)): four films at 1080 x 1920 and 30 fps measured with ffprobe (255 frames / 8.5 s for Frame Break and both Device showcase modes, 270 frames / 9.0 s for Headlines), contact sheets every 0.5 s looked at, motion activity PASS for all four. A client's material and sound: NOT_RUN.
- Checks: canonical validator and `scripts/check_all.sh` pass. No host or API evaluation was run for this release (`NOT_RUN`).

## 1.176.0, 2026-11-11

Research intake 2026-11-11 (Phases B and E of the implementation handover), a bounded task opened by the owner.

- **Three new HyperFrames reel starters** ([reel starters](plugins/framecore-work-creative-studio/skills/hyperframes-workflow/assets/reel-starters/README.md)): `frame-break` (a character steps out of its poster while the poster face cracks into tiles around the breach), `headline-wall` (a perspective wall of headline cards, neighbouring columns running in opposite directions, the wall stopping for each flat reading hold) and `device-showcase` (one phone drawn in code with a running feed, in `orbit` and `screens` modes). Every frame comes from one clock, so any seek gives the same picture; copy, colours, font, boxes, times and seed are editable. Original code; the Ultra Skills preview and an owner-supplied list of eleven effect briefs are credited by link only.
- The brief index can name fitting reel starters per brief type (`reel_starters`, validated).
- Companion pins: FrameCore Works Toolbox 1.13.0 (TasteSkill 2.5.1) and Open Assets 0.6.0 (NASA audio).

## 1.175.0, 2026-11-11

Research intake 2026-11-11 (Phase A of the implementation handover), a bounded task opened by the owner.

- **Missing glyphs stop the Python motion renderer.** When the chosen font cannot draw a character of the copy, `motion-render/render.py` now stops before rendering with exit code 4 and `"status": "missing_glyph"`, naming the characters and the font, instead of drawing empty boxes. Copy is drawn in its composed Unicode form, so decomposed Polish letters render with fonts that carry the precomposed ones ([motion-render](plugins/framecore-work-creative-studio/skills/hyperframes-workflow/assets/motion-render/README.md)).
- **New regression tests:** a FrameCut sequence with a speed change or transition exports no EDL/OTIO subset; seek order 0, 100, 20, 100 leaves frame 100 unchanged; 240 frames at 30000/1001 last 8.008 s.
- **Craft decisions in existing references:** whole-scene compositing per motion-blur sub-frame, looping noise, live clocks and alpha association ([After Effects craft](plugins/framecore-work-creative-studio/skills/hyperframes-workflow/references/after-effects-craft.md)); a Generative Icons note on the Lottie card; a product-light symptom table; a prop hand-off continuity check; mono-fold and pronunciation-input rows in the audio repair tree; the review-round bound never waives a technical acceptance failure ([loop protocol](plugins/framecore-work-creative-studio/skills/pipeline-core/references/loop-protocol.md)).

## 1.174.1, 2026-11-08

Trigger: owner-opened task 2026-11-07 (professional After Effects and editing craft); the owner's Deep Research reports from Gemini (editing, and two After Effects reports) and ChatGPT, reviewed against primary sources. Only verified facts were added; wrong or unverifiable claims were left out.

- [After Effects craft](plugins/framecore-work-creative-studio/skills/hyperframes-workflow/references/after-effects-craft.md): anticipation (4 to 6 frames, 5 to 10% of the distance), overshoot (10 to 15%, settling in 10 to 15 frames, less on brand marks), follow-through (3 to 5 frames), squash and stretch keeping `scaleX * scaleY` near 1, render order with Continuously Rasterize and Collapse Transformations (masks, transforms, effects; Gradient Ramp points stop following), a centred motion blur (180° with -90° phase), glow stack radii (about 10, 40 to 50 and 150 to 200 px), a new gooey-merge row (blur, then alpha Levels; SVG `feColorMatrix` `0 0 0 18 -7`), and a visual hit one or two frames before the audio peak (ITU-R BT.1359 tolerance).
- [Editor craft](plugins/framecore-work-creative-studio/skills/opencut-video-studio/references/editor-craft.md): four-point edit and fit to fill, 29.97 drop-frame timecode, lowering loud breaths 6 to 12 dB instead of cutting, room tone only in gaps, cutting the 15 s ad first, cut density by music energy, a creative LUT after correction at 50 to 70%, and caption speed corrected to the Netflix guides (20 cps English, 17 cps Polish).
- Checks: canonical validator and `scripts/check_all.sh` pass. No host or API evaluation was run for this release (`NOT_RUN`).

## 1.174.0, 2026-11-07

Trigger: owner request 2026-11-07 ("dokładnie sprawdził i rozbudował lub ulepszył moduły Motion graphics ... i moduł FrameCut", then "wtyczka powinna rozumować jak twórca, profesjonalny twórca After Effects ... jak doświadczony montażysta ... Da Vinci"), a bounded task opened by the owner. Built on two research compendia (After Effects craft, 93 sources; professional editing in DaVinci Resolve and Premiere, 68 sources), written in Studio's own words.

- Motion Graphics reads the new [After Effects craft](plugins/framecore-work-creative-studio/skills/hyperframes-workflow/references/after-effects-craft.md) at the motion-design step: the professional's mindset and stages (brief, styleframes, animatic, blocking, curves, polish), After Effects terms mapped to their code form (anchor point to `transform-origin`, track mattes to masks, Trim Paths to `stroke-dashoffset`, precomps and nulls to nested timelines and wrappers), Graph Editor curves converted to `cubic-bezier` and GSAP eases, overshoot, overlap and stagger, effect stacking and render order, recipes by job, camera and depth, a pre-delivery check and beginner-versus-pro habits.
- Motion Graphics knows the 16 Toolbox motion entries: [Toolbox motion entries](plugins/framecore-work-creative-studio/skills/hyperframes-workflow/references/motion-toolkit-routing.md#toolbox-motion-entries) says, per request, Studio's own route and when an entry (for example `gsap-skills`, `threejs-skills`, `gl-transitions`, `bang-motion`, `motion-launch-videos`, `stickman-kino`, `cutaway`) is worth using or offering. Before, eight of them were named nowhere in Studio.
- FrameCut reads the new [editor craft](plugins/framecore-work-creative-studio/skills/opencut-video-studio/references/editor-craft.md): Murch's priorities, a reason for every cut, working stages from selects to picture lock, editor terms mapped to FrameCut operations, dialogue and talking-head cutting, pacing and short-form retention, cutting to music, transitions with meanings and lengths, sound levels and loudness targets, colour for editors, delivery and QC, and what FrameCut cannot do here.
- FrameCut engine: `transition_style` (`dissolve`, `dip_black`, `dip_white`, four wipes, four slides) rendered with `xfade` and drawn in stills; a 6 ms audio fade at every hard cut whose sound does not continue (before, a hard cut could click); `plan-cuts` turns detected silences into reviewed split/remove operations with speech pads (before, "przytnij ciszę" had no operation behind it); `beats` gives tempo, beat times and frames with a confidence and a low-confidence warning.
- Checks: canonical validator and `scripts/check_all.sh` pass, including the new `framecut_editor_test.py` (8 tests, failing before the engine change). No host or API evaluation was run for this release (`NOT_RUN`).

## 1.173.4, 2026-11-07

Trigger: the full API pass on 1.173.3 (2026-11-07, run 42371075106: 133 PASS, 25 FAIL), where 8 prompts without the Studio name loaded no skill; owner request "Naprawiaj".

- The descriptions of `copy-voice`, `humanizer`, `storyboard-sequence-architect`, `screenplay-story-architect`, `image-prompt-architect` and `hyperframes-workflow` open with when to use them, also for a short task (total skill descriptions 7,765 of 7,800 characters).
- Checks: canonical validator and `scripts/check_all.sh` pass. Local headless reruns: RT01, RT08, RT20, RT23, M15, M22 and M25 now PASS (M17 still fails); the routing suite 24 of 25 (RT14 picked a skill synced only in the local container) and the release gate 5 of 5 PASS.

## 1.173.3, 2026-11-07

Trigger: the API rerun of the 51 failures on 1.173.1 (2026-11-07, run 42365023120: 21 PASS, 30 FAIL), owner decision "Druga runda poprawek i pełny test".

- `workflow-orchestrator` routes first: it loads the owner with the Skill tool before any answer, question or file search, also when files are missing, and the owner opens its reference before asking only for what its method needs.
- `hyperframes-workflow` puts "open the linked kit or reference first" at the top of the skill, naming lyric timing, Iso Glow, dense reels, sound listening, reference breakdown and art-style explainers.
- `research-evidence` names FrameCore Open Assets in the first lines of a reply about photos, footage, music or sound to find, also when the network is blocked.
- Checks: canonical validator and `scripts/check_all.sh` pass. Local headless reruns: AD06, AD07, AD08, AD13, M08 and OV03 now PASS; AD04, AD14, CV03 and OV01 still fail; release gate PASS (W02 passed on rerun). Full API pass follows.

## 1.173.2, 2026-11-07

Trigger: consistency after Toolbox 1.12.0 (new entry `cutaway`), owner request 2026-11-07.

- The extension registry and the companion registry pin Toolbox 1.12.0 at `adc8094` (were 1.11.0 at `8ab0736`); README companion versions and the companion intake test follow.
- Checks: canonical validator and `scripts/check_all.sh` pass; host behaviour NOT_RUN.

## 1.173.1, 2026-11-07

Trigger: defects found by the first full API host-evaluation pass (2026-11-07, run 42353510635: 108 PASS, 51 FAIL of 159), owner decision "Naprawić i powtórzyć test".

- `workflow-orchestrator` description now covers every message addressed to Studio, not only a bare invocation, and the entry tells the model to load the owning skill with the Skill tool before answering, short tasks too (27 cases had loaded no skill). Poster cues add "powiększ do druku".
- `video-prompt-architect`, `image-prompt-architect`, `humanizer` and `hyperframes-workflow` tell the model to open their linked reference or kit README with the file tool before writing (11 cases skipped it).
- `research-evidence`, `static-graphic-design-creator` and `audio-production-director` name FrameCore Open Assets as the free licensed source and say whether it is installed (4 regressions against 1.145.0).
- `output-critic-iteration` measures a colour contrast question through the craft-lint README and `contrast_check.py`, also without an image.
- Checks: canonical validator and `scripts/check_all.sh` pass. Local headless reruns: release gate 5/5 PASS, 14 of 18 targeted failures PASS (AD04, AD07, AD14 and M25 still fail). API rerun of the failed cases NOT_RUN at release time.

## 1.173.0, 2026-11-07

Trigger: owner request 2026-11-07 ("wprowadzaj to repo do toolboxa", then "połączyć te stickmankino z tym poprzednią wiedzą z tamtego repo i razem wprowadzić"), an explicit exception to the stabilisation stage.

- New reference [stickman explainer craft](plugins/framecore-work-creative-studio/skills/hyperframes-workflow/references/stickman-explainer-craft.md) in `hyperframes-workflow`, in Studio's own words from reviews of dsauce/stickman-kino (`d3d6653`, MIT) and kaomei/stickman-video-director (`eb4bb37`, MIT): route to the Toolbox entry `stickman-kino` when installed, six general stickman looks (no imitation of a specific creator), a frozen character description repeated in every generator clip, voice-led rhythm (20 to 25 words per 10 s, a change every 2 to 3 s, at most about 2.5 s without motion), scene beds and planned silences with a reason and a return, one-line captions and the frame check.
- `hyperframes-workflow/SKILL.md` routes stickman and faceless explainers to that reference.
- The extension and companion registries pin Toolbox 1.11.0 (`8ab0736`, new `stickman-kino`); README companion versions and the companion intake test follow.
- Checks: canonical validator and `scripts/check_all.sh` pass; renders and host behaviour NOT_RUN.

## 1.172.0, 2026-11-06

Trigger: owner request 2026-11-06 to add the Pinterest connector (terryso/mcp-pinterest) as a reference source, an explicit exception to the stabilisation stage, delivered as a pull request at the owner's request.

- `reference-pack-curator` gains "Optional Pinterest References": with the Toolbox connector `pinterest-references` present, Pinterest pins become mood, style or example inspiration only, saved with pin link and author in a `.reference.json`; never canonical source, an asset or generator material. Without the connector the skill says so and continues.
- `research-evidence` points its inspiration lane to that section.
- The extension and companion registries pin Toolbox 1.10.0 (`0e5786c`, new `pinterest-references`) and Open Assets 0.5.0 (`aa4275c`, Pinterest as a reference-only source); README companion versions and the companion intake test follow.
- Checks: canonical validator and `scripts/check_all.sh` pass; host behaviour NOT_RUN.

## 1.171.3, 2026-11-06

Trigger: consistency after Toolbox 1.9.0 (new entries `gsap-skills`, `motion-launch-videos`, `manim-skill`, `papercut-explainer`), owner request 2026-11-06.

- The extension registry and the companion registry pin Toolbox 1.9.0 at `8c39edc` (were 1.8.0 at `cc1b3de`); README companion versions and the companion intake test follow.
- Checks: canonical validator and `scripts/check_all.sh` pass; host behaviour NOT_RUN.

## 1.171.2, 2026-11-06

Trigger: consistency after Toolbox 1.8.0 (new entries `gl-transitions`, `threejs-skills`, `bang-motion`) and Open Assets 0.4.3 (Incompetech music), both owner requests 2026-11-06.

- The extension registry and the companion registry pin Toolbox 1.8.0 at `cc1b3de` (were 1.7.0 at `bfce3e7`) and Open Assets 0.4.3 at `b92cae1` (were 0.4.2 at `f71bd42`); README companion versions and the companion intake test follow.
- Records: commit `818e463` (docs only, no ledger entry) carries Change-ID `CC-20261105-01`, already used by the 1.170.0 release; it is recorded as `CC-20261105-07` in the ledger entry of this release.
- Checks: canonical validator and `scripts/check_all.sh` pass; host behaviour NOT_RUN.

## 1.171.1, 2026-11-05

Trigger: consistency after Toolbox 1.7.0 added `pixelfx`, which Studio 1.171.0 routes to.

- The extension registry and the companion registry pin Toolbox 1.7.0 at `bfce3e7` (were 1.6.3 at `e9fe001`); README companion versions and the companion intake test follow.
- Checks: canonical validator and `scripts/check_all.sh` pass; host behaviour NOT_RUN.

## 1.171.0, 2026-11-05

Trigger: owner request 2026-11-05 (patch-gg/pixelfx: "wyciągnąć wiedzę jak to tworzyć"), an explicit exception to the stabilisation stage; bounded task under current rule 1.

- New reference `skills/hyperframes-workflow/references/pixel-vfx-craft.md`: pixel art effects (fire, hits, magic, pickups, transitions) and sprite sheets in Studio's own words from a review of [pixelfx](https://github.com/patch-gg/pixelfx) at `a841596` (MIT, Patch; method by Hugo Duprez, MIT): colour plus light layers, a ten-point quality bar, acting (wind-up, hit-stop, reacting target, recovery, poses on 12 fps steps), seeded frames and seamless loops, the render-look-fix loop with a symptom-to-fix table, placing effects in a film, and rights. No code or skill text copied.
- Routing: Motion Graphics gets a pixel VFX bullet that uses the `pixelfx` Toolbox entry when its skill is listed and offers it once otherwise; the orchestrator's animation row gains the cue "pixel art"; the Animate engine's pixel additions and the Toolbox catalog list point to the new reference and entry.
- Toolbox 1.7.0 lists `pixelfx` through a pinned wrapper.
- Checks: canonical validator and `scripts/check_all.sh` pass; host behaviour (Claude, Codex, ChatGPT Work) NOT_RUN.

## 1.170.1, 2026-11-05

Stabilization fixes from the [review of 2026-11-05](https://github.com/FrameCoreWorks/framecore-works-creative-studio/blob/d7278ed8ecc47fdf58002340abb38796f921c6a3/docs/handover-claude-code-2026-10-27.md#stabilization-review-2026-11-05). No new features.

- **FrameCut render lock.** A SIGTERM or Ctrl-C that arrived after the render lock was created but before the render's cleanup was armed left `render.lock` behind, which made the check workflow on `main` fail intermittently. `take_lock` now removes the lock it created when interrupted, and `render` arms its cleanup right after taking the lock. A new test reproduces the case (it failed before the fix and passes after).
- **Dead links.** Five links in the release history, the skill-naming guide and this changelog pointed to handovers removed on 2026-10-27; they now point to commit `8a8c78c`, where those files are kept.

Older releases (1.169.1 and earlier) are in [docs/archive/changelog-to-1.169.md](docs/archive/changelog-to-1.169.md).
