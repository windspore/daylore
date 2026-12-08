# Quality control and creative generalization

Inspect actual artifacts, not prose. Use thumbnail, intended-size and clean master views. Check subject recognition independent of palette, dominant mass hierarchy, coherent geometry, restrained detail and original composition. If producing several distinct concepts, compare their thumbnails and silhouettes: substantial differences must survive recoloring or removal of small decorative details. A seed swap is not evidence of generalization.

## Mandatory gates

- No unexpected text, badges, watermarks, logos or bubbles in artwork; no copied branded mascot or proprietary composition.
- Clean programmatic masters use coherent square cells and crisp edges. Generated raster must visually preserve pixel language; report exact-grid uncertainty.
- No generic vector, dense RPG map, arcade HUD, voxel/3D or cinematic aesthetic substituted for the requested language.
- Follow subject and medium: do not force a landscape into an indoor or underwater brief, or rasterize a required editable master.
- No critical functional accessibility failures; validate contrast, keyboard interaction and mobile overflow where relevant.
- Files exist, render, meet intended sizes and have no unapproved dependencies or network calls.

## Drift and recovery

| Failure | Repair |
|---|---|
| Same horizon and objects across unrelated subjects | Redesign silhouette hierarchy and framing; use the subject cues rather than a scene preset |
| Always cyan/lime, regardless of brief | Build a local palette from relationships; test actual adjacency |
| No subject recognition | Recover three key silhouette cues, then add only necessary internal shapes |
| Muddy, neon, excessive contrasts | Restore dominant hue and quieter supporting values; limit strong accents |
| Voxel, glossy, photorealistic, anime, generic vector | Flatten material and shading; rebuild stepped clusters without smooth pixelation filter |
| Repeated hills, stamped clouds, random sparkles | Vary silhouettes and rhythm; remove nonsemantic marks |
| CRT, distressed grain, blurred cells | Remove filter, verify clean master and apply optional fine texture separately |
| UI retro fonts, glassmorphism, unreadable overlays | Restore the existing modern design system, solid surfaces and semantic controls |

Run `python3 scripts/validate.py` for package and authored example integrity. For your own art, use format-specific checks, including exact nearest-neighbor block equality when applicable. Use [rubric](../evals/rubric.md) for visual judgment. Technical checks are not aesthetic scores; live activation and independent visual grading must be reported separately.
