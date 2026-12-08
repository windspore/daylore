# Original pixel creatures

## Build a sprite

1. Choose a grid that supports the requested silhouette, e.g. 16–48 cells per side. Leave 1–3 transparent cells at edges. Align the feet to a consistent baseline.
2. Block out a compact body approximately 55–80% of canvas width and 50–80% of height, using one opaque saturated color. Use a distinctive stepped silhouette (e.g. seed pod with asymmetrical leaf, pebble with a side fin, or folded-paper creature). Vary head/body proportion and appendage shapes. Do not trace an existing mascot or use recognizable branded features.
3. For the minimalist creature archetype, place two simple vertical eyes on one visual row (e.g. 1–2 cells wide, 2–4 high); gap 2–4 cells. Use white on darker bodies, ink on light bodies. Keep face otherwise empty. A slight eye shift or one-cell body pose conveys expression; no detailed mouth, cheeks or outlines by default.
4. Validate at 32px/48px display. If eyes or shape vanish, simplify or enlarge logical features. Check silhouette against the intended environment. Add a solid neutral platform only if needed for separation, not a drop shadow.

Original archetype directions: a notched seed with a single side leaf; a wide pebble with a shallow scalloped base; a folded kite with asymmetric stepped top. They are prompts for new silhouettes, not a request to reproduce any specific commercial creature. Do not require these archetypes; invent the silhouette from the creature’s requested traits.

## Animation state table

| State | Discrete motion | Timing starting point |
|---|---|---|
| Idle | Whole sprite shifts up 1 cell and returns; optional single-frame shape change | 1.6–3s loop |
| Blink | Eyes reduce from 3 cells to 1, then restore | 100–160ms every 3–6s |
| Hop | 1-cell squat, rise 2–4 cells, hold, land | 6 frames, 80–120ms |
| Walk | Alternate two foot clusters, shift x by integer cells | 4 frames, 100–160ms |
| Squash/stretch | Increase width by 1–2 cells, decrease height by 1, preserve baseline | 2–3 frames, brief |

Draw discrete poses or use `steps()` with integer movement at an integer display scale. Do not interpolate a sprite's shape using smooth nonuniform CSS scaling; redraw frames. Keep anchor stable, avoid clipping, and avoid flashing. Use `@media (prefers-reduced-motion: reduce)` to disable decorative motion and show idle frame. Any functional meaning conveyed by animation must also be communicated in text or accessible state. Provide transparent standalone SVG/PNG; don't embed eyes as typography. A mixed scene should layer sprites after environmental grain.
