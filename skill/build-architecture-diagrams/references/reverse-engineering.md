# Reverse-engineering a reference diagram

Use this workflow for screenshots, scans, slide exports, or existing diagrams that must be recreated.

## Evidence pass

1. Inspect the image at its original resolution when possible.
2. Record canvas ratio, orientation, margins, and reading order.
3. Separate structural evidence from decoration:
   - sections, groups, nodes, edges, and branch labels;
   - color, icons, typography, borders, and spacing.
4. Transcribe labels exactly. Preserve visible capitalization and punctuation.
5. Mark uncertain text with an explicit confidence note; never “repair” it silently.
6. Identify repeated components and infer a reusable layout rule only when repetition supports it.

## Reconstruction order

Rebuild in this sequence:

1. page frame and layout grid;
2. major sections;
3. groups and containers;
4. nodes and exact labels;
5. edges and branch annotations;
6. state marks, logos, and badges;
7. visual polish.

## Fidelity levels

- **Semantic recreation:** preserve information and relationships; allow a new visual system.
- **Layout recreation:** preserve information, hierarchy, approximate positions, and grouping.
- **Visual facsimile:** preserve typography, color, spacing, geometry, and marks as closely as source quality permits.

State which level is being delivered. For low-resolution sources, semantic recreation is safer than pretending to provide a facsimile.

## Verification

Compare the source and render side by side. Check node count, section count, edge directions, labels, states, and aspect ratio before comparing decorative details.
