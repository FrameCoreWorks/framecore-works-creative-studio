# Creative Studio 1.202.0

Trigger: owner request 2026-12-27 to bring image and video prompting up to the newest generators and to keep ideas fresh. An audit replayed prompt and idea requests against 1.201.0 and fixed what failed.

- **Prompts start from what must be seen:** image, video, graphic design, camera, board and shot skills first name the one visible fact that carries the idea, then where the camera stands to show it, and stop there. Stock style words, unearned camera moves and general quality checklists are gone. A held, fixed frame counts as a full choice.
- **Generators checked on 2026-12-27:** 25 image families and 22 video families, each by operation (new image, edit, mask, layers, first frame, both endpoints, extension, sound) with its own limits, opposite mask conventions and a small worked example. The image map went from 63 KB to 24 KB.
- **Structured prompts:** `prompt_record.py` compiles the current Kling 3.0 request and Ideogram captions, and keeps settings outside the pasted words. A request for bare JSON returns only JSON.
- **Prompt packs:** one job can cover several consecutive shots; unbound references, gaps, double coverage and missing durations are reported before credits are spent.
- **Exact text and series:** each string is tied to its place and product; a strict match without an approved picture stays pending instead of being promised.
- **"Show me something else":** offered ideas are stored in the project passport (`passport.py shown`), so a rejected pitch does not return. The taste card separates media and brands, and new slogans are checked against it after drafting.
- Companion versions checked with: FrameMotion 0.56.0, FrameCut 0.28.0, Toolbox 1.25.4, Open Assets 0.15.4.
- No new skill, no welcome change. The comparisons of prompts and ideas were read by models, not by people, and no image or video was generated. The Claude apps, ChatGPT and Codex: `NOT_RUN`.
