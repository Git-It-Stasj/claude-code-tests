"""MAG7 foreground supercar arrivals with a continuous backward dolly (0 credits, post-built 2.5D rig).

Director brief 2026-12-01 ("Foreground Supercar Arrival Sequence"): each car arrives from screen-right in a
lane nearer the camera than the last, stops with its front wheel centred, and the camera dollies straight
back between arrivals. Proof of concept first: two cars (S06 Linda's Aston, S07 Walter's GT3).

World model (one shared coordinate system, measured on CAM_WHEEL_EMPTY_R02; the plate is never modified):
  - Camera looks along +Z, principal point (PPX, YH) = the wall's vanishing point. Camera position c <= 0
    (it backs away along -Z). Depth units: ground row y <-> Z = K / (y - YH).
  - Sky, sun, skyline and ocean: at infinity, so a pure backward dolly leaves them where they are
    (the ocean keeps its wave animation from mag7_wheel_rollin.ocean_layer).
  - Pier wall: a vertical plane along Z (column x <-> Z = A / (PPX - x)). Lines that run along the wall
    (cap, base) pass through the vanishing point and stay fixed on screen; the panels and lamps slide toward
    the vanishing point and shrink. Wall nearer than the plate shows is filled from one lamp period
    (P_WALL) further along, cross-faded so there is no seam.
  - Pavement: split into a smooth shading/reflection layer and a fine detail layer (grain and seams).
    Reflections of the wall lamps belong to the wall, so the smooth layer moves with the wall mapping
    (lamp streaks follow their lamps; distant skyline reflections stay put). The detail layer is fixed
    to the ground plane, so seams and grain slide toward the horizon as the camera backs off; pavement
    nearer than the plate's bottom row is synthesised from the plate's nearest band (mirrored tiling),
    with new seams at NEW_SEAM spacing copied from the plate's nearest seam. No stretching, no scaled plate.
  - Cars: the approved END-frame cut-outs from mag7_wheel_rollin (one per car, reflection, nose cap,
    rolling wheel, brake dip and settle). Car k parks in lane w_k = c_k + D_k, where c_k is the camera
    position at its arrival and D_k its contact depth in its END frame, so every car stops at its END
    framing (wheel centred, same camera-to-wheel distance). A car at depth Z is drawn at scale D/Z about
    the principal point, so parked cars recede correctly and an arriving car is larger while it is still
    nearer than its parking distance. The far side of each cut-out (cropped at the END frame's right edge)
    is extended so a receding car never shows a cut edge.
Timeline (all configurable): car 1 rolls in (1.65 s), hold, then for every next car the camera dollies
back one lane spacing (smoothstep over DOLLY s) while the car rolls in and stops as the camera settles.
Usage: python3 scripts/mag7_dolly_rig.py [--cars 6 7] [--recede 0.6] [--dolly 2.6] [--hold 0.25]
       [--tail 0.75] [--sub 6] [--out NAME] [--plate-test]
"""
import os, sys, argparse
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mag7_wheel_rollin as WR

EP, FPS = WR.EP, WR.FPS
OUT = os.path.join(EP, '04_GENERATED_CLIPS/post_built')
REV = 'R01'
YH, PPX = 361.0, 275.0           # horizon row and wall vanishing-point column
K = 1000.0                       # ground: Z = K / (y - YH)
A = K * PPX / (558.0 - YH)       # wall: Z = A / (PPX - x); wall base meets the left edge at y = 558
CAP_Y0, BASE_Y0, VPY = 426.0, 558.0, 362.5   # wall silhouette at the left edge (ocean side, ground side)
P_WALL = 2.5                     # lamp spacing along the wall (Z units, measured over 9 lamps)
Z_EDGE = A / PPX                 # wall depth at the left frame edge
SEAMS = [413, 427, 447, 466, 498, 538, 589, 697, 799, 997, 1169]   # strong pavement seams (rows)
SEAM0 = K / (1169 - YH)          # nearest plate seam
NEW_SEAM = 0.35                  # spacing of synthesised seams nearer than the plate (= nearest plate gap)
EXT = 900                        # columns added beyond each END frame's right edge


def tri(u, p):
    """Mirror-repeat u into [0, p]."""
    m = np.mod(u, 2 * p); return np.where(m > p, 2 * p - m, m)


class Stage:
    def __init__(self, empty):
        self.empty = empty.astype(np.float32); H, W = empty.shape[:2]; self.H, self.W = H, W
        self.ocean = WR.ocean_layer(empty)
        yy, xx = np.mgrid[:H, :W].astype(np.float32); self.yy, self.xx = yy, xx
        line = lambda y0: VPY + (y0 - VPY) * (PPX - xx) / PPX
        left = xx < PPX
        self.m_wall = (left & (yy >= line(CAP_Y0)) & (yy <= line(BASE_Y0))).astype(np.float32)
        self.m_ground = ((yy > YH + 0.5) & ~(left & (yy < line(BASE_Y0)))).astype(np.float32)
        aa = lambda m: cv2.GaussianBlur(m, (0, 0), 0.7)
        self.m_wall, self.m_ground = aa(self.m_wall), aa(self.m_ground)
        # pavement split: seams painted out, then blurred = smooth layer; plate - smooth = detail
        clean = self.empty.copy()
        for s in SEAMS:
            a, b = s - 5, s + 5
            for y in range(a + 1, b):
                u = (y - a) / (b - a); clean[y] = clean[a] * (1 - u) + clean[b] * u
        self.smooth = cv2.GaussianBlur(clean, (0, 0), 4)
        self.detail = self.empty - self.smooth

    def wall_map(self, d):
        """Column mapping for the wall and anything that moves with it (lamp reflections). Returns two
        (xs, ys) candidates and a blend weight (cross-fade at the plate's near edge)."""
        x, y = self.xx, self.yy; dx = np.maximum(PPX - x, 1e-3)
        zp = A / dx; zs = zp - d
        delta = 0.35                                     # fade band at every period boundary
        lo = Z_EDGE - delta                              # direct samples may reach delta past the edge
        k = np.where(zs >= lo, 0, np.ceil((lo - zs) / P_WALL))
        za = zs + k * P_WALL                             # in [lo, lo + P)
        w = np.clip((za - lo) / delta, 0, 1)             # near lo, fade to the next period: no jump
        out = []
        for z in (za, za + P_WALL):
            xs = PPX - A / z; ys = YH + (y - YH) * (PPX - xs) / dx
            out.append((np.where(x < PPX, xs, x).astype(np.float32), np.where(x < PPX, ys, y).astype(np.float32)))
        return out, np.where(x < PPX, w, 1.0).astype(np.float32)

    def ground_map(self, d):
        """Ground-plane mapping for the pavement detail layer."""
        x, y = self.xx, self.yy
        zp = K / np.maximum(y - YH, 0.5); z = zp - d; X = (x - PPX) * zp / K
        near = K / (self.H - 1 - YH)
        zsrc = np.where(z >= near, z, near + tri(near - z, 0.2))
        # synthesised seams nearer than the plate: copy the plate's nearest seam band
        n = np.maximum(np.round((SEAM0 - z) / NEW_SEAM), 1); zn = SEAM0 - n * NEW_SEAM
        band = np.abs(z - zn) < 0.02
        zsrc = np.where((z < SEAM0 - 0.1) & band, SEAM0 + (z - zn), zsrc)
        zsrc = np.maximum(zsrc, near)
        ys = YH + K / zsrc; xs = PPX + K * X / zsrc
        lo = np.maximum(PPX - A * (ys - YH) / K, 0); hi = self.W - 1
        xs = lo + tri(xs - lo, np.maximum(hi - lo, 1))
        return xs.astype(np.float32), ys.astype(np.float32)

    def frame(self, d, T):
        rm = lambda im, m: cv2.remap(im, m[0], m[1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        (m1, m2), w = self.wall_map(d)
        w3 = w[..., None]
        wall = rm(self.empty, m1) * w3 + rm(self.empty, m2) * (1 - w3)
        smooth = rm(self.smooth, m1) * w3 + rm(self.smooth, m2) * (1 - w3)
        ground = smooth + rm(self.detail, self.ground_map(d))
        f = self.ocean(T)
        mw, mg = self.m_wall[..., None], self.m_ground[..., None]
        f = f * (1 - mg) + ground * mg
        f = f * (1 - mw) + wall * mw
        return f


class RigCar:
    """An END-frame cut-out extended past its right edge, drawn at any depth."""
    def __init__(self, n, empty):
        c = WR.Car(n, empty); self.c = c; self.n = n
        self.ground = c.cy + c.R; self.D = K / (self.ground - YH)
        ext = lambda m: np.concatenate([m, np.repeat(m[:, -8:].mean(1, keepdims=True), EXT, 1)], 1)
        self.img, self.body, self.refl = ext(c.img), ext(c.body), ext(c.refl)
        # the extended side darkens slightly with distance so it reads as the door, not a smear
        g = np.concatenate([np.ones(c.img.shape[1]), np.linspace(1, 0.82, EXT)])[None, :, None]
        self.img = (self.img * g).astype(np.float32)
        self.tyre = np.concatenate([c.tyre, np.zeros((c.H, EXT), np.float32)], 1)
        self.size = (self.img.shape[1], self.img.shape[0])

    def wheel_img(self, x):
        c = self.c
        if x == 0: return self.img
        rot = cv2.warpAffine(c.endf, cv2.getRotationMatrix2D((c.cx, c.cy), -np.degrees(x / c.R), 1.0),
                             (c.W, c.H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        w = rot * c.rim + c.endf * (1 - c.rim)
        return np.concatenate([np.zeros((c.H, WR.PAD, 3), np.float32), w,
                               np.zeros((c.H, EXT, 3), np.float32)], 1)

    def draw(self, f, x, t, sig):
        H, W = f.shape[:2]
        tx = PPX * (1 - sig) + sig * (x - WR.PAD); ty = YH * (1 - sig)
        Mw = np.float32([[sig, 0, tx], [0, sig, ty]])
        Mb = np.float32([[sig, 0, tx], [0, sig, ty + sig * (WR.dip(t) if t is not None else 0)]])
        wp = lambda im, M: cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR, borderValue=0)
        for al, col, M in ((self.refl, self.img, Mw), (self.body, self.img, Mb),
                           (self.tyre, self.wheel_img(x), Mw)):
            a = wp(al, M)[..., None]; f = f * (1 - a) + wp(col, M) * a
        return f


def smooth01(u):
    u = np.clip(u, 0, 1); return u * u * (3 - 2 * u)


def plan(cars, recede, dolly, hold, tail):
    """Lanes and timeline. Camera c(t) <= 0; car k stops at camera position c_k with depth D_k."""
    roll = WR.T_STOP
    s = cars[0].D * (1 / recede - 1)                     # lane spacing = camera move per arrival
    ev, t, c = [], 0.0, 0.0
    for k, car in enumerate(cars):
        if k == 0:
            ev.append(dict(car=car, start=0.0, stop=roll, lane=car.D, c0=0.0, c1=0.0)); t = roll
        else:
            d0 = t + hold; stop = d0 + dolly
            ev.append(dict(car=car, start=stop - roll, stop=stop, lane=c - s + car.D, c0=c, c1=c - s,
                           d0=d0)); t, c = stop, c - s
    return ev, s, t + tail


def cam(ev, t):
    c = 0.0
    for e in ev[1:]:
        c = e['c0'] + (e['c1'] - e['c0']) * smooth01((t - e['d0']) / (e['stop'] - e['d0'])) if t >= e['d0'] else c
        if t < e['d0']: break
    return c


def render(stage, ev, total, sub):
    frames = []
    for k in range(int(round(total * FPS))):
        T = k / FPS
        bg = stage.frame(-cam(ev, T), T)
        movers = []
        for e in ev:
            if T < e['start']: continue
            if T >= e['stop'] + 0.6:             # parked (settle finished): drawn once at frame time
                bg = e['car'].draw(bg, 0.0, None, e['car'].D / (e['lane'] - cam(ev, T)))
            else:
                movers.append(e)
        if not movers:
            frames.append(np.clip(bg, 0, 255).astype(np.uint8)); continue
        acc = np.zeros_like(bg)
        for s_ in range(sub):
            ts = T + WR.SHUTTER * ((s_ + 0.5) / sub - 0.5) / FPS
            f = bg
            for e in movers:
                lt = max(ts - e['start'], 0.0)
                f = e['car'].draw(f, WR.offset(lt, e['car'].c.D), lt, e['car'].D / (e['lane'] - cam(ev, ts)))
            acc += f
        frames.append(np.clip(acc / sub, 0, 255).astype(np.uint8))
    return frames


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--cars', type=int, nargs='+', default=[6, 7])
    ap.add_argument('--recede', type=float, default=0.6)
    ap.add_argument('--dolly', type=float, default=2.6)
    ap.add_argument('--hold', type=float, default=0.25)
    ap.add_argument('--tail', type=float, default=0.75)
    ap.add_argument('--sub', type=int, default=6)
    ap.add_argument('--out', default=None)
    ap.add_argument('--plate-test', action='store_true')
    a = ap.parse_args()
    empty = cv2.imread(WR.EMPTY); stage = Stage(empty)
    if a.plate_test:
        cars = [RigCar(n, empty) for n in a.cars[:1]]
        s = cars[0].D * (1 / a.recede - 1)
        tiles = [cv2.resize(np.clip(stage.frame(d, 0), 0, 255).astype(np.uint8), (376, 672))
                 for d in np.linspace(0, 2 * s, 5)]
        cv2.imwrite(a.out or '/tmp/plate_test.png', np.hstack(tiles)); print('lane spacing', s); sys.exit()
    cars = [RigCar(n, empty) for n in a.cars]
    ev, s, total = plan(cars, a.recede, a.dolly, a.hold, a.tail)
    for e in ev:
        print('S%02d D=%.3f lane=%.3f start %.2f stop %.2f' % (e['car'].n, e['car'].D, e['lane'], e['start'], e['stop']))
    print('lane spacing %.3f, total %.2f s' % (s, total))
    frames = render(stage, ev, total, a.sub)
    os.makedirs(OUT, exist_ok=True)
    name = a.out or f'MAG7_DOLLY_POC_S{a.cars[0]:02d}-S{a.cars[-1]:02d}_{REV}.mp4'
    WR.write(os.path.join(OUT, name), frames); print('wrote', name, len(frames), 'frames')
