# AI Agent Platform — Diagram brief

| Field | Decision |
|---|---|
| Pattern | Layered stack with a bounded orchestration flow |
| Pipeline | HTML/SVG because the output is review-facing and all labels must remain exact |
| Direction | Top-down layers; left-to-right flow inside orchestration |
| Section sequence | Experience → Agent runtime → Model and tools → Data and governance |
| Color system | Indigo experience; violet runtime; cyan model/tools; emerald data/governance; amber only for review states |
| Groups | Channels, Agent services, Execution, Intelligence, Enterprise data, Control plane |
| Node inventory | Web Copilot; Operations Console; API; Planner; Router; Memory; Tool Runtime; Model Gateway; Search; Code Execution; CRM; Knowledge Base; Observability; Policy Engine |
| States and marks | Solid = production; dashed = planned; amber Review badge = requires approval |
| Visual language | White canvas, flat color, 16px radius, 1px borders, no gradients, system sans-serif, compact executive density |

## Edges and relationships

- Web Copilot → Router — request
- Operations Console → Router — operator request
- API → Router — API request
- Router → Planner — classify and plan
- Planner → Memory — retrieve context
- Planner → Tool Runtime — execute plan
- Tool Runtime → Model Gateway — inference
- Tool Runtime → Search — retrieval
- Tool Runtime → Code Execution — computation
- Search → Knowledge Base — indexed content
- Policy Engine → Router — policy check
- Observability → Agent services — traces and metrics

## Delivery context

- Audience: executive review
- Fidelity: semantic recreation
- Editable source: HTML/SVG
- Export: SVG and PDF
- Target size: 16:9 slide
- Open questions: None
