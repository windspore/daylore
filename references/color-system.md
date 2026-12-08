# Color as relationships

[Palette anchors](../assets/palette.json) and [CSS tokens](../assets/tokens.css) are an optional starting point. They are not an allowed-color list, theme requirement, or exact sampled brand colors. Invent scene-specific colors freely. Keep existing functional UI tokens independent.

## Build a local palette

- Pick a dominant hue from the subject, setting or requested art direction (cyan daylight, peach autumn, periwinkle snow, turquoise underwater, cream interior). Choose a broad field where this hue can breathe.
- Choose two related supporting hues or value variants. Keep distant/supporting regions quieter in local contrast than the focal object. Use warm/cool separation when adjacent shapes merge.
- Add a small contrasting accent family, often cream, butter, pink or another warm hue against cool surroundings. Saturated characters can be deeper than the environment; use saturation to direct attention, not evenly across the image.
- Choose shadow by shifting hue and value within the local family. Prefer lavender/cool shade or warm cream over neutral gray/black. No mandatory shadow on flat shapes.
- Preview swatches in their actual spatial proportions. Check grayscale for silhouette recognition and hierarchy. If two broad masses compete, lower the less important one's chroma or contrast; if an object disappears, adjust its adjacency instead of adding a black outline.

Use OKLCH or HSL when helpful; for a supporting ramp start with a small hue shift (roughly 5–30 degrees), a modest lightness step, and lower chroma for quiet/distant regions. These are starting experiments, not thresholds. Convert to sRGB and check gamut/appearance. Hue shifts may be larger when subject demands. Avoid absolute lightness rules across different settings.

## Calibration directions (not mandatory hex values)

| Setting | Dominant / support / accent |
|---|---|
| Clear summer | cyan / lavender and spring green / warm ivory |
| Autumn | pale apricot or blue / ochre and sage / berry or cream |
| Winter | light periwinkle / ice blue and cool lilac / butter or coral |
| Underwater | turquoise / quieter blue-green / coral and ivory |
| Interior | ivory or soft lilac / mint or muted blue / one saturated prop |
| Sunset (requested) | warm peach / soft lilac / butter or deeper teal |

A few large fields usually occupy most of a composition; accents often need only a few percent. A clean simple scene may use 6–12 colors, but a complex object can need more and a sprite fewer. Do not enforce palette counts or percentages as acceptance gates. Inspect relationships, not exact hex match. For coherent series share some semantic colors or value/chroma behavior; do not require every scene to use identical swatches.

When authorized source pixels are available, sample clean interior regions locally, exclude overlays, cluster close colors in perceptual space and record robust medians. The shipped anchors are approximate, not programmatically extracted. Never redistribute reference images without rights. For interface text and controls test actual WCAG contrast; do not use bright decorative colors as automatic text tokens.
