# Prompt records

One structured planning record per image or video, checked and compiled for the generator that will run it. The record is Studio's own planning object, never a model's API; what reaches a generator is its own form. Why and when: [structured image prompts](../../../image-prompt-architect/references/structured-image-prompts.md) and [structured video prompts](../../../video-prompt-architect/references/structured-video-prompts.md).

Set `PROMPT_RECORD` to the absolute path of [prompt_record.py](prompt_record.py) in the active Studio package. Run these examples in a fresh project folder. The first command for each medium writes a file there.

```sh
python3 "$PROMPT_RECORD" example image > poster.json      # a filled example to edit
python3 "$PROMPT_RECORD" check poster.json                # errors (exit 1) and warnings
python3 "$PROMPT_RECORD" compile poster.json --to ideogram   # Ideogram 4.x native JSON
python3 "$PROMPT_RECORD" compile poster.json --to flux2      # the FLUX.2 JSON template
python3 "$PROMPT_RECORD" compile poster.json --to prose      # ordered prose for every other image model
python3 "$PROMPT_RECORD" example video > film.json
python3 "$PROMPT_RECORD" compile film.json --to kling3       # Kling 3.0 text-to-video request body
python3 "$PROMPT_RECORD" compile film.json --to timestamps   # prose with [00:00-00:04] segments
python3 "$PROMPT_RECORD" compile film.json --to prose        # one paragraph to adapt
```

- **Image inputs.** List references in upload order, for example `"references":[{"role":"source","take":"dented tin"},{"role":"material","take":"weave only"}]`. Use `label` for a verified target spelling instead of the default Image 1, Image 2. Attach the actual files separately. For an edit use `"edit":{"change":"Replace only the strap","preserve":"the dents and stamped date"}`. Describe the intended result in `summary`. All three outputs carry the roles and change.
- **Input names.** One entry per attachment. Give each a distinct `label` in the host's spelling. Combine roles on a single file. Keep a passport asset in `references`. Add the host label and say what to take in words, e.g. `"take":"the two light bands only"`. Keep paths, URLs and licence fields out of all prompt cues. The compiler reserves `path` for files except for directions in `camera`, `lighting` or `style`. For a light with both `source` and `role` use `direction`, since a `path` there also looks like a project file. Inspect the result. Bare filenames without extensions in a direction and plain strings can still pass. Only stills have a fallback (`Image 1`, `Image 2`, … in list order, or use a positive `index`). Omit `edit` for a new picture.
- **Camera.** A `camera` note can be text or use `distance`, `angle`, `lens`, `focus` and `depth_of_field`. FLUX.2 carries distance in the composition and the focus cue in depth of field. Ideogram adds camera notes to `photo` or, for art, describes the view without adding a photo field.
- **Image checks:** a summary, exact text in `text[]`, Ideogram's `bbox` scale and colour limits, `photo` and `art_style` not together, settings kept out of the prose, a FLUX.2 warning for an avoid list, an edit with its change and a short preserve clause.
- [Ideogram 4.6, 4.5 and 4.0](https://docs.ideogram.ai/prompting/json-prompting) (checked 2026-12-27). Use integer `bbox` coordinates from 0 to 1000, top then left then bottom then right. Put up to five `#RRGGBB` values in an object's or text element's `color_palette`. Global colour names stay in prose. For generation paste just the JSON with Magic Prompt off. With sources, treat this output as a layout draft. Use an edit instruction on the [selected surface](../../../image-prompt-architect/references/structured-image-prompts.md#ideogram-edits). Above 10,000 characters the 4.5/4.6 app needs a shorter prompt.
- **Changing image targets.** Put a local `color_palette` with its subject or text. Give a subject its `position` and lettering its `location`. In prose and FLUX.2 those words take priority. If only a box sets the position, it becomes approximate horizontal and vertical percentages. Ideogram keeps the numeric box. Handle `avoid` separately according to the model. No exclusions or attachment fields are invented.
- **Video checks.** Shots start at 0, touch without gaps and end at `settings.duration_s`. Give each shot its own visible or audible cue, even a hold. For several events in one take use `"beats":["0–2 s she looks up","2–4 s she waits"]`. These words express intent. Only shot boundaries are checked. The tool checks speaker IDs, flags competing moves, long dialogue (over three words per second), negative wording and misplaced settings, and checks the Kling limits below.
- **Video handoff.** Give every subject a unique spoken or visible `id` and short `anchors`, including people who never speak. Give attachments their verified `label` and `role` and bind them in the tool. Put `transition_in` on the incoming shot and `language` inside each dialogue entry. Describe the opening in the first shot and the final state in the record’s `end_frame`. Words here go straight into the prompt, including any filename typed as text. Keep `start_frame` paths in the review plan. For a supplied endpoint list the image in `references` and attach it separately on a supported route. Prose and timestamps carry the cues. Times express intent only. Apply `avoid` per target and add exact `on_screen_text` in post.
- **Operation.** Use `target.mode` in a record. The [shared plan](../../templates/creative-prompt-contract.md) calls this `target.task_mode` and static design notes use `task_mode`. If carried over, these must agree. An image `edit` needs `edit.change`. For `kling3` use `text-to-video` even for a native multishot text request. List the cuts in `shots`. Convert the other plan fields separately and check actual attachments.
- `compile` refuses a record with errors and prints warnings to stderr. For other routes adapt the words by hand from the relevant cards. Seedance accepts ordered shots or time ranges on the documented routes. MiniMax H3 can take bracketed camera cues. Bria generation and edits use different fields.

### Kling 3.0 text-to-video

Use `--to kling3` for [POST /text-to-video/kling-3.0](https://kling.ai/document-api/api/video/3-0-omni/text-to-video.md) (checked 2026-12-27). The exporter builds one `prompt` plus `settings`, for example

```json
{"prompt":"shot 1, 2, A safety pin springs open under the needle.; shot 2, 3, Cut on the click. One red thread catches the tip and stops it.;","settings":{"duration":5,"multi_shot":true,"audio":"native","aspect_ratio":"16:9"}}
```

One shot gets plain prose. For multiple shots, keep each under the 512-character ceiling including any shared instructions. The full prompt allows 3072 characters, preferably 2500. In the record use `duration_s` (integer 3–15), optional `resolution` (720p, 1080p, 4k), `aspect_ratio` (16:9, 9:16, 1:1) and `audio` (off by default, native for sound, on maps to native). Shot count sets `multi_shot`. Attachments need a different endpoint. The exporter uses whole-second cuts because fractional shot precision is unclear. For finer timings or literal semicolons in multi-shot dialogue, use `timestamps` to plan the edit.

`--to kling` (old `multi_prompt` fields) and `--to sora` (headed blocks) are for archive comparisons only. Standard library only. Nothing is sent anywhere. Tests live in `tests/prompt_record_test.py`.
