---
name: daylore
description: Art-direct and create original bright, peaceful pixel-world illustrations, stepped landscapes, expressive pixel creatures, decorative brand artwork and modern interfaces with pixel-world storytelling. Use when the user requests this specific colorful, sparse, poster-like pixel aesthetic or explicitly invokes the skill. Do not activate for ordinary UI design, generic pixel art, dark arcade art, voxel art or photorealism without a request for this visual language.
license: MIT
metadata:
  version: '0.2.0'
---
# Daylore

Create new artwork, not variations of a supplied template. Treat the skill as an artistic language, not a scene generator. The subject, composition, local palette, grid dimensions, scale, setting and medium are creative decisions derived from the brief. A requested style override takes precedence; explain material departures rather than silently reverting to a meadow.

## Keep the language; invent the scene

- Build readable, intentional square-pixel clusters and stepped contours on a coherent structural grid. Fine surface texture is independent. Never pixelate a finished smooth illustration as a shortcut.
- Prioritize a few large fields, asymmetrical massing, clear silhouettes, quiet areas and deliberate accents. Let the subject determine layout; no mandatory horizon, cloud, grass band, mountain or character.
- Use luminous, inviting color relationships: a dominant field, related neighboring hues, quieter supporting masses and small contrasting accents. Default daylight anchors are cyan, lavender, lime and ivory, not a required palette. Translate these relationships to the requested setting, season or material.
- Simplify distance by reducing contrast and detail. Use overlaps, value grouping and scale rather than blur, cinematic light or complex shading. Interior and standalone art need no distant scenery.
- Make each object recognizable through its own silhouette and a few meaningful details. Design original shapes; avoid tracing recognizable branded art, mascot or layout. Keep the functional UI separate from illustration.

## Creative workflow (mandatory)

1. Read the brief and relevant project context. Determine subject, audience, aspect ratio, focal intent, viewing size, medium, safe areas and any explicitly requested departures. Read [visual system](references/visual-system.md) and [color system](references/color-system.md).
2. Develop at least two materially different thumbnail concepts mentally or as small sketches: change viewpoint/framing, focal placement or large mass geometry, not just seed or colors. Choose the one that best serves the brief; for multiple requested options preserve these differences. Identify three subject-specific shape cues, a dominant field and a deliberate quiet region. Do not present planning instead of the artifact.
3. Choose a logical grid that fits the smallest meaningful shape at the delivery size. Build a local palette by role and test adjacency; use [palette anchors](assets/palette.json) only if helpful. Record design intent in the editable source or delivery notes, not inside the artwork.
4. Select a production route by output requirements: image generation when a raster illustration is suitable and a tool is available; bespoke SVG/Canvas/pixel matrix when editability or deterministic geometry matters; modern frontend plus independent art layers for a website. Never substitute a rendered screenshot for required editable UI. There is no preset renderer. Optional [grid primitives](scripts/pixelgrid.py) accept any dimensions, colors and geometry; they contain no aesthetic or subject decisions.
5. Author the selected composition from scratch. Draw big shapes before internal detail; vary cluster size, run lengths and spacing intentionally. Read only the relevant technical references below. If using image generation, specify the actual scene and inspect the output; if coding, render the custom implementation.
6. Inspect at thumbnail and target scale. Ask whether the scene would still be recognizable without its palette, and whether its composition differs from example art. Remove unmotivated marks, correct silhouette or value grouping, and add optional texture only after the clean geometry works. Iterate visibly on major defects when feasible.
7. Verify requested format, dimensions, crop, grid, provenance, and accessibility where applicable. Deliver the actual artifact and editable master when requested. Disclose unperformed checks. Do not claim a visual score or live activation result without evidence.

## Load on demand

| Need | Reference |
|---|---|
| Adapt a subject or art direction | [Visual system](references/visual-system.md), [color system](references/color-system.md) |
| Invent environmental and object forms | [Shape grammar](references/environments.md), [pixel geometry](references/pixel-geometry.md) |
| Compose, crop or art-direct multiple formats | [Composition](references/composition.md) |
| Surface finish | [Textures](references/textures.md) |
| Creatures, poses or animation | [Sprites](references/sprites.md) |
| Raster generation | [Image generation](references/image-generation.md) |
| Web / app integration | [Frontend integration](references/frontend-integration.md) |
| Inspect and evaluate | [Quality control](references/quality-control.md), [evaluation rubric](evals/rubric.md) |

Examples are optional, independent calibration artifacts, not starting scenes or mandatory references. See [examples](assets/examples/README.md) only after selecting a concept or when the user requests a demonstration. Do not copy their composition or require their palette. No internet or proprietary service is required for the code route.

## Recovery and completion

- Template-looking: discard the default layer order; redesign the dominant mass, change the focal scale and develop subject-specific silhouettes. Do not just vary a seed.
- Same palette every time: choose a local anchor hue from the actual setting and construct compatible supporting values and accents.
- RPG/arcade/voxel/glossy: remove grids, HUD, dense texture, black outlines and realistic material lighting; recover broad poster masses.
- Generic vector or blurry pixels: rebuild clusters on a square grid or request a cleaner generated image. Do not claim exact grid compliance for unchecked raster generation.
- Crowded: remove unrelated clusters; preserve purposeful scale cues and one quiet region. Avoid text, badges, watermarks, bubbles and copied branding in art.
- Unreadable interface: restore semantic HTML, actual text and tested solid contrast surfaces; verify narrow layouts and reduced motion.

Finish only with a subject-specific original artifact that meets the requested medium and constraints, rendered and inspected where possible. Report any remaining defects instead of treating the example library as proof of quality.
