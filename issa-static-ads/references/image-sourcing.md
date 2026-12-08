# Sourcing, generating and preparing images

**Standard for every image:** photoreal; clean space where text will go; no text, logos, legible signage or app screens. People must look real and correctly proportioned from any angle. Score every candidate against the vibe spec's image-fit rubric (`visual-dissection.md`).

## 1. Scene brief and story clues

Before any search, write a one-line scene brief: **who** the person is, **where** they are, and **what** they are doing, all taken from the inspo. If the inspo is travel, the person is a traveller; if lifestyle, they live there. Do not shift the category (for example into fashion editorial).

Each photo carries **2 to 3** story clues, never more than 3:

| Clue | Examples |
|---|---|
| Place | Recognisably Thailand: Bangkok skyline, the Chao Phraya, a soi, a street-food stall, a BTS station, the Chiang Mai hills, blurred Thai signage in the background |
| Mobility | Arriving, moving or settling: a backpack, a suitcase, an airport, a scooter, a condo with boxes |
| Phone or laptop | Used naturally during another activity. Never a staged "looking at the app" pose; the screen faces away or is out of frame. |
| Ongoing life | Living there rather than visiting: working in a café, grocery shopping, coffee on a balcony |

**Exclusions.** No passports, visa stamps or documents (they read as stock and imply approval). No tourist clichés as the main subject (temples, longtail boats, elephants). The person remains the subject; clues belong in the setting.

**Gate.** A photo with 0 or 1 clues fails regardless of vibe. If a viewer cannot tell within two seconds that this is Thailand and about travelling or living there, it fails. Example: the same woman in the same arms-up pose reads as "moving to Thailand" on a rooftop with the Bangkok skyline and a backpack or phone, and as "fashion shoot" against plain sky.

Include the scene brief and clue list in search queries and in the Higgsfield prompt.

## 2. Pexels (first source)

Pexels photos are free for advertising use without attribution. Search pages only respond to a real browser, so search in the browser (preferred browser; load its skill first) and work from the photo URLs.

**Search**

- URL: `https://www.pexels.com/search/<query>/?orientation=portrait` (portrait suits both 4:5 and 9:16).
- Run 3 to 6 queries from different angles: the literal scene, the mood, the place ("bangkok cafe laptop"), the person ("woman remote work candid").
- Extract ids and preview URLs with one script call rather than scrolling and screenshotting page by page (snippet below). Shortlist on the grid, then open the best two or three at larger size to judge realism and mood.

**Full-size URL:** `https://images.pexels.com/photos/<id>/pexels-photo-<id>.jpeg`, optionally with `?w=2160` for a lighter file that is still large enough. The URL is public and can go directly to Canva's `upload-asset-from-url`.

**Selection bar.** Score the best 3 to 5. A candidate must match the inspo's saturation, brightness and energy (including pose, gesture and how much of the frame the subject fills), not just its subject matter. A `palette.py compare` score below **75**, or weaker energy, is a fail: move to Higgsfield Soul 2.0 rather than settling for the best weak option.

**Reject**

- Tourist-only signals (camera around the neck, guidebook) unless the inspo uses them. A backpack or suitcase is acceptable as a mobility clue.
- Readable brand names or logos on people or props (small, illegible product marks are acceptable).
- Photos already used in another Issa ad (check the log).
- Stock clichés: thumbs up, pointing at a laptop, handshakes.
- Settings that are not Thailand when the message is about living in Thailand.

**Shortlist grid.** Run in the browser's JavaScript tool on a Pexels search page after scrolling once, then take one screenshot:

```js
const items = [...document.querySelectorAll("article a[href^='/photo/'] img")]
  .slice(0, 24)
  .map(i => ({
    id: (i.closest('a').getAttribute('href').match(/-(\d+)\/?$/) || [])[1],
    src: i.currentSrc || i.src,
  }));
document.body.innerHTML =
  '<div style="display:grid;grid-template-columns:repeat(6,1fr);gap:4px;background:#000">' +
  items.map(x =>
    `<div style="position:relative"><img src="${x.src}" style="width:100%;height:260px;object-fit:cover">` +
    `<span style="position:absolute;top:2px;left:2px;background:#fff;font:12px sans-serif">${x.id}</span></div>`
  ).join('') +
  '</div>';
items.map(x => x.id).join(',');
```

## 3. Pinterest (reference only)

Use Pinterest only to study the target vibe: search it, select two or three pins that capture the mood, light and composition, and describe what they share. Never use a Pinterest image, or a close copy of one, in an ad. Do not upload another person's photo to Higgsfield as a reference without the user's approval. The written description carries the vibe into the prompt.

## 4. Higgsfield Soul 2.0

**Zero-credit route (verified December 2026).** Soul 2.0 is free (0 credits) when run in the Higgsfield app, but the connector charges about 0.12 credits per image and does not offer the free route. Therefore:

1. Do not generate through the connector.
2. Write the prompt and settings; the user runs it in the app (4 images).
3. Retrieve results with the connector's generation history (`show_generations`, type image). Each result has a public URL that goes directly to Canva via `upload-asset-from-url`.
4. Confirm with `transactions` that the Soul V2 lines show 0 credits.

**Credit control.** Use Soul 2.0 only, at no cost. Record the credit balance before the first generation in a session and check it afterwards. If it has dropped, stop and tell the user before generating anything further. Paid features (expand, upscale) are for approved ads only, with notice to the user first.

**Output.** Generate at 4:5 (or Soul's closest ratio, then crop). Produce 2 to 4 variations, score them, and present the best with its score.

**Prompt structure.** One natural paragraph, in this order:

1. **Shot type and camera feel:** "candid iPhone photo", "35mm film photo", "editorial lifestyle photograph, 50 mm lens".
2. **Subject:** age range, appearance, clothing, action, expression. People should resemble Issa's actual clients; vary ethnicity and age across a batch.
3. **Setting:** specific and real ("a small Ari neighbourhood café in Bangkok with plants and a concrete floor", "a condo balcony in Sukhumvit at dusk with the skyline soft behind").
4. **Light and colour:** time of day, light direction, grade ("soft late-afternoon window light, warm neutral grade, gentle film grain").
5. **Composition and empty space:** subject position and clean area ("subject in the lower-right third, calm out-of-focus wall filling the top-left half").
6. **Realism guards:** "natural skin texture, realistic hands, correct anatomy, no text, no logos, no signage with letters, no phone or laptop screens visible".

**Landmarks.** When the inspo places a landmark behind the person, name one famous enough for the model to render correctly and for a viewer to recognise as Thailand within two seconds: Wat Arun, the Grand Palace, the Bangkok skyline with King Power MahaNakhon, the Phi Phi or Railay karsts. Lesser-known landmarks (the Giant Swing, Democracy Monument) render generically or incorrectly; use the Giant Swing only from a real stock photo, never in a prompt. A famous temple as a backdrop is acceptable; the no-temples rule applies to temples as the main subject. Dress people appropriately for the setting (shoulders and knees covered at temples).

**Inspection.** Check every output closely: hands, fingers, ears, teeth, eyes, limbs at the frame edge, warped lines, invented lettering, and invented landmark details (a cross on a Thai spire, extra pillars, incorrect roofs). Crop or regenerate; never present a flawed image.

## 5. The 9:16 version

1. **Reframe first.** Fit the 4:5 photo into 1080 × 1920 with `fades.py fit` and review the crop. It works when the subject survives and the text area keeps clean space inside the safe zone. The command reports the upscale factor; above about 1.5× the image starts to look soft.
2. **Extend if needed.** If the reframe breaks the composition, run Higgsfield expand (outpaint) on the approved image to 9:16, prompting it to continue the scene above and below (more ceiling and wall, more floor or street) without altering the subject. This costs credits: approved ads only, with notice to the user. Check extended areas for seams and invented text.

## 6. Prep: gradients, fades, blur, floor shadow

Canva offers only flat shapes and black transparency, so softer effects are made with `scripts/fades.py` on the user's computer. The cloud workspace cannot download from Pexels or Higgsfield or upload to Canva, so these steps run in that computer's shell, in the campaign's working folder.

**First run.** Copy `scripts/fades.py` into the working folder (`device_commit_files`) and confirm Python and Pillow are installed (`python3 -c "import PIL"`). If Pillow is missing, ask before installing it.

**Separate layers (default).** Transparent PNGs the user can move, soften or delete in Canva. These are effects, not overlays (see `brand-and-layout.md`).

| Command | Output and use |
|---|---|
| `gradient` | Colour to transparent from any edge, with configurable extent and strength. Use behind text at the top of the frame, or along one side as a visual anchor for a QR code or a single large word. Usually white, or a tone sampled from the photo so it blends; black is possible but Canva already supports it. Green gradients only when the inspo uses its brand colour as a gradient (see `brand-and-layout.md` → Colour). |
| `shadow` | Soft ellipse (white or any colour) beneath a person or object: a floor glow that lifts a cut-out off a light background. |

**Baked into the photo.** Only when the effect requires the photo's pixels:

| Command | Output and use |
|---|---|
| `blur` | Progressive blur increasing towards one edge (frosted-glass effect behind a headline), or a uniform blurred band. Also upload the unblurred original. |
| `bake` | Composites gradient layers onto the photo, when the user requests a single image. |

**Utilities.** `fit` (crop and scale to an exact size around a focal point), `guides` (safe-zone and margin check sheet over an exported ad), `sidebyside` (ad beside inspo for the side-by-side gate), `upload` (POST a file to a Canva upload URL). Run `python3 fades.py -h` for all options.

**Strength.** Start at 35 to 55% peak opacity for gradients and a blur radius of 12 to 24 px, review the result, and adjust. Effects should be barely perceptible.
