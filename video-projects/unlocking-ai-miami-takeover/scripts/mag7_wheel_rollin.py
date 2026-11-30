"""MAG7 S06-S12 post-built wheel roll-ins (0 credits): the free method from the animation brief.

R02 (director notes 2026-11-30: pier wall stuck to the hoods; ocean should move):
  - Layered scene. One background for the whole sequence: CAM_WHEEL_EMPTY_R02, with the ocean band
    animated (waves, glitter) on one clock that runs continuously across all seven shots.
  - Each car is a layer cut from its approved END frame: GrabCut seeded from the difference against
    the empty plate, then filled column by column from the hood line down to the tyre contact, so the
    wall, lights, sky and floor never travel with a car. Its reflection is the car's own silhouette
    mirrored about the ground line, fading with depth.
  - The parked car from the previous shot stays as a layer behind the arriving car; any part of it left
    above the new car dissolves over 0.35 s after the new nose passes that column (it would otherwise be
    sliced by a vertical line), so each shot ends on the approved END framing.
  - Motion (as R01): nose-first from screen-right; constant speed to 1.2 s, smooth braking, stop at
    1.65 s, hold to 2.0 s. Rim turns anti-clockwise by distance / rolling radius and lands at 0 deg
    (spokes as in the END frame). Braking nose-dip and damped settle on the body only. Off-screen
    rounded, inked nose cap (the END frames crop each nose). 10-sample motion blur, 180-degree shutter.
  - Camera (director 2026-11-30, option B): one slow pull-back across all seven shots, 1.15x at the
    start of S06 easing out to 1.0x (the approved framing) as Rachel parks at the end of S12. Pivot at
    wheel-hub height, frame centre. Applied after compositing, on the global 14 s clock.
Input frames are never modified. Writes 04_GENERATED_CLIPS/post_built/MAG7_SHOT_<NN>_POSTBUILT_R03.mp4
(752x1344, 24 fps, 2.0 s) and the 14 s sequence MAG7_S06-S12_POSTBUILT_SEQ_R03.mp4.
Usage: python3 scripts/mag7_wheel_rollin.py"""
import os, subprocess
import numpy as np, cv2

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes/08-magnificent-seven')
EMPTY = os.path.join(EP, '01_REFERENCES/CAMERA_MASTERS/CAM_WHEEL_EMPTY_R02.png')
END = os.path.join(EP, '02_STORYBOARD/ACT_02/MAG7_SHOT_%02d_END_R01.png')
OUT = os.path.join(EP, '04_GENERATED_CLIPS/post_built')
REV = 'R03'
FPS, DUR, T_BRAKE, T_STOP = 24, 2.0, 1.2, 1.65
SUB, SHUTTER = 10, 0.5
TYRE_K = 1.19                    # tyre outer radius / rim radius (measured on S06: 272 / 229)
PAD, CAP = 90, 70
FADE_PREV = 0.35                 # the covered car's leftover top dissolves this long after the nose passes
INKC = np.array([18, 12, 14], np.float32)
OCEAN = np.array([[0, 356], [272, 356], [272, 362], [0, 426]], np.int32)   # band left of the pier wall

# ---------------- ocean ----------------
def ocean_layer(empty):
    H, W = empty.shape[:2]
    m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [OCEAN], 255)
    m = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 1.2)
    yy, xx = np.mgrid[:H, :W].astype(np.float32)
    depth = np.clip((yy - 358) / 64, 0, 1)                       # 0 at the horizon, 1 at the wall
    lum = empty.astype(np.float32).mean(2)
    glit = np.clip((lum - 150) / 60, 0, 1) * m                    # sun glitter
    def at(T):
        amp = 0.3 + 2.6 * depth
        mx = xx + amp * (np.sin(yy * 0.55 - T * 2.1) + 0.6 * np.sin(xx * 0.045 + yy * 0.3 - T * 1.3))
        my = yy + 0.45 * amp * np.sin(xx * 0.06 + yy * 0.8 - T * 2.7)
        my = np.maximum(my, 359).astype(np.float32); mx = mx.astype(np.float32)
        w = cv2.remap(empty, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT).astype(np.float32)
        sh = 1 + 0.22 * glit * np.sin(xx * 0.9 + yy * 1.7 - T * 9.0) * np.sin(xx * 0.13 - T * 3.1)
        w = np.clip(w * sh[..., None], 0, 255)
        return empty.astype(np.float32) * (1 - m[..., None]) + w * m[..., None]
    return at

# ---------------- car cut-out ----------------
def wheel(end):
    g = cv2.medianBlur(cv2.cvtColor(end, cv2.COLOR_BGR2GRAY), 5)
    x, y, r = cv2.HoughCircles(g, cv2.HOUGH_GRADIENT, dp=1, minDist=400, param1=80, param2=40,
                               minRadius=200, maxRadius=320)[0][0]
    return float(x), float(y), float(r)

def car_mask(end, empty, cx, cy, R):
    H, W = end.shape[:2]; ground = int(cy + R)
    d = cv2.GaussianBlur(np.abs(end.astype(np.float32) - empty.astype(np.float32)).mean(2), (0, 0), 2)
    gc = np.full((H, W), cv2.GC_PR_BGD, np.uint8)
    core = cv2.morphologyEx((d > 30).astype(np.uint8), cv2.MORPH_OPEN, np.ones((9, 9), np.uint8))
    gc[core > 0] = cv2.GC_PR_FGD
    gc[d < 8] = cv2.GC_BGD; gc[:250] = cv2.GC_BGD; gc[ground + 6:] = cv2.GC_BGD
    yy, xx = np.mgrid[:H, :W]; gc[np.hypot(xx - cx, yy - cy) < R * 0.97] = cv2.GC_FGD
    gc[int(cy - R * 0.2):ground - 10, max(0, int(cx + R * 1.15)):] = cv2.GC_FGD
    bg, fg = np.zeros((1, 65)), np.zeros((1, 65))
    cv2.grabCut(end, gc, None, bg, fg, 6, cv2.GC_INIT_WITH_MASK)
    m = ((gc == cv2.GC_FGD) | (gc == cv2.GC_PR_FGD)).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(m); m = (lab == 1 + np.argmax(st[1:, 4])).astype(np.uint8)
    # solid silhouette: per column, from the hood line (first run of >= 60 px) to the lowest car pixel
    top = np.full(W, H, np.float32); bot = np.zeros(W, np.float32)
    for x in range(W):
        c = m[:ground + 6, x]
        runs = np.convolve(c, np.ones(60), 'valid') >= 60
        if runs.any():
            top[x] = np.argmax(runs); bot[x] = len(c) - 1 - np.argmax(c[::-1])
    ok = top < H
    top = np.where(ok, cv2.medianBlur(top.astype(np.float32).reshape(1, -1), 5).ravel(), H)
    rows = np.arange(H)[:, None]
    hard = ((rows >= top[None]) & (rows <= bot[None]) & ok[None]).astype(np.float32)
    hard = cv2.GaussianBlur(hard, (0, 0), 0.9)                    # anti-aliased edge
    # reflection: the silhouette mirrored about the ground line, fading with depth
    refl = np.zeros_like(hard); hcar = ground - top[ok].min()
    for y in range(ground, H):
        src = 2 * ground - y
        if 0 <= src < H: refl[y] = hard[src] * max(0.0, 1 - (y - ground) / (0.5 * hcar))
    refl = cv2.GaussianBlur(refl, (0, 0), 4) * 0.9
    return hard, refl, ground

def nose_cap(endf, a, ground):
    """Pad car-space arrays by PAD columns on the left and draw the off-screen nose."""
    H, W = a.shape
    img = np.zeros((H, W + PAD, 3), np.float32); al = np.zeros((H, W + PAD), np.float32)
    img[:, PAD:], al[:, PAD:] = endf, a
    edge = endf[:, :4].mean(1); ys = np.where(a[:int(ground), 0] > 0.5)[0]
    xs = np.arange(W + PAD)[None, :] - PAD
    if len(ys):
        y0, y1 = ys.min(), ys.max(); yy = np.arange(H)[:, None]
        u = np.clip((yy - y0) / max(1, y1 - y0), 0, 1)
        e = CAP * np.sqrt(np.clip(1 - (2 * u - 1) ** 2, 0, 1)) * ((yy >= y0) & (yy <= y1))
        inside = np.clip(e + xs + 0.5, 0, 1) * (xs < 0)
        dist = np.clip((xs + e) / np.maximum(e, 1), 0, 1)
        col = edge[:, None, :] * (0.72 + 0.28 * dist[..., None])
        ink = np.clip(1 - np.abs(xs + e) / 2.2, 0, 1)[..., None] * (e[..., None] > 3)
        col = col * (1 - ink) + INKC * ink
        img[:, :PAD] = (col * inside[..., None])[:, :PAD]; al[:, :PAD] = inside[:, :PAD]
    return img, al

class Car:
    def __init__(self, n, empty):
        end = cv2.imread(END % n); H, W = end.shape[:2]; self.W, self.H = W, H
        self.cx, self.cy, self.r = wheel(end); self.R = self.r * TYRE_K
        hard, refl, ground = car_mask(end, empty, self.cx, self.cy, self.R)
        endf = end.astype(np.float32); self.endf = endf
        yy, xx = np.mgrid[:H, :W]; rr = np.hypot(xx - self.cx, yy - self.cy)
        self.rim = np.clip((self.r * 1.03 - rr) / 4 + 0.5, 0, 1)[..., None]
        tyre = np.clip((self.R - rr) / 3 + 0.5, 0, 1) * hard
        self.img, a_p = nose_cap(endf, hard, ground)
        body = a_p.copy(); body[:, PAD:] = hard * (1 - tyre); self.body = body
        pad = lambda m: np.pad(m, ((0, 0), (PAD, 0)) + ((0, 0),) * (m.ndim - 2))
        self.tyre = pad(tyre)
        xs = np.arange(W + PAD) - PAD
        fade = (np.clip(1 + xs / 60.0, 0, 1) * (xs < 0))[None, :PAD]
        self.refl = pad(refl); self.refl[:, :PAD] = self.refl[:, PAD:PAD + 1] * fade
        rows = np.arange(H) > ground                          # reflection colours under the nose cap
        self.img[rows, :PAD] = endf[rows, :1]
        cols = np.where(hard.max(0) > 0.5)[0]
        self.nose = int(cols.min()) - CAP                     # nose-cap tip column at rest
        self.D = W - self.nose + 12

    def draw(self, f, x, t, wipe=None):
        W, H = self.W, self.H
        sh = lambda im, M: cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR, borderValue=0)
        ang = -np.degrees(x / self.R)                         # anti-clockwise while moving left
        rot = cv2.warpAffine(self.endf, cv2.getRotationMatrix2D((self.cx, self.cy), ang, 1.0), (W, H),
                             flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        wimg = np.pad(rot * self.rim + self.endf * (1 - self.rim), ((0, 0), (PAD, 0), (0, 0)))
        Mb = np.float32([[1, 0, x - PAD], [0, 1, dip(t)]]); Mw = np.float32([[1, 0, x - PAD], [0, 1, 0]])
        k = 1.0 if wipe is None else wipe[..., None]
        ra = sh(self.refl, Mw)[..., None] * k; f = f * (1 - ra) + sh(self.img, Mw) * ra
        ba = sh(self.body, Mb)[..., None] * k; f = f * (1 - ba) + sh(self.img, Mb) * ba
        wa = sh(self.tyre, Mw)[..., None] * k; f = f * (1 - wa) + sh(wimg, Mw) * wa
        return f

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

def render(prev, car, ocean, T0):
    W, H = car.W, car.H; cols = np.arange(W, dtype=np.float32)
    ts = np.linspace(0, DUR, 2001); nose = np.array([offset(t, car.D) for t in ts]) + car.nose
    t_pass = np.interp(-cols, -nose, ts)                     # when the new nose passes each column
    frames = []
    for k in range(int(DUR * FPS)):
        acc = np.zeros((H, W, 3), np.float32)
        bg = ocean(T0 + k / FPS)
        for s in range(SUB):
            t = max((k + SHUTTER * (s + 0.5) / SUB - SHUTTER / 2) / FPS, 0.0) if k else 0.0
            x = offset(t, car.D); f = bg
            if prev is not None:                              # hidden as the new nose passes
                wipe = np.repeat(np.clip(1 - (t - t_pass) / FADE_PREV, 0, 1)[None], H, 0)
                f = prev.draw(f, 0.0, 9.0, wipe)
            acc += car.draw(f, x, t)
        frames.append(np.clip(acc / SUB, 0, 255).astype(np.uint8))
    return frames

Z0, SEQ_DUR, PIVOT = 1.15, 7 * 2.0, (376.0, 775.0)

def dolly(frame, T):
    """Pull-back on the sequence clock T (0 = start of S06, 14 = end of S12)."""
    u = np.clip(T / (SEQ_DUR - 1 / FPS), 0, 1); e = u * u * (3 - 2 * u)      # ease in and out
    z = Z0 + (1.0 - Z0) * e
    px, py = PIVOT
    M = np.float32([[z, 0, px - z * px], [0, z, py - z * py]])
    return cv2.warpAffine(frame, M, (frame.shape[1], frame.shape[0]), flags=cv2.INTER_LANCZOS4,
                          borderMode=cv2.BORDER_REFLECT)

def write(path, frames):
    H, W = frames[0].shape[:2]
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24',
                          '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '16',
                          '-preset', 'slow', '-pix_fmt', 'yuv420p', path], stdin=subprocess.PIPE)
    for f in frames: p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait()

if __name__ == '__main__':
    import sys
    os.makedirs(OUT, exist_ok=True)
    only = [int(a) for a in sys.argv[1:]]
    empty = cv2.imread(EMPTY); ocean = ocean_layer(empty); seq = []; prev = None
    for n in range(6, 13):
        car = Car(n, empty)
        if not only or n in only:
            frames = render(prev, car, ocean, (n - 6) * DUR)
            frames = [dolly(f, (n - 6) * DUR + k / FPS) for k, f in enumerate(frames)]
            write(os.path.join(OUT, f'MAG7_SHOT_{n:02d}_POSTBUILT_{REV}.mp4'), frames); seq += frames
            print('S%02d wheel (%.0f,%.0f) rim %.0f tyre %.0f travel %d px' % (n, car.cx, car.cy, car.r, car.R, car.D))
        prev = car
    if not only:
        write(os.path.join(OUT, f'MAG7_S06-S12_POSTBUILT_SEQ_{REV}.mp4'), seq)
