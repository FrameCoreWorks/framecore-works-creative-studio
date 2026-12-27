# Prompt Format And Continuity Contract

## Purpose

This contract keeps image and video prompt packs portable without pretending that
all generators accept the same fields or share context between requests. It applies
to prompt planning only. It does not select or activate a provider, authorize an
upload, approve cost, or execute generation.

## Resolve The Prompt Surface

Before finalizing a generator-specific prompt, record:

- `target_generator`: the named generator or `unresolved`
- `task_mode`: text-to-image, image-to-image, edit, text-to-video,
  image-to-video, reference input, source-video edit, interpolation, extension or native multishot
- `input_assets`: only the references, frames, clips, masks, or manifests attached
  to that exact request
- `prompt_field_shape`: main prompt plus any fields the selected surface actually
  exposes
- `negative_handling_mode`: `integrated_constraints`, `separate_field`,
  `minimal_exclusions`, or `unresolved`

If the target generator is unresolved, produce a portable prompt contract and mark
generator-specific formatting as pending. Do not invent a schema from memory.

Do not append a universal `Negative Prompt`, `negative_prompt`, or long generic
artifact list by default. Express desired evidence positively first. Use a separate
negative field only when the selected interface exposes one and the current
generator profile confirms it. Artifact-level `negative_constraints` remain a
suppression ledger; they are not automatically a separate provider field.

## Independent Generation Units

Classify every separately generated image, shot, or clip as one of:

- `independent_text_generation`
- `independent_reference_conditioned`
- `frame_chained_i2v`
- `native_extension`
- `native_multishot_single_job`

A separate generation request sees only its current prompt and the inputs attached
to that request. Phrases such as `same character`, `same location`, `as before`, or
`continue the previous shot` do not create strict continuity by themselves.

### Strict Continuity Carriers

For every strict property, identify the **actual approved input that carries it in this request**. Check whether the target can use it that way. The required property, the available binding and the observed match are three separate answers.

- For identity or product, bind the view that actually shows the relevant feature. Use a multi-view sheet as a reference only if the route supports its purpose. For an opening frame take a clean, approved [individual image](../../storyboard-board-architect/references/production-reference-sheets.md). A panel name, grid or verbal description cannot play that role.
- For a source change, bind the source image or clip. For a continuation use the accepted outgoing frame, clip or verified native context. Keep a property reference separate from a start frame. If the target cannot take both, prepare a start image that already includes the required property and get it checked before use.
- For a new series without pictures, write the requested standalone drafts now. Mark the first accepted view needed for later identity as a planned dependency. Bind that same master to each independent job. Add the latest accepted state for changes such as a wet coat where supported. An earlier dry portrait governs identity alone.

Keep a strict requirement strict when a carrier is missing. Request the source and block only the dependent execution. Label the likely drift and use approximate matching only when requested or explicitly accepted. Repeated prose or a seed alone cannot secure a match.

## Standalone Prompt Rule

Every final prompt must be understandable as a standalone request. It may name only
asset aliases that are present in that request's asset manifest. Storyboard
inheritance, start state, end state, and transition notes remain planning metadata
until they are mapped to concrete per-request inputs.

Give each prompt a standalone fenced code block by default. If the user requests bare JSON, test the entire reply as JSON. Omit Markdown and notes. Otherwise keep requested settings and any [reference checklist](presentation-and-interaction.md#prompts-and-references) separate. Distinguish planned inputs from files received.

## QA Observables

Review prompt packs for:

- a resolved or explicitly unresolved generator format
- a task mode that matches the requested operation
- no invented negative-prompt field
- one generation-unit classification per independent request
- a named continuity carrier for every strict lock
- blocked strict requests distinguished from agreed approximate continuity
- standalone wording and manifest-valid asset aliases
- no implied provider, upload, API, cost, or execution permission
