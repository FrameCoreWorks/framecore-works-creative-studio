# Image generation and editing

Snapshot date: 2026-12-27. Owner: `research-evidence`. All linked sources below were checked on this date. Named controls apply to that **version, surface and operation**. Unlisted limits, other hosts, account access and fidelity are unknown. Examples are original prompt tests. No images were generated.

## How to use this snapshot

Find the requested family below. Pick the **operation** first. A style sample supplies no identity contract. A reference can influence the whole picture. A mask may lock pixels, guide a change or even have the opposite polarity on another service. Check the base, order, dimensions and editable side before giving instructions. Keep controls outside the prompt unless the surface reads them there.

If the version is newer, the host differs or a result contradicts the card, check that operation in the maker's current guide and the host's request schema, even with recent notes. Record the URL, date and what changed. If offline, label the gap once outside the copy block when it affects use. Give the useful scene or edit in words, hold back unverified switches. Never substitute a different model silently.

## Family cards

### Gemini image / Nano Banana

[Gemini API](https://ai.google.dev/gemini-api/docs/image-generation) recommends [Nano Banana 3](https://ai.google.dev/gemini-api/docs/models/gemini-nano-banana-3) (`gemini-nano-banana-3`). Generation from 1K to 8K, 131,072 input tokens across the request. Give each [reference](https://ai.google.dev/gemini-api/docs/image-generation#use-14-images) a role in order. Up to 4 character images and 10 object images. Pro has different limits. Verify before relying on a sixth high-fidelity input, since its table and [limitations](https://ai.google.dev/gemini-api/docs/image-generation#limitations) disagree. [Imagen 4, Fast and Ultra](https://ai.google.dev/gemini-api/docs/deprecations) closed on this API on 17 Aug 2026.

- [Direct upscale](https://ai.google.dev/gemini-api/docs/image-generation#direct-upsampling-rules), 3 v1beta Interactions. **No text prompt or `aspect_ratio`.** Send 1–14 images or `previous_interaction_id`. Select `generation_config.image_config.task` = `"upscale"` and `response_format.image_size` = `"2K"`, `"4K"` or `"8K"`. 8K needs a 2K-tier source. For a 1K original upscale to 2K first, then use that result for 8K. Check the actual dimensions.
- For a cutout on 3 v1beta Interactions use [image output](https://ai.google.dev/gemini-api/docs/image-generation#transparency-prompting-tips) with `"response_format": {"type":"image","background":"transparent","mime_type":"image/png"}`. “A red safety pin seen through a strip of translucent surgical tape. Give the tape partial alpha and the steel full opacity. Leave all surrounding space transparent.” Check over black and white, including the loop.
- For movable subjects use [decomposition](https://ai.google.dev/gemini-api/docs/image-generation#layer-decomposition) on the accepted image. Request 3–6 full-canvas layers. Match `aspect_ratio` to the source, set `mime_type` to `"image/png"`, leave `background` auto or unset. “Layer 0 reconstructs the whole desk. Separate the scissors and their cast shadow into two more layers. Preserve the original offsets, canvas and scale.” Reassemble, then hide both to check the uncovered surface.
- [Hard mask](https://ai.google.dev/gemini-api/docs/image-generation#hard-mask-editing) needs `base_image` (512×512 through the 2K patch budget, at most 8:1) and `mask` annotations. Match the oriented base dimensions with a PNG. White changes, black stays. Include at least one white pixel.
- For editable type use [layered SVG](https://ai.google.dev/gemini-api/docs/image-generation#svg-layering) on 3 v1beta Interactions. Set `generation_config.image_config.task` to `"svg_layering"`. Single turn, omit tools and `previous_interaction_id`. Allow at least 300 s. “Bus ticket. The punch hole forms the hub of the rear wheel. Group the wheel separately. Keep ‘NIGHT’ above it as live text.” In `steps` select the `model_output` image with MIME type `image/svg+xml`. The PNG is a preview. Check the word in `<text>` and the wheel in its own `<g>`.

### OpenAI GPT Image

Images API [Sunburst](https://developers.openai.com/api/docs/models/gpt-image-2.6-sunburst) (`gpt-image-2.6-sunburst`) for detail, [Flare](https://developers.openai.com/api/docs/models/gpt-image-2.6-flare) (`gpt-image-2.6-flare`) for iteration. [Generate](https://developers.openai.com/api/reference/resources/images/methods/generate) or [edit](https://developers.openai.com/api/reference/resources/images/methods/edit) with up to 32,000 characters. Up to 16 edit images. Latest base first. Choose mask or markup on it. For generation use auto or sides in 16s up to 3,840, ratio 1:3–3:1 and area 655,360–8,294,400 px. [GPT Image 2](https://developers.openai.com/api/docs/deprecations) is deprecated, shutdown scheduled for 10 Feb 2027.

[Local repair](https://developers.openai.com/api/docs/guides/image-prompting), low `complexity`. “In image 1 replace only the snapped key on the accordion with the ivory key from image 2. Match the gap between its neighbours. Preserve the wear on every other key, the bellows and crop.” Check adjacent scratches. Composite the repair over the original if pixels must match. [Masks, markup, SVG and GIF](../../image-prompt-architect/references/gpt-image-2-6.md).

### Black Forest Labs FLUX

[3.1 Image API](https://docs.bfl.ai/api-reference/utility/generate-an-image-with-flux-3-1.md) takes up to 10 images (9 plus mask), [fast or quality](https://docs.bfl.ai/flux_3_1/flux31_image_overview.md), 1K–4K or custom 0.25–16.82 MP. For a local [edit](https://docs.bfl.ai/flux_3_1/flux31_image_edit.md) match both ratio and resolution to the first image. Black locks, white edits. Allow room for the replacement and its shadow. In ordinary prose count from `image 1`. For `bounding_boxes` use top, left, bottom, right on **0–1**. In the API edit example the first image is `"from":"ref_image_0"` with `src_bbox` and `tgt_bbox`. Use `<ref_image_0>` and the boxed object's ID, e.g. `<chair>`, in that prompt.

“Leave the stage in image 1 intact. Set a single folded chair of the design in image 2 under the work light at far left. Cast its long shadow toward the lip.” Check that both feet and shadow reach the floor. If clipped, widen the mask.

[FLUX.2 Pro/Max](https://docs.bfl.ai/guides/prompting_guide_flux2) accepts prose or a JSON description. No negative prompt. “Top down. A wet oval of #146C5A paint exactly one roller wide, with the bare wood of the roller handle showing through the last pass.” Check paint on the print alone. [Image limits](https://docs.bfl.ai/flux_2/flux2_image_editing) vary by variant. [Kontext](https://docs.bfl.ai/kontext/kontext_image_editing) has its own editing route.

### ByteDance Seedream

ModelArk [5.5](https://ai.byteplus.com/ark/region:ap-southeast-1/docs/seedream-5-5) (`dola-seedream-5-5-261028`), generation, edit, RGBA and [layers](https://seed.bytedance.com/blog/more-realistic-images-more-stable-editing-across-100-rounds-introducing-seedream-5-5). [API](https://ai.byteplus.com/ark/region:ap-southeast-1/docs/image-generation-api) recommends at most 300 Chinese characters or 600 English words. Ordinary generation takes up to 10 images on 5.5 and 5.0 Pro/Flash, 14 on 5.0 Lite/4.5/4.0. 5.5 presets 1K/1.5K/2K.

- Flat cutout. Set `"background":"transparent"` and `"output_format":"png"` together. On 5.5 use text alone or up to 10 images. On 5.0 Pro/Flash supply one image with alpha and override the JPEG default.
- [Layer decomposition](https://ai.byteplus.com/ark/region:ap-southeast-1/docs/image-generation-api.md) needs **one PNG or JPEG**. Set `layer_decomposition` true. Omit `background` entirely, even `auto`. In 5.5 `layer_decomposition_options.max_images` counts the base (2–100 total, default 30). On 5.0 Pro/Flash allow up to 16 additional layers. Fit the alpha PNGs to `bounding_box.absolute` (left, top, right, bottom) on the output base in ascending `z_index` order.

“Keep the torn playbill from image 1 at its exact angle. Lift only its lower corner to reveal the older concert date printed beneath, ‘1974’. Let the bent paper cast a thin shadow.” Verify digits and tear against the approved master after each turn.

### Alibaba Qwen Image

Model Studio [OpenAI-compatible interface](https://www.alibabacloud.com/help/en/model-studio/qwen-image-generation-and-editing-api-reference). Text or ordered edits, 1–3 images on `qwen-image-3.0` and `qwen-image-3.0-pro`, 1–10 on 2.1 Pro/Turbo. English or Chinese, ≤4,500 tokens recommended. Area 512²–2048² px, ratio 1:8–8:1. `negative_prompt` here is specific to the 3.0 line. Direct mode defaults to prompt expansion. Agent mode is for generation.

“On the ferry bell in image 1, change only the engraved ‘IV’ to ‘VI’. Keep the curved baseline, salt crust and the slash of reflected sky.” Check letter order, then the highlight across the cut.

### Midjourney

[V9](https://docs.midjourney.com/hc/en-us/articles/32199405667853-Version) default since 9 Dec 2026, 4,096 characters before shortening. [Short scene](https://docs.midjourney.com/hc/en-us/articles/32023408776205-Prompt-Basics) then [flags](https://docs.midjourney.com/hc/en-us/articles/32859204029709-Parameter-List). Ratio up to 14:1 (4:1 HD). 4K is an upscale. [Style](https://docs.midjourney.com/hc/en-us/articles/32180011136653-Style-Reference) supports `--sw`. [Inspiration](https://docs.midjourney.com/hc/en-us/articles/32040250122381-Image-Prompts) borrows subject or framing. For identity or changes use the [Edit Model](https://docs.midjourney.com/hc/en-us/articles/48495453462797-Edit-Model) (V8.2, up to four images). Web Edit takes instructions, Discord adds `--edit` and the image URLs. Leave V7 Omni Reference out. Niji 8 uses its own editor.

`A row of roof tiles drying on a line, a small clay footprint pressed into the last tile, side view in a potter's yard, chalk on grey paper --ar 3:2 --v 9`

Check that the footprint indents one tile. If it becomes a separate foot, describe the hollow catching light on its inside edge.

### Ideogram

[Native JSON](https://docs.ideogram.ai/prompting/json-prompting) works on 4.6, 4.5 and 4.0. 10,000 characters on the first two in the app. Paste a bare object. Keep Magic Prompt off for fixed wording. Start with the principal element. Boxes are integers `[top,left,bottom,right]` on **0–1000**, approximate. Up to 16 HEX colours globally, five per element.

```json
{
  "high_level_description": "A narrow ticket for an overnight swimming pool",
  "compositional_deconstruction": {
    "background": "Dark pool tiles seen straight on",
    "elements": [
      {"type": "text", "bbox": [100,100,550,900], "text": "09", "desc": "One large lane number painted across three tiles, white enamel"},
      {"type": "obj", "bbox": [520,0,1000,1000], "desc": "The water line cuts the bottoms of the numerals. Small ripples below."}
    ]
  }
}
```

Check the leading zero and the overlap. [4.6 generation API](https://developer.ideogram.ai/v2/api-reference/images/generate/ideogram-4-6.md) takes up to five sources, first to edit. With a matching mask use **black to edit**, white to keep, up to three additional images and no size override. [Precise Edit](https://developer.ideogram.ai/v2/api-reference/images/precise-edit/ideogram-4-6.md) takes a base and up to four more images, three with a mask. Use an [edit instruction](../../image-prompt-architect/references/structured-image-prompts.md#ideogram-edits). Local 4.6 Dev has its own instruction format.

### Bria Fibo

[Generation](https://docs.bria.ai/image-generation/generation/image-generate.md) takes `prompt` alone, or one image or serialized `structured_prompt` with optional prose. Keep images and structure separate. For [Fibo 2](https://docs.bria.ai/llms.txt) extra ratios like 21:9 start with text at `1MP`. Even async `4MP` fails there. [Check combinations](../../image-prompt-architect/references/structured-image-prompts.md#bria-fibo-2). [Edit](https://docs.bria.ai/image-editing/editing/edit-image.md) uses `instruction` or `structured_instruction` with 1–4 images, one with a mask.

Edit instruction for a packaging variant. “Replace just the lemon cutout in the carton with a pear-shaped window. Reveal the same green soap inside and keep the surrounding print flat.” Check that soap appears through the opening and that no fruit was added.

### Recraft

[API V4.1](https://www.recraft.ai/docs/api-reference/models/recraft-v4-1.md) `recraftv4_1` for 1K raster, `recraftv4_1_vector` for SVG. [Pro, Flash V2](https://www.recraft.ai/docs/api-reference/agents.md) are distinct, Flash raster only. Up to 10,000 characters. Set `size` by listed ratio or dimensions. On generation, [V4 Styles](https://www.recraft.ai/docs/api-reference/models/recraft-v4-styles.md) takes 1–10 style URLs or a style ID. [Palette](https://www.recraft.ai/docs/llms-full.txt) up to 10 RGB colours. Leave older `negative_prompt` (V2/V3) and `text_layout` (V3) out of V4.1.

[Image to image](https://www.recraft.ai/docs/api-reference/tools/image-to-image.md) needs one image, a change prompt and `strength` from 0 (almost identical) to 1 (least similar). No V4 styles or V4.1 Flash V2 there. For a local [masked repair](https://www.recraft.ai/docs/api-reference/tools/inpainting.md) confirm a switch to V3. Use a same-size binary mask, white to change, and up to 1,000 characters.

For a repair-shop icon, vector, square. “Two blunt scissor blades opened just enough to make the white gap between them a sewing needle. Solid dark shapes. Leave the needle eye open at the pivot.” At 24 px check the eye. Inspect the actual paths before reuse.

### Krea

[Krea 3 API](https://www.krea.ai/docs/api-reference/krea/krea-3) takes up to eight ordered `image_urls`. Use `"resolution":"2K"` for native 2K (also 1K or upscaled 4K). Optional `aspect_ratio` includes 4:5, 3:2 and 9:16. [For a local edit](https://www.krea.ai/docs/developers/krea-3/overview) set `"regional_edit":true` with an input. Omit it for a global change such as relighting.

Use up to 24 [regions](https://www.krea.ai/app/api/models/image/krea/krea-3/api). `image_idx` starts at 0 for the target, 1 for the first source. Use top-left and size as fractions of each image. Name a box without spaces and use `@label` in the prompt. Without a label the first box is `@1`. A `note` overrides the prompt there. [Image numbers](https://www.krea.ai/krea-3) name whole inputs.

For a chair and cloth sample in that order, replace these example boxes with the measured ones in `regions`.

`[{"image_idx":0,"x":0.1,"y":0.5,"width":0.8,"height":0.25,"label":"seat"},{"image_idx":1,"x":0.2,"y":0.1,"width":0.4,"height":0.5,"label":"weave"}]`

“Re-cover @seat with @weave, stripes across the narrow dimension, binding #892631. Leave the curved wooden rim inside @seat and the rest of the chair untouched.” Check both the wood **inside** the box and the legs outside it for stray colour.

### Meta Muse Image

[`muse-image-2.0`](https://dev.meta.ai/docs/muse-image) API generation or edits. Name up to ten images `@Image1` etc. Ratio 1:4–4:1, 262,144–4,608,000 px after rounding each edge up to 16. Search and Responses on [Muse 1](https://dev.meta.ai/docs/media-generation) do not establish support on 2.

“Keep the ticket seller and booth of @Image1. Dress the seller in the striped jacket from @Image2, sleeve ends visible on the sill. Keep the brass plate reading ‘CASH’.” Inspect the face and the word independently. Repeat anchors on the next request.

### Kling Image

[Image 4.0 app](https://kling.ai/quickstart/kling-image-4-user-guide), 15,000 input tokens. Up to ten references or ten related outputs in Series. 2K/4K/8K, auto or listed ratios including 3:4, 16:9 and 21:9. The maker advertises up to 2,000 visible characters, font samples and six languages (Chinese, English, Japanese, Korean, Spanish, Portuguese).

Series, 3 frames. “Use the same left-handed baker with a forked eyebrow and a flour-dusted black apron. Across the same counter she weighs a lump of dough, stamps it with her thumb, then weighs the missing scrap.” Check which hand moves and where the thumbprint survives.

### MiniMax H3 Image

[API](https://platform.minimax.io/docs/guides/image-generation.md) `MiniMax-H3-Image` or `MiniMax-H3-Image-Highspeed`. Up to 32,000 characters, roughly the first 4,096 tokens effective without enhancement. Enhanced by default, always enhanced for edits. 1–16 ordered inputs. No mask or alpha. Choose explicit size (655,360–20M pixels within 3:1) or ratio and 1K/2K/4K. Unenhanced generation needs fixed framing.

“Move the worn path in image 1 so it detours around the young tree from image 2. Keep the grass worn down to clay on the outer bend and the fence exactly where it is.” Check the old path disappeared. Use the original for locked pixels.

### Grok Imagine

[Image 2.0](https://docs.grok.com/developers/model-capabilities/images/generation) API `grok-imagine-image-2.0`, 1K or 2K. [Old Quality and Pro IDs](https://docs.grok.com/developers/release-notes) route to 2.0 low. [Edits](https://docs.grok.com/developers/model-capabilities/images/multi-image-editing) take up to five ordered images. First sets default ratio. [Name the source and its job](https://docs.grok.com/developers/model-capabilities/images/prompting-guide) in words.

“Image 1 supplies the chipped porcelain basin and framing. Reproduce the comb from image 2 as a reflection in its still water, two teeth missing. Keep the rim dry.” Check tooth count in the reflection and that no solid comb appears in the basin.

### Microsoft MAI Image

[Foundry preview](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/use-foundry-models-mai) `MAI-Image-2.7` and `MAI-Image-2.7-Flash`. 32K context. Generation at least 768 per custom side. Edits with up to five repeated JPEG/PNG image parts. PNG out. Do not borrow the 2.6 pixel limit.

“Keep the rain gauge in image 1 and raise the water to the third graduation. Curve the surface slightly upward at both walls. Keep every ink mark.” Check the water, then count the ticks.

### Tencent HY Image

[TokenHub](https://cloud.tencent.com/document/product/1823/135745) `hy-image-v3.5`, single-turn edits, sets and transparency. First five inputs kept. Edges 256–8192 and area ≤2048². `hy-image-v3.5-preview` supports multiple turns, area ≤4096². [HunyuanImage 3.0 Instruct](https://huggingface.co/tencent/HunyuanImage-3.0-Instruct) is a separate checkpoint.

“Cut the swallow-shaped hole out of the paper in image 1. Preserve the blue pencil tracing around its edge and return the empty shape as transparent.” Request alpha. Place over a texture to check the hole and surrounding sheet separately.

### Reve

[Reve 2.1](https://blog.reve.com/posts/launching-reve-2.1/) describes 4K, region edits and better type. Invoke [saved references](https://blog.reve.com/posts/introducing-references/) by name after `@`. Native API ID and reference ceiling unknown.

After saving a prop as DeskLamp, “@DeskLamp lights a wall map at night. Its circle of light ends exactly at the ferry crossing. Keep the dent in its shade.” Check which prop came through, then the location of the light.

### Runway Gen-4 Image

[App](https://help.runwayml.com/hc/en-us/articles/37053594806419-Creating-with-Gen-4-Image) 1,000 characters, six ratios, 720p or 1080p. Select up to three [references](https://help.runwayml.com/hc/en-us/articles/40042718905875-Creating-with-Gen-4-Image-References), name them with `@`. Use [positive sentences](https://help.runwayml.com/hc/en-us/articles/35694045317139-Gen-4-Image-Prompting-Guide). [API](https://docs.dev.runwayml.com/api.md) `gen4_image` allows 0–3 `referenceImages`. `gen4_image_turbo` needs 1–3. Each takes `uri` and optional `tag`, 3–16 letters, digits or underscores, letter first. `promptText` ≤1,000 UTF-16 units, `ratio` a pixel pair such as `1080:1440`.

Tag a portrait and a composition sketch in the app. “@keeper leans over the curved railing in @plan. Her gaze follows the spiral down to a shoe on the bottom stair.” Check identity and eyeline separately. To animate on [Gen-4.5](video-generator-snapshot.md#runway), select one approved opening still.

### Adobe Firefly

[Web guide](https://helpx.adobe.com/firefly/web/work-with-images/generate-images/writing-effective-text-prompts.html) asks for a direct description of at least three words. [Web editing](https://helpx.adobe.com/firefly/web/work-with-images/edit-images/edit-an-image-using-text.html) lists 1K/2K and model-dependent reference controls. Check the picker for [Image Model 5](https://blog.adobe.com/en/publish/2026/03/19/adobe-firefly-expands-video-image-creation-with-new-ai-capabilities-custom-models) versus partner models.

“Square stamp for a seed exchange, two peas balanced on opposite ends of one open pod, solid green silhouette on unprinted paper.” Show the mark at thumbnail size. If it needs a caption to read as an exchange, angle the pod like a scale.

### NovelAI Diffusion

[V5 Full / Curated](https://docs.novelai.net/en/image/models/) approximately 1,471 / 703 effective base tokens. Put exclusions in [Undesired Content](https://docs.novelai.net/en/image/undesiredcontent/). For [English lettering](https://docs.novelai.net/en/image/textrendering/) use tags and end the base prompt with `Text:` and the copy. The guides disagree about units for lettering. Check the counter.

`train interior, empty luggage rack, one knitted scarf escaping through a cracked window, hand-lettered luggage tag, text, english text. Text: HOME`

If short copy goes missing, test with Quality Tags disabled.

### Stable Diffusion

[3.5 Large checkpoint](https://huggingface.co/stabilityai/stable-diffusion-3.5-large). CLIP's 77-token window is not a universal ceiling. Training context varies by encoder and the example pipeline sets `max_sequence_length` to 512. Check the actual text encoders, size, sampler and conditioning.

“Sun print of a locksmith's apron. Pale key silhouettes stay inside the two dark pocket shapes. A thin strip of cloth crosses every stem.” If a relationship vanishes, move it ahead of texture and check the tokenizer on that pipeline.

### Z-Image

[Base](https://huggingface.co/Tongyi-MAI/Z-Image) takes negative prompting. [Turbo](https://huggingface.co/Tongyi-MAI/Z-Image-Turbo) does not. [Edit](https://github.com/Tongyi-MAI/Z-Image) is separate. Verify the checkpoint before specifying steps or guidance.

Turbo. “A stone fishmonger’s counter after closing, one fish-shaped gap in a thin layer of melting ice. Overhead, fluorescent light reflected in the exposed stone.” If a fish appears, describe two arcs of crushed ice closing around bare stone.

### Leonardo

[Phoenix 1.0](https://docs.leonardo.ai/docs/phoenix) API `phoenix-v1.0`. One character, content and image-to-image guide each, up to four style references, `negative_prompt`. [Lucid Origin](https://docs.leonardo.ai/docs/lucid-origin) takes a content guide and a style guide. Both 2,000 characters. Dimensions in eights, Phoenix 32–2048, Lucid 16–3840 wide and 16–3616 high.

Phoenix, portrait in character slot, floor plan as content. “Show this gardener kneeling in the path where the two beds meet. The fork of the path frames her face.” Check likeness separately from position.

### HiDream O1

[O1 Image](https://huggingface.co/HiDream-ai/HiDream-O1-Image) checkpoint. Generation, instruction editing and multi-reference personalization with layout or pose controls. Confirm which pipeline is loaded. Dev is a separate variant.

In the edit pipeline, “Close the gap between the two stacks of plates until their rims touch. Leave the lean of the left stack and the plate count on each side intact.” Check contact at just one rim.

### GLM Image

[Z.AI hosted `glm-image`](https://docs.z.ai/guides/image/glm-image) text generation, edges 512–2048 in steps of 32. [Open checkpoint](https://huggingface.co/zai-org/GLM-Image) also describes image edits and multiple subjects. Check the pipeline before promising an edit.

At 1024×1536, “Vertical calendar cover. One black page curls over a second white page. Print ‘31’ on the curl and ‘01’ on the newly exposed corner beneath. Only those two numbers.” Check the page carrying each number.

## Other checkpoints

These are local leads with unknown host parity. Confirm the exact weights, pipeline and accepted input before giving settings.

| Model and operation | Test prompt | Check |
|---|---|---|
| [MOSS-Image Base](https://github.com/OpenMOSS/MOSS-Image/blob/main/USERGUIDE.md), prose, tags or experimental JSON. Centered pixel coordinates in yxyx order, 1–2 MP suggested | “Top strip of a tide chart reads ‘LOW’. Below it, one row of exposed posts gets shorter toward the right.” | Line break and descending order. Do not send Ideogram boxes. |
| [SenseNova U1.6](https://huggingface.co/sensenova/SenseNova-U1.6-8B-MoT), generation and edit | “Add a copper staple across the crack in this bowl. Keep the glaze and both ends of the crack.” | Check both ends before more edits. |
| [Cosmos3 Super Text2Image](https://huggingface.co/nvidia/Cosmos3-Super-Text2Image), generation | “Overhead view of fresh concrete. A bicycle track swerves around a single dry leaf.” | Follow the track through the bend. |
| [BAGEL](https://huggingface.co/ByteDance-Seed/BAGEL-7B-MoT), manipulation | “Fold only the bottom right corner of this menu up to the price. Show the blank reverse.” | Look for duplicated print. |
| [LongCat Image](https://huggingface.co/meituan-longcat/LongCat-Image), quote lettering | “A red classroom eraser leaves one word on the board, ‘STAY’, in chalk.” | Exact text and no extra letters. |

## What to verify in the image

Independent evidence, checked 2026-12-27. [Artificial Analysis](https://artificialanalysis.ai/methodology/image) separates generation and editing in blind human comparisons. [GIE-Bench](https://arxiv.org/abs/2505.11493) measures edit success and preservation separately. [InfoSceneBench](https://arxiv.org/abs/2611.36216) and [UltraText](https://arxiv.org/abs/2610.09823) give reasons to check spelling, association and placement independently. Judge the label on the right item at delivery size.

Two small commercial first-take comparisons ([CellCog](https://cellcog.ai/blog/nano-banana-3-vs-gpt-image-2-6/), [Seeddance](https://www.seeddance.io/blog/nano-banana-3-vs-gpt-image-2-6)) report drift outside small edits and differences in focus. Their inputs, settings and models vary. Compare an untouched patch against the approved source and the inserted object against its neighbours. Correct the smallest failing part. These studies do not rank the best tool for a particular brief.
