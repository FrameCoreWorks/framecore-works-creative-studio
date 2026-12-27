# GPT Image 2.6, edits and animated GIFs

Checked 2026-12-27. Use the [Image API guide](https://developers.openai.com/api/docs/guides/image-generation) and the exact [generation](https://developers.openai.com/api/reference/resources/images/methods/generate) or [edit](https://developers.openai.com/api/reference/resources/images/methods/edit) request. Confirm project access. The chat client decides which options it exposes. No render or client test here.

## Start with the operation

- [Flare](https://developers.openai.com/api/docs/models/gpt-image-2.6-flare) (`gpt-image-2.6-flare`) for iteration. [Sunburst](https://developers.openai.com/api/docs/models/gpt-image-2.6-sunburst) (`gpt-image-2.6-sunburst`) for detail. Both take up to 32,000 prompt characters. For a new still name the purpose and the relationship the viewer must see. Put each exact string in quotes once with its position and relative size. [Prompt guide](https://developers.openai.com/api/docs/guides/image-prompting).
- Set `complexity` for planning (low, medium, high, default high). Try low for one local fix. For dense relationships keep high. `quality` sets rendering detail separately (auto, low, medium, high, xhigh, max). For native alpha use `background` transparent and PNG or WebP. Match the asset to its [size limits](../../research-evidence/references/image-generator-snapshot.md#family-cards).
- [GPT Image 2](https://developers.openai.com/api/docs/deprecations) is deprecated, shutdown scheduled for 10 Feb 2027. Treat older worked examples as composition studies. Leave legacy `input_fidelity` out on 2 and later.

## Choose one editing route

**Standard edit.** Put the accepted base first. Up to 16 inputs total. Give each secondary image a role. JSON takes `images`, multipart takes `image`. Identify the change, its physical consequences and what must survive.

> In image 1 replace only the loose ceramic knob with the brass knob from image 2. Fit its centre to the existing screw hole. Take the small reflection from the adjacent blue tile. Keep the flaking varnish around the hole, the other knobs and the framing unchanged.

For a protected edge choose one of these.

- **Mask.** Guide the replacement on image 1 with alpha zero over the editable region, opaque elsewhere. Use matching PNGs and dimensions. The guide gives a 50 MB ceiling, the [Python reference](https://developers.openai.com/api/reference/python/resources/images/methods/edit) specifies a mask under 4 MB. Stay under the stricter limit. Check the worn edge after generation. Composite the change over the original for pixel locks.
- **Markup.** Show location with a transparent PNG of matching oriented dimensions. Image 1 and overlay each ≤16,777,216 pixels, overlay ≤50 MB. “Replace only the knob inside the circle. Remove the circle. Keep the adjacent flaking varnish.” Never combine markup with a mask.

**[Continue an accepted edit](https://developers.openai.com/api/docs/guides/image-generation).** For “make the same knob smaller” keep the prompt to that change. Keep IDs and state private and out of prompts.

**If the user forbids retention**, provide the prompt and settings conditionally. Advise against uploading until the project meets that condition. Check [data controls](https://developers.openai.com/api/docs/guides/your-data) separately from saving an edit. Zero Data Retention needs approval and project configuration. Even then, flagged image inputs can be retained for review. Never promise unconditional deletion.

- **Stored JSON edit**, where enabled. Eligible first Sunburst edits and ID follow-ups can save by default. Use `store:false` to skip saving. In the same project send the new prompt with the latest saved `x-request-id` as `previous_request_id`. Omit `images` to reuse stored inputs. All IDs expire 30 days from the **first** save. A day-28 edit cannot restart the clock.
- **Client-held state.** Zero Data Retention ignores `store` and `previous_request_id`. Pair `data[0].b64_json` with `data[0].encrypted_edit_state` from the same accepted response. Send that image first. Pass the matching state separately. Keep both unchanged. One additional reference is allowed. Resend it as image 2 on each turn that needs it, such as another match to the knob sample. Request one PNG, JPEG or WebP per turn in the same organization, project and region. Omit masks, markup, streaming and partials.

If the latest state is empty or missing, stop that chain and check the request. For a fresh edit, expired sequence or masked repair, start with the approved image and omit prior IDs and state. Never pair a new image with old state or advance from a rejected result.

## SVG

With SVG access use `output_format` = `"svg"` and `n` = 1. For an edit supply PNG, JPEG or WebP. Omit streaming, partial images and `output_compression`. Leave `prompt_rewriter` out of generation.

Check **SVG model selection** separately. If enabled, supply the available author ID in `svg.model` (`svg[model]` for multipart). Otherwise omit `svg`. The top-level `model` and `quality` control the reference image. Decode `data[0].b64_json` to a static SVG. Check paths and type with the intended fonts at final size. Keep original paths for an exact logo.

## Animated GIFs

Use one readable action that returns to its starting condition. For timed copy use Motion Graphics (FrameMotion, `framemotion`), for a sound cue or a scene use [Video Prompt](../../video-prompt-architect/SKILL.md).

With GIF preview access use `output_format` `gif` on `POST /v1/images/generations` or `POST /v1/images/edits`. Use edits for a still input. Omit masks, streaming, partial images and custom compression. Use 2–16 frames (default 9), 20–2000 ms per frame in 10 ms steps (default 200). Size applies to each frame. If the pixel budget fails, reduce size, count or `n`. Decode the returned `b64_json` to a GIF.

Generation test. The hinge must stay still. Check that the action does not pause twice at the seam.

```json
{
  "model": "gpt-image-2.6-flare",
  "prompt": "An overhead paper cutout of a folding rule pinned at its centre. One arm stays flat. The other swings open, slows, then folds almost shut. The last small step closes it into the first pose. Keep the pin and viewpoint fixed. Keep the same chipped edge on the moving arm throughout.",
  "output_format": "gif",
  "size": "auto",
  "n": 1,
  "frame_count": 8,
  "frame_duration_ms": 150
}
```

Expect 8 frames and 1.2 s. Inspect all frames for jumps, clipping, moving pins, changed copy or a mismatched background. To check counts and delays locally run `ffprobe -v error -select_streams v:0 -count_frames -show_entries stream=nb_read_frames,duration:frame=pts_time,duration_time loop.gif`. Timing alone cannot verify the seam.

**Still-only fallback** if the user wants a sheet. Specify one borderless 3×2 grid, six equal cells in row order, the same pivot in each cell, incremental changes and the sixth pose one step short of the first. Check cell boundaries and registration before assembling. For an opaque sheet at 10 fps expect 6 frames and 0.6 s.

```bash
ffmpeg -i sheet.png -vf "untile=3x2,settb=1/10,setpts=N,fps=10,split[a][b];[a]palettegen[p];[b][p]paletteuse" -loop 0 loop.gif
```
