# Texture: finish, not geometry

The inspiration's public images show fine paper/weave-like variation and occasional horizontal streaks. These are visual observations, not verified knowledge of the original production method. Structural cells stay crisp. Work in sRGB, keep a clean master, export texture as a deliberate separate variant.

| Mode | Use | Rule |
|---|---|---|
| Clean | Editable SVG, UI-adjacent illustrations | Exact palette, no noise, no filters |
| Paper | Environmental PNG/poster | Add seeded zero-centered monochrome RGB offset, typically ±2–4 levels (8-bit), after integer upscale |
| Woven | Optional large poster | Combine tiny ±1–2-level periodic row/column variation with paper noise; avoid obvious regular checkerboard |
| Horizontal | Open sea/sky | Sparse faint horizontal streaks, 1 output-pixel tall, low amplitude, no repeated CRT banding |
| Sprite | Characters, icons | No environmental grain, no shadows baked outside silhouette |

A simple reproducible texture: for each output pixel, derive a deterministic hash from x, y, seed. Add `((hash % 7)-3)` equally to RGB channels; clamp 0–255. For woven add ±1 periodic variations on selected rows/columns. Preserve alpha. Optional streaks can use a hash of y and floor(x/24); add 1–2 only on a few rows. Do not smooth or alter geometry, introduce chromatic noise, or tile a visibly repeated texture. Texture amplitude should be tiny relative to color separation, and texture must disappear in thumbnail view. Mask it away from characters and text. Compare clean and textured variants at 100%; if grain is the first thing noticed, reduce amplitude or remove it.

The optional grid library can apply bounded deterministic grain to explicitly designated texture layers only; for other stacks implement the same generic operation. Keep clean exports as masters. Apply environmental grain before clean sprite/UI layers. Never use an unlicensed texture photograph or heavy live SVG turbulence.
