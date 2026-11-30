"""MAG7 S06-S12 post-built wheel roll-ins (0 credits): the free method from the animation brief.

For each shot the arriving car is cut out of its approved END frame (difference against the empty
wheel camera master; the backgrounds line up to a few levels) and slid in nose-first from screen-right
over the START frame (the previous shot's END frame; S06 starts on CAM_WHEEL_EMPTY_R02).
  - Timing per the brief: constant speed to 1.2 s, smooth braking, stop exactly on the END pose at
    1.65 s, hold to 2.0 s. The last frame is the END frame exactly.
  - The rim turns counter-clockwise by distance / rolling radius and lands at 0 deg on the stop, so
    the spokes match the END frame. The tyre, its lighting and the arch stay unrotated.
  - Braking nose-dip and a damped 2-3 px suspension settle on the body only (wheel stays on the ground).
  - The END frames crop each car's nose at the left edge, so a nose cap is added off-screen: the
    body's edge colours extended ~70 px left under a rounded, inked bumper curve, and the reflection
    faded out in front of it. It is only seen while the car moves; at rest it is outside the frame.
  - Motion blur: 10 sub-samples over a 180-degree shutter.
Input frames are never modified. Writes 04_GENERATED_CLIPS/post_built/MAG7_SHOT_<NN>_POSTBUILT_R01.mp4
(752x1344, 24 fps, 2.0 s), the 14 s sequence MAG7_S06-S12_POSTBUILT_SEQ_R01.mp4 and a QA strip.
Usage: python3 scripts/mag7_wheel_rollin.py [shot numbers, default 6..12]"""
import os, sys, subprocess
import numpy as np, cv2

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes/08-magnificent-seven')
EMPTY = os.path.join(EP, '01_REFERENCES/CAMERA_MASTERS/CAM_WHEEL_EMPTY_R02.png')
END = os.path.join(EP, '02_STORYBOARD/ACT_02/MAG7_SHOT_%02d_END_R01.png')
OUT = os.path.join(EP, '04_GENERATED_CLIPS/post_built')
FPS, DUR, T_BRAKE, T_STOP = 24, 2.0, 1.2, 1.65
SUB, SHUTTER = 10, 0.5
TYRE_K = 1.19                    # tyre outer radius / rim radius (measured on S06: 272 / 229)

def car_layer(end, empty):
    d = cv2.GaussianBlur(np.abs(end.astype(np.float32) - empty.astype(np.float32)).mean(2), (0, 0), 2)
    hard = (d > 22).astype(np.uint8)
    hard = cv2.morphologyEx(hard, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25)))
    n, lab, st, _ = cv2.connectedComponentsWithStats(hard)
    hard = (lab == 1 + np.argmax(st[1:, 4])).astype(np.uint8)           # the car
    ff = np.pad(1 - hard, 1, constant_values=1).copy(); m = np.zeros((ff.shape[0] + 2, ff.shape[1] + 2), np.uint8)
    cv2.floodFill(ff, m, (0, 0), 2); hard = ((ff[1:-1, 1:-1] != 2)).astype(np.float32)   # fill holes
    soft = np.clip((d - 9) / 20, 0, 1)                                   # reflection, contact shadow
    a = np.maximum(cv2.GaussianBlur(hard, (0, 0), 1.2), soft)
    return a

def wheel(end):
    g = cv2.medianBlur(cv2.cvtColor(end, cv2.COLOR_BGR2GRAY), 5)
    x, y, r = cv2.HoughCircles(g, cv2.HOUGH_GRADIENT, dp=1, minDist=400, param1=80, param2=40,
                               minRadius=200, maxRadius=320)[0][0]
    return float(x), float(y), float(r)

PAD, CAP = 90, 70
INKC = np.array([18, 12, 14], np.float32)                     # BGR comic ink

def nose_cap(endf, a, ground):
    """Pad car-space arrays by PAD columns on the left and draw the off-screen nose."""
    H, W = a.shape
    img = np.zeros((H, W + PAD, 3), np.float32); al = np.zeros((H, W + PAD), np.float32)
    img[:, PAD:], al[:, PAD:] = endf, a
    edge = endf[:, :4].mean(1); ys = np.where(a[:int(ground), 0] > 0.5)[0]
    xs = np.arange(W + PAD)[None, :] - PAD                       # car-space x (negative = cap)
    if len(ys):
        y0, y1 = ys.min(), ys.max(); yy = np.arange(H)[:, None]
        u = np.clip((yy - y0) / max(1, y1 - y0), 0, 1)
        e = CAP * np.sqrt(np.clip(1 - (2 * u - 1) ** 2, 0, 1)) * ((yy >= y0) & (yy <= y1))   # rounded
        inside = np.clip(e + xs + 0.5, 0, 1) * (xs < 0)          # 0 > x > -e
        dist = np.clip((xs + e) / np.maximum(e, 1), 0, 1)        # 0 at the curve, 1 at the frame edge
        col = edge[:, None, :] * (0.72 + 0.28 * dist[..., None])
        ink = np.clip(1 - np.abs(xs + e) / 2.2, 0, 1)[..., None] * (e[..., None] > 3)
        col = col * (1 - ink) + INKC * ink
        img[:, :PAD] = (col * inside[..., None])[:, :PAD]; al[:, :PAD] = inside[:, :PAD]
    # reflection under the cap: edge colours fading out in front of the nose
    fade = np.clip(1 + xs / 60.0, 0, 1) * (xs < 0)
    ry = np.arange(H) > ground
    img[ry, :PAD] = np.where(al[ry, :PAD, None] > 0, img[ry, :PAD], edge[ry][:, None, :])
    al[ry, :PAD] = np.maximum(al[ry, :PAD], (a[ry, :1] * fade[0, :PAD])[:, :])
    return img, al

def offset(t, D):
    v = D / (T_BRAKE + (T_STOP - T_BRAKE) / 2)
    if t <= 0: return D
    if t < T_BRAKE: return D - v * t
    if t < T_STOP:
        u = t - T_BRAKE; return D - v * T_BRAKE - v * u + v * u * u / (2 * (T_STOP - T_BRAKE))
    return 0.0

def dip(t):
    if t < T_BRAKE: return 0.0
    if t < T_STOP: s = (t - T_BRAKE) / (T_STOP - T_BRAKE); return 2.5 * s * s * (3 - 2 * s)
    u = t - T_STOP; return 2.5 * np.exp(-7 * u) * np.cos(2 * np.pi * 2.6 * u)

def render(n, start, end, empty):
    H, W = end.shape[:2]
    a = car_layer(end, empty)
    cx, cy, r = wheel(end); R = r * TYRE_K
    yy, xx = np.mgrid[:H, :W]; rr = np.hypot(xx - cx, yy - cy)
    rim = np.clip((r * 1.03 - rr) / 4 + 0.5, 0, 1)                      # rotating disc, feathered
    tyre = np.clip((R - rr) / 3 + 0.5, 0, 1) * a                        # wheel layer (no settle)
    body_a = a * (1 - tyre)
    cols = int(np.where(a.max(0) > 0.5)[0].min())
    D = W - cols + CAP + 12                                              # nose cap fully off-screen at t=0
    endf, startf = end.astype(np.float32), start.astype(np.float32)
    ground = cy + R
    cimg, a_p = nose_cap(endf, a, ground)
    pad = lambda m: np.pad(m, ((0, 0), (PAD, 0)) + ((0, 0),) * (m.ndim - 2))
    body_a_p = a_p.copy(); body_a_p[:, PAD:] = body_a
    tyre_p = pad(tyre)
    frames = []
    for k in range(int(DUR * FPS)):
        acc = np.zeros_like(endf)
        for s in range(SUB):
            t = (k + SHUTTER * (s + 0.5) / SUB - SHUTTER / 2) / FPS if k else 0.0
            t = max(t, 0.0); x = offset(t, D)
            ang = -np.degrees(x / R)                                     # CCW as the car moves left
            rot = cv2.warpAffine(endf, cv2.getRotationMatrix2D((cx, cy), ang, 1.0), (W, H),
                                 flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
            wimg = pad(rot * rim[..., None] + endf * (1 - rim[..., None]))
            Mb = np.float32([[1, 0, x - PAD], [0, 1, dip(t)]]); Mw = np.float32([[1, 0, x - PAD], [0, 1, 0]])
            sh = lambda im, M: cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR, borderValue=0)
            ba, bi = sh(body_a_p, Mb)[..., None], sh(cimg, Mb)
            wa, wi = sh(tyre_p, Mw)[..., None], sh(wimg, Mw)
            f = startf * (1 - ba) + bi * ba
            acc += f * (1 - wa) + wi * wa
        frames.append(np.clip(acc / SUB, 0, 255).astype(np.uint8))
    frames[-1] = end.copy()
    return frames, (cx, cy, r, R, D)

def write(path, frames):
    H, W = frames[0].shape[:2]
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24',
                          '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '16',
                          '-preset', 'slow', '-pix_fmt', 'yuv420p', path], stdin=subprocess.PIPE)
    for f in frames: p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait()

if __name__ == '__main__':
    shots = [int(s) for s in sys.argv[1:]] or list(range(6, 13))
    os.makedirs(OUT, exist_ok=True)
    empty = cv2.imread(EMPTY); seq = []
    for n in shots:
        start = empty if n == 6 else cv2.imread(END % (n - 1))
        frames, info = render(n, start, cv2.imread(END % n), empty)
        write(os.path.join(OUT, 'MAG7_SHOT_%02d_POSTBUILT_R01.mp4' % n), frames); seq += frames
        print('S%02d wheel centre (%.0f,%.0f) rim %.0f tyre %.0f travel %d px' % ((n,) + info))
    if shots == list(range(6, 13)):
        write(os.path.join(OUT, 'MAG7_S06-S12_POSTBUILT_SEQ_R01.mp4'), seq)
