"""MAG7 plate assets lettered to look like the approved BBY TIGR plate (user's photo-derived design).

1. blank(): removes the BBY TIGR lettering (band refilled from clean paper above/below; orange and FLORIDA kept).
2. Lettering matches the photo:
   - B Y T I G R are the photo's own letterforms, cut from BBY_TIGR_florida_plate.png.
   - Every other letter is Bebas Neue (templates/fonts, OFL), normalised to the photo's cap height (130 px),
     letter width (photo B = 65 px), stem (23 px) and softened corners.
   - Photo spacing: 8 px between letters, 48 px word gap; text wider than the band is squeezed horizontally.
   - Rendered with the photo's look: near-black ink (9,6,6), soft edge, cool-white halo, pink band paper.
   BBY TIGR itself is never rebuilt: the photo file stays the master.
Writes assets/plates/<TEXT>_florida_plate.png (RGBA 600x300), BLANK_florida_plate.png and a contact sheet
(photo BBY TIGR first, then a rebuilt BBY TIGR as the calibration check, then the eight plates).
Usage: python3 scripts/mag7_hero_plates.py"""
import os
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, 'assets/plates')
SRC = os.path.join(P, 'BBY_TIGR_florida_plate.png')
FONT = os.path.join(ROOT, 'templates/fonts/BebasNeue-Regular.woff')
LABEL = os.path.join(ROOT, 'templates/fonts/Anton-Regular.ttf')
PLATES = ['IFALO UP', 'FNE PRNT', 'WEB BOSS', 'FIND ME', 'GT LEADS', 'I POST 4U', 'TIME BAC', 'RNG RNG']
Y0, Y1, X0, X1 = 124, 258, 53, 558          # measured BBY TIGR lettering band

def blank():
    im = np.array(Image.open(SRC).convert('RGBA')); rgb = im[..., :3].astype(np.float32); a = im[..., 3]
    hsv = cv2.cvtColor(im[..., :3], cv2.COLOR_RGB2HSV)
    orange = (hsv[..., 1] > 120) & (hsv[..., 2] > 120)        # keep the orange/leaves out of the paper estimate
    orange = cv2.dilate(orange.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
    m = np.zeros(rgb.shape[:2], bool); m[Y0 - 12:Y1 + 12, X0 - 16:X1 + 16] = True   # whole lettering band (the
    m &= ~orange                                                                     # photo's letters carry a halo)
    # paper colour: only clean paper pixels (light, unsaturated; no ink, bolts, orange or yellow smudge)
    # from strips above and below the band, averaged per column, smoothed, blended top-to-bottom
    paper = (rgb.min(2) > 205) & (hsv[..., 1] < 40) & ~orange
    gmed = np.median(rgb[paper], 0)
    def strip(y0, y1):
        w = paper[y0:y1].astype(np.float32)[..., None]
        col = (rgb[y0:y1] * w).sum(0) / np.maximum(w.sum(0), 1)
        col[w.sum(0)[:, 0] < 1] = gmed
        return cv2.GaussianBlur(col[None], (0, 0), 25)[0]
    ya, yb = Y0 - 16, Y1 + 16
    top, bot = strip(ya - 22, ya), strip(yb, yb + 14)
    t = ((np.arange(rgb.shape[0]) - ya) / (yb - ya)).clip(0, 1)[:, None, None]
    bg = top[None] * (1 - t) + bot[None] * t
    soft = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.5)[..., None]
    out = rgb * (1 - soft) + bg * soft
    return np.dstack([np.clip(out, 0, 255).astype(np.uint8), a])

# ---------------- glyphs ----------------
U = 4                                                     # supersample factor
BX = {'B': (51, 116), 'Y': (193, 265), 'T': (313, 378), 'I': (388, 410), 'G': (421, 487), 'R': (496, 562)}
TOP, BOT = 122, 256                                       # photo cap top / baseline
GAP, WORD = 8 * U, 48 * U                                 # photo letter gap / word gap
INK = np.array([9, 6, 6], np.float32)                     # measured on the photo
HALO = np.array([245, 255, 255], np.float32)
PAPER, BLANKMED = np.array([247, 238, 235], np.float32), np.array([244, 244, 235], np.float32)

def _crop(m):
    ys, xs = np.where(m > 0); return m[ys.min():ys.max() + 1, xs.min():xs.max() + 1]

def _photo_glyphs():
    lum = np.array(Image.open(SRC).convert('RGB')).astype(np.float32).mean(2); out = {}
    for ch, (x0, x1) in BX.items():
        up = cv2.resize(lum[TOP - 6:BOT + 6, x0 - 4:x1 + 4], None, fx=U, fy=U, interpolation=cv2.INTER_CUBIC)
        n, lab, st, _ = cv2.connectedComponentsWithStats((up < 125).astype(np.uint8))
        out[ch] = _crop((lab == 1 + np.argmax(st[1:, 4])).astype(np.uint8) * 255)   # the letter only
    cap = out['T'].shape[0]
    for ch in out: out[ch] = (cv2.resize(out[ch], (out[ch].shape[1], cap)) > 127).astype(np.uint8) * 255
    return out, cap

PH, CAPU = _photo_glyphs()
STEM, BW = PH['I'].shape[1], PH['B'].shape[1]

def _bebas(ch, size):
    f = ImageFont.truetype(FONT, size); b = ImageDraw.Draw(Image.new('L', (1, 1))).textbbox((0, 0), ch, font=f)
    im = Image.new('L', (b[2] - b[0] + 20, b[3] - b[1] + 20), 0); ImageDraw.Draw(im).text((10 - b[0], 10 - b[1]), ch, font=f, fill=255)
    return _crop((np.array(im) > 127).astype(np.uint8) * 255)

SIZE = 400
for _ in range(3): SIZE = int(SIZE * CAPU / _bebas('T', SIZE).shape[0])
KX = BW / _bebas('B', SIZE).shape[1]                      # widen Bebas to the photo's letter width

def _norm(a):
    return (cv2.resize(a, (max(1, int(a.shape[1] * KX)), CAPU), interpolation=cv2.INTER_LINEAR) > 127).astype(np.uint8) * 255

GROW = max(0, (STEM - _norm(_bebas('I', SIZE)).shape[1]) // 2)

def _synth(ch):
    a = _norm(_bebas(ch, SIZE))
    if GROW:                                               # thicken to the photo's stem
        a = cv2.copyMakeBorder(a, GROW, GROW, GROW, GROW, cv2.BORDER_CONSTANT)
        a = cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * GROW + 1, 2 * GROW + 1)))
        a = cv2.resize(a, (a.shape[1], CAPU), interpolation=cv2.INTER_LINEAR)
    return _crop((cv2.GaussianBlur(a, (0, 0), 2 * U) > 127).astype(np.uint8) * 255)   # softened corners

def word_mask(text, use_photo=True):
    gs = [None if c == ' ' else (PH[c] if use_photo and c in PH else _synth(c)) for c in text]
    m = np.zeros((CAPU, sum(WORD if g is None else g.shape[1] for g in gs) + GAP * len(gs)), np.uint8); x = 0
    for g in gs:
        if g is None: x += WORD - GAP
        else: m[:, x:x + g.shape[1]] = np.maximum(m[:, x:x + g.shape[1]], g); x += g.shape[1]
        x += GAP
    return m[:, :x - GAP]

def plate(text, base, use_photo=True):
    m = word_mask(text, use_photo); tw = (X1 - X0 + 6) * U
    squeeze = min(1.0, tw / m.shape[1])
    if squeeze < 1: m = cv2.resize(m, (tw, m.shape[0]), interpolation=cv2.INTER_AREA)
    full = np.zeros((300 * U, 600 * U), np.float32)
    x = int((X0 + X1) / 2 * U - m.shape[1] / 2); full[TOP * U:TOP * U + CAPU, x:x + m.shape[1]] = m / 255.0
    core = cv2.resize(full, (600, 300), interpolation=cv2.INTER_AREA)
    ink = cv2.GaussianBlur(core, (0, 0), 1.9)                                  # photo edge ramp
    halo = cv2.GaussianBlur(cv2.dilate(core, np.ones((9, 9), np.uint8)), (0, 0), 2.5)
    out = base[..., :3].astype(np.float32)
    bm = np.zeros((300, 600), np.float32); bm[Y0 - 12:Y1 + 12, X0 - 16:X1 + 16] = 1
    bm = cv2.GaussianBlur(bm, (0, 0), 4)[..., None]                            # pink band paper like the photo
    out = out * (1 - bm) + np.clip(out * (PAPER / BLANKMED), 0, 255) * bm
    out = out * (1 - halo[..., None]) + HALO * halo[..., None]
    out = out * (1 - ink[..., None]) + INK * ink[..., None]
    return Image.fromarray(np.dstack([np.clip(out, 0, 255).astype(np.uint8), base[..., 3]])), squeeze

if __name__ == '__main__':
    base = blank(); Image.fromarray(base).save(os.path.join(P, 'BLANK_florida_plate.png'))
    tiles = [('BBY TIGR (photo master)', Image.open(SRC).convert('RGBA')),
             ('BBY TIGR rebuilt (calibration only)', plate('BBY TIGR', base)[0])]
    for t in PLATES:
        im, sq = plate(t, base); fn = os.path.join(P, t.replace(' ', '_') + '_florida_plate.png'); im.save(fn)
        tiles.append((t, im)); print(fn, 'squeeze', round(sq, 2))
    lab = ImageFont.truetype(LABEL, 24)
    sheet = Image.new('RGB', (2 * 620 + 20, 5 * 350 + 20), (60, 50, 70)); d = ImageDraw.Draw(sheet)
    for i, (n, im) in enumerate(tiles):
        x, y = 20 + (i % 2) * 620, 20 + (i // 2) * 350
        sheet.paste(im, (x, y), im); d.text((x, y + 302), n, font=lab, fill=(245, 240, 230))
    sheet.save(os.path.join(P, 'MAG7_PLATES_contact.png'))
