# Routing matrix

Use this reference after classifying the diagram and before implementation.

## Decision order

1. **Audience:** external/review deliverables require a structured source.
2. **Text fidelity:** exact labels rule out image generation.
3. **Logic density:** branching and many connectors favor Mermaid or draw.io.
4. **Composition density:** logos, badges, multiple panels, and long annotations favor HTML/SVG.
5. **Handoff:** choose the format the next editor can actually maintain.

## Pipeline comparison

| Pipeline | Best for | Strengths | Limits | Preferred export |
|---|---|---|---|---|
| HTML/CSS/SVG | Layered systems, matrices, executive information graphics | Exact text, responsive layout, brand styling, vector-capable | Requires browser QA; pagination needs care | PDF or SVG plus source |
| Mermaid | Flows, sequences, Gantt, compact C4/topology | Fast structural edits, source-controlled, deterministic labels | Limited pixel control; dense graphs may sprawl | SVG plus `.mmd` |
| draw.io | Complex topology and manually tuned connector layouts | Fine control, familiar visual editing, strong handoff | Verbose XML; automation is less pleasant | SVG/PDF plus `.drawio` |
| Image generation | Moodboards and approximate composition sketches | Fast visual exploration, rich texture | Text errors, pixels, weak editability, inconsistent geometry | PNG clearly labeled “concept” |

## Tie-breakers

- Choose HTML/SVG over Mermaid when visual hierarchy and typography carry as much meaning as connections.
- Choose Mermaid over HTML when the graph topology is the main information.
- Choose draw.io over Mermaid when crossings, ports, or manual routing need persistent control.
- Choose a hybrid HTML/SVG composition when one page contains panels with different internal structures.
- If downstream software is unknown, prefer open text source plus SVG export.

## Fallbacks

- Mermaid becomes unreadable: split into overview and drill-down diagrams, or move to draw.io.
- HTML becomes connector-heavy: embed a bounded SVG graph or create a paired Mermaid detail.
- draw.io editing is unavailable: provide Mermaid if the structure is simple enough; otherwise provide SVG plus a node/edge inventory.
- Image-generated sketch is approved: rebuild the final in a structured pipeline rather than repairing raster text.
