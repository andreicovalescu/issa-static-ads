#!/usr/bin/env python3
"""Image preparation for Issa Compass static ads. Requires Python 3 and Pillow.

Run on the user's computer: the cloud workspace cannot reach Pexels, Higgsfield or Canva's upload
server. Commands that only process local files run anywhere.

  gradient  Transparent PNG layer: colour -> clear from one edge.
            fades.py gradient out.png --size 1080x1350 --edge top --extent 0.45 --color #FFFFFF --opacity 0.5
  shadow    Transparent PNG layer: soft ellipse (floor glow / shadow) under a subject.
            fades.py shadow out.png --size 1080x1350 --center 540,1180 --radius 380,70 --color #FFFFFF --opacity 0.8
  blur      Bake a blur into a photo: progressive towards one edge (default) or a uniform band.
            fades.py blur in.jpg out.jpg --edge top --extent 0.4 --radius 20 [--uniform]
  bake      Composite one or more overlay PNGs onto a photo (photo is fitted to the overlay's size first).
            fades.py bake in.jpg out.jpg layer1.png [layer2.png ...] [--focus 0.5,0.4]
  fit       Crop and scale a photo to an exact size around a focal point; reports the upscale factor.
            fades.py fit in.jpg out.jpg --size 1080x1920 --focus 0.5,0.4
  guides    Draw Meta safe zones and margins over an exported ad (check sheet, never uploaded).
            fades.py guides ad.png check.png [--bottom reels|stories]
  sidebyside  Put the ad next to one or more inspo images at the same height, for the side-by-side gate.
            fades.py sidebyside check.png ad.png inspo1.png [inspo2.png ...] [--height 900]
  upload    POST a file's raw bytes to a single-use Canva upload URL; prints Canva's response.
            fades.py upload file.png "<upload_url>"

Sizes: feed 1080x1350 (4:5), story 1080x1920 (9:16). Focus is x,y as fractions of the image (0..1).
"""
import argparse, json, math, sys, urllib.request
from PIL import Image, ImageDraw, ImageFilter

# 9:16 safe zone (Reels, the strictest Meta placement), defined on a 1080 x 1920 canvas and scaled
# to the input: top 270 px, bottom 672 px (Reels) or 384 px (Stories only), sides 65 px.
SAFE = {"top": 270 / 1920, "reels_bottom": 672 / 1920, "stories_bottom": 384 / 1920, "side": 65 / 1080}


def size(s):
    w, h = s.lower().split("x")
    return int(w), int(h)


def pair(s, cast=float):
    a, b = s.split(",")
    return cast(a), cast(b)


def rgb(hexstr):
    h = hexstr.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def ease(t, curve):
    """0..1 -> 0..1. 'smooth' avoids the visible band a linear ramp leaves."""
    t = max(0.0, min(1.0, t))
    if curve == "linear":
        return t
    if curve == "ease":
        return t * t
    return t * t * (3 - 2 * t)  # smoothstep


def ramp_mask(w, h, edge, extent, curve="smooth", peak=1.0):
    """L-mode mask: `peak` at `edge`, fading to 0 at `extent` of the way across."""
    horizontal = edge in ("left", "right")
    n = w if horizontal else h
    span = max(1, int(n * extent))
    line = []
    for i in range(n):
        d = i if edge in ("top", "left") else n - 1 - i
        v = 0.0 if d >= span else 1.0 - ease(d / span, curve)
        line.append(int(round(255 * peak * v)))
    if horizontal:
        strip = Image.new("L", (n, 1)); strip.putdata(line); return strip.resize((w, h))
    strip = Image.new("L", (1, n)); strip.putdata(line); return strip.resize((w, h))


def cmd_gradient(a):
    w, h = size(a.size)
    layer = Image.new("RGBA", (w, h), rgb(a.color) + (0,))
    layer.putalpha(ramp_mask(w, h, a.edge, a.extent, a.curve, a.opacity))
    layer.save(a.out)
    print(json.dumps({"out": a.out, "size": [w, h], "edge": a.edge, "extent": a.extent, "opacity": a.opacity}))


def cmd_shadow(a):
    w, h = size(a.size)
    cx, cy = pair(a.center)
    rx, ry = pair(a.radius)
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=int(255 * a.opacity))
    mask = mask.filter(ImageFilter.GaussianBlur(a.softness if a.softness else max(rx, ry) * 0.35))
    layer = Image.new("RGBA", (w, h), rgb(a.color) + (0,))
    layer.putalpha(mask)
    layer.save(a.out)
    print(json.dumps({"out": a.out, "size": [w, h], "center": [cx, cy], "radius": [rx, ry]}))


def fit_image(im, w, h, focus=(0.5, 0.5)):
    """Scale to cover w x h, crop around focus. Returns (image, upscale factor)."""
    im = im.convert("RGB")
    scale = max(w / im.width, h / im.height)
    nw, nh = math.ceil(im.width * scale), math.ceil(im.height * scale)
    im = im.resize((nw, nh), Image.LANCZOS)
    fx, fy = focus
    left = int(min(max(fx * nw - w / 2, 0), nw - w))
    top = int(min(max(fy * nh - h / 2, 0), nh - h))
    return im.crop((left, top, left + w, top + h)), scale


def cmd_fit(a):
    w, h = size(a.size)
    out, scale = fit_image(Image.open(a.inp), w, h, pair(a.focus))
    out.save(a.out, quality=95)
    note = "ok" if scale <= 1.5 else "soft: upscaled more than 1.5x, consider extend image or a bigger source"
    print(json.dumps({"out": a.out, "size": [w, h], "upscale": round(scale, 2), "note": note}))


def cmd_blur(a):
    im = Image.open(a.inp).convert("RGB")
    blurred = im.filter(ImageFilter.GaussianBlur(a.radius))
    if a.uniform:
        mask = ramp_mask(im.width, im.height, a.edge, a.extent, "linear", 1.0)
        mask = mask.point(lambda v: 255 if v > 0 else 0).filter(ImageFilter.GaussianBlur(a.feather))
    else:
        mask = ramp_mask(im.width, im.height, a.edge, a.extent, a.curve, 1.0)
    Image.composite(blurred, im, mask).save(a.out, quality=95)
    print(json.dumps({"out": a.out, "edge": a.edge, "extent": a.extent, "radius": a.radius, "uniform": a.uniform}))


def cmd_bake(a):
    layers = [Image.open(p).convert("RGBA") for p in a.layers]
    w, h = layers[0].size
    base, scale = fit_image(Image.open(a.inp), w, h, pair(a.focus))
    base = base.convert("RGBA")
    for L in layers:
        if L.size != (w, h):
            L = L.resize((w, h), Image.LANCZOS)
        base = Image.alpha_composite(base, L)
    base.convert("RGB").save(a.out, quality=95)
    print(json.dumps({"out": a.out, "size": [w, h], "layers": a.layers, "upscale": round(scale, 2)}))


def cmd_guides(a):
    im = Image.open(a.inp).convert("RGBA")
    w, h = im.size
    over = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(over)
    red = (230, 40, 40, 90)
    side = round(w * SAFE["side"])
    if h / w > 1.6:  # 9:16
        top = round(h * SAFE["top"])
        bottom = round(h * SAFE["reels_bottom" if a.bottom == "reels" else "stories_bottom"])
        d.rectangle([0, 0, w, top], fill=red)
        d.rectangle([0, h - bottom, w, h], fill=red)
        d.rectangle([0, 0, side, h], fill=red)
        d.rectangle([w - side, 0, w, h], fill=red)
        d.rectangle([side, top, w - side, h - bottom], outline=(40, 200, 120, 255), width=4)
        zone = {"x": [side, w - side], "y": [top, h - bottom]}
    else:  # feed: comfort margin only
        d.rectangle([side, side, w - side, h - side], outline=(40, 200, 120, 255), width=4)
        zone = {"x": [side, w - side], "y": [side, h - side]}
    Image.alpha_composite(im, over).convert("RGB").save(a.out, quality=90)
    print(json.dumps({"out": a.out, "size": [w, h], "text_safe_zone": zone,
                      "note": "red = keep text, logo, buttons and phone out; green box = safe area"}))


def cmd_sidebyside(a):
    ims = [Image.open(p).convert("RGB") for p in [a.ad] + a.others]
    ims = [im.resize((round(im.width * a.height / im.height), a.height), Image.LANCZOS) for im in ims]
    gap = 24
    sheet = Image.new("RGB", (sum(i.width for i in ims) + gap * (len(ims) - 1), a.height), (255, 255, 255))
    x = 0
    for im in ims:
        sheet.paste(im, (x, 0)); x += im.width + gap
    sheet.save(a.out, quality=90)
    print(json.dumps({"out": a.out, "size": list(sheet.size), "order": [a.ad] + a.others}))


def cmd_upload(a):
    with open(a.file, "rb") as fh:
        data = fh.read()
    req = urllib.request.Request(a.url, data=data, method="POST",
                                 headers={"Content-Type": "application/octet-stream"})
    with urllib.request.urlopen(req, timeout=120) as r:
        print(r.read().decode("utf-8", "replace"))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    edges = ["top", "bottom", "left", "right"]
    curves = ["smooth", "linear", "ease"]

    g = sub.add_parser("gradient"); g.add_argument("out"); g.add_argument("--size", default="1080x1350")
    g.add_argument("--edge", choices=edges, default="top"); g.add_argument("--extent", type=float, default=0.45)
    g.add_argument("--color", default="#FFFFFF"); g.add_argument("--opacity", type=float, default=0.5)
    g.add_argument("--curve", choices=curves, default="smooth"); g.set_defaults(fn=cmd_gradient)

    s = sub.add_parser("shadow"); s.add_argument("out"); s.add_argument("--size", default="1080x1350")
    s.add_argument("--center", required=True); s.add_argument("--radius", required=True)
    s.add_argument("--color", default="#FFFFFF"); s.add_argument("--opacity", type=float, default=0.8)
    s.add_argument("--softness", type=float, default=0); s.set_defaults(fn=cmd_shadow)

    b = sub.add_parser("blur"); b.add_argument("inp"); b.add_argument("out")
    b.add_argument("--edge", choices=edges, default="top"); b.add_argument("--extent", type=float, default=0.4)
    b.add_argument("--radius", type=float, default=20); b.add_argument("--curve", choices=curves, default="smooth")
    b.add_argument("--uniform", action="store_true"); b.add_argument("--feather", type=float, default=30)
    b.set_defaults(fn=cmd_blur)

    k = sub.add_parser("bake"); k.add_argument("inp"); k.add_argument("out"); k.add_argument("layers", nargs="+")
    k.add_argument("--focus", default="0.5,0.5"); k.set_defaults(fn=cmd_bake)

    f = sub.add_parser("fit"); f.add_argument("inp"); f.add_argument("out")
    f.add_argument("--size", default="1080x1350"); f.add_argument("--focus", default="0.5,0.5")
    f.set_defaults(fn=cmd_fit)

    gd = sub.add_parser("guides"); gd.add_argument("inp"); gd.add_argument("out")
    gd.add_argument("--bottom", choices=["reels", "stories"], default="reels"); gd.set_defaults(fn=cmd_guides)

    sb = sub.add_parser("sidebyside"); sb.add_argument("out"); sb.add_argument("ad"); sb.add_argument("others", nargs="+")
    sb.add_argument("--height", type=int, default=900); sb.set_defaults(fn=cmd_sidebyside)

    u = sub.add_parser("upload"); u.add_argument("file"); u.add_argument("url"); u.set_defaults(fn=cmd_upload)

    a = p.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
