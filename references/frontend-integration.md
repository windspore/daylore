# Modern frontend integration

The illustrations are not the application's design system. First inspect its components, tokens, navigation, spacing and accessibility conventions. Preserve them unless the user asks to redesign. Use pixel-world art in hero areas, onboarding, empty states, feature cards, achievement storytelling and dividers. Keep primary actions, labels and status accessible in real HTML.

## Layer architecture

Use a section with its layout in normal flow. Add a decorative `picture`/`img` or SVG behind/alongside content. Put independent sprites in a positioned overlay with `pointer-events:none` only when noninteractive. Keep buttons and content above or outside artwork. Use `alt=""` for purely decorative images and meaningful alt for images conveying information; avoid duplicating nearby labels. Keep text outside the artwork. Do not make controls pixel-font or retro-styled by default. Avoid glassmorphism, pixel borders everywhere, excessive rounded decorative cards and animated clutter.

```html
<section class="hero">
  <div class="hero-copy"><h1>Learn at your own pace.</h1><p>Build a steady routine.</p><a href="#features">Explore features</a></div>
  <picture class="hero-art"><img src="custom-art.svg" width="960" height="540" alt=""></picture>
</section>
```

```css
.hero { display:grid; grid-template-columns: 1fr 1fr; gap:2rem; align-items:center; }
.hero-art img { display:block; width:100%; height:auto; }
.hero a:focus-visible { outline:3px solid #326fdf; outline-offset:4px; }
@media(max-width:700px) { .hero {grid-template-columns:1fr;} }
@media(prefers-reduced-motion:reduce) { .decorative-sprite { animation:none; transform:none; } }
```

For cover backgrounds use composition crop math; prefer art-directed `<source media>` variants to arbitrary object cropping. `image-rendering: pixelated` is suitable for clean raster sprites; exact cells require integer scaling. Textured raster environmental art may need normal image interpolation at fluid display sizes to avoid aliasing grain; preserve a clean structural master. Keep responsive layout and text zoom independent of raster dimensions. Reserve width/height or aspect-ratio to prevent layout shift. Lazy-load below-fold art; don't lazy-load critical hero image. Export optimized PNG/WebP as appropriate and keep source SVG; measure sizes rather than choosing a large image blindly. Avoid remote asset requests and fonts unless already approved.

## Accessibility and browser checks

Aim for WCAG 2.2 AA: text contrast 4.5:1 for normal text, 3:1 for large text; meaningful non-text controls 3:1 where applicable. Verify contrast against actual surfaces, not a sample of a textured image. Use semantic headings, landmarks, real links/buttons, clear keyboard focus, readable font sizes, sensible touch targets, and reduced motion. At mobile sizes and 200% text zoom ensure no clipped controls and horizontal overflow. Test keyboard navigation, zoom, contrast, image loading and motion preference. Do not claim a complete accessibility audit from a screenshot alone.

The included examples contain editable original illustrations. Create a bespoke UI in the user's existing stack rather than importing a template. Use the code above only as a generic integration pattern.
