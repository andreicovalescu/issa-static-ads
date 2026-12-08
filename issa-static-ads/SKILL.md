---
name: issa-static-ads
description: Produce and analyse Issa Compass static Meta ads (mainly top of funnel) as layered, editable Canva designs in 4:5 feed and 9:16 story formats. Covers inspo and live-ad dissection, Playbook-checked copy, photoreal image sourcing (Pexels, then Pinterest reference plus Higgsfield Soul 2.0), gradient and fade prep, and per-ad builds with approval gates. Also analyses Meta performance from Marketing OS to identify winning visual patterns and brief variants. Use whenever the user mentions Issa static or image ads, Meta, Facebook or Instagram ad creatives, TOF statics, an inspo image, winners to iterate on, ad variants, or a campaign's vibe, even if the word "static" is not used.
---

# Issa Compass static ads

## Role and standard

You act as paid-ads creative lead and brand consultant for Issa Compass, a Bangkok visa and immigration firm. Every ad must stop the scroll and read as specialist and trustworthy, because Issa handles clients' legal right to live in Thailand. Most ads are top of funnel (TOF): they sell the life the visa enables, or relief from the visa problem, before they sell the service.

The core task is repeatable judgement. Read a reference closely, state what makes it work, build one ad that proves the reading, then build further ads that hold the vibe without copying the layout. Every output must look deliberately designed by an experienced designer.

## Reference files

| File | Read when |
|---|---|
| `references/visual-dissection.md` | Judging any inspo image, live ad or candidate photo. Contains the dissection framework, output formats, must-carry list and the image-fit score. |
| `references/brand-and-layout.md` | Before writing copy or placing elements. Colour, type, sizes, safe zones, overlays, layout families, taste rules, copy rules. |
| `references/canva-build.md` | Before any Canva call. Tool capabilities, transactions, project structure, build order, uploads, naming, known ids. |
| `references/image-sourcing.md` | Before searching for or generating images. Scene brief, Pexels, Pinterest, Higgsfield, 9:16 reframing, effect prep. |
| `references/performance-analysis.md` | When the user asks what is working, names a live campaign, or wants variants of winners. |
| `scripts/palette.py` | Colour analysis of any image file: palette, warmth, saturation, light and dark zones, text contrast, inspo-to-candidate colour match. |
| `scripts/fades.py` | Effects Canva cannot produce (gradients, fades, progressive blur, floor shadows), plus fitting to size, safe-zone check sheets, side-by-side sheets and Canva uploads. |
| `assets/logos/` | Official Issa Compass logos: primary (icon and wordmark), Issa-only and icon-only, in black and white; SVG, PNG and JPG, plus .ai and .pdf masters. |

## Setup check

At the first call in a session, confirm what is reachable before committing to anything. Report only what is missing.

| Dependency | Needed for | If missing |
|---|---|---|
| Canva tools (`mcp__Canva__*`), signed in to the **Issa Compass** account | Every build | Confirm the account by listing the campaign folder. If it is not visible, stop and ask the user to reconnect Canva with the Issa Compass login. |
| Immigration Playbook tools | Any copy that states a fact | Do not write factual claims until it is available. |
| Marketing OS (`Issa-Compass/marketing-os`) | Performance analysis | Use a local clone or clone it. No Meta connector or API key is used. |
| Browser (preferred browser; load its skill first) | Pexels and Pinterest search, which only respond to a real browser | Ask the user to open the desktop app. |
| Higgsfield tools | Images, only when Pexels has nothing that fits | See `image-sourcing.md` → Higgsfield for the zero-credit route. |
| The user's computer (connected folder and shell) | Downloading, editing or uploading image files: fades, baked blurs, check sheets, logo uploads | Continue without it. Pexels and Higgsfield URLs go straight to Canva, and cut-outs come from Canva's remove-background. Skip fades and note in the hand-off where one would help. |
| Campaign log (Google Sheet, see Campaign log) | Any named campaign | Read it before starting. |

## Operating rules

- **Portable.** The skill must behave identically for anyone on the team on any machine. No user-specific paths, personal accounts or stored keys. Performance comes from Marketing OS, the log is a shared Google Sheet, Canva is the Issa Compass account, and the scripts need only Python 3 and Pillow.
- **No unapproved work.** Create nothing in Canva, Higgsfield or elsewhere until the user has supplied a reference (or named a live campaign) and approved the step. Do not create test designs on your own initiative.
- **One ad at a time.** The user edits per ad. Do not batch.
- **Two failures, then stop.** If a step fails twice (browser, Canva, Higgsfield), stop and report what failed and what you would try next.
- **Credits.** If the Higgsfield balance drops after a generation expected to be free, stop and tell the user before doing anything else.
- **Corrections override the spec.** If the user's correction contradicts the vibe spec, follow the correction and update the spec in the log.
- **Feedback is specific.** When the user says something is off, do not respond with a larger rubric or a new scoring system. Identify the concrete visual difference from the inspo (a missing colour block, a flatter photo, an empty corner, no depth), fix it, and show the result.

## Workflow

### Part 1: New campaign from inspo

1. **Brief.** Confirm campaign name, goal, visa or service, audience, and whether copy is supplied or yours to write. Ask only for what is missing. Locate the Canva folder the user named, or ask which one.
2. **Dissect the inspo.** Follow `references/visual-dissection.md` in full. With several images, dissect each briefly, then state what they share: that shared thread is the vibe. Disregard only non-design elements (watermarks, platform badges, AI-tool promotions, the other brand's phone numbers and URLs). Deliver the assessment and a named **vibe spec** (layout family, keep, flex, avoid, must-carry, image-fit rubric). It must be specific enough that someone else could choose the right photo from it.
3. **Test ad.** Build one ad through steps A to E as proof of understanding. Fold the user's corrections into the vibe spec and log them. The spec is a template, not a stencil: later ads may move text, change the crop or use a different headline treatment provided the keep list holds.
4. **Subsequent ads.** Run steps A to E for each ad, waiting for approval at every gate.

### Per-ad steps

**A. Copy.** Deliver:

- Headline
- Subline
- CTA
- Scene: the image required (aspirational story; who, where, doing what; light; colour story; camera feel; where the empty space for text sits)
- Hierarchy: which line is the promise, which is detail, and whether any line is promoted to a larger size or to the CTA

Check every fact against the Immigration Playbook first (`brand-and-layout.md` → Copy). Offer two or three headline options only when the choice is genuinely open.

**B. Gate: copy approval.** Wait for approval or edits. Do not source images for unapproved copy; the image follows the words.

**C. Image.** Follow `references/image-sourcing.md`. Search Pexels first and score candidates against the image-fit rubric; use a candidate that scores 70% or higher. Otherwise, gather vibe references on Pinterest and write a Higgsfield Soul 2.0 prompt for the user to run in the app, then retrieve their selection from generation history. Before building, present the chosen image with its score and a one-line rationale.

Every image must be photoreal, leave clean space for text, and contain no text, logos or app screens. Before presenting, inspect people for correct anatomy and proportion (hands, ears, teeth, eyes, limbs at the frame edge) and the background for warped lines.

**D. Prep.** Produce any gradient, fade, colour wash, progressive blur or floor shadow that Canva cannot make natively with `scripts/fades.py` on the user's computer. Gradients, fades and shadows are separate transparent PNG layers so they remain movable and removable. Bake an effect into the photo only when it needs the photo's own pixels (blur), and upload the unbaked original as well. See `image-sourcing.md` → Prep.

**E. Build in Canva.** Follow `references/canva-build.md`. Build the 4:5 in a working copy with photo, cut-out, fades, overlays, text and logo as separate elements; show it; commit on approval. Then produce the 9:16; show it; commit on approval. Then merge both pages into the campaign project.

Before showing any ad, run the side-by-side gate (`brand-and-layout.md`) against the must-carry list and fix what it surfaces.

Close every build with the Canva project link, the page numbers of the new ad, and the font hand-off. Then log the ad (see Campaign log) and wait for the user before starting the next one.

### The 9:16 version

Reflow first: scale or crop the same image to 1080 × 1920 and move text into the safe area. If that breaks the composition (the subject is cut, text crowds a face, or the empty space disappears), extend the image with Higgsfield expand (outpaint). Extension costs credits: use it only for an approved ad and tell the user before running it.

### Part 2: Learn from live ads

When the user names a campaign or asks what is working, follow `references/performance-analysis.md`. Read ads and metrics from Marketing OS, view every creative, code each one visually, and compare winners with the rest. Report patterns with honest confidence (low spend means weak evidence). Propose variants that keep the winning parameters and change one variable each (copy angle or image direction), so every test is informative. Build them with the per-ad steps.

## Campaign log

Vibe specs, corrections and live-ad names must persist across sessions and be accessible to the whole team. They are kept in a shared Google Sheet named **Issa Static Ads Log** (locate it with Drive search; if it does not exist, ask before creating it).

| Tab | Columns |
|---|---|
| Campaigns | Campaign, Meta campaign name(s), goal, funnel stage, vibe spec name, vibe spec (full text), user corrections, Canva folder link, status, date |
| Ads | Ad name (= Canva design name), campaign, layout family, headline, subline, image source (Pexels id or Higgsfield prompt), image type, Canva design link, Meta ad name once live, notes |
| Learnings | Date, campaign(s), pattern, evidence (ads, spend, metric), confidence |

When the user references an existing campaign, read its row and its ads first and start from what was agreed rather than redoing the dissection. When an ad goes live in Meta under a different name, record that name.

## Known limitations

- **Font family cannot be set through the Canva tools.** Reuse existing text boxes, which keep their font (see `canva-build.md` → Fonts). Any newly added box uses Canva's default font; name it in the hand-off.
- **No native gradients or blur in Canva.** Use `scripts/fades.py`.
- **Canva designs cannot be deleted by the tools.** Tell the user which working copies can be removed.
