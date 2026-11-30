"""MAG7 S29: animated contract-review redline, 4 s, with Linda's VO.
Timeline (s): VO starts 0.30 ("discrepancy" ~1.20-1.95); highlighter wipes 1.20-1.75;
red strike draws 2.30-2.55; caret + EIGHT pop in 2.65-2.95; hold to 4.00. Slow push 1.00->1.05 throughout.
Usage: python3 build_s29_anim.py
"""
import os, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from build_title_cards import layout, kenburns, W, H, FPS, WHITE, BANG, HERE
EP = os.path.abspath(os.path.join(HERE, '../..'))
VO = os.path.join(EP, '05_AUDIO/VO/MAG7_S29_LINDA_DISCREPANCY_R01.mp3')
DUR, VO_AT = 4.0, 0.30
RED = (220, 30, 40); DARK = (40, 30, 30)

def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def back(x):  # ease-out with a small overshoot
    x = max(0.0, min(1.0, x)); c = 1.7; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2

L = layout(); sx0, sy0, sx1, sy1 = L[2][4]
glow = Image.new('RGB', (W, H), 'black'); gd = ImageDraw.Draw(glow)
for t, f, x, y, _ in L: gd.text((x, y), t, font=f, fill=(120, 90, 160))
BASE = Image.eval(glow.filter(ImageFilter.GaussianBlur(30)), lambda v: v // 2)
HX0, HY0, HX1, HY1 = sx0 - 30, sy0 - 18, sx1 + 30, sy1 + 18
fr = ImageFont.truetype(BANG, 190); b = ImageDraw.Draw(BASE).textbbox((0, 0), 'EIGHT', font=fr)
ew = b[2] - b[0]; EIGHT = Image.new('RGBA', (ew + 80, b[3] + 80), (0, 0, 0, 0))
ImageDraw.Draw(EIGHT).text((40 - b[0], 20), 'EIGHT', font=fr, fill=RED + (255,))
EIGHT = EIGHT.rotate(-4, resample=Image.BICUBIC, expand=True)
ETX, ETY = (W - ew) // 2 - 40, sy1 + 50

def frame(t):
    img = BASE.copy().convert('RGBA')
    hp = ease((t - 1.20) / 0.55); hx = HX0 + (HX1 - HX0) * hp
    if hp > 0:
        hl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(hl).rounded_rectangle((HX0, HY0, max(HX0 + 28, hx), HY1), 14, fill=(255, 220, 0, 235))
        img = Image.alpha_composite(img, hl)
    d = ImageDraw.Draw(img)
    for i, (txt, f, x, y, _) in enumerate(L):
        d.text((x, y), txt, font=f, fill=WHITE)
    if hp > 0:  # SEVEN turns dark where the highlighter has passed
        dk = Image.new('RGBA', (W, H), (0, 0, 0, 0)); txt, f, x, y, _ = L[2]
        ImageDraw.Draw(dk).text((x, y), txt, font=f, fill=DARK + (255,))
        m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).rectangle((0, 0, int(hx), H), fill=255)
        img.paste(dk, (0, 0), Image.composite(dk.getchannel('A'), Image.new('L', (W, H), 0), m))
    sp = ease((t - 2.30) / 0.25)
    if sp > 0:
        ym = (sy0 + sy1) // 2; x0, y0, x1, y1 = sx0 - 40, ym + 10, sx1 + 40, ym - 10
        d = ImageDraw.Draw(img); d.line((x0, y0, x0 + (x1 - x0) * sp, y0 + (y1 - y0) * sp), fill=RED, width=18)
    ep = (t - 2.65) / 0.30
    if ep > 0:
        s = back(ep); a = ease(ep * 2)
        e = EIGHT.resize((max(1, int(EIGHT.width * s)), max(1, int(EIGHT.height * s))), Image.LANCZOS)
        e.putalpha(e.getchannel('A').point(lambda v: int(v * a)))
        cx, cy = ETX + EIGHT.width // 2, ETY + EIGHT.height // 2
        img.alpha_composite(e, (cx - e.width // 2, cy - e.height // 2))
        if a > 0.5:
            ImageDraw.Draw(img).line((W // 2 - 40, ETY + 10, W // 2, sy1 + 15, W // 2 + 40, ETY + 10), fill=RED, width=10)
    return img.convert('RGB')

if __name__ == '__main__':
    n = int(DUR * FPS); fd = os.path.join(HERE, '_s29'); os.makedirs(fd, exist_ok=True)
    for i in range(n):
        t = i / FPS; z = 1.0 + 0.05 * ease(t / DUR); img = frame(t)
        big = img.resize((W * 2, H * 2), Image.LANCZOS); cw, ch = W * 2 / z, H * 2 / z
        x0, y0 = (W * 2 - cw) / 2, (H * 2 - ch) / 2
        big.crop((round(x0), round(y0), round(x0 + cw), round(y0 + ch))).resize((W, H), Image.LANCZOS).save(f'{fd}/{i:04d}.png')
    out = os.path.join(HERE, 'MAG7_S29_TITLE_REDLINE_ANIM_R01.mp4')
    subprocess.run(['ffmpeg', '-nostdin', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', f'{fd}/%04d.png', '-i', VO,
                    '-filter_complex', f'[1:a]adelay={int(VO_AT*1000)}:all=1,apad[a]', '-map', '0:v', '-map', '[a]', '-t', str(DUR),
                    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '16', '-c:a', 'aac', '-b:a', '192k', out], check=True)
    for f in os.listdir(fd): os.remove(os.path.join(fd, f))
    os.rmdir(fd)
