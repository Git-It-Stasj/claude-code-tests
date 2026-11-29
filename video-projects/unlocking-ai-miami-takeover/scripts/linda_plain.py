"""EP07 v2: Plain-English Summary close-up (post-only, no generation).

Each summary card lights up in turn (the card itself brightens; no outline box),
then settles to a soft glow. Slow push-in. Text is never re-rendered.

Usage: python3 scripts/linda_plain.py <out.mp4> [dur_s] [first_s] [gap_s]
Prints the ping times (s) for the timeline's ui_chime cues.
"""
import subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

SRC = "episodes/07-linda-legal/keyframes/user/S13B_plain_english_summary.png"
W, H, FPS = 1080, 1920, 30
CARDS = [(400, 565, 882, 712), (402, 716, 886, 824), (404, 830, 888, 946), (412, 960, 896, 1120)]


def ease(t):
    t = min(max(t, 0), 1)
    return t * t * (3 - 2 * t)


def main(out, dur=3.4, first=0.3, gap=0.65):
    src = np.array(Image.open(SRC).convert("RGB")).astype(np.float32)
    sh, sw = src.shape[:2]
    masks = []
    for x0, y0, x1, y1 in CARDS:
        m = Image.new("L", (sw, sh), 0)
        ImageDraw.Draw(m).rounded_rectangle((x0 + 6, y0 + 6, x1 - 6, y1 - 6), radius=18, fill=255)
        masks.append(np.array(m.filter(ImageFilter.GaussianBlur(6))).astype(np.float32)[..., None] / 255)
    warm = np.array([255, 214, 120], np.float32)
    starts = [first + i * gap for i in range(len(CARDS))]
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "15", "-pix_fmt", "yuv420p", out],
                         stdin=subprocess.PIPE)
    for i in range(int(round(dur * FPS))):
        t = i / FPS
        f = src.copy()
        for m, t0 in zip(masks, starts):
            if t < t0:
                continue
            up = ease((t - t0) / 0.18)                       # light up
            down = ease((t - t0 - 0.45) / 0.3)               # settle
            k = up * (1 - 0.65 * down)                       # peak 1.0 -> rest 0.35
            lit = np.minimum(f * (1 + 0.55 * k) + warm * 0.10 * k, 255)
            f = f * (1 - m) + lit * m
        z = 1 + 0.05 * ease(t / dur)
        cw, ch = sw / z, sh / z
        cx, cy = sw * 0.5, sh * 0.5
        im = Image.fromarray(f.clip(0, 255).astype(np.uint8)).crop(
            (int(cx - cw / 2), int(cy - ch / 2), int(cx + cw / 2), int(cy + ch / 2)))
        p.stdin.write(im.resize((W, H), Image.LANCZOS).tobytes())
    p.stdin.close(); p.wait()
    print("pings", [round(x, 2) for x in starts])


if __name__ == "__main__":
    main(sys.argv[1], *[float(x) for x in sys.argv[2:5]])
