# Visual dissection

Apply this framework to inspo images, live Meta ads and candidate photos. The purpose of inspo is to see how the design is constructed: placement, layering, colour, type, overlays and photographic style. Describe these concretely; do not theorise at length about why it works.

| Inventory (insufficient) | Dissection (required) |
|---|---|
| "A woman at a laptop in a café." | "Eye-level phone shot, late-afternoon window light, subject mid-laugh at something off-frame. The soft background leaves a calm field top-left where the headline sits; a white pill at the bottom holds the CTA." |

Treat everything the inspo shows as design, including its busy parts. An info strip with icons, a booking pill or a price card is an overlay to learn from (shape, colour, placement, how it separates information from the hook), even when its content does not apply to Issa.

View the image at full size and at thumbnail size (about 200 px wide). Most viewers see the ad at thumbnail size while scrolling; whatever survives the reduction is what actually works.

## 1. First read (two-second test)

- Eye path: where the eye lands first, second and third (focal point → headline → supporting line → CTA or logo).
- The single idea a scroller takes away in two seconds. If it cannot be stated in one short sentence, record that.
- The scroll-stopper: a face, an unusual crop, a large word, a colour that clashes with the feed, a surprising scene.

## 2. Composition and text-image relationship

- **Subject:** position (thirds, centre, edge, cropped), size, and the direction it faces or looks. Text usually sits where the subject looks or opposite its visual weight; state which and why it works.
- **Negative space:** where it is, and whether the text sits in it naturally or competes with the photo.
- **Text framing:** above the focal point like a caption, beside it as a counterweight, wrapped around it, behind it (subject overlapping the headline), or on a separate band.
- **Scale:** headline cap height relative to the face or main object. Large type with a small subject reads editorial; small type with a large face reads intimate.
- **Margins and alignment:** tight or generous, left-aligned or centred, and the effect on mood.
- **Layout family:** name it (see `brand-and-layout.md`).

## 3. Type

- Number of hierarchy levels. Effective statics rarely need more than three.
- Typefaces: serif or sans, weight contrast, case, letter spacing, line breaks (where a break falls changes meaning and rhythm).
- Emphasis: which word is singled out and how (colour, weight, italic serif swap, highlight bar, underline, size jump); one emphasis or several competing.
- Eyebrows, labels, badges and buttons: whether each performs a function or is decoration.

## 3b. Information and CTA

- **Location:** which zone each piece of information occupies and what it sits on (sky, shadow, a panel, a plain wall).
- **Separation:** what distinguishes the information from its background: value contrast, a calm area, a fade or panel, size and weight jumps, colour, or isolation. Name the method and whether it holds at thumbnail size.
- **Levels:** which line is the promise, which is proof or detail, which is the action, and whether visual size matches importance.
- **CTA:** form (button, pill, text link, arrow, or the promise line doubling as the action), position (does it end the eye path?), colour against its background, and loudness relative to the headline.
- **Text density:** light (headline only), medium (headline and subline) or heavy (list, stats, proof). Part 2 tracks this variable.

## 3c. Overlays

An overlay is any static shape on the image that carries information (text or symbols) or is a 2D element that completes the design: card, band, pill, badge, tag, icon strip, sticker, line, frame. The logo is not an overlay. For each overlay record:

- **Shape and style:** rounded or square, solid or outlined, colour, opacity, size relative to the canvas.
- **Placement:** position, alignment, and what it avoids covering.
- **Content:** text, icons, a number, the CTA.
- **Job:** separating information from the hook, stylistic (rhythm, framing, accent), or both.
- **Contrast:** how the overlay separates from the photo, and how its text separates from the overlay.

## 4. Light, depth and effects

For each blur, gradient, shadow, vignette, fade or grain: location, function (legibility behind text, subject separation, focus, mood), strength, and whether it is noticeable without looking for it. Effective effects are nearly invisible; the viewer should only notice that the text reads easily. Record overdone effects as things to avoid.

## 4b. Colour (measured)

Colour is a major scroll-stopper, so measure it. Run `scripts/palette.py palette` on the inspo and every candidate, and `zones` on any area that will carry text.

- **Colour story:** the 2 or 3 carrying colours and their relationship: warm against cool (teal landscape, golden light), one family (all greens), or neutral with a single accent.
- **Temperature, saturation and brightness:** warm, cool or neutral; vivid or muted; value range (deep shadows with bright highlights reads punchy; uniform mid-greys read flat).
- **Light and dark areas:** these determine where black or white text can sit without assistance.
- **Against the feed:** feeds are mostly white UI, faces and beige. Saturated cool colours, deep contrast and a single warm accent stand out; muted grey images disappear.
- **Against the type:** black or white type needs a calm area of the right value. Verify with `contrast` on the clean photo before placing text.

When matching a candidate to the inspo, run `palette.py compare candidate.jpg inspo1.png inspo2.png ...` with all inspo images (it returns each score and the average). A candidate can have the right scene and the wrong colour story, and that alone can flatten the ad.

## 5. Image vibe

Go beyond what the image depicts. Cover each point:

- **Aspirational story:** the life the image sells, in one line, taken from what the inspo shows (a holiday, a lifestyle, relief, status). Both holiday and lifestyle are valid; derive the story from the inspo rather than choosing it yourself.
- **Mood:** calm, relieved, energetic, smug, cosy, focused, free.
- **Scenario:** the life moment shown, and whether the target audience has it or wants it.
- **Relationship to copy:** literal (shows what the words say), emotional (shows the feeling after), contrast (shows the problem the copy solves) or metaphor; and whether it lands.
- **Aspiration distance:** attainable ("that could be me next month") or aspirational ("a life goal"). Issa TOF usually performs best at attainable-but-better.
- **Editorial or candid** (only when people are present): magazine-composed, lifestyle stock, UGC-real or documentary. Cues: lens (phone wide, 35 to 50 mm, telephoto compression), depth of field, posing, eye contact with the camera, imperfections.
- **Light and colour:** time of day, hard or soft light, grade (warm film, clean neutral, muted, high contrast), and how it works with Issa's black and white type.
- **People:** age, style, number, what their hands are doing, whether they resemble Issa's actual clients (remote workers, retirees, students, families, business visitors in Thailand), and whether anyone looks generated.
- **Place:** recognisably Thailand or Bangkok, generically tropical, or anywhere; and whether that matters for the message.
- **Authenticity risk:** anything that signals stock or AI (perfect teeth, plastic skin, excessive symmetry, malformed hands, garbled signage).

## 6. Translation to Issa

State what to keep, what to adapt for Issa's brand and audience, and what not to copy (a competitor's signature device, an off-brand colour, a gimmick that would cheapen a legal service).

## Output format: batch of inspo

For several images, open with two or three lines per image (eye path, type and overlay construction, colour). Then a **What they share** paragraph: the shared thread is the vibe, and it includes their shared overlay style, not only the hero image. List devices that appear in only one image as optional. Disregard only non-design elements: watermarks, platform badges, AI-tool promotions, and the other brand's phone numbers and URLs. Then continue with the assessment format below.

## Output format: inspo assessment

Keep it concise. The user reads it to confirm the reading is correct, not as an essay.

```
## What makes it work
3 to 6 sentences: first read, composition and type, effects, vibe. Specific, no filler.

## Image for this campaign
One paragraph describing the required photo: aspirational story, subject, scenario, light,
colour story, camera feel, mood, location of empty space.

## Information and CTA
Where information sits in the inspo, which overlays carry it (shape, colour, job), and the CTA
style; then how this ad will carry its copy levels and which overlays it will use.

## Vibe spec: <short memorable name, e.g. "Quiet Relief, Top-Left">
- Layout family:
- Keep (holds across the batch): 3 to 6 bullets
- Flex (may change per ad): 3 to 5 bullets
- Avoid: 2 to 4 bullets
- Colour story: 2 or 3 carrying colours, temperature, saturation, value range (from palette.py)
- Aspirational story: one line
- Overlays: shape, colour, placement and job (default on a photo: white with black text)
- Must-carry (3 to 4): see below
- Image-fit rubric: the weighted criteria below, defined for this vibe
```

## Must-carry list

Close every visual analysis with the 3 or 4 visual moves that, if removed, would stop the ad looking like the inspo. Write each as a concrete visual, never an adjective:

- Correct: "a brand-colour diagonal slab covering about 40% of the frame"; "the subject's arm breaking past a frame edge"; "a person filling half the frame, arms thrown open against vivid blue sky".
- Incorrect: "bold and vibrant".

If a must-carry cannot be used as is (a real app screen, a competitor's mascot), name a substitute that performs the same visual job, for example a cut-out person stepping out of a green frame instead of a phone breaking out of the frame. Never simply drop it.

## Image-fit score (70% threshold)

For each vibe spec, define what each criterion means for that vibe, then score every candidate against it. Weights depend on whether the inspo centres on **place** or **people**.

**Place inspo** (landscape, city, landmark; people absent or small)

| Criterion | Weight | Assesses |
|---|---|---|
| Story and mood | 30 | Same aspirational story and feeling as the inspo |
| Colour | 20 | Same colour story, temperature, saturation and value range (`palette.py compare` as a guide) |
| Composition and text space | 25 | Subject placement, and a calm area of the right value for text or an element to overlap |
| Light | 10 | Similar quality and time of day |
| Audience and place | 15 | Setting suits the message, anyone present fits the audience, 2 to 3 story clues (`image-sourcing.md`) |

**People inspo** (people are a principal subject)

| Criterion | Weight | Assesses |
|---|---|---|
| Story and mood | 25 | Same aspirational story and feeling as the inspo |
| Colour | 20 | As above |
| Composition and text space | 20 | As above |
| Light | 10 | As above |
| Editorial or candid feel | 10 | Same register (phone-real or composed), camera feel, posing and eye contact |
| Audience and place | 15 | People resemble Issa's clients, setting suits the message, 2 to 3 story clues (`image-sourcing.md`) |

**Scoring.** Rate each criterion 0 to 10, multiply by its weight, divide by 10 and sum to a percentage. 70% or higher is a fit. Present the score with one line per criterion. Any realism defect (malformed hands, fake signage, wrong proportions) is an automatic fail regardless of score.

## Live ads (Part 2)

Apply the same lenses, but record them as a short code per ad so ads can be compared side by side (coding sheet in `performance-analysis.md`). Always code from the creative itself, never from the ad name.
