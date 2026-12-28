# Structured image prompts

Checked 2026-12-27. Start with the **thing the user will paste**. Is it a native caption, a description using a maker's template, an API request body or a planning record? Keep the brief and exact copy fixed when changing formats. For a simple prose request go straight to [narrative prompts](narrative-image-prompts.md).

## Studio record to Ideogram

With input images skip to [edits](#ideogram-edits). For text-to-image reuse, prepare one [Studio record](../../pipeline-core/assets/prompt-record/README.md). For JSON only, return just the object. Otherwise give essential settings outside it. Use equivalent fields by hand if the tool is unavailable. Never require a user to run code to get the prompt.

Set `PROMPT_RECORD` to the absolute path of [prompt_record.py](../../pipeline-core/assets/prompt-record/prompt_record.py) in the active Studio package. Save the input below as `ticket.json` in a fresh project folder and run there.

```sh
python3 "$PROMPT_RECORD" check ticket.json --model ideogram
python3 "$PROMPT_RECORD" compile ticket.json --to ideogram
```

**Studio input** for a return ticket. The perforation separates outbound and inbound journeys. Each half must make sense after tearing.

```json
{
  "kind": "image",
  "summary": "A return ticket cut into two readings by its central perforation. Exactly two words.",
  "background": "Flat pale card with one vertical row of pinholes at the centre",
  "style": {"art_style": "Two-colour letterpress"},
  "text": [
    {"text": "ALLER", "font": "heavy slab", "color": "blue", "location": "left of the holes", "bbox": [300,40,700,460]},
    {"text": "RETOUR", "font": "condensed slab", "color": "red", "location": "right of the holes", "bbox": [300,540,700,960]}
  ],
  "params": {"aspect_ratio": "2:1"}
}
```

**Native Ideogram caption.** Use the [4.6, 4.5 or 4.0 JSON guide](https://docs.ideogram.ai/prompting/json-prompting). Set 2:1 [in the app](https://docs.ideogram.ai/create/image-settings) (custom dimensions on 4.6 if needed). For literal wording, turn Magic Prompt off and paste the object alone, without Markdown fences.

```json
{
  "high_level_description": "A return ticket cut into two readings by its central perforation. Exactly two words.",
  "style_description": {"art_style": "Two-colour letterpress"},
  "compositional_deconstruction": {
    "background": "Flat pale card with one vertical row of pinholes at the centre",
    "elements": [
      {"type": "text", "bbox": [300,40,700,460], "text": "ALLER", "desc": "heavy slab, blue, left of the holes"},
      {"type": "text", "bbox": [300,540,700,960], "text": "RETOUR", "desc": "condensed slab, red, right of the holes"}
    ]
  }
}
```

- Keep the **outer** keys in order. Start with `high_level_description`, add `style_description` if needed (`photo` or `art_style`), then `compositional_deconstruction` with `background` and `elements`. The app orders the inner fields automatically. Keep essential elements early. Give each a `type` (`"obj"` or `"text"`) and `desc`. For lettering include the exact `text`, using `\n` for actual breaks.
- The [local 4.6 Dev verifier](https://github.com/ideogram-oss/ideogram4.6/blob/main/src/ideogram4/caption_verifier.py) also checks inner order. For reusable captions follow the example, `type`, optional `bbox`, any `text`, `desc`, optional `color_palette`.
- Optional `bbox` takes **integer** top, left, bottom, right on 0–1000. Optional `color_palette` takes up to 16 `#RRGGBB` values in the style and five per element. For 4.6/4.5 stay within 10,000 characters including formatting. Check valid JSON and these fields. Malformed input can fall back to plain text.
- Check the two halves at print size. If a letter crosses the perforation, first pull its box in. Boxes guide placement. Exact editable type needs the agreed production route.

## Ideogram edits

`--to ideogram` gives a generation caption. With sources, use it to review the layout only. Send the change and the details to preserve as an instruction. For a [4.6 masked change](https://developer.ideogram.ai/v2/api-reference/images/generate/ideogram-4-6.md) attach the original and a matching mask, black to edit, white to keep. The hosted generation endpoint converts edits to structured prompts even with Magic Prompt off. [Precise Edit](https://developer.ideogram.ai/v2/api-reference/images/precise-edit/ideogram-4-6.md) also accepts plain instructions. “On the right half of image 1 replace only ‘RETOUR’ with ‘NUIT’. Keep the red condensed slab at the same height, the perforation and the entire left half.” Check the undisturbed word after the edit.

Local [4.6 Dev](https://huggingface.co/ideogram-ai/Ideogram-4.6-dev) takes plain instructions or an [instruction caption](https://github.com/ideogram-oss/ideogram4.6/blob/main/docs/prompting.md#prompting-with-reference-images). Number the separate inputs from one. For structured edits keep these five keys in order. Describe positions in words and changes separately from locks. The two style lists can be empty. Confirm the schema before transferring to another host.

```json
{
  "instruction_caption": {
    "high_level_instruction": "Change one word on the right half of the ticket in image 1.",
    "content_change_instructions": [
      {"type": "text_reference:text_modify", "desc": "Replace \"RETOUR\" on the right of image 1 with \"NUIT\" at the same letter height."}
    ],
    "content_that_stay_the_same": [
      {"type": "object_reference:object_same", "desc": "Keep the ticket from image 1 with the same perforation and the left half reading \"ALLER\"."}
    ],
    "style_change_instructions": [],
    "style_that_stay_the_same": [
      {"type": "style_reference", "desc": "Keep the two inks from image 1 and the condensed red slab lettering on the right."}
    ]
  }
}
```

## FLUX.2 Pro and Max

[BFL's template](https://docs.bfl.ai/guides/prompting_guide_flux2) is a way to describe the picture. It can be sent as prompt text. No advantage over equally specific prose is assumed. `--to flux2` produces a description. An API call would still need the host's own fields.

```json
{
  "scene": "A print proof of a return ticket, the perforation dividing the two journeys",
  "subjects": [
    {"description": "Only the word \"ALLER\" in heavy blue #144CA6 slab letters", "position": "left half"},
    {"description": "Only the word \"RETOUR\" in condensed red #B12824 slab letters", "position": "right half"}
  ],
  "composition": "Face on, ticket fills the frame, centre row of pinholes clear of ink",
  "background": "Pale uncoated card",
  "style": "Letterpress proof"
}
```

Bind a colour and its lettering to the same subject. Use `position` and `action` if relevant. Describe the desired state directly. FLUX.2 has no negative prompt. [FLUX 3.1 boxes](https://docs.bfl.ai/api-reference/utility/generate-an-image-with-flux-3-1.md) use fractions on 0–1 and belong to that request schema.

## Bria Fibo 2

- [Generation](https://docs.bria.ai/image-generation/generation/image-generate.md). Start with `prompt` alone. Alternatively send one image in `images` or a serialized `structured_prompt`, each optionally with `prompt`. For a variation change one attribute in the returned structure and reuse the seed.
- For a wide ticket use `{"prompt":"A warm grey return ticket. One row of pinholes splits a printed circle down the middle.","aspect_ratio":"21:9","resolution":"1MP"}`. The endpoint allows `4MP` only with `sync:false`. The twelve Fibo 2 extra ratios (16:10, 2:1, 21:9, 3:1, 4:1, 5:1 and their reverses) reject `4MP` even then. They also reject `style_id`, `prompt` plus `structured_prompt`, and `images` without `prompt`.
- For a photographic `style` use text alone at `1MP`. Leave out `style_id`, `structured_prompt` and `images`.
- [Editing](https://docs.bria.ai/image-editing/editing/edit-image.md). Attach the base under `images`. Use plain text in `instruction` or send the returned `structured_instruction` as a JSON string. With a mask use exactly one same-size source and **white to edit**. Describe the new content in the white area, for example “Rebuild the missing corner in pale unprinted stock. Continue the outer rule to the edge.”
- An older [checkpoint caption](https://raw.githubusercontent.com/Bria-AI/FIBO/main/default_json_caption.json) is useful for studying image description. Do not send its keys as a current edit body. Write the Fibo request by hand. The Studio compiler has no Fibo export.

## Keep the contract straight

The [compiler](static-prompt-compiler.md) handles approved wording, protected features and references. Include the actual inputs in the right order. Give each a role and state what may change. `params` stays outside descriptive prose. A planning record can carry instructions the target lacks. Check every requested lock in the final block and in any separate settings. Use the [family map](../../research-evidence/references/image-generator-snapshot.md#family-cards) for the chosen operation. Leave unsupported fields out and flag a conflict that affects the result.
