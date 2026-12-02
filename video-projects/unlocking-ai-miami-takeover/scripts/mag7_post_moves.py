"""MAG7 EP08 post-built camera moves (0 credits), 1080x1920, 24 fps, H.264.
pan  : S21 / S27 lateral lineup pan, left to right, ending on Noelle. A crop window of the source's full height and
       9:16 width slides from x=0 to x_end with smoothstep easing (same easing for both shots).
push : S22 / S28 low hero shot from the water. Slow eased push-in (1 -> Z about a focus point on the group) and an
       animated ocean: rows below the barrier foam line are displaced by travelling sine ripples whose amplitude
       grows toward camera, with a soft mask so the barrier, foam and people never move.
Usage: python3 scripts/mag7_post_moves.py pan  src.png out.mp4 x_end dur_s
       python3 scripts/mag7_post_moves.py push src.png out.mp4 dur_s zoom water_y fx fy"""
import sys, subprocess, cv2, numpy as np
W, H, FPS = 1080, 1920, 24
def ease(e): return e * e * (3 - 2 * e)
def writer(out):
    return subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}',
                             '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'slow', '-crf', '15',
                             '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
mode, src, out = sys.argv[1:4]; im = cv2.imread(src); sh, sw = im.shape[:2]
if mode == 'pan':
    x_end, dur = float(sys.argv[4]), float(sys.argv[5]); N = round(dur * FPS); cw = sh * W / H
    p = writer(out)
    for i in range(N):
        x = x_end * ease(i / (N - 1)); s = W / cw
        M = np.float32([[s, 0, -x * s], [0, s, 0]])                # sub-pixel crop + scale in one resample
        p.stdin.write(cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REFLECT).tobytes())
    p.stdin.close(); p.wait(); print(out, N, 'frames, window', round(cw), 'px, x 0 ->', x_end)
elif mode == 'push':
    dur, Z, wy, fx, fy = map(float, sys.argv[4:9]); N = round(dur * FPS)
    yy, xx = np.mgrid[0:sh, 0:sw].astype(np.float32)
    depth = np.clip((yy - wy) / (sh - wy), 0, 1)                   # 0 at the foam line, 1 at the bottom edge
    mask = np.clip((yy - wy) / 14.0, 0, 1)                         # soft start just below the foam
    cw, ch = sw, sw * H / W                                        # 9:16 window of the source (752 x 1337)
    p = writer(out)
    for i in range(N):
        t = i / FPS
        amp = mask * (2.0 + 18.0 * depth ** 1.3)                   # R02: ~2.5x stronger, visibly rolling
        dx = amp * (0.6 * np.sin(2 * np.pi * (yy / (18 + 40 * depth) - 0.9 * t)) + 0.4 * np.sin(2 * np.pi * (xx / 140 + yy / 60 + 0.55 * t)))
        dy = amp * 0.35 * np.sin(2 * np.pi * (xx / 95 - yy / 45 + 0.7 * t))
        fr = cv2.remap(im, xx + dx, yy + dy, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
        lum = fr.astype(np.float32).max(2, keepdims=True) / 255.0             # travelling glints on the bright crests
        gl = 1 + mask[..., None] * 0.22 * lum * np.sin(2 * np.pi * (xx / 90 + yy / (45 + 60 * depth) - 1.1 * t))[..., None]
        fr = np.clip(fr * gl, 0, 255).astype(np.uint8)
        z = 1 + (Z - 1) * ease(i / (N - 1))
        s0 = W / cw; s = s0 * z                                    # z=1: centre 9:16 window; zoom about the focus
        px, py = fx * s0, (fy - (sh - ch) / 2) * s0                # focus point's position on screen at z=1
        ox, oy = px - fx * s, py - fy * s
        M = np.float32([[s, 0, ox], [0, s, oy]])
        p.stdin.write(cv2.warpAffine(fr, M, (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REFLECT).tobytes())
    p.stdin.close(); p.wait(); print(out, N, 'frames, zoom 1 ->', Z, 'about', (fx, fy))
