"""MAG7 S06-S12 post-built wheel roll-ins (0 credits): the free method from the animation brief.

R02 (director notes 2026-11-30: pier wall stuck to the hoods; ocean should move):
  - Layered scene. One background for the whole sequence: CAM_WHEEL_EMPTY_R02, with the ocean band
    animated (waves, glitter) on one clock that runs continuously across all seven shots.
  - Each car is a layer cut from its approved END frame: GrabCut seeded from the difference against
    the empty plate, then filled column by column from the hood line down to the tyre contact, so the
    wall, lights, sky and floor never travel with a car. Its reflection is the car's own silhouette
    mirrored about the ground line, fading with depth.
  - R04 also fixes the hood-line mask (Rachel's dark, sunset-reflecting hood had holes and a flat block):
    the hood line is now also taken from the first sustained difference against the empty plate.
  - R04 (director 2026-12-01): no dissolve. Every parked car stays drawn; the arriving car simply covers
    it. While each new car rolls in, the camera backs away: all parked cars recede (x0.6 per arrival,
    smoothstep over the roll-in) toward the horizon at the right frame edge, so they sink behind the
    new car the way a car one space further back would, and their cropped right side never shows.
  - Motion (as R01): nose-first from screen-right; constant speed to 1.2 s, smooth braking, stop at
    1.65 s, hold to 2.0 s. Rim turns anti-clockwise by distance / rolling radius and lands at 0 deg
    (spokes as in the END frame). Braking nose-dip and damped settle on the body only. Off-screen
    rounded, inked nose cap (the END frames crop each nose). 10-sample motion blur, 180-degree shutter.
  - S12B (R04, director option "close-ups, then pull back"): after Rachel parks, the camera pulls back
    and up from her wheel into the approved parked-row plate (MAG7_PARKED_ROW_PLATE_R02), so the
    whole line of seven shows. The close-up dissolves (0.5 s) into the plate at 3x on Rachel's front
    wheel, which then eases out to the approved framing; 2.0 s.
Input frames are never modified. Writes 04_GENERATED_CLIPS/post_built/MAG7_SHOT_<NN>_POSTBUILT_R04.mp4
(752x1344, 24 fps, 2.0 s), MAG7_SHOT_12B_POSTBUILT_R04.mp4 (2.0 s) and the 16 s sequence
MAG7_S06-S12B_POSTBUILT_SEQ_R04.mp4. Shot numbers as arguments render only those (13 = S12B).
Usage: python3 scripts/mag7_wheel_rollin.py"""
import os, subprocess
import numpy as np, cv2

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes/08-magnificent-seven')
EMPTY = os.path.join(EP, '01_REFERENCES/CAMERA_MASTERS/CAM_WHEEL_EMPTY_R02.png')
END = os.path.join(EP, '02_STORYBOARD/ACT_02/MAG7_SHOT_%02d_END_R01.png')
OUT = os.path.join(EP, '04_GENERATED_CLIPS/post_built')
REV = 'R04'
ROW = os.path.join(EP, '02_STORYBOARD/ACT_04/MAG7_PARKED_ROW_PLATE_R02.png')
ROW_WHEEL = (231.0, 881.0, 34.0)  # Rachel's front wheel in the parked-row plate (centre, tyre radius)
FPS, DUR, T_BRAKE, T_STOP = 24, 2.0, 1.2, 1.65
SUB, SHUTTER = 10, 0.5
TYRE_K = 1.19                    # tyre outer radius / rim radius (measured on S06: 272 / 229)
PAD, CAP = 90, 70
RECEDE, PIVOT_R = 0.6, (752.0, 358.0)   # parked cars shrink x0.6 per arrival toward the right-edge horizon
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
    # R04: dark, sunset-reflecting hoods (Rachel) can fool GrabCut; also take the first sustained
    # difference against the empty plate (>= 25 levels for 25 px) as a hood-line candidate
    dd = (d[:ground + 6] > 25).astype(np.float32)
    for x in range(W):
        runs = np.convolve(dd[250:, x], np.ones(25), 'valid') >= 25
        if runs.any() and m[:ground + 6, x].any():
            top[x] = min(top[x], 250 + np.argmax(runs))
            if bot[x] == 0: bot[x] = len(m[:ground + 6, x]) - 1 - np.argmax(m[:ground + 6, x][::-1])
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

def rest(car):
    """The parked car (reflection, body, wheel at rest) as premultiplied colour + alpha in frame space."""
    W, H = car.W, car.H; f = np.zeros((H, W, 3), np.float32); a = np.zeros((H, W), np.float32)
    M = np.float32([[1, 0, -PAD], [0, 1, 0]]); sh = lambda im: cv2.warpAffine(im, M, (W, H))
    img = sh(car.img)
    for al in (car.refl, np.clip(car.body + car.tyre, 0, 1)):
        aa = np.clip(sh(al), 0, 1); f = f * (1 - aa[..., None]) + img * aa[..., None]; a = a + aa * (1 - a)
    return f, a

def recede(t):
    u = np.clip(t / T_STOP, 0, 1); return RECEDE ** (u * u * (3 - 2 * u))

def draw_parked(f, parked, t):
    """parked: [(colour, alpha, depth)], oldest first; depth = arrivals already behind; t = roll-in clock."""
    px, py = PIVOT_R
    for c, a, depth in parked:
        z = RECEDE ** depth * recede(t)
        M = np.float32([[z, 0, px - z * px], [0, z, py - z * py]])
        cw = cv2.warpAffine(c, M, (f.shape[1], f.shape[0]), flags=cv2.INTER_AREA)
        aw = cv2.warpAffine(a, M, (f.shape[1], f.shape[0]), flags=cv2.INTER_AREA)[..., None]
        f = f * (1 - aw) + cw * aw
    return f

def render(parked, car, ocean, T0):
    W, H = car.W, car.H; frames = []
    for k in range(int(DUR * FPS)):
        acc = np.zeros((H, W, 3), np.float32)
        bg = ocean(T0 + k / FPS)
        for s in range(SUB):
            t = max((k + SHUTTER * (s + 0.5) / SUB - SHUTTER / 2) / FPS, 0.0) if k else 0.0
            acc += car.draw(draw_parked(bg, parked, t), offset(t, car.D), t)
        frames.append(np.clip(acc / SUB, 0, 255).astype(np.uint8))
    return frames

def pullback(last, car, n=int(DUR * FPS)):
    """S12B: from Rachel's close-up (last frame) back and up into the parked-row plate.
    The plate starts at 3x on Rachel's front wheel (placed where her close-up wheel is) and eases out to
    the approved framing; the full-frame close-up dissolves into it over the first 0.5 s."""
    row = cv2.imread(ROW).astype(np.float32); H, W = row.shape[:2]
    rx, ry, _ = ROW_WHEEL; z0 = 3.0; lastf = last.astype(np.float32); out = []
    for k in range(n):
        u = k / (n - 1); e = u * u * (3 - 2 * u)
        zp = z0 ** (1 - e)                                    # plate zoom, log-eased to 1.0
        cx, cy = car.cx + (rx - car.cx) * e, car.cy + (ry - car.cy) * e
        Mp = np.float32([[zp, 0, cx - zp * rx], [0, zp, cy - zp * ry]])
        f = cv2.warpAffine(row, Mp, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
        a = np.clip(1 - k / (0.5 * FPS), 0, 1); a = a * a * (3 - 2 * a)
        out.append(np.clip(f * (1 - a) + lastf * a, 0, 255).astype(np.uint8))
    return out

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
    empty = cv2.imread(EMPTY); ocean = ocean_layer(empty); seq = []; parked = []; frames = None
    for n in range(6, 13):
        car = Car(n, empty)
        if not only or n in only or (n == 12 and 13 in only):
            frames = render(parked, car, ocean, (n - 6) * DUR)
            if not only or n in only:
                write(os.path.join(OUT, f'MAG7_SHOT_{n:02d}_POSTBUILT_{REV}.mp4'), frames); seq += frames
            print('S%02d wheel (%.0f,%.0f) rim %.0f tyre %.0f travel %d px' % (n, car.cx, car.cy, car.r, car.R, car.D))
        parked = [(c, a, d + 1) for c, a, d in parked] + [(*rest(car), 0)]
    if not only or 13 in only:
        pb = pullback(frames[-1], car)
        write(os.path.join(OUT, f'MAG7_SHOT_12B_POSTBUILT_{REV}.mp4'), pb); seq += pb
    if not only:
        write(os.path.join(OUT, f'MAG7_S06-S12B_POSTBUILT_SEQ_{REV}.mp4'), seq)
