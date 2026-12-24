# FrameCore Works Creative Studio

[![FrameCore Works Creative Studio: Motion Graphics, FrameCut Editing, Storyboards, UGC Ads, Ad Graphics, Copywriting, Music & Sound, Brand Identity, Learning Mode, Open Assets](assets/banner/creative-studio-banner.gif)](assets/banner/creative-studio-banner.mp4)

Creative Studio is a plugin for Claude, Codex and ChatGPT that works with you on creative projects: ideas, ads, videos, motion graphics, graphics, writing, music and sound. You choose and direct; Studio plans the work with you, and where your assistant can run code it also makes the finished file.

**Install:** paste this repository's link into your assistant and ask it to install Studio; see [Install](#install) for each host's guide.

## Watch it

[![FrameCore Works Creative Studio trailer: kinetic type, FrameCut and the studio in 40 seconds](assets/demo/trailer.gif)](assets/demo/trailer.mp4)

The trailer (40 s). Click the preview for the full film.

The motion reels (a client chat that becomes a reel, a brief that becomes a film, a paper box, a chart that becomes a name title) are in the README of [FrameMotion](https://github.com/FrameCoreWorks/framemotion#watch-it).

## Listen

[![Listen to 10 example sounds made with Studio](https://img.shields.io/badge/%E2%96%B6%20Listen-10%20example%20sounds-e8321f?style=for-the-badge)](https://framecoreworks.github.io/framecore-works-creative-studio/sounds/)

Click to hear [ten example sounds](https://framecoreworks.github.io/framecore-works-creative-studio/sounds/), eight effects and two music beds made in code and checked with Earshot, free to use under CC0 ([details](assets/sounds/README.md)).

## What Studio can do

- **Ideas:** when you do not know what to make, Studio sets aside what everyone in your field shows, offers two or three different directions and lets you mix their parts. A named artist, brand or place is researched first, with sources.
- **Graphics and advertising:** posters, flyers, banners, social posts and campaign looks.
- **Video and motion graphics:** reels, ads, animated type, explainers, storyboards and shot plans; coded motion is built and rendered by the FrameMotion companion.
- **Editing:** your own footage cut into a film with captions, animation and sound in one timeline, by the FrameCut companion; interviews too, with several takes or two cameras and a vertical version built around the face.
- **Writing:** headlines, slogans, descriptions and dialogue in your audience's language.
- **Prompts and references:** instructions for image and video generators, with references that guide the project.
- **Music, voice and sound:** music ideas, lyrics, voice-over and sound design matched to the picture.
- **Learning mode:** a simple plan, short lessons, exercises and feedback on your own work.
- **Teacher Studio:** lesson scenarios, worksheets, quizzes and games for teachers.
- **One project, one memory:** in a project folder, the chosen idea, colours, exact words and decisions are kept in one small file (`framecore-passport.json`) that Studio and its companions read, so you explain the project once.
- **Remembers your taste, if you want it to:** after your yes, Studio notes what you choose and reject, and why, in one file on your own computer. The next ideas start closer to you and are not repeated. "Taste off" stops it, and you can see, correct or delete every note.
- **Brand DNA:** a passport for each brand: who it is, how it is recognised without its logo, how it looks, moves, sounds and speaks, what it never does and which ideas it has already used. Made from a website, your materials or a short conversation; every new project can start from it, and one ZIP hands it to someone else.
- **You choose with your eyes:** before a film, ad or poster is built, Studio draws one picture of each direction, always the moment people will retell. You compare three frames on one sheet and pick, or mix them. In a place without a browser it describes them instead.
- **Production team, on request:** one agent does the work by default. Ask for a team and several work at once as copywriter, director or designer. It uses several times the tokens, so Studio shows the crew and waits for your yes.

Studio speaks your language and starts with a short menu: creative mode, FrameMotion (motion graphics from code), FrameCut (editing your footage), learning mode, a skill finder, recommended repositories and the production team. A concrete request skips the menu. Generating images, video or sound uses the tools and accounts you already have; Studio bundles no paid service.

The [full feature list](docs/features.md) describes every part in detail.

## Install

**No terminal needed.** Paste this repository's link into Claude Code (desktop, web, cloud or phone), Codex or ChatGPT and ask it to install Studio and explain each step; the [prompt at the top of each guide](CLAUDE_INSTALL.md#paste-this-prompt) says it in one sentence. The assistant installs Studio, asks whether to add FrameCore Open Assets, makes sure the other companions are there and shows a numbered list of recommended tools, split into those that work right away and those that also install programs.

**ChatGPT: install Plugin Creator first (one time).** ChatGPT saves plugins only through OpenAI's Plugin Creator. If you have never added a plugin in ChatGPT: open the side menu > **Plugins** (Wtyczki) > search `Plugin Creator` > pick the one by **OpenAI** > **+** or **Install**. Then, in a new Work conversation, type `@`, select **Plugin Creator** from the menu and paste the install request. [Full steps](CHATGPT_INSTALL.md#before-you-start-install-plugin-creator-one-time). Codex needs nothing extra: Plugin Creator is built in there (`$plugin-creator`).

| Where you work | Full instructions |
|---|---|
| Claude Code and the Claude apps | [Claude installation guide](CLAUDE_INSTALL.md) |
| Codex | [Codex installation guide](CODEX_INSTALL.md) |
| ChatGPT | [ChatGPT installation guide](CHATGPT_INSTALL.md) |

Each guide also holds the step-by-step terminal procedure, checks and updates for advanced users. See also the [installation overview](INSTALL.md) and [updates](UPDATE.md).

## Companions

- [FrameMotion](https://github.com/FrameCoreWorks/framemotion): motion graphics from code, from the idea to a rendered MP4 with frame checks and sound. Studio plans the film and FrameMotion builds it: install it for reels, ads, animated type and explainers.
- [FrameCut](https://github.com/FrameCoreWorks/framecut): editing your own footage into a finished film, with captions and subtitles, mix, storyboard and render. Studio plans the film and FrameCut edits it: install it for films from your recordings.
- [FrameCore Open Assets](https://github.com/FrameCoreWorks/framecore-open-assets): free photos, illustrations, textures, 3D models, video, music and sound, each with a checked licence and a credit record.
- [FrameCore Works Toolbox](https://github.com/FrameCoreWorks/framecore-works-toolbox): a checked list of extra tools for design, writing, video, marketing and code, with the built-in Earshot sound engine.

**What gets installed.** In Claude Code, Studio brings Toolbox, FrameMotion and FrameCut with it, about 260 MB on disk in all, most of it FrameMotion's engines and the example films of this repository; Open Assets is asked for. In the Claude apps you turn each plugin on yourself. The plugins are free and run nothing in the background; one small check runs when the assistant ends a turn and looks at new files in `export/` folders. Studio works without the companions, but motion graphics need FrameMotion, and editing and captions need FrameCut. Each companion also works on its own. Measured voice-overs and a brand kit read from a website are built into Studio. If Open Assets finds nothing in a cloud session, the environment is probably blocking the media sites: see [If search fails](https://github.com/FrameCoreWorks/framecore-open-assets#if-search-fails).

## For advanced users

Companion versions Studio was checked with (23 December 2026): FrameMotion 0.42.0, FrameCut 0.17.2, Toolbox 1.25.2 (these three follow their repository's `main` in this marketplace, so you may get a newer one), Open Assets 0.15.1 (pinned by this marketplace).

Source version: **1.200.0**. [Release status](RELEASE_STATUS.md) · [Changelog](CHANGELOG.md) · [Full Studio documentation](plugins/framecore-work-creative-studio/README.md) · [Maintaining the repository](docs/maintaining.md) (layout, checks and packaging) · [Verification record](VERIFICATION.md)

[![Check Studio sources](https://github.com/FrameCoreWorks/framecore-works-creative-studio/actions/workflows/checks.yml/badge.svg?branch=main)](https://github.com/FrameCoreWorks/framecore-works-creative-studio/actions/workflows/checks.yml)

## Licensing

FrameCore Works original code, instructions and documentation are licensed under [Apache-2.0](LICENSE). Bundled upstream sources keep their own licences and notices. The music-video editing reference adapts rules from [Vidmoat Skills](https://github.com/vidmoat/skills) (Vidmoat Skills contributors, CC-BY-4.0) with attribution. See [licensing scope](LICENSE_STATUS.md) and [NOTICE](NOTICE).
