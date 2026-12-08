#!/usr/bin/env python3
"""Colour analysis for Issa Compass static ads. Requires Python 3 and Pillow. Runs wherever the image file is.

  palette   Main colours with their share of the image, plus overall warmth, saturation and brightness.
            palette.py palette photo.jpg [--colors 6]
  zones     Brightness and busyness of a 3x3 grid (where the calm light and dark areas are, i.e. where
            black or white text can sit).
            palette.py zones photo.jpg
  contrast  Contrast ratio of a text colour against a region of the PHOTO (run it on the photo or the ad before
            text goes on, or the text's own pixels skew the result). WCAG formula, worst spot and average.
            palette.py contrast photo.jpg --box x0,y0,x1,y1 --text #FFFFFF
  compare   How close a candidate photo's colour story is to the inspo (0-100). Pass several inspo images to get
            each score plus the average.
            palette.py compare candidate.jpg inspo1.png [inspo2.png ...]

Flat borders (such as the dark page around a photo in a browser screenshot) are trimmed automatically,
so a screenshot of a single Pexels photo works as input. Boxes are pixel coordinates in the input image.
Output is JSON with a one-line plain-English summary.
"""
import argparse, colorsys, json, math, warnings
warnings.filterwarnings("ignore", category=DeprecationWarning)
from PIL import Image, ImageChops, ImageFilter, ImageStat


def trim(im):
    """Cut away a flat border (e.g. the dark page around a photo in a browser screenshot)."""
    bg = Image.new("RGB", im.size, im.getpixel((0, 0)))
    box = ImageChops.difference(im, bg).convert("L").point(lambda v: 255 if v > 18 else 0).getbbox()
    if box and (box[2] - box[0]) * (box[3] - box[1]) > 0.2 * im.size[0] * im.size[1]:
        return im.crop(box)
    return im


def load(p, max_side=600):
    im = trim(Image.open(p).convert("RGB"))
    im.thumbnail((max_side, max_side))
    return im


def hexc(rgb):
    return "#%02x%02x%02x" % tuple(int(v) for v in rgb)


def hsv(rgb):
    return colorsys.rgb_to_hsv(*[v / 255 for v in rgb])


def lum(rgb):
    def ch(c):
        c = c / 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = rgb
    return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)


def ratio(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)


def hue_name(h, s, v):
    if v < 0.18:
        return "near-black"
    if s < 0.12:
        return "near-white" if v > 0.85 else "grey"
    deg = h * 360
    names = [(15, "red"), (40, "orange"), (65, "yellow"), (160, "green"), (200, "teal/cyan"),
             (255, "blue"), (290, "purple"), (335, "pink"), (360, "red")]
    for lim, n in names:
        if deg <= lim:
            return n
    return "red"


def palette(im, n):
    q = im.quantize(colors=n, method=Image.Quantize.MEDIANCUT)
    pal = q.getpalette()[: n * 3]
    counts = sorted(q.getcolors(), reverse=True)
    total = sum(c for c, _ in counts)
    out = []
    for c, idx in counts:
        rgb = tuple(pal[idx * 3: idx * 3 + 3])
        h, s, v = hsv(rgb)
        out.append({"hex": hexc(rgb), "share": round(c / total, 3), "name": hue_name(h, s, v),
                    "sat": round(s, 2), "bright": round(v, 2)})
    return out


def overall(im):
    px = list(im.getdata())
    n = len(px)
    sats, vals, warm = 0, 0, 0
    for r, g, b in px[:: max(1, n // 40000)]:
        h, s, v = hsv((r, g, b))
        sats += s; vals += v; warm += (r - b) / 255
    k = len(px[:: max(1, n // 40000)])
    return {"saturation": round(sats / k, 2), "brightness": round(vals / k, 2), "warmth": round(warm / k, 2)}


def describe(o, pal):
    t = "warm" if o["warmth"] > 0.06 else "cool" if o["warmth"] < -0.06 else "neutral"
    s = "vivid" if o["saturation"] > 0.45 else "muted" if o["saturation"] < 0.25 else "moderately saturated"
    b = "bright" if o["brightness"] > 0.65 else "dark" if o["brightness"] < 0.4 else "mid-tone"
    top = ", ".join(f'{p["name"]} {int(p["share"]*100)}%' for p in pal[:4])
    return f"{t}, {s}, {b}; mostly {top}"


def cmd_palette(a):
    im = load(a.img)
    pal = palette(im, a.colors)
    o = overall(im)
    print(json.dumps({"palette": pal, "overall": o, "read": describe(o, pal)}, indent=1))


def cmd_zones(a):
    im = load(a.img)
    gray = im.convert("L")
    edges = gray.filter(ImageFilter.FIND_EDGES)
    w, h = im.size
    rows = []
    labels = ["top", "middle", "bottom"]
    cols = ["left", "centre", "right"]
    for r in range(3):
        for c in range(3):
            box = (c * w // 3, r * h // 3, (c + 1) * w // 3, (r + 1) * h // 3)
            mean = ImageStat.Stat(gray.crop(box)).mean[0] / 255
            busy = ImageStat.Stat(edges.crop(box)).mean[0] / 255
            text = "black text" if mean > 0.62 else "white text" if mean < 0.42 else "needs a fade or panel"
            calm = "calm" if busy < 0.06 else "busy" if busy > 0.12 else "some detail"
            rows.append({"zone": f"{labels[r]}-{cols[c]}", "brightness": round(mean, 2), "busyness": round(busy, 3),
                         "suits": text, "texture": calm})
    print(json.dumps(rows, indent=1))


def cmd_contrast(a):
    im = Image.open(a.img).convert("RGB")
    x0, y0, x1, y1 = [int(v) for v in a.box.split(",")]
    reg = im.crop((x0, y0, x1, y1))
    reg.thumbnail((200, 200))
    t = tuple(int(a.text.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4))
    rs = [ratio(t, p) for p in reg.getdata()]
    rs.sort()
    worst = rs[max(0, len(rs) // 20)]  # 5th percentile, ignores single stray pixels
    avg = ratio(t, tuple(ImageStat.Stat(reg).mean))
    verdict = "fine for body text" if worst >= 4.5 else "fine for big headlines only" if worst >= 3 else "too low: add a fade, move it, or change colour"
    print(json.dumps({"text": a.text, "box": [x0, y0, x1, y1], "average_ratio": round(avg, 2),
                      "worst_5pct_ratio": round(worst, 2), "verdict": verdict}))


def score_pair(A, B):
    oa, ob = overall(A), overall(B)
    pa, pb = palette(A, 6), palette(B, 6)
    d = abs(oa["saturation"] - ob["saturation"]) * 1.2 + abs(oa["brightness"] - ob["brightness"]) + abs(oa["warmth"] - ob["warmth"]) * 2
    def rgb(hx):
        return tuple(int(hx[i:i + 2], 16) for i in (1, 3, 5))
    pd = sum(p["share"] * min(math.dist(rgb(p["hex"]), rgb(q["hex"])) for q in pb) / 441 for p in pa)
    return max(0, round(100 - (d * 60 + pd * 140))), describe(oa, pa), describe(ob, pb)


def cmd_compare(a):
    B = load(a.cand)
    rows = []
    for ip in a.inspo:
        sc, di, dc = score_pair(load(ip), B)
        rows.append({"inspo": ip, "score": sc, "inspo_read": di})
    print(json.dumps({"candidate_read": describe(overall(B), palette(B, 6)), "scores": rows,
                      "average": round(sum(r["score"] for r in rows) / len(rows))}, indent=1))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    x = s.add_parser("palette"); x.add_argument("img"); x.add_argument("--colors", type=int, default=6); x.set_defaults(fn=cmd_palette)
    x = s.add_parser("zones"); x.add_argument("img"); x.set_defaults(fn=cmd_zones)
    x = s.add_parser("contrast"); x.add_argument("img"); x.add_argument("--box", required=True); x.add_argument("--text", required=True); x.set_defaults(fn=cmd_contrast)
    x = s.add_parser("compare"); x.add_argument("cand"); x.add_argument("inspo", nargs="+"); x.set_defaults(fn=cmd_compare)
    a = p.parse_args(); a.fn(a)


if __name__ == "__main__":
    main()
