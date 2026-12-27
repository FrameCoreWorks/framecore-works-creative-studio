# Exact layers in video

Generated video is good at light, space, material and motion; it cannot be trusted to keep a logo, a price or an interface exact from frame to frame. When a film mixes generated shots with brand material, decide for each element who owns it before anything is generated.

| Element | Exact owner | What generation may add |
| --- | --- | --- |
| Logo and wordmark | The supplied vector or raster, or a wordmark set as outlines ([`svg_wordmark.py`](../../static-graphic-design-creator/scripts/svg_wordmark.py)) | Depth, light or material around it |
| Text that must be read: supers, prices, dates, claims, legal lines | A real font set in the edit or the motion layer | The scene behind it |
| Interface and real interactions | A screen capture or a faithful layered rebuild | The space outside the screen |
| Product and packaging | The supplied photo or footage, or a verified product layer | Light, staging and movement around it |
| Numbers and claims | Approved text from the copy pack | Nothing |
| An organic or spatial transformation | Generation, when it adds something code cannot | The transformation itself, inspected at both ends |

## Give the interaction to the prompt

If the product must appear in a generated demonstration, bind the approved view where supported. Direct the shape, visible cue, gesture and response. Reserve only the protected detail for replacement. If the entire product must be exact through motion, start from real footage or an approved composite plan. Tell the user which parts the generated shot can supply. Incidental lettering can be part of the set if its exact wording is immaterial.

**Sliding-door reveal.** The approved emblem is enamel fixed to the left door. The right door slides behind it. Keep the seam, light and moving shadow in the prompt.

> Fixed street-level view of two pale shop doors. The left door stays put, a blank enamel oval just above its handle. The right door slips behind it. Sunlight through the gap widens across the floor. A passerby's shadow crosses the oval and clears it. Hold the open doorway.

Track the supplied mark to the oval. Carry the shadow over it. Inspect both ends, the frame where the shadow bisects the mark and the final legible hold. If the brief requires the generator alone to reveal a mark, supply the best supported reference or endpoint route, identify the risk and test every visible frame. Do not promise path fidelity.

## Rules

- **Map the protected moments first.** List every interval where a logo, text, interface or product must be exact and the layer that owns it. A start image guides the first frame's appearance; it does not hold the logo for every frame after it.
- **Remove what the generator damaged.** If a generated shot contains a wrong logo, garbled text or a changed product, cover or remove it. A correct logo laid over a wrong one leaves both visible as soon as anything moves.
- **Exact layers belong to the shot.** They are lit, masked, occluded and moved with it, not stuck on top.
- **Leave it out when covering fails.** If the damaged element cannot be covered cleanly, generate the plate without it and build those moments in code (Motion Graphics (FrameMotion plugin, `framemotion`)) or in the edit.
- **Check the export, not the plan.** Compare the composite with the source: spelling, geometry, colour, the readable hold and the final frame.

For stills the same split is the [exact-copy route](../../pipeline-core/references/text-image-generation-policy.md).
