# Artifact evaluation rubric

Score each dimension as 0–100% of its weight, with these anchors: excellent 100%, acceptable 70%, unacceptable 0%; interpolate with evidence. Sum to 100. Passing target ≥90 and no mandatory gate failure. A rating must refer to actual output files/screenshots and specific observed evidence. Do not score missing outputs as passing; mark unexecuted cases separately.

| Criterion | Weight | Excellent | Acceptable | Unacceptable |
|---|---:|---|---|---|
| Visual-language fidelity | 30 | Immediately reads as luminous, minimal pixel-world poster; calm visual rhythm, subject-appropriate setting | Recognizable style but slightly game-like or busy | Generic vector, RPG, arcade, voxel, cinematic or photorealistic art |
| Color relationships | 15 | Coherent scene-specific value/chroma and warm/cool relationships; appropriate accents; pale distance | Minor palette deviation but roles and hierarchy intact | Muddy dark colors, arbitrary rainbow or flat equal saturation |
| Pixel geometry | 15 | One square grid; deliberate stepped silhouettes; crisp edges | Mostly consistent with a minor display-scale issue | Mixed grid, smoothing, blurred or filtered vectors |
| Composition and negative space | 15 | Broad uninterrupted fields, clear focus and crop-safe grouping | Slightly crowded or overly centered but functional | Clutter, no clear hierarchy, crop destroys focal point |
| Texture fidelity | 10 | Clean when appropriate; subtle grain subordinate to form | Slight excess or absence of intended finish | Heavy noise, CRT, distressed surface, textured sprites |
| Originality and consistency | 10 | Original subject-specific layout and silhouette; variants differ in large massing, not just seed or palette | Familiar subject but original layout, minor inconsistencies | Copied branded art or incoherent mix of styles |
| Technical quality | 5 | Valid files, intended dimensions, accessible UI, working exports | Minor non-blocking issue with disclosure | Broken output, inaccessible controls, unusable files |

Mandatory failures: unwanted text/logos/badges in environmental artwork; forcing an unrelated preset or ignoring requested subject/medium; broken structural grid in master; recognizable copied branding; generic illustration aesthetic or major drift; critical functional accessibility failure. For explicit no-skill negative tests, judge correct routing separately, not artistic score.

## Protocol

1. Use a clean isolated task workspace with the same model, tools, permissions and prompt for both conditions (skill installed / not installed). No shared history. For explicit invocation, run only skill condition; for comparison use neutral prompts with no skill mention.
2. Record model/version, client, tool availability, prompt, seed if relevant, actual skill activation evidence (not assumed from answer), generated file paths, screenshots, and runtime errors. Repeat at least 3 times per positive case when feasible. Separate image-tool and code-only tracks.
3. Run deterministic checks: files exist, correct format/dimensions, palette and grid for clean programmatic outputs, no text SVG nodes in art, screenshot overflow and broken assets for web. Do not falsely require exact palette for raster AI tools. Record qualitative gates and evidence from rendered outputs.
4. Blind visual reviewers to condition when possible; score independently then reconcile. Use `result.schema.json` for consistent storage. Report scores and gate failures per case, activation precision/recall, and paired improvement (mean score difference and spread). Do not claim statistical significance from a small sample.
5. Review failures, change the relevant instruction, then rerun held-out unusual-subject and negative routing cases. Do not tune only against bundled examples.

The included validator covers deterministic authored examples and generic utility behavior, not agent behavior. End-to-end activation, image-generation output quality and the ≥90 target require a live agent benchmark.

For generalization cases compare outputs with bundled study thumbnails and with each other. Judge whether major shape placement, dominant region and framing differ after mentally removing color and small decoration. Check that a requested non-daylight palette is not silently replaced with standard cyan/lime. Keep held-out cases separate from the example studies.
