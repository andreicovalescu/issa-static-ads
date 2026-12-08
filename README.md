# issa-static-ads

A Claude skill for producing and analysing Issa Compass static Meta ads. It builds layered, editable Canva designs in 4:5 feed and 9:16 story formats, with an approval gate at each step.

## What it does

- **New campaigns from inspo.** Dissects reference images, defines a named vibe spec, writes copy checked against the Immigration Playbook, sources photoreal images (Pexels first, Higgsfield Soul 2.0 as fallback), prepares soft effects, and builds each ad in Canva one at a time.
- **Learning from live ads.** Reads Meta performance from Marketing OS, codes every creative on a fixed set of visual fields, identifies winning patterns with stated confidence, and briefs single-variable test variants.

## Repository layout

```
issa-static-ads/              The skill (this folder is what gets packaged)
  SKILL.md                    Entry point: role, setup check, workflow, gates
  references/
    visual-dissection.md      Dissection framework, vibe spec format, image-fit score
    brand-and-layout.md       Colour, type, safe zones, overlays, layout families, taste and copy rules
    canva-build.md            Canva tool usage, build order, uploads, naming, known ids
    image-sourcing.md         Scene brief, Pexels, Pinterest, Higgsfield, 9:16 reframe, effect prep
    performance-analysis.md   Marketing OS data, winner classification, coding sheet, report format
  scripts/
    fades.py                  Gradients, shadows, blur, fit, safe-zone guides, side-by-side, Canva upload
    palette.py                Palette, zones, contrast and colour-match scoring
  assets/logos/               Official Issa Compass logo files
  evals/                      Test cases for the three core flows
build.sh                      Packages the skill as dist/issa-static-ads.skill
```

## Requirements

| Dependency | Purpose |
|---|---|
| Canva connector (Issa Compass account) | All builds |
| Immigration Playbook connector | Fact-checking copy |
| `Issa-Compass/marketing-os` repository | Performance analysis |
| Browser (Claude desktop app or Claude in Chrome) | Pexels and Pinterest search |
| Higgsfield connector | Image generation fallback and history retrieval |
| Python 3 with Pillow | `scripts/` |
| Shared Google Sheet "Issa Static Ads Log" | Campaign memory |

## Packaging

```sh
./build.sh
```

This writes `dist/issa-static-ads.skill`, which can be uploaded to Claude as a skill.

## Editing

`SKILL.md` stays short and routes to the reference files; put detailed rules in the relevant reference file. Update the Known ids table in `references/canva-build.md` whenever a logo or base design is uploaded or changed.
