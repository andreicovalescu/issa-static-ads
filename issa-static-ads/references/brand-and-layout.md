# Brand, layout and taste

## Colour

| Role | Values | Rule |
|---|---|---|
| Base | Black `#000000`, white `#FFFFFF` | Most of every ad is the photo plus black or white type. |
| Brand green | `#268d66`, `#106950`, `#3dbe97` | Use as large shapes (blocks, diagonal slabs, frames, blobs, card fills, gradients) only when the inspo uses its own brand colour that way. Match the inspo's coverage and placement: a yellow blob in one corner becomes a green blob of similar size and position; a teal slab over 40% of the frame becomes a green slab over about 40%. |
| Green, fallback | Same | When the inspo has no colour blocks, green is for text only: one emphasised word or short phrase, mainly on white backgrounds. |

**Contrast.** Body text needs about 4.5:1 against what is behind it; large headlines about 3:1. If a value is borderline, place the text on an overlay or add a subtle fade rather than changing the colour.

## Type

- **Inter** is the house font for body text, sublines, buttons, labels and any secondary heading.
- **Display headlines** may use a more distinctive font when it suits the vibe (approved by the user): for example a serif italic for a calm editorial ad, or a condensed bold sans for a punchy number-led ad. Choose one per ad deliberately. In the hand-off, name the exact Canva font and weight with one line on why it fits. Vary display fonts across a batch only where the vibe spec allows.
- The Canva tools cannot set a font family (see `canva-build.md` → Fonts). Set size, weight, colour and alignment correctly, and leave enough room in each line that a slightly wider final font will not break it.

**Headline colour**

| Background | Headline colour |
|---|---|
| Photo | Black or white, whichever reads better on that area |
| White | Black or dark green (`#106950`) |
| Black or another solid colour | White |

## Formats

| Version | Canvas | Placement |
|---|---|---|
| Feed 4:5 | 1080 × 1350 | Facebook and Instagram feed |
| Story 9:16 | 1080 × 1920 | Stories and Reels |

Every ad is delivered in both formats.

## Safe zones and margins

**4:5 feed.** No platform UI covers the image, so margins are for visual comfort. Keep text, logo and buttons at least 65 px (about 6%) from every edge; 80 to 100 px reads as more premium.

**9:16 story.** Meta merged the Stories and Reels safe zones in March 2026, and published guidance differs on the bottom margin (20% for Stories, 35% for Reels). Design to the stricter Reels zone so one file works in every placement:

| Zone | Rule |
|---|---|
| Top 270 px | No text, logo, phone or face |
| Bottom 672 px | Photo only; nothing the viewer needs to read |
| Sides | 65 px each |
| **Safe area** | **x 65 to 1015, y 270 to 1248** for all text, buttons, QR codes and the phone |

If a layout cannot fit (for example a long list), say so and offer the Stories-only bottom margin (bottom 384 px clear, so y up to 1536), noting that the ad would then be restricted to Stories placements. Always run `scripts/fades.py guides` on the exported 9:16 before showing it.

## Information hierarchy and CTA

Ads vary in how much they say, but all information the brief requires must be present and must read in a clear order. A paragraph set in a single size is not a layout.

- **Assign levels before placing copy.** Promise (the line people remember), detail (proof or who it is for), action. Then decide whether any line should be promoted. A reassurance line such as "We'll get yours right" is often stronger as a large level-2 line or as the CTA itself than as the end of a sentence.
- **Differentiate each level visually**: size, weight, italic, case or colour (black or white, or green on white backgrounds). Two lines at the same size and weight read as one block.
- **Separate every piece of information from its background.** Usually with an overlay (below); otherwise a calm area of suitable brightness (verify with `palette.py zones` and `contrast`), surrounding space, or a subtle fade from `fades.py`. Body text needs about 4.5:1 contrast against what sits directly behind it.
- **Group, don't scatter.** Detail and action usually sit together in one corner or band, aligned to the headline's edge or to a line in the photo.

**CTA style.** Choose deliberately and state the reason.

| Style | Use |
|---|---|
| Text link (underline or arrow) | Editorial and photo-led ads |
| Promise as CTA | The reassurance line doubles as the action ("We'll get yours right →") |
| Button or pill (an overlay) | White with black text on a photo; black with white text on white; green when the inspo's buttons use its brand colour |

The CTA ends the eye path, sits on a calm area, and is the quietest element that is still clearly legible at thumbnail size.

## Overlays

An overlay is any static shape on top of the image that either carries information (text or symbols) or is a 2D element that completes the design: a card, band, pill, badge, tag, sticker, icon strip, speech bubble, line or frame. **The logo is not an overlay**, and neither are fades or blurs (those are effects).

Most ads need at least one overlay; a photo with only floating text usually looks unfinished.

- **Default on a photo:** white shape, black text. Corner style (rounded or square) follows the vibe. Use the inspo's overlays as the reference for form and placement.
- **Define each overlay's job** and state it in the analysis and hand-off:
  - *Separating information from the hook:* the photo and headline stop the scroll; the overlay holds detail and action so they read cleanly without competing with the hook.
  - *Stylistic:* rhythm, framing or a contrast accent that makes the ad feel designed.
  - Often both.
- **Icons** that carry information (inclusions, steps, audience) belong inside an overlay. Keep them simple and consistent in stroke weight.
- **Placement:** never cover the focal point or cut through the face or landmark the ad depends on. Align to text edges or a line in the photo.
- **On white backgrounds** an overlay may be black with white text, or a thin black outline; green text is permitted.

## Quality gates (before showing the user anything)

### Side-by-side gate

Place the ad next to the inspo at the same height (`fades.py sidebyside`).

1. Mark each must-carry from the vibe spec as **present**, **substituted** (state with what) or **missing**.
2. List every visible gap in colour, energy, depth, scale and empty space. Count the photo's story clues (2 to 3 required).
3. If a must-carry is missing, or a gap is one you would point out yourself, fix it before showing the ad. Do not present work you already know is weaker.

Show the user the must-carry check together with the ad.

### Completeness check

- **One idea:** photo and headline communicate the same message.
- **Three beats in order down the eye path:** stop (hook), understand (promise and detail), act (CTA).
- **Colour:** the image has a clear colour story and enough contrast to stand out in a feed. A muted grey image needs a stated reason.
- **Legibility:** every piece of information is readable against its background, measured rather than estimated.
- **Overlay:** at least one, with a defined job, not covering the focal point. If there is none, state why the design does not need one.
- **Balance:** a heavy element at the top is answered at the bottom; nothing floats in isolation.
- **Thumbnail test:** at about 120 px wide, the hook still reads and the ad still reads as one unit.

## Layout families

Assign each vibe one of these families, or define a new one with a short descriptive name. The family name appears in the Canva project name and the log so Part 2 can compare families.

| Family | Definition |
|---|---|
| Hero image | Full-bleed photo carries the ad; short headline in the photo's natural empty space; small subline. |
| Headline-led | Type dominates (often 40% or more of the canvas); the photo is a band, a cut-out or a quiet background. |
| Split | Photo on one half; solid black or white field with the text on the other. |
| Editorial | Magazine feel: large image, small refined type, generous margins, possibly a serif italic. |
| Overlap | The subject is cut out and stands in front of part of the headline (Canva remove-background creates the cut-out layer). |
| Number-led | One large figure (a fee, a timeline, a count) is the hook. Every number must be verified. |
| Phone | A phone mockup showing an Issa screen is the focal point. The phone is a Canva element, never part of the photo. |
| Note / native | Styled as a note, message or post rather than an ad; minimal styling. |

## Headline treatments

Apply a treatment when the headline is meant to catch the eye, and vary treatments across a batch so the ads do not read as one template.

- Weight contrast within one line (Inter Light with Inter Bold)
- One word set in a serif italic
- One word in green (when the inspo has no colour blocks; mainly on white backgrounds)
- A flat highlight bar behind a word or phrase (black or white, understated)
- One oversized number or word with the rest small
- Stacked short lines with tight leading and deliberate line breaks
- Sentence case for warmth; all caps only for very short lines
- Text partly behind the subject (Overlap family)

Choose the treatment that fits the message, not the most striking one. A reassurance message calls for restraint.

## Taste rules

### Lessons from test ad 01

The first test ad (v1) was a centred stack of logo, large word, kicker, subline and button over an eye-level stock photo of two people. The user rejected it for lacking editorial vision and any interesting use of type: the text ignored the image, so it read as a template. The rules below prevent that outcome.

- **Text must interact with the image.** Options: place the hero word behind part of the subject (cut-out stacked as photo → word → cut-out); let it bleed off the edges; align it to a line in the photo (a tower, horizon, cable, railing); or set it in the photo's negative space with real scale contrast. Use overlap only when the subject's edge contrasts with the type (dark type behind dark hair merges). If the text could sit on any photo, the layout is wrong.
- **Mix type deliberately.** Contrast size, weight and style between the hero word and the kicker (for example a very large bold word with a small italic line). Prefer left-aligned or offset layouts to centring by default.
- **Choose editorial photography, not stock.** The photo needs a point of view (high or low angle, small figures in a large scene, a strong graphic line), real light (dusk, side light) and documentary candour. Eye-level shots of posed people looking at a view are stock.
- **Match the CTA style to the design:** a white pill or card on a photo, a black button on white, or an underlined text line for strongly editorial layouts.

### Restraint rules

The user has seen a great deal of interchangeable AI-made design. Each rule below is a form of restraint.

- **Eyebrows:** none by default. At most one small label per ad, and only when it does something the headline cannot (naming the visa, flagging an offer).
- **Hierarchy:** three levels maximum.
  1. Headline. A hero word and its kicker count as one level because they read as one sentence.
  2. Detail: a subline, or a checklist of up to three rows when the inspo is checklist-led.
  3. CTA and logo.

  A fourth level means the copy is too long.
- **Decoration:** no sparkles, emoji, drop shadows on text or gradient-filled text. Icons, pills, cards and badges are acceptable as overlays when they carry information or complete the design; never scatter them without a purpose.
- **Effects:** fades and blurs should be barely perceptible. If someone would describe the ad as "the one with the gradient", it is too strong.
- **Logo:** small, quiet, one placement (usually a corner or beneath the CTA). Use only the official files in `assets/logos/` (white on dark photos, black on light). Never redraw or recolour it.
- **Whitespace:** let the photo breathe. Text never sits on a busy area.
- **Consistency without sameness:** a batch shares the vibe spec's keep list, not identical text positions, crops and treatments.

## Copy

**Length.** Headline: usually 3 to 8 words. Subline: one sentence of up to about 15 words. Both must read as written by a person.

**Voice**

- Plain, specific and human.
- No em dashes. No exclamation marks unless the user requests them.
- Avoid these words and phrases: unlock, seamless, hassle-free, navigate, journey, elevate, effortless, game-changer, "your dream life awaits".

**TOF angles that suit Issa**

- *Life:* the life the visa enables (staying longer, working from Bangkok, retiring well).
- *Relief:* from a known pain (visa runs, border bounces, confusing paperwork, agents who stop replying).
- *Credibility:* specialists, done properly and legally.

**Factual accuracy**

- Verify every claim about eligibility, requirements, fees, timelines, services or rules with the Immigration Playbook tools before showing it. If the Playbook does not confirm a claim, do not make it.
- Tools: `search_playbook`; `lookup_services` for fees; `lookup_embassy` for embassy-specific figures; `get_page` to read a full page. Playbook search sometimes intercepts fee-related queries and returns pricing tables; if a heading or filtered search returns the wrong content, read the whole page with `get_page`.
- Claims confirmed only on pages marked for internal audiences (for example the free 15-minute consultation) must be flagged to the user for approval before use in an ad.

**Prices.** Never show a single lump-sum or "all-in" price. If an ad mentions price, show the Issa service fee and the government fee as two separate figures (a total may follow). Prefer no prices in TOF ads.

**Timelines.** Speak in general terms (processing typically takes 2 to 8 weeks). Never state a guaranteed date.

**Approval.** Never promise or imply guaranteed visa approval.

**Meta personal-attributes policy.** Avoid "you" lines that assert sensitive personal characteristics (finances, health and so on). "Living in Bangkok on a tourist visa?" is acceptable; lines implying a person's financial or legal difficulty carry more risk. When in doubt, describe the situation rather than the person.
