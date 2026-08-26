---
name: build-architecture-diagrams
description: Plan, reverse-engineer, create, and refine architecture diagrams, flowcharts, layered system maps, timelines, swimlanes, topology/C4 views, matrices, and dense information graphics. Use when Codex needs to turn a written system description or reference image into an accurate diagram; recreate or improve an existing structural diagram; choose between HTML/SVG, Mermaid, draw.io, or image generation; or deliver an editable diagram for reviews, proposals, presentations, or clients.
---

# Build Architecture Diagrams

Produce diagrams by routing each request to the right representation before drawing. Optimize for semantic accuracy, editability, and audience fitness; treat visual polish as a controlled second pass.

## Core workflow

Follow this order:

1. Inspect the source and delivery context.
2. Classify the diagram pattern.
3. Route to a production pipeline.
4. Build the nine-field diagram brief.
5. Produce the artifact.
6. Render or validate it and report risks.

Do not jump directly to image generation. Do not infer unreadable labels from a reference image.

## 1. Inspect the source

Identify:

- source type: written requirements, reference image, existing code, or mixed input;
- audience: internal exploration, engineering collaboration, executive review, or client delivery;
- required fidelity: exact labels, approximate concept, or visual inspiration;
- deliverable constraints: editable source, vector export, embedding target, dimensions, brand assets, and language.

When the audience is unknown, default to a review-safe structured pipeline and state the assumption. Ask a blocking question only when an unreadable label, missing branch condition, required brand asset, or delivery format would materially change the artifact.

For reference images, read [references/reverse-engineering.md](references/reverse-engineering.md) before recreating the diagram.

## 2. Classify the diagram pattern

Choose the primary pattern and note any secondary pattern:

| Observable structure | Primary pattern |
|---|---|
| Horizontal or vertical bands with one color family per band | Layered stack |
| Boxes and arrows with order, branches, or decisions | Flow / pipeline |
| Time or phase columns with parallel bars | Timeline / swimlane |
| Dense multi-panel composition with badges, logos, or attribution | Composite infographic |
| One core surrounded by related capabilities | Hub-and-spoke |
| System-to-system connections without a dominant hierarchy | Topology / C4 |
| Row-column intersections carrying content | Matrix |

If two patterns genuinely compete, select one as the layout spine and use the other only inside bounded sections.

## 3. Route to a production pipeline

Use this default routing:

| Need | Default pipeline |
|---|---|
| Review/client layered architecture or dense information graphic | HTML/CSS with SVG where needed |
| Branching process, sequence, or compact topology | Mermaid |
| Complex topology, manual connector control, or handoff to designers | draw.io |
| Timeline/swimlane | HTML table/grid or Mermaid Gantt |
| Matrix | HTML table |
| Internal moodboard or disposable concept sketch | Image generation |

Apply these gates:

- Require exact text, editable output, vector export, or external delivery: use HTML/SVG, Mermaid, or draw.io.
- Require branching logic: use Mermaid or draw.io.
- Require dense labels, logos, badges, or signatures: use HTML/SVG.
- Use image generation only when approximate text and non-editable pixels are acceptable.

Read [references/routing-matrix.md](references/routing-matrix.md) when the choice is ambiguous or a fallback is needed.

## 4. Build the nine-field diagram brief

Complete all fields before production. Copy [assets/diagram-brief-template.md](assets/diagram-brief-template.md) when a standalone brief is useful.

1. **Pattern** — primary and secondary diagram patterns.
2. **Pipeline** — chosen format and reason.
3. **Direction** — top-down, left-to-right, radial, or time-based.
4. **Section sequence** — ordered layers, stages, or panels.
5. **Color system** — semantic color roles and contrast rules.
6. **Groups** — containers and their titles.
7. **Node inventory** — exact text for every smallest unit.
8. **States and marks** — live, planned, highlighted, numbered, logo, or ownership states.
9. **Visual language** — typography, spacing, borders, corners, background, shadows, and density.

Use `TBD — source unreadable` or `TBD — user decision` instead of inventing content. For large diagrams, keep the brief in a file and run:

```bash
python scripts/validate_diagram_brief.py path/to/diagram-brief.md
```

## 5. Produce the artifact

Read only the matching section in [references/pipeline-playbooks.md](references/pipeline-playbooks.md), then create the editable source artifact.

- For HTML/SVG, start from [assets/layered-architecture-template.html](assets/layered-architecture-template.html) when appropriate.
- For Mermaid, start from [assets/flowchart-template.mmd](assets/flowchart-template.mmd).
- For draw.io, produce valid uncompressed `.drawio` XML or use an available draw.io integration; keep labels separate from connector geometry.
- For image generation, generate a composition sketch and retain the exact node inventory separately. Never present it as a text-accurate final.

Preserve user labels exactly, including casing, punctuation, and language. Use semantic grouping before decorative styling. Prefer fewer visual encodings with consistent meaning.

## 6. Validate and hand off

Read [references/quality-gates.md](references/quality-gates.md). At minimum:

- compare every rendered label against the node inventory;
- verify connector direction and branch labels;
- test the intended viewport or page size;
- check contrast, overlaps, clipping, alignment, and reading order;
- preserve editable source and identify the recommended export format.

For HTML, render at the target dimensions and visually inspect the result. For Mermaid or draw.io, parse or render the source when a renderer is available. Iterate until the artifact passes the relevant gates.

## Response contract

Lead with the completed artifact or a link to it. Then summarize:

1. classification;
2. pipeline and rationale;
3. brief decisions or unresolved `TBD` items;
4. validation performed;
5. pipeline-specific risk and fallback.

Keep intermediate reasoning compact. If the user explicitly asks to approve the brief before production, stop after the brief; otherwise complete the artifact in the same task whenever the source is sufficient.

## Non-negotiable rules

- Do not use image generation for client, review, or proposal deliverables that contain important text.
- Do not invent, silently normalize, or omit node labels.
- Do not force complex branching into a decorative composition.
- Do not call a raster artifact editable.
- Do not hand off an unrendered visual artifact when rendering or parsing is available.
