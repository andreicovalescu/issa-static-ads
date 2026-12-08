# Building in Canva

Every ad must be editable without rebuilding: the user must be able to move the headline, swap the photo or delete an overlay. An ad is therefore never a single flattened image. The photo, each cut-out, each fade, each overlay shape, each text box and the logo are separate elements.

## Tool capabilities

**Supported** (all as operations inside an open transaction in `edit-design`):

- Place images (`insert_fill`, with position and size)
- Add vector shapes (`insert_shape`)
- Move, resize, crop, group, recolour, set opacity
- Layer elements (send to front or back only)
- Replace text; format text (size, bold or normal, italic, underline, colour, alignment, line height)
- Add pages with a custom size (`add_page`)

**Not supported:**

| Limitation | Workaround |
|---|---|
| Setting a font family | Reuse existing text boxes (see Fonts). Name any new box in the font hand-off. |
| Renaming an existing page | Build in working copies and merge (see Projects). |
| Gradient fills, blur | Make them as PNGs with `scripts/fades.py`. |
| Open stroke-only paths (lines, ribbons) render incorrectly | Draw ribbons and swooshes as closed, filled band shapes. |
| Recolouring image elements (logos) | Use the logo file whose colour suits the background (white on dark green or dark photos). |
| Shapes shorter than about 8 px | For a hairline divider, use an 8 px tall box containing a thin path in a 100 × 8 view box. |

**Transactions.** `read-design` with `open_transaction: true` returns the `transaction_id`, page ids and element locator ids. `edit-design` with `finalize: "keep_open"` applies operations and returns a thumbnail. Show the thumbnail to the user and call `edit-design` with `finalize: "commit"` only after approval. Nothing is saved before commit, so the design link shows the previous state until then; say so when sharing the link.

## Fonts

`replace_text` preserves a text box's font; `add_text` creates a box in Canva's default font. Every ad therefore starts from a copy of a design whose text boxes are already set in the intended font, and those boxes are reused: one each for the hero word, kicker, subline and CTA. Delete boxes that are not needed. If an additional box is unavoidable, flag it in the hand-off as default font.

## Projects, pages and order of work

Each campaign is one Canva project in the folder the user specifies, titled `<Campaign> | <Layout family>`. Each ad adds a 4:5 page and a 9:16 page to it.

Text boxes cannot move between pages and pages cannot be renamed, so each ad is built in its own working copy and then merged into the project:

1. **Create the working copy.** `copy-design` the source: for the first ad, the base design (see Known ids); for later ads, the campaign's last approved 4:5 page (via `page_numbers`). Set the title with `update_title` to `<Campaign> | <NN> <hook>` and file it in the campaign folder.
2. **Build the 4:5** (steps below). Show it. **Gate:** commit only on approval.
3. **Build the 9:16.** `copy-design` the approved working copy and `resize-design` it to 1080 × 1920 (fonts carry over). Open a transaction, refit the photo and cut-out, and move text into the safe area. Show it. **Gate:** commit only on approval.
4. **Merge.** Use `merge-designs` with `modify_existing_design` on the campaign project to append the 4:5 page, then the 9:16 page. For the first ad, the 4:5 working copy can become the project: retitle it `<Campaign> | <Layout family>` and insert the 9:16 after page 1. Merging requires explicit approval; ask once for both pages. Tell the user which working copies can now be deleted.
5. **Hand off** the project link and the page numbers of the new ad.

## Build steps: 4:5

1. **Open.** `read-design` on the working copy with `open_transaction: true` and `fields: ["design_content", "page_metadata", "thumbnails"]`.
2. **Clear.** Delete everything not being reused (old photo, background shape, surplus text). Keep the required text boxes, the logo element, and any card or pill shape that can serve as an overlay (the base design includes a white rounded card and a pill).
3. **Photo.** `insert_fill` the photo asset at `left: 0`, `width: 1080`, a negative `top` to set the framing, and the height that preserves its aspect ratio. The overflow beyond the page is the crop.
4. **Cut-out (Overlap family).** Run `remove-background` on the photo asset. The result keeps the photo's full dimensions with the background transparent, so `insert_fill` it in exactly the same box as the photo for a perfect registration. Check the cut-out thumbnail first: it must retain the element that will overlap the headline (a head, a tower, a rock).
5. **Fades** (only when the user's computer is connected). `insert_fill` each fade PNG at full canvas size. Tune with `opacity` rather than regenerating. Without the computer, skip fades and note in the hand-off where one would help.
6. **Overlays** (see `brand-and-layout.md` → Overlays). Reuse the base design's card or pill, or `insert_shape` a rectangle: `path: "M0 0 H100 V100 H0 Z"`, `view_box_width: 100`, `view_box_height: 100`, then set `width`, `height`, `left`, `top`, `color` and `corner_rounding`. Default: white shape, black text. Simple icons are also shapes (SVG paths using only M, L, H, V, C, S, A, Z). Place the overlay's text boxes on top, then `group_elements` the shape with its text so they move as one.
7. **Text.** The base design has five Inter text boxes (hero, kicker, subline and two small lines); `read-design` lists their locator ids. `replace_text` into the reused boxes, then `format_text`, `resize_element` (width only for text) and `position_element`. For a checklist, use one box with one line per item (line height about 1.8) and align icon shapes to the rows, or one box per row if each row must move independently. A text box wider than the page with a negative `left` makes a word bleed off both edges deliberately.
8. **Layer order.** `insert_fill` places new images on top, and `layer_element` only sends to front or back, so build the stack by sending elements to the back in order from highest to lowest. For photo, hero word, cut-out, other text, logo:
   1. `layer_element` cut-out → back
   2. hero word → back
   3. photo → back

   This yields photo, hero word, cut-out, then everything else above. Without a cut-out, send only the photo to the back. Fades sit directly above the photo; overlays and their text sit above everything except the logo.
9. **Logo.** Reuse the base design's logo element on light backgrounds. On dark photos use the white primary logo (`assets/logos/IssaCompass-PrimaryLogo-White.png`); upload it once (see Uploads) and record its asset id under Known ids. The logo is not an overlay.
10. **Check.** From `design_content`, compute every text, button, logo and phone element's bounding box and verify it against the safe areas in `brand-and-layout.md`. Review the thumbnail at small size: the headline reads, the overlap is visible, nothing crowds a face or an edge. Estimate contrast for small text over busy areas.
11. **Present.** Show the thumbnail, state anything you are unsure of, and wait for approval.

## Uploads

| Source | Method |
|---|---|
| Public image URL (Pexels photo, Higgsfield result) | `upload-asset-from-url`. Pexels may return a smaller original than the requested `w`; check the dimensions the upload reports. |
| Local file (logo PNG, fade PNG, baked photo) on the user's computer | Call `create-upload-url`, then run `python3 fades.py upload <file> "<upload_url>"` on that computer. Each upload URL is single-use. |

Whenever an effect is baked into a photo, upload the unbaked original as well.

## Naming

- **Project:** `<Campaign> | <Layout family>`
- **Working copy:** `<Campaign> | <NN> <hook>`
- **Campaign name:** use the user's. If none is given, ask. If asking is not possible, use `<Visa or topic> <angle>` (for example `DTV Stay Longer`) and state that you did so.
- **Meta ad name:** ask the user to use `<Campaign> | <NN> <hook>`, or record the live name in the log, so performance can be matched back to the design.

## Known ids (Issa Compass Canva)

| Item | Id / status | Notes |
|---|---|---|
| Base design | `DAHcqJrVs5E` | "S3-A4-V2", 1 page, 1080 × 1350, in folder "DTV S3 Retargeting". Always copy this id. Designs with the same title in "Claude Skills" are earlier test copies. Text boxes use fontRef `YAFdJvSyp_k,3`, believed to be Inter; confirm with the user once. |
| Logo in base design | `MAHco8kUMNI` | Renders dark green, not black (as used in the S3 ads). Suitable on pale skies. For true black or white, upload the file from `assets/logos/`. |
| Logo, black primary | Not uploaded | Upload once from `assets/logos/` and record the id here. |
| Logo, white primary | Not uploaded | Upload `IssaCompass-PrimaryLogo-White.png` once from the user's computer, or ask the user to drag it into Canva, and record the id here. |
| Campaign folder | "Claude Skills" `FAHcpdUIIiA` | Temporary. Confirm the folder each time until a placement system exists. |
