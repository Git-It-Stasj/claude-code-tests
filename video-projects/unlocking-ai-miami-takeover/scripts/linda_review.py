"""EP07 v2: Linda reviews the contract (post-only, no generation).

Starts from S13A with the yellow highlights and green checks removed, then:
highlight bands wipe in left-to-right one by one, each check pops in after its band,
and the Items for Review box pulses. Slow push-in. Text is never re-rendered.

Usage: python3 scripts/linda_review.py <out.mp4> [dur_s] [first_band_s] [gap_s]
Prints the ping times (s) for the timeline's ui_chime cues.
"""
import subprocess, sys
import numpy as np
from PIL import Image, ImageFilter

SRC = "episodes/07-linda-legal/keyframes/user/S13A_contract_analysis_closeup.png"
W, H, FPS = 1080, 1920, 30
BANDS = [(774, 811), (876, 918), (965, 1012)]          # yellow highlight rows (source px)
DOC_X = (150, 425)
CHECKS = [(652, 700), (731, 779), (810, 858)]          # green check rows
CHK_X = (476, 540)
REVIEW = (468, 878, 885, 1005)                         # x0, y0, x1, y1 of Items for Review box


def ease(t):
    t = min(max(t, 0), 1)
    return t * t * (3 - 2 * t)


def main(out, dur=3.6, start=0.25, gap=0.7):
    src = np.array(Image.open(SRC).convert("RGB")).astype(np.float32)
    r, g, b = src[..., 0], src[..., 1], src[..., 2]

    # --- highlight-free base: yellow pixels in the doc -> paper colour
    yel = (r > 170) & (g > 140) & (b < 140) & (r - b > 70)
    doc = np.zeros(yel.shape, bool)
    for y0, y1 in BANDS:
        doc[y0 - 4:y1 + 5, DOC_X[0]:DOC_X[1]] = True
    hm = Image.fromarray(((yel & doc) * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5))
    hmask = np.array(hm).astype(np.float32)[..., None] / 255
    paper = np.median(src[700:760, 170:400].reshape(-1, 3), axis=0)
    base = src * (1 - hmask) + paper * hmask
    # restore faint grey text lines through the removed highlight
    lines = (np.abs(r - g) < 25) & (np.abs(g - b) < 35) & (r < 200) & (r > 90)
    base = np.where((lines & doc)[..., None], src, base)

    # --- check-free base: check circles -> panel colour
    for y0, y1 in CHECKS:
        cy0, cy1 = y0 - 4, y1 + 5
        panel = np.median(np.concatenate([src[cy0:cy1, CHK_X[0] - 10:CHK_X[0] - 4].reshape(-1, 3), src[cy0:cy1, CHK_X[1] + 2:CHK_X[1] + 6].reshape(-1, 3)]), axis=0)
        base[cy0:cy1, CHK_X[0]:CHK_X[1]] = panel

    n = int(round(dur * FPS))
    band_t = [start + i * gap for i in range(3)]   # wipe start per band
    wipe = 0.45
    check_t = [t + wipe + 0.05 for t in band_t]   # pop after its band finishes
    review_t = check_t[-1] + 0.45
    pings = check_t + [review_t]

    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "15", "-pix_fmt", "yuv420p", out],
                         stdin=subprocess.PIPE)
    sh, sw = src.shape[:2]
    for i in range(n):
        t = i / FPS
        f = base.copy()
        for (y0, y1), t0 in zip(BANDS, band_t):
            k = ease((t - t0) / wipe)
            if k <= 0:
                continue
            xe = int(DOC_X[0] + (DOC_X[1] - DOC_X[0]) * k)
            sl = (slice(y0 - 4, y1 + 5), slice(DOC_X[0], xe))
            m = hmask[sl]
            f[sl] = f[sl] * (1 - m) + src[sl] * m
        for (y0, y1), t0 in zip(CHECKS, check_t):
            k = ease((t - t0) / 0.15)
            if k <= 0:
                continue
            sl = (slice(y0 - 4, y1 + 5), slice(CHK_X[0], CHK_X[1]))
            f[sl] = f[sl] * (1 - k) + src[sl] * k
            if t - t0 < 0.35:  # brief flash on pop
                f[sl] = np.minimum(f[sl] * (1 + 0.35 * (1 - (t - t0) / 0.35)), 255)
        if t >= review_t:
            x0, y0, x1, y1 = REVIEW
            pulse = 0.18 * (0.5 + 0.5 * np.sin((t - review_t) * 2 * np.pi * 1.6))
            f[y0:y1, x0:x1] = np.minimum(f[y0:y1, x0:x1] * (1 + pulse), 255)
        # slow push-in toward the panel centre
        z = 1 + 0.06 * ease(t / dur)
        cw, ch = sw / z, sh / z
        cx, cy = sw * 0.5, sh * 0.5
        im = Image.fromarray(f.clip(0, 255).astype(np.uint8)).crop(
            (int(cx - cw / 2), int(cy - ch / 2), int(cx + cw / 2), int(cy + ch / 2)))
        p.stdin.write(im.resize((W, H), Image.LANCZOS).tobytes())
    p.stdin.close(); p.wait()
    print("pings", [round(x, 2) for x in pings])


if __name__ == "__main__":
    main(sys.argv[1], *[float(x) for x in sys.argv[2:5]])
