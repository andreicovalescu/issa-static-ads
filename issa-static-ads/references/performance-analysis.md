# Learning from live ads

**Objective:** identify which visual parameters correlate with stronger results, then build new ads that hold those parameters and change one variable each, so every test round produces a usable learning.

## 1. Data source: Marketing OS

Ad performance is already extracted and stored in the team's Marketing OS repository (`Issa-Compass/marketing-os`). Use a local clone if one exists (it contains `weekly-os/` and `data/meta/`); otherwise clone it. Pull the latest changes before reading. Read its `CLAUDE.md` and `.cursor/rules` first: they define agreed rules (pixel events, how results are graded) that override older documentation.

| Path | Contents |
|---|---|
| `data/meta/<YYYY-MM>/weekly/<week-ending Sunday>/ad.csv` | One row per ad per Monday-to-Sunday week: spend, impressions, reach, frequency, CPM, link CTR, link CPC, landing page views, quiz and registration events, objective, optimisation goal, learning phase. Use several weeks for ads still running. |
| `.../structure-ads.json` | Each ad's creative: title, body, image hash, thumbnail URL |
| `weekly-os/data/meta-ads/current.json` | Latest week summarised by campaign, ad set and ad, with headline and primary text |
| `channels/creatives.tsv` | Creative registry: id, name, hook, ICP cell, landing page, status, dates |
| `measurement/grading.md` | The team's grading definitions. Use these, not your own. |

Load the CSVs in Python; do not read or page through large files in the conversation. If the most recent week is missing, state which week was used.

## 2. Classifying winners

- **Like for like.** Compare ads only within the same campaign or ad set (same audience and objective). A TOF traffic ad cannot be ranked against a retargeting conversion ad.
- **Spend floor.** Exclude ads below the floor: by default ฿1,000 spend or 3,000 impressions, whichever is reached later. Confirm the floor with the user the first time. List excluded ads separately as "insufficient data".
- **Primary metric.** Cost per result when the campaign optimises for a result with at least a handful of conversions; otherwise link CTR and CPC. Also record spend share: Meta allocating most of an ad set's budget to one ad is itself a signal.
- **Thresholds.** Winner: about 20% or more better than the ad set median on the primary metric. Loser: about 20% or more worse. Everything else: middle.

## 3. Reviewing creatives

View every image at a size that allows judgement. Marketing OS thumbnails are small (64 px) and Meta image links expire, so match each ad to its Canva design and use the design's page thumbnails, or ask the user for the image. Never code an ad from its name.

Code each ad on the same fields, one row per ad alongside its metrics:

| Field | Values |
|---|---|
| Layout family | Hero image, headline-led, split, editorial, overlap, number-led, phone, note/native, other |
| Text density | Light (headline only), medium (plus subline), heavy (list, stats, several blocks) |
| Words on image | Count |
| Headline position | Top, middle, bottom, left, right; on photo or on a band |
| Headline treatment | Weight contrast, serif swap, green word, highlight bar, oversized, plain |
| Accent use | None, one, two or more |
| Image source | Pexels, generated, team or UGC photo, product or screen |
| Image type | Person lifestyle, group, place, object, abstract |
| Subject | Who, how many, eye contact with camera or not |
| Setting | Recognisably Bangkok or Thailand, generic tropical, anywhere |
| Mood | Calm, relieved, energetic, focused, free, other |
| Register | Editorial, lifestyle stock, candid UGC, documentary |
| Aspiration | Attainable, aspirational |
| Copy angle | Life, relief, credibility, price, speed, other |
| CTA on image | Yes, no |
| Effects | None, gradient or fade, blur, shadow |
| Overlays | None, card, band, pill, badge, icon strip, other; plus job (separating information, stylistic, both) |
| Colour story | Main colours, warm or cool, vivid or muted (from `palette.py palette`) |
| Information placement | Where detail and CTA sit, and what separates them (overlay, calm area, fade) |
| CTA style | Text link, promise as CTA, button, none |
| Aspirational story | Lifestyle, holiday, relief, credibility, other |

## 4. Pattern analysis

For each field, compare the distribution among winners with the rest, and look for combinations (for example "hero image + candid + Bangkok setting" against "headline-led + stock").

- Report a pattern only with its evidence: number of ads, spend, and metric difference.
- With fewer than about 5 ads on either side, label it a hypothesis to test, not a finding.
- State any plausible alternative explanation (different audience, different week, copy angle rather than image).

## 5. Report and variant plan

```
## Performance: <campaign / date range>
Short table: ad, spend, primary metric vs median, layout, density, image type, angle.

## Patterns
3 to 5 bullets, each with evidence and confidence level.

## Winning parameters
The combination to hold constant.

## Next variants
3 to 5 variants. Each keeps the winning parameters and changes ONE variable
(copy angle, image subject, setting, headline treatment, text density),
with a one-line hypothesis.
```

Add the patterns to the **Learnings** tab of the log, and update a campaign's vibe spec there if the evidence warrants it. Then build the variants one at a time using the per-ad steps in `SKILL.md`.
