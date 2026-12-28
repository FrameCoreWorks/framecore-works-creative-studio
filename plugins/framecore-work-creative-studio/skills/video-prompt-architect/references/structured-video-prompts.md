# From a shot plan to a video request

Checked 2026-12-27. Identify what the user will paste. For a prompt box, write the actual [shot direction](narrative-video-prompts.md) using the [model's notation](generator-dialects.md). For an API body, verify the operation and field names. For a reusable plan, label it as Studio JSON. A single prompt can carry several shots only when the selected route supports them.

## Working example

**Studio planning record** for a five-second insert. One audible cue ties two scales together.

```json
{
  "kind": "video",
  "target": {"model": "kling3", "mode": "text-to-video"},
  "settings": {"duration_s": 5, "aspect_ratio": "16:9", "audio": "native"},
  "shots": [
    {"start_s": 0, "end_s": 2, "framing": "At floor level", "action": "A billiard ball rolls right and touches the brass foot of a music stand", "sfx": "One low ping"},
    {"start_s": 2, "end_s": 5, "transition_in": "Cut on contact", "framing": "Close on the same foot", "action": "The ball rebounds left as the foot vibrates", "sfx": "The ping decays"}
  ]
}
```

Set `PROMPT_RECORD` to the absolute path of [prompt_record.py](../../pipeline-core/assets/prompt-record/prompt_record.py) in the active Studio package. Save that object as `insert.json` in a fresh project folder and run the [compiler](../../pipeline-core/assets/prompt-record/README.md) there. No provider calls.

```sh
python3 "$PROMPT_RECORD" check insert.json --model kling3
python3 "$PROMPT_RECORD" compile insert.json --to kling3
```

**[Kling 3.0 API, text to video](https://kling.ai/document-api/api/video/3-0-omni/text-to-video.md)**. Expected request body for `POST /text-to-video/kling-3.0`. If the installation lacks `kling3`, build this form by hand. The older `kling` output is incompatible.

```json
{
  "prompt": "shot 1, 2, At floor level. A billiard ball rolls right and touches the brass foot of a music stand. Sound: One low ping.; shot 2, 3, Cut on contact. Close on the same foot. The ball rebounds left as the foot vibrates. Sound: The ping decays.;",
  "settings": {"duration": 5, "multi_shot": true, "audio": "native", "aspect_ratio": "16:9"}
}
```

Check that **2 + 3 = 5**. The numbers after the shot labels are lengths, not end times. Use up to six shots, ≥1 s each, ≤512 characters per description, 3–15 s total. The whole prompt allows 3,072 characters, preferably ≤2,500. End each segment with a semicolon. For one take use plain prose and `multi_shot` false. Choose `native` for sound, otherwise the API defaults to `off`.

Move the cut to 2.5 s in **both** places as a test. `--to timestamps` should preserve that boundary. `--to kling3` should refuse to round it. Fractional cut precision is unconfirmed on this route. Time the change in the edit or agree new whole-second durations. For attachments use the corresponding [image](https://kling.ai/document-api/api/video/3-0-omni/image-to-video.md) or [Omni](https://kling.ai/document-api/api/video/3-0-omni/video-omni.md) schema instead.

## What survives translation

| Planning field | Where it goes |
|---|---|
| `target`, `settings` | Select version, host, mode, total length, aspect, resolution and sound where supported. Apply actual controls in the app or API. |
| `summary`, `setting`, `style`, `lighting` | Keep only brief-specific facts the inputs leave open. No automatic palette, lens or film stock. |
| `subjects[]`, `references[]` | Each subject has an `id` and distinguishing `anchors`. Give each input a verified `label` and `role`. Bind real files separately. Check the silent subjects too. |
| `shots[]` | Consecutive `start_s` and `end_s` from zero, main `action` or ordered `beats`, framing, motivated `camera_move` and any `transition_in`. At each cut verify direction and the changed state. |
| `dialogue[]`, `sfx` on each shot, overall `audio` | Bind `speaker` to a subject ID. Preserve exact `line`, `language` and `delivery`. Rehearse pauses. Translate speaker punctuation and sound cues for the target. |
| `end_frame` | Desired final state in words. A supplied endpoint still needs a supported input. |
| `avoid`, `on_screen_text` | Manual decisions. Apply exclusions only as supported. Route protected copy to an [exact layer](exact-layers-in-video.md). The compiler warns and keeps these out of the prompt. |

Read a `prose` or `timestamps` export as an intermediate draft. [Cloud Veo](https://docs.cloud.google.com/gemini/platform/models/video/best-practice) wants speech after a colon without quotation marks. [LTX](https://docs.ltx.io/api-documentation/implementation-guides/prompting-guide.md) uses a continuous paragraph with quoted dialogue and explicit cuts. [Seedance](https://ai.byteplus.com/ark/region:ap-southeast-1/docs/seedance-2-5-prompt-guide.md) uses numbered shots or timed beats. Do not add compulsory braces. [Pika H3 Flex](https://github.com/Pika-Labs/Pika-H3-Flex/blob/main/docs/prompt-guidance.md) describes distinct fields for text, endpoints and references. [Sora](https://developers.openai.com/api/docs/deprecations) is retired. Use its old headed blocks only for archive comparison.

**One job or several.** For one native request, keep both segments in a single [pack](../SKILL.md#prompt-pack-and-clip-review) row. Use `{"id":"J1","covers":["S01","S02"],"duration_s":5,"prompt":"…"}` with the **entire** prompt above in place of the ellipsis. Use the IDs in the original shot plan. The pack checks total coverage and bindings. Compare the internal 2 s cut separately.

If the approved list needs separate requests, compile each with its own local clock and an independently usable opening. Here the first shot alone is below the 3 s minimum. Give the ball an extra second of approach and trim the head so contact still lands at the approved cut. For the second shot above, “At floor level a billiard ball just touching the brass foot of the music stand rebounds to screen left. The stand shivers.” Supply the approved contact frame if strict. Carry the original ping across the cut in the edit. Never restart it on impact twice.
