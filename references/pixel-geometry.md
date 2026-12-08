# Pixel geometry and implementation

## Grid

| Use | Logical grid | Integer export example |
|---|---|---|
| Wide strip | 192×80 | 1152×480 (6×) |
| Hero | 160×90 | 1280×720 (8×) |
| Poster | 160×106 | 960×636 (6×) |
| Social | 160×84 | 1200×630 only by choosing 200×105 at 6×; do not stretch 160×84 |
| Portrait | 90×160 | 720×1280 (8×) |
| Sprite | 16×16 to 32×32 | 128×128 from 16×16 (8×) |

These are illustrative grid sizes, not presets. Choose any dimensions that support subject cues and intended display. Use one logical cell size throughout an asset. At 1000px across a 160-cell poster, a structural pixel is ~6px. This is a visual calibration estimate, not a measurement of reference artwork. A higher-resolution fine texture may be applied after scaling, without changing silhouettes.

## Primitives

- Rectangles: integer x, y, width, height. Avoid strokes centered on half cells. Use SVG `viewBox="0 0 W H"` and `shape-rendering="crispEdges"`; use no diagonal vector segments, curves or gradients for structural forms.
- Profile fill: define ordered integer (x,y) control points. Interpolate y for each integer x, round once, then fill every cell from y(x) to the bottom boundary. Compress runs of equal y into rectangles. For hills, sample at 2–4-cell intervals and hold the height between samples. Use unequal peak spacing and broad plateaus.
- Mountain: combine asymmetric triangular profiles with broad shoulders. For a snow cap, fill an irregular strip from the peak contour down 2–6 cells; cap follows the summit and breaks into short fingers. Clip to silhouette; no continuous white stroke.
- Ellipse-like cluster: at each integer row derive width from the ellipse equation, round to cells and fill a centered horizontal run. Flatten lower rows for clouds and pads. Keep the same grid for all subshapes.
- Atmosphere: choose adjacent flat colors A/B; a boundary y(x)=base+seeded integer jitter of ±1 cell gives a stepped join. Add sparse 1×1 or 2×1 clusters in the 1–3-cell transition zone. Use ordered 4×4 Bayer thresholds only when a softer transition is essential, and taper coverage away from the boundary.
- Detail: prefer connected 2–5-cell clusters. Reserve lone cells for deliberate flower centers, foam, eyes or controlled dither; avoid arbitrary noise on silhouettes. Avoid stair bands that mimic outlines.

## Raster and Canvas

Draw to a W×H logical bitmap. Use `imageSmoothingEnabled=false` on the destination context and draw at integer coordinates with integer scale. For CSS use `image-rendering: pixelated` for pixel sprites; for exact grid display size choose an integer multiple and letterbox/crop. Responsive fluid SVG/PNG display can have fractional cell widths; accept that only as a display compromise, never bake it into the master. Do not stretch aspect ratio. Use transparent PNG for sprites and lossless PNG for structural masters.

Use custom SVG paths/rectangles, Canvas, or the optional [generic grid library](../scripts/pixelgrid.py). It accepts arbitrary hex colors, dimensions and scene geometry; no scene names or fixed palettes. Its polygon routine rasterizes custom vertices at cell centers, producing actual logical cells (not a filter on a finished image). Keep editable layers and test clean PNGs by nearest-neighbor downsample/upsample equality.
