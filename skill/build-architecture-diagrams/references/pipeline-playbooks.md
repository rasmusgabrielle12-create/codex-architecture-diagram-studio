# Pipeline playbooks

Read only the section matching the chosen pipeline.

## Contents

- [HTML/CSS/SVG](#htmlcsssvg)
- [Mermaid](#mermaid)
- [draw.io](#drawio)
- [Image generation](#image-generation)

## HTML/CSS/SVG

Use semantic sections and CSS custom properties. Keep content in HTML and use SVG only for relationships or geometry that CSS cannot express cleanly.

- Build the layout with grid for two-dimensional alignment and flex for one-dimensional groups.
- Store colors, spacing, radii, border widths, and type scale as variables.
- Use real text, not text embedded in raster images.
- Use inline SVG with markers for connectors; give each connector a stable semantic class.
- Reserve fixed canvas dimensions only when the target page or slide demands them.
- Provide print styles when PDF export is expected.
- Keep logos as replaceable assets with useful alt text.
- Test at the target viewport and one narrower viewport unless fixed-size delivery was requested.

For layered diagrams, use a two-column section: compact layer label and flexible content panel. Keep groups and nodes in nested grids. Use status colors as accents, not as the sole state indicator.

## Mermaid

Select the smallest diagram grammar that represents the structure:

- `flowchart` for processes and compact system maps;
- `sequenceDiagram` for request/response interactions;
- `C4Context` or `C4Container` only when the renderer supports Mermaid C4 syntax;
- `gantt` for phased schedules;
- `stateDiagram-v2` for state transitions.

Use stable node IDs unrelated to display labels. Quote labels containing punctuation. Label decision edges. Keep direction consistent. If the graph exceeds roughly 25–35 nodes or contains many crossing edges, split it into overview and detail views before attempting styling.

Keep theme customization modest and render to SVG for validation. Do not rely on unsupported experimental syntax without checking the local renderer.

## draw.io

Use draw.io when manual geometry is part of the deliverable.

- Use one page per abstraction level.
- Assign meaningful object names or IDs where possible.
- Keep containers, nodes, labels, and connectors as separate editable objects.
- Snap repeated nodes to a grid and reuse styles.
- Use orthogonal connectors for architecture diagrams unless the visual language requires otherwise.
- Put labels on edges rather than floating near them.
- Export with embedded diagram data when the consumer needs to re-edit the SVG or PNG.

When generating XML directly, prefer uncompressed `<mxGraphModel>` XML for reviewability and validate that draw.io can open it.

## Image generation

Use only for approximate internal concepts or visual direction.

- Keep labels short and keep a separate exact node inventory.
- Limit the number of text-bearing nodes; split dense compositions.
- Prompt for hierarchy, shapes, palette, and whitespace before decorative detail.
- State that typography and labels require reconstruction in a structured tool.
- If the sketch will be shared beyond exploration, rebuild it in HTML/SVG, Mermaid, or draw.io.

Never promise exact Chinese or English text in generated pixels. Never call the output a production-ready editable diagram.
