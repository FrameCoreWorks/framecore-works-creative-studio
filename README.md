# FrameCore Works Creative Studio

[![FrameCore Works Creative Studio: Motion Graphics, FrameCut Editing, Storyboards, UGC Ads, Ad Graphics, Copywriting, Music & Sound, Brand Identity, Learning Mode, Open Assets](assets/banner/creative-studio-banner.gif)](assets/banner/creative-studio-banner.mp4)

Creative Studio is a plugin for ChatGPT Work, Codex and Claude that works with you on creative projects: ideas, ads, videos, motion graphics, graphics, writing, music and sound. You choose and direct; Studio plans the work with you, and where your assistant can run code it also makes the finished file.

**Install:** paste this repository's link into your assistant and ask it to install Studio; see [Install](#install) for each host's guide.

[![Listen to 10 example sounds made with Studio](https://img.shields.io/badge/%E2%96%B6%20Listen-10%20example%20sounds-e8321f?style=for-the-badge)](https://framecoreworks.github.io/framecore-works-creative-studio/sounds/)

## Watch it

[![FrameCore Works Creative Studio trailer: kinetic type, FrameCut and the studio in 40 seconds](assets/demo/trailer.gif)](assets/demo/trailer.mp4)

The trailer (40 s). Click the preview for the full film.

The motion reels (a client chat that becomes a reel, a brief that becomes a film, a paper box, a chart that becomes a name title) are in the README of [FrameMotion](https://github.com/FrameCoreWorks/framemotion#watch-it).

## Listen

[![Listen to 10 example sounds made with Studio](https://img.shields.io/badge/%E2%96%B6%20Listen-10%20example%20sounds-e8321f?style=for-the-badge)](https://framecoreworks.github.io/framecore-works-creative-studio/sounds/)

Click to hear [ten example sounds](https://framecoreworks.github.io/framecore-works-creative-studio/sounds/), eight effects and two music beds made in code and checked with Earshot, free to use under CC0 ([details](assets/sounds/README.md)).

## What Studio can do

- **Graphics and advertising:** posters, flyers, banners, social posts and campaign looks.
- **Video and motion graphics:** reels, ads, animated type, explainers, storyboards and shot plans; coded motion is built and rendered by the FrameMotion companion.
- **FrameCut:** edit your own video with captions, animation and sound in one timeline, through the [FrameCut](https://github.com/FrameCoreWorks/framecut) companion.
- **Writing:** headlines, slogans, descriptions and dialogue in your audience's language.
- **Prompts and references:** instructions for image and video generators, with references that guide the project.
- **Music, voice and sound:** music ideas, lyrics, voice-over and sound design matched to the picture.
- **Learning mode:** a simple plan, short lessons, exercises and feedback on your own work.
- **Teacher Studio:** lesson scenarios, worksheets, quizzes and games for teachers.

Studio speaks your language and starts with a short menu: creative mode, FrameMotion (motion graphics from code), FrameCut (editing your footage), learning mode, a skill finder and recommended repositories. A concrete request skips the menu. Generating images, video or sound uses the tools and accounts you already have; Studio bundles no paid service.

The [full feature list](docs/features.md) describes every part in detail.

## Install

**No terminal needed.** Paste this repository's link into ChatGPT Work, Codex or Claude Code (desktop, web, cloud or phone) and ask it to install Studio and explain each step; the [prompt at the top of each guide](CLAUDE_INSTALL.md#paste-this-prompt) says it in one sentence. The assistant installs Studio, asks whether to add FrameCore Open Assets, adds FrameCore Works Toolbox and shows a numbered list of recommended tools, split into those that work right away and those that need your computer.

**ChatGPT Work: install Plugin Creator first (one time).** Work saves plugins only through OpenAI's Plugin Creator. If you have never added a plugin in ChatGPT: open the side menu > **Plugins** (Wtyczki) > search `Plugin Creator` > pick the one by **OpenAI** > **+** or **Install**. Then, in a new Work conversation, type `@`, select **Plugin Creator** from the menu and paste the install request. [Full steps](CHATGPT_INSTALL.md#before-you-start-install-plugin-creator-one-time). Codex needs nothing extra: Plugin Creator is built in there (`$plugin-creator`).

| Where you work | Full instructions |
|---|---|
| ChatGPT Work | [ChatGPT Work installation guide](CHATGPT_INSTALL.md) |
| Codex | [Codex installation guide](CODEX_INSTALL.md) |
| Claude Code and the Claude apps | [Claude installation guide](CLAUDE_INSTALL.md) |

Each guide also holds the step-by-step terminal procedure, checks and updates for advanced users. See also the [installation overview](INSTALL.md) and [updates](UPDATE.md).

## Companions

- [FrameMotion](https://github.com/FrameCoreWorks/framemotion): motion graphics from code, from the idea to a rendered MP4 with frame checks and sound. Studio plans the film and FrameMotion builds it: install it for reels, ads, animated type and explainers.
- [FrameCut](https://github.com/FrameCoreWorks/framecut): editing your own footage into a finished film, with captions and subtitles, mix, storyboard and render. Studio plans the film and FrameCut edits it: install it for films from your recordings.
- [FrameCore Open Assets](https://github.com/FrameCoreWorks/framecore-open-assets): free, licence-checked photos, video, music and sound to use in your projects.
- [FrameCore Works Toolbox](https://github.com/FrameCoreWorks/framecore-works-toolbox): reviewed tools that extend Studio, with the built-in Earshot sound engine.
- Voice And Narration and Brand Kit: measured voice-overs, and a brand kit read from a website. Both are built into Studio since 1.180.8, not separate plugins.

Companion versions Studio was checked with (11 December 2026): FrameMotion 0.21.0, FrameCut 0.1.24, Toolbox 1.19.0 (all three follow their repository's `main` in this marketplace), Open Assets 0.10.0 (pinned by this marketplace). In Claude Code, installing Studio also installs Toolbox, FrameMotion and FrameCut (about 160 MB in all, most of it FrameMotion's engines); Open Assets is asked for. Studio still works without any of them, but motion graphics need FrameMotion and editing and captions need FrameCut. Each companion also works on its own. If Open Assets finds nothing in a cloud session, the environment is probably blocking the media sites: see [If search fails](https://github.com/FrameCoreWorks/framecore-open-assets#if-search-fails).

## For advanced users

Source version: **1.187.0**. [Release status](RELEASE_STATUS.md) · [Changelog](CHANGELOG.md) · [Full Studio documentation](plugins/framecore-work-creative-studio/README.md) · [Maintaining the repository](docs/maintaining.md) (layout, checks and packaging) · [Verification record](VERIFICATION.md)

[![Check Studio sources](https://github.com/FrameCoreWorks/framecore-works-creative-studio/actions/workflows/checks.yml/badge.svg?branch=main)](https://github.com/FrameCoreWorks/framecore-works-creative-studio/actions/workflows/checks.yml)

## Licensing

FrameCore Works original code, instructions and documentation are licensed under [Apache-2.0](LICENSE). Bundled upstream sources keep their own licences and notices. The music-video editing reference adapts rules from [Vidmoat Skills](https://github.com/vidmoat/skills) (Vidmoat Skills contributors, CC-BY-4.0) with attribution. See [licensing scope](LICENSE_STATUS.md) and [NOTICE](NOTICE).
