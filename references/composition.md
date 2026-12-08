# Composition and responsive art direction

Treat the following examples as optional starting positions, not required layouts. Choose an original frame and grid based on subject and use. A focal object must have a reason to be present. A blank area is intentional space, not a hole to fill.

| Asset | Grid / aspect | Negative-space plan | Safe zone / object placement |
|---|---|---|---|
| Marketing strip / divider | 192×80, 12:5 | 30–55% main field, shallow horizontal layers | Keep salient objects inside central 60% or art-direct crop |
| Landscape hero | 160×90, 16:9 | Upper 45–65% quiet sky | If content overlays, reserve a 55×35-cell block or place text outside art |
| Onboarding background | 90×160, 9:16 | Top 45–55% clear | Put landscape low; content on solid panel where required |
| Feature illustration | 128×96, 4:3 | 25–45% open field | One object group, not a complete dashboard scene |
| Empty state | 96×72, 4:3 | 45–65% clear | Small original sprite + one environmental clue; no embedded instructions |
| Social card | 200×105, ~1.91:1 | Clear left/top or central area for separately typeset copy | Avoid critical details in outer 10%; text composed afterward |
| Wallpaper | 160×90 or 90×160 | 50%+ quiet | Reserve top/center for clock or icons as appropriate |
| Standalone sprite | 16–32 square | 1–3 transparent cells around body | Baseline consistent across animation frames |

For a simple scene, try one primary focus, a supporting mass and a few smaller groups; vary this if the subject calls for another hierarchy. Asymmetry prevents static clip-art appearance. Use a simple scale hierarchy: distant motifs 2–5 cells, medium 5–12, foreground 10–24. Use 1–3 sizes of related repeated objects, not dozens of unique ones. Verify silhouettes at thumbnail scale.

## Crop math

For a source W×H and viewport w×h with cover, scale s=max(w/W,h/H). The visible source rectangle has width w/s and height h/s. Centering crops (W-w/s)/2 from each horizontal side. A 160×90 hero in a 390×600 viewport shows only ~58.5 logical columns. Keep essential objects inside that region if one asset must serve both; otherwise design a separate portrait layout. Use `object-position` to align a focal point. Never squash or stretch.

Check 1440×900, 768×1024 and 390×844 layouts; use actual container dimensions too. At narrow widths switch to independent portrait assets or change the art placement. Maintain readable controls with no horizontal scrolling. Respect the user's existing layout; these numbers govern art, not application design.

For multiple creative options, change the arrangement of dominant masses, framing and focal scale. Two different seeds, color swaps or object substitutions in the same layout are not distinct concepts. For non-landscape subjects omit horizon altogether if it adds nothing.
