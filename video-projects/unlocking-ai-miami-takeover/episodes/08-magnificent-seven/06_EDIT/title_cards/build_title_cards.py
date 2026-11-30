"""MAG7 title cards (post-built, no generation).
S21P: black frame, THE MAGNIFICENT SEVEN, slow Ken Burns push-in, 2 s.
S29:  same card; SEVEN highlighted like a contract review, struck through in red, EIGHT written in.
Usage: python3 build_title_cards.py  (writes PNGs + preview MP4s next to this file)
"""
import os, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '../../../..'))
ANTON = os.path.join(ROOT, 'templates/fonts/Anton-Regular.ttf')
BANG = os.path.join(ROOT, 'templates/fonts/Bangers-Regular.ttf')
W, H, FPS = 1080, 1920, 30
WHITE = (245, 240, 230)

def layout():
    fs = ImageFont.truetype(ANTON, 90); fb = ImageFont.truetype(ANTON, 200)
    lines = [('THE', fs), ('MAGNIFICENT', ImageFont.truetype(ANTON, 170)), ('SEVEN', fb)]
    d = ImageDraw.Draw(Image.new('RGB', (W, H)))
    boxes = [d.textbbox((0, 0), t, font=f) for t, f in lines]
    gap = 30; total = sum(b[3] - b[1] for b in boxes) + gap * 2
    y = (H - total) // 2; out = []
    for (t, f), b in zip(lines, boxes):
        w = b[2] - b[0]; x = (W - w) // 2
        out.append((t, f, x - b[0], y - b[1], (x, y, x + w, y + b[3] - b[1])))
        y += b[3] - b[1] + gap
    return out

def card(stage=0):
    """stage 0 plain, 1 SEVEN highlighted, 2 highlighted + red strike + EIGHT."""
    L = layout()
    sx0, sy0, sx1, sy1 = L[2][4]
    # black frame with a soft purple glow behind the words
    glow = Image.new('RGB', (W, H), 'black'); gd = ImageDraw.Draw(glow)
    for t, f, x, y, _ in L: gd.text((x, y), t, font=f, fill=(120, 90, 160))
    img = Image.eval(glow.filter(ImageFilter.GaussianBlur(30)), lambda v: v // 2)
    if stage >= 1:  # highlighter goes on after the glow so it stays bright yellow
        img = img.convert('RGBA'); hl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(hl).rounded_rectangle((sx0 - 30, sy0 - 18, sx1 + 30, sy1 + 18), 14, fill=(255, 220, 0, 235))
        img = Image.alpha_composite(img, hl).convert('RGB')
    d = ImageDraw.Draw(img)
    for i, (t, f, x, y, _) in enumerate(L):
        d.text((x, y), t, font=f, fill=(40, 30, 30) if (stage >= 1 and i == 2) else WHITE)
    if stage >= 2:
        RED = (220, 30, 40); ym = (sy0 + sy1) // 2
        d.line((sx0 - 40, ym + 10, sx1 + 40, ym - 10), fill=RED, width=18)
        fr = ImageFont.truetype(BANG, 190)
        b = d.textbbox((0, 0), 'EIGHT', font=fr); w = b[2] - b[0]
        tx = (W - w) // 2; ty = sy1 + 50
        rot = Image.new('RGBA', (w + 80, b[3] + 80), (0, 0, 0, 0))
        ImageDraw.Draw(rot).text((40 - b[0], 20), 'EIGHT', font=fr, fill=RED + (255,))
        rot = rot.rotate(-4, resample=Image.BICUBIC, expand=True)
        img.paste(rot, (tx - 40, ty), rot)
        # caret pointing up to the struck word
        d.line((W // 2 - 40, ty + 10, W // 2, sy1 + 15, W // 2 + 40, ty + 10), fill=RED, width=10)
    return img

def kenburns(img, path, secs=2.0, z0=1.0, z1=1.08):
    n = int(secs * FPS); fr = os.path.join(HERE, '_frames'); os.makedirs(fr, exist_ok=True)
    big = img.resize((W * 2, H * 2), Image.LANCZOS)
    for i in range(n):
        t = i / (n - 1); t = t * t * (3 - 2 * t); z = z0 + (z1 - z0) * t
        cw, ch = W * 2 / z, H * 2 / z; x0 = (W * 2 - cw) / 2; y0 = (H * 2 - ch) / 2
        big.crop((round(x0), round(y0), round(x0 + cw), round(y0 + ch))).resize((W, H), Image.LANCZOS).save(f'{fr}/{i:04d}.png')
    subprocess.run(['ffmpeg', '-nostdin', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', f'{fr}/%04d.png',
                    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '16', path], check=True)
    for f in os.listdir(fr): os.remove(os.path.join(fr, f))
    os.rmdir(fr)

if __name__ == '__main__':
    for s, name in [(0, 'S21P_TITLE_SEVEN'), (1, 'S29_TITLE_HIGHLIGHT'), (2, 'S29_TITLE_REDLINE_EIGHT')]:
        card(s).save(os.path.join(HERE, f'MAG7_{name}_R01.png'))
    kenburns(card(0), os.path.join(HERE, 'MAG7_S21P_TITLE_KENBURNS_2s_PREVIEW.mp4'))
