"""Render transparent 1080x1920 overlay PNGs for the vertical edit.

Usage: python3 scripts/build_overlays.py <episode_manifest.json> <out_dir>
Produces: title.png, endcard.png, <lower_third.file> (default rachel_lt.png), cap_<id>.png
"""
import json, sys, os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = os.path.join(ROOT, "templates", "fonts")
BANG = os.path.join(FONTS, "Bangers-Regular.ttf")
ANTON = os.path.join(FONTS, "Anton-Regular.ttf")
W, H = 1080, 1920
YELLOW = (255, 214, 10, 255)
PINK = (255, 46, 160, 255)
WHITE = (255, 255, 255, 255)
BLACK = (10, 8, 14, 255)


def font(path, size):
    return ImageFont.truetype(path, size)


def text_w(d, s, f):
    b = d.textbbox((0, 0), s, font=f)
    return b[2] - b[0], b[3] - b[1]


def label(img, cx, y, s, f, fg, bg=BLACK, pad=(28, 14), skew=-0.12, stroke=0, stroke_fill=BLACK):
    """Comic-book slanted label (poster style): black parallelogram + text."""
    d = ImageDraw.Draw(img)
    tw, th = text_w(d, s, f)
    bw, bh = tw + pad[0] * 2, th + pad[1] * 2
    x0 = cx - bw // 2
    off = int(bh * abs(skew))
    d.polygon([(x0 + off, y), (x0 + bw + off, y), (x0 + bw - off, y + bh), (x0 - off, y + bh)], fill=bg)
    d.text((cx - tw // 2, y + pad[1] - d.textbbox((0, 0), s, font=f)[1]), s, font=f, fill=fg,
           stroke_width=stroke, stroke_fill=stroke_fill)
    return y + bh


def big(img, cx, y, s, f, fg, stroke=8, stroke_fill=BLACK, shadow=PINK):
    d = ImageDraw.Draw(img)
    tw, th = text_w(d, s, f)
    top = d.textbbox((0, 0), s, font=f)[1]
    d.text((cx - tw // 2 + 8, y - top + 8), s, font=f, fill=shadow, stroke_width=stroke, stroke_fill=shadow)
    d.text((cx - tw // 2, y - top), s, font=f, fill=fg, stroke_width=stroke, stroke_fill=stroke_fill)
    return y + th


def endcard(m, out):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    # soft dark scrim behind the text block for legibility over sky
    scrim = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(scrim)
    for i in range(0, 900):
        a = int(150 * (1 - i / 900))
        sd.line([(0, 150 + i), (W, 150 + i)], fill=(20, 0, 40, a))
    img.alpha_composite(scrim)
    l = m["end_card"]["lines"]
    y = 230
    y = big(img, W // 2, y, l[0].replace(" CHALLENGE", ""), font(BANG, 150), YELLOW) + 6   # UNLOCKING AI
    y = big(img, W // 2, y, "CHALLENGE", font(BANG, 150), YELLOW) + 34
    y = label(img, W // 2, y, l[1], font(ANTON, 50), WHITE) + 40                            # BUILD AN AI-AMPLIFIED BUSINESS
    l = (l + ["", "", "", ""])[:6]
    if l[2]:
        y = big(img, W // 2, y, l[2], font(BANG, 132), WHITE, shadow=PINK) + 30             # BLACK FRIDAY (optional)
    if l[3]:
        y = label(img, W // 2, y, l[3], font(ANTON, 58), YELLOW) + 22                       # date (optional)
    tail = "  •  ".join(x for x in (l[4], l[5]) if x)                                       # time • LIVE, or just LIVE
    if tail:
        if not (l[2] or l[3] or l[4]):                                                       # evergreen (EP02): big LIVE badge; EP01 pack keeps the pill
            y = label(img, W // 2, y + 10, tail, font(BANG, 120), BLACK, bg=YELLOW, pad=(48, 10))
        else:
            y = label(img, W // 2, y, tail, font(ANTON, 58), BLACK, bg=YELLOW)
    # registration pill, above bottom UI safe zone
    ec = m["end_card"]
    promo = ec.get("promo")
    y = 1600 if promo else 1650          # lift the pill when a promo line sits under it
    y = label(img, W // 2, y, ec.get("cta") or ("REGISTER: " + ec["registration"]), font(ANTON, 44), WHITE, bg=PINK, skew=-0.08)
    if promo:                            # e.g. "USE CODE GTA6LI  •  $27 → $1"
        label(img, W // 2, y + 14, promo, font(ANTON, 44), BLACK, bg=YELLOW, skew=-0.08)
    img.save(out)


def title(out):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    y = 190
    y = big(img, W // 2, y, "UNLOCKING AI", font(BANG, 120), WHITE, shadow=(0, 0, 0, 180)) + 4
    big(img, W // 2, y, "MIAMI TAKEOVER", font(BANG, 132), PINK, stroke=8, shadow=(0, 0, 0, 180))
    img.save(out)


def employee_lt(out, name="RACHEL", role="AI RECEPTIONIST"):
    """AI-employee name label (top of frame, clear of captions) + 'Dramatization' note."""
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    y = label(img, W // 2, 210, name.upper(), font(BANG, 92), YELLOW) + 10
    label(img, W // 2, y, role.upper(), font(ANTON, 46), WHITE)
    d = ImageDraw.Draw(img)
    s, f = "Dramatization", font(ANTON, 28)
    tw, _ = text_w(d, s, f)
    d.text(((W - tw) // 2, 1560), s, font=f, fill=(255, 255, 255, 190), stroke_width=2, stroke_fill=BLACK)
    img.save(out)


def caption(text, out, y=1330):
    """Burned-in subtitle, mobile-safe (above bottom UI, clear of right rail)."""
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    f = font(ANTON, 62)
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if text_w(d, t, f)[0] > 860 and cur:
            lines.append(cur); cur = w_
        else:
            cur = t
    lines.append(cur)
    for i, ln in enumerate(lines):
        tw, th = text_w(d, ln, f)
        d.text(((W - tw) // 2, y + i * 82), ln, font=f, fill=WHITE, stroke_width=7, stroke_fill=BLACK)
    img.save(out)


# ---------------- 16:9 (1920x1080) layouts ----------------
def endcard_wide(m, out):
    """Top band over the sky (title + event lines), bottom band (register + promo). Car/plate in the middle stays clear."""
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(img)
    for i in range(0, 380):                       # top scrim
        sd.line([(0, i), (W, i)], fill=(20, 0, 40, int(170 * (1 - i / 380))))
    for i in range(0, 260):                       # bottom scrim
        sd.line([(0, H - i), (W, H - i)], fill=(20, 0, 40, int(170 * (1 - i / 260))))
    l = m["end_card"]["lines"]
    y = 40
    y = big(img, W // 2, y, l[0], font(BANG, 120), YELLOW) + 14                              # UNLOCKING AI CHALLENGE
    y = label(img, W // 2, y, l[1], font(ANTON, 40), WHITE) + 16                             # BUILD AN AI-AMPLIFIED BUSINESS
    parts = [x for x in l[2:6] if x]
    if parts:
        label(img, W // 2, y, "  •  ".join(parts), font(ANTON, 44), BLACK, bg=YELLOW)         # LIVE ONLINE • LIMITED SEATS
    ec = m["end_card"]
    promo = ec.get("promo")
    y = H - 200 if promo else H - 130
    y = label(img, W // 2, y, "REGISTER: " + ec["registration"], font(ANTON, 42), WHITE, bg=PINK, skew=-0.08)
    if promo:
        label(img, W // 2, y + 12, promo, font(ANTON, 40), BLACK, bg=YELLOW, skew=-0.08)
    img.save(out)


def title_wide(out):
    """Title in the open sky, upper right (S01 has buildings on the left)."""
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    cx = int(W * 0.70)
    y = big(img, cx, 90, "UNLOCKING AI", font(BANG, 120), WHITE, shadow=(0, 0, 0, 180)) + 4
    big(img, cx, y, "MIAMI TAKEOVER", font(BANG, 132), PINK, stroke=8, shadow=(0, 0, 0, 180))
    img.save(out)


def employee_lt_wide(out, name="RACHEL", role="AI RECEPTIONIST"):
    """Name label top-left over the soft background of the phone insert."""
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    cx = 380
    y = label(img, cx, 70, name.upper(), font(BANG, 84), YELLOW) + 10
    label(img, cx, y, role.upper(), font(ANTON, 40), WHITE)
    d = ImageDraw.Draw(img)
    s, f = "Dramatization", font(ANTON, 26)
    d.text((40, H - 60), s, font=f, fill=(255, 255, 255, 190), stroke_width=2, stroke_fill=BLACK)
    img.save(out)


def caption_wide(text, out):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    f = font(ANTON, 58)
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if text_w(d, t, f)[0] > 1500 and cur:
            lines.append(cur); cur = w_
        else:
            cur = t
    lines.append(cur)
    y = H - 70 - 76 * len(lines)
    for i, ln in enumerate(lines):
        tw, th = text_w(d, ln, f)
        d.text(((W - tw) // 2, y + i * 76), ln, font=f, fill=WHITE, stroke_width=7, stroke_fill=BLACK)
    img.save(out)


if __name__ == "__main__":
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from manifest_util import load
    m = load(sys.argv[1], check=False)
    out = sys.argv[2]
    os.makedirs(out, exist_ok=True)
    W, H = m.get("frame", [W, H])
    wide = W > H
    (endcard_wide if wide else endcard)(m, os.path.join(out, "endcard.png"))
    (title_wide if wide else title)(os.path.join(out, "title.png"))
    lt = m.get("lower_third", {"name": "RACHEL", "role": "AI RECEPTIONIST", "file": "rachel_lt.png"})
    (employee_lt_wide if wide else employee_lt)(os.path.join(out, lt.get("file", "employee_lt.png")), lt["name"], lt["role"])
    for c in m.get("captions", []):
        if wide:
            caption_wide(c["text"], os.path.join(out, f"cap_{c['id']}.png"))
        else:
            caption(c["text"], os.path.join(out, f"cap_{c['id']}.png"), y=c.get("y", 1330))
    print("ok")
