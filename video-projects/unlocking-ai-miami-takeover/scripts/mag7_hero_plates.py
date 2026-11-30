"""MAG7 plate assets from the approved BBY TIGR plate (user's reference design: palms, FLORIDA, orange).
Removes the BBY TIGR lettering (normalised-convolution fill from the surrounding paper, orange and FLORIDA kept)
and sets each new plate text in condensed caps (Anton), dark ink, fitted to the original lettering band.
Writes assets/plates/<TEXT>_florida_plate.png (RGBA 600x300) and a contact sheet.
Usage: python3 scripts/mag7_hero_plates.py"""
import os
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, 'assets/plates')
SRC = os.path.join(P, 'BBY_TIGR_florida_plate.png')
FONT = os.path.join(ROOT, 'templates/fonts/Anton-Regular.ttf')
PLATES = ['IFALO UP', 'FNE PRNT', 'WEB BOSS', 'FIND ME', 'GT LEADS', 'I POST 4U', 'TIME BAC', 'RNG RNG']
Y0, Y1, X0, X1 = 124, 258, 53, 558          # measured BBY TIGR lettering band
INK = (24, 22, 26)

def blank():
    im = np.array(Image.open(SRC).convert('RGBA')); rgb = im[..., :3].astype(np.float32); a = im[..., 3]
    hsv = cv2.cvtColor(im[..., :3], cv2.COLOR_RGB2HSV)
    dark = rgb.sum(2) < 420                                   # ink + its anti-aliased edge
    letters = np.zeros(dark.shape, bool); letters[Y0 - 8:Y1 + 8, X0 - 10:X1 + 10] = dark[Y0 - 8:Y1 + 8, X0 - 10:X1 + 10]
    orange = (hsv[..., 1] > 120) & (hsv[..., 2] > 120)        # keep the orange/leaves out of the paper estimate
    orange = cv2.dilate(orange.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
    m = np.zeros(dark.shape, bool); m[Y0 - 12:Y1 + 12, X0 - 16:X1 + 16] = True   # whole lettering band (the photo's
    m &= ~orange                                                                  # letters carry a light halo)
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

def plate(text, base):
    img = Image.fromarray(base.copy()); d = ImageDraw.Draw(img)
    for size in range(200, 60, -2):
        f = ImageFont.truetype(FONT, size); b = d.textbbox((0, 0), text, font=f)
        if b[3] - b[1] <= (Y1 - Y0) and b[2] - b[0] <= (X1 - X0): break
    b = d.textbbox((0, 0), text, font=f); tw, th = b[2] - b[0], b[3] - b[1]
    x = (X0 + X1 - tw) / 2 - b[0]; y = Y1 - th - b[1]          # baseline on the original baseline
    layer = Image.new('RGBA', img.size, (0, 0, 0, 0)); ImageDraw.Draw(layer).text((x, y), text, font=f, fill=INK + (255,))
    layer = layer.filter(ImageFilter.GaussianBlur(0.6))        # match the photo plate's softness
    img = Image.alpha_composite(img, layer)
    return img, size

if __name__ == '__main__':
    base = blank(); Image.fromarray(base).save(os.path.join(P, 'BLANK_florida_plate.png'))
    tiles = []
    for t in PLATES:
        im, s = plate(t, base); fn = os.path.join(P, t.replace(' ', '_') + '_florida_plate.png'); im.save(fn); tiles.append(im)
        print(fn, 'font', s)
    sheet = Image.new('RGB', (2 * 620 + 20, 4 * 320 + 20), (60, 50, 70))
    for i, im in enumerate(tiles): sheet.paste(im, (20 + (i % 2) * 620, 20 + (i // 2) * 320), im)
    sheet.save(os.path.join(P, 'MAG7_PLATES_contact.png'))
