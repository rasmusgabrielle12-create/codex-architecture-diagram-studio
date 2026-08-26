# Quality gates

Apply the common gates and the selected pipeline gates before handoff.

## Common gates

- Every brief field is present or explicitly marked `TBD`.
- Every visible label matches the node inventory.
- Every node belongs to the intended group and section.
- Every arrow points in the intended direction; each decision branch is labeled.
- Color meanings are consistent and are reinforced by text, icons, or line style.
- Reading order is clear without verbal explanation.
- No text, node, connector, badge, or logo is clipped or overlapping.
- The artifact includes editable source and a recommended export.

## HTML/SVG

- Open without console-breaking errors or missing local assets.
- Render at the delivery viewport and inspect visually.
- Verify print/PDF output if requested.
- Check one narrower viewport unless the canvas is intentionally fixed.
- Preserve text as selectable text in the final export when possible.

## Mermaid

- Parse with the intended Mermaid version.
- Render to SVG and inspect edge routing and line breaks.
- Avoid unsupported syntax and excessively long node labels.

## draw.io

- Open the source in draw.io.
- Verify that objects and labels remain separately editable.
- Check connector attachment after moving a representative node.

## Image generation

- Label the output as a concept sketch.
- Compare composition against the brief, not text fidelity.
- Provide a structured-pipeline rebuild recommendation.

## Handoff note

Report the target size, source format, export format, validation performed, known limitations, and any unresolved `TBD` items.
