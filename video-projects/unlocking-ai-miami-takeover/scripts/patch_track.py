"""Hold a region of frame 0 still on a moving clip: track a reference box, paste the frame-0 patch at the tracked offset.

Usage: python3 scripts/patch_track.py in.mp4 out.mp4 <ref x y w h> <patch x y w h> [search=20] [feather=8]
Used for EP07 S02: Grok ticked the checklist boxes; this keeps them empty as drawn.
"""
import subprocess, sys, json
import numpy as np


def probe(p):
    s = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries",
        "stream=width,height,r_frame_rate", "-of", "json", p], capture_output=True, text=True).stdout)["streams"][0]
    return s["width"], s["height"], s["r_frame_rate"]


def main(src, dst, rx, ry, rw, rh, px, py, pw, ph, search=20, feather=8):
    W, H, fps = probe(src)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3).copy()
    g = lambda f: f.astype(np.float32).mean(2)
    tmpl = g(fr[0])[ry:ry + rh, rx:rx + rw]
    tmpl = tmpl - tmpl.mean()
    patch = fr[0][py:py + ph, px:px + pw].astype(np.float32)
    m = np.ones((ph, pw), np.float32)
    for i in range(feather):
        a = (i + 1) / (feather + 1)
        m[i] = np.minimum(m[i], a); m[-1 - i] = np.minimum(m[-1 - i], a)
        m[:, i] = np.minimum(m[:, i], a); m[:, -1 - i] = np.minimum(m[:, -1 - i], a)
    dx = dy = 0
    for k, f in enumerate(fr):
        gg = g(f); best = None
        for ddy in range(dy - 4, dy + 5):
            for ddx in range(dx - 4, dx + 5):
                if abs(ddx) > search or abs(ddy) > search: continue
                w = gg[ry + ddy:ry + ddy + rh, rx + ddx:rx + ddx + rw]
                if w.shape != tmpl.shape: continue
                s = ((w - w.mean()) * tmpl).sum()
                if best is None or s > best[0]: best = (s, ddx, ddy)
        _, dx, dy = best
        y0, x0 = py + dy, px + dx
        reg = f[y0:y0 + ph, x0:x0 + pw].astype(np.float32)
        f[y0:y0 + ph, x0:x0 + pw] = (patch * m[..., None] + reg * (1 - m[..., None])).clip(0, 255).astype(np.uint8)
        if k % 12 == 0: print(k, dx, dy)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", fps, "-i", "-",
                    "-i", src, "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "copy", dst],
                   input=fr.tobytes(), check=True)


if __name__ == "__main__":
    a = sys.argv[1:]
    main(a[0], a[1], *map(int, a[2:]))
