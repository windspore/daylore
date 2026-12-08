<p align="center"><img src="assets/brand/svg/daylore-stacked.svg" alt="Daylore" width="240"></p>

# Daylore

A portable Agent Skill for art-directing original, luminous, minimal pixel-world illustrations and integrating them into modern interfaces. The skill teaches how to construct coherent visual language across arbitrary subjects instead of selecting a preset scene. Version 0.2.0.

## Original studies

| Railway | Reef | Floating library |
|---|---|---|
| ![Railway](assets/examples/railway-textured.png) | ![Reef](assets/examples/reef-textured.png) | ![Floating library](assets/examples/library-textured.png) |

See the [editable sources and design decisions](assets/examples/README.md). These are examples, never required templates.

## What changed in 0.2

The fixed scene renderer, scene-selection CLI and fixed scene palette lists are removed. Agents develop two distinct composition concepts, choose a local palette by relationship, and invent subject-specific shapes. The optional utility handles only drawing mechanics. A requested season, aspect ratio or setting can change without breaking the underlying pixel grammar. Existing frontend design systems remain independent.

## Install

Install with the [skills CLI](https://skills.sh):

```sh
npx skills@latest add windspore/daylore
```

Choose your agent when prompted. For a global installation, use:

```sh
npx skills@latest add windspore/daylore -g
```

To preview the available skill without installing it:

```sh
npx skills@latest add windspore/daylore --list
```

### Manual installation

```sh
git clone https://github.com/windspore/daylore.git ~/.agents/skills/daylore
```

Alternatively, use the local copy instructions below.

Extract the archive and keep the directory named `daylore`. For Codex, use a user-level skill directory (`~/.agents/skills`) or a repository-level `.agents/skills` directory as described in [Codex skills documentation](https://developers.openai.com/codex/skills). Replace an existing version intentionally rather than merging old files:

```sh
mkdir -p ~/.agents/skills
cp -R daylore ~/.agents/skills/
```

For a repository-specific installation, copy the folder into `.agents/skills/` at the repository root instead. Restart the client if necessary. Invoke `$daylore` in Codex or use your client's explicit skill mechanism. Other [Agent Skills specification](https://agentskills.io/specification) clients have their own discovery paths. No API key or Python dependency is required for reading the skill; the optional utilities and example sources use Python 3.9+ standard library. Live client installation was not tested here.

## Try it

- `$daylore` Create a peaceful pixel-art bakery interior with a peach-and-mint palette. Deliver editable SVG, no exterior landscape.
- `$daylore` Art-direct three genuinely distinct compositions for a coastal science museum landing page; don't reuse the same framing.
- `$daylore` Create an original creature inspired by a folded kite. Deliver transparent sprite poses and a reduced-motion fallback.
- `$daylore` Design a quiet snowy observatory wallpaper, using cool lavender and a warm window as the focal accent.

Use image generation when available and appropriate, or bespoke SVG/Canvas/CSS for editable output. If a coding agent wants generic integer-grid drawing support, import `Grid` from `scripts/pixelgrid.py`; it has no color or scene constants. For example, with that folder on the Python module path:

```python
from pixelgrid import Grid
art = Grid(53, 79)
art.layer('background', texture=True).rect(0, 0, 53, 79, '#C7BDF4')
art.layer('custom shape').polygon([(8, 34), (26, 15), (45, 34), (45, 57), (8, 57)], '#FFE8B6')
art.export('my-art', 6, grain=2, seed=11)
```

The example is an API demonstration, not a design prescription. `rect`, `polygon`, `matrix`, `layer`, `svg`, `png` and `export` support arbitrary subject geometry and colors. Polygon input is scan-converted onto the structural grid. Grain is optional and applies only to pixels from texture-enabled layers. Authors may use any other tool instead.

## Architecture

- `SKILL.md`: concise, subject-first creative workflow.
- `references/`: visual grammar, palette relationships, shape construction, geometry, composition, textures, sprites, image generation, frontend integration and QA.
- `assets/`: optional palette anchors, independent artwork studies, and the [Daylore brand kit](assets/brand/README.md).
- `scripts/`: optional generic drawing utilities and package validator.
- `evals/`: routing, generalization and artifact evaluation cases, rubric and validation report.

Run `python3 scripts/validate.py` for offline package checks. Add `--rebuild` to also regenerate and compare all study exports. See [validation results](evals/validation.md) and [rubric](evals/rubric.md). The original studies do not prove independent agent performance or a 90/100 visual score.

## License

Daylore is licensed under the [MIT License](LICENSE). See [licensing notes](LICENSING.md) for third-party attribution.
