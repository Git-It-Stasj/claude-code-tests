"""MAG7 EP08: replace a drawn rear plate with an approved plate asset on a short clip (hero inserts S13H-S19H).
Seeded per clip: seed box (x0 y0 x1 y1) around the plate in frame 0. Each frame: sample the plate colour from
frame 0 (median HSV of the seed box's bright half), threshold near it inside a window that follows the plate,
close the lettering holes, keep the plate-shaped blob, fit 4 corners; corners smoothed over time with a
degree-2 polynomial (CLAUDE.md: per-frame placement jitters). Art tinted from the plate's bright pixels.
Optional push-in after compositing (zoom from 1 to Z about the frame centre, eased).
Usage: python3 scripts/mag7_plate_track.py in.mp4 plate.png out.mp4 x0 y0 x1 y1 [zoom] [debug_png]"""
import os, sys, cv2, numpy as np
src, art_p, out = sys.argv[1:4]; x0, y0, x1, y1 = map(int, sys.argv[4:8])
Z = float(sys.argv[8]) if len(sys.argv) > 8 else 1.0; dbg = sys.argv[9] if len(sys.argv) > 9 else None
cap = cv2.VideoCapture(src); fps = cap.get(cv2.CAP_PROP_FPS); F = []
while True:
    ok, f = cap.read()
    if not ok: break
    F.append(f)
H, W = F[0].shape[:2]
h0 = cv2.cvtColor(F[0], cv2.COLOR_BGR2HSV)[y0:y1, x0:x1].reshape(-1, 3).astype(int)
ref = np.median(h0[h0[:, 2] >= np.percentile(h0[:, 2], 50)], 0)          # plate paper, not the lettering
def order(q):
    q = np.array(q, np.float32).reshape(-1, 2); s = q.sum(1); d = np.diff(q, axis=1)[:, 0]
    return np.array([q[s.argmin()], q[d.argmin()], q[s.argmax()], q[d.argmax()]], np.float32)
cx, cy, bw, bh = (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0
Q, T, idx = [], [], []
for i, f in enumerate(F):
    hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV).astype(int)
    dh = np.abs(hsv[..., 0] - ref[0]); dh = np.minimum(dh, 180 - dh)
    m = ((dh < 14) & (np.abs(hsv[..., 1] - ref[1]) < 55) & (hsv[..., 2] > ref[2] - 45)).astype(np.uint8)
    win = np.zeros_like(m); wx, wy = int(bw * 0.8), int(bh * 0.9)
    win[max(0, int(cy) - wy):int(cy) + wy, max(0, int(cx) - wx):int(cx) + wx] = 1; m &= win
    kk = int(os.environ.get("PLATE_CLOSE", 7)) | 1; m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((kk, kk), np.uint8))   # bridge FLORIDA band / palms
    n, lab, st, cen = cv2.connectedComponentsWithStats(m)
    area0 = bw * bh
    cand = [k for k in range(1, n) if 0.4 * area0 < st[k, 4] < 1.8 * area0 and 1.4 < st[k, 2] / max(1, st[k, 3]) < 3.0
            and st[k, 4] / (st[k, 2] * st[k, 3]) > 0.6]
    if not cand: continue
    k = min(cand, key=lambda k: (cen[k][0] - cx) ** 2 + (cen[k][1] - cy) ** 2); blob = (lab == k).astype(np.uint8)
    cnt = max(cv2.findContours(blob, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)[0], key=cv2.contourArea)
    hull = cv2.convexHull(cnt); ap = cv2.approxPolyDP(hull, 0.05 * cv2.arcLength(hull, True), True)
    Q.append(order(ap) if len(ap) == 4 else order(cv2.boxPoints(cv2.minAreaRect(cnt)))); idx.append(i)
    cx, cy = cen[k]
    px = f[blob > 0].astype(np.float32); T.append(np.median(px[px.sum(1) >= np.percentile(px.sum(1), 60)], 0))
if os.environ.get('PLATE_TEMPLATE'):      # plate same colour as the body (18H white Rolls): track the seed patch itself
    Q, T, idx = [], [], []; g0 = cv2.cvtColor(F[0], cv2.COLOR_BGR2GRAY); tp = g0[y0:y1, x0:x1]
    for i, f in enumerate(F):
        g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY); best = None
        for sc in np.linspace(0.9, 1.2, 31):
            t2 = cv2.resize(tp, None, fx=sc, fy=sc, interpolation=cv2.INTER_AREA); th, tw = t2.shape
            r = cv2.matchTemplate(g, t2, cv2.TM_CCOEFF_NORMED); _, v, _, p = cv2.minMaxLoc(r)
            if best is None or v > best[0]: best = (v, p, tw, th)
        v, (px, py), tw, th = best
        Q.append(np.float32([(px, py), (px + tw, py), (px + tw, py + th), (px, py + th)])); idx.append(i)
        px_ = f[py:py + th, px:px + tw].reshape(-1, 3).astype(np.float32)
        T.append(np.median(px_[px_.sum(1) >= np.percentile(px_.sum(1), 60)], 0))
if len(idx) < len(F) * 0.5: sys.exit(f'FAIL: plate found in only {len(idx)}/{len(F)} frames')
t = np.array(idx, float); allt = np.arange(len(F), dtype=float); Qa = np.array(Q).reshape(len(idx), 8)
deg = 2 if len(idx) > 8 else 1
sm = np.stack([np.polyval(np.polyfit(t, Qa[:, j], deg), allt) for j in range(8)], 1)
res = np.abs(Qa - sm[idx]).max(1); Ta = np.array(T)
tint = np.stack([np.polyval(np.polyfit(t, Ta[:, c], 1), allt) for c in range(3)], 1)
w0 = np.linalg.norm(sm[0, 2:4] - sm[0, 0:2]); h0 = np.linalg.norm(sm[0, 6:8] - sm[0, 0:2])
print(f'{src.split("/")[-1]}: found {len(idx)}/{len(F)}; plate ~{w0:.0f}x{h0:.0f}px; residual median {np.median(res):.1f} max {res.max():.1f}px')
art = cv2.imread(art_p, cv2.IMREAD_UNCHANGED).astype(np.float32); ah, aw = art.shape[:2]
paper = np.median(art[..., :3][(art[..., 3] > 250) & (art[..., :3].min(2) > 200)], 0)
sq = np.float32([(0, 0), (aw, 0), (aw, ah), (0, ah)])
vw = cv2.VideoWriter(out, cv2.VideoWriter_fourcc(*'mp4v'), fps, (W, H)); shots = []
for i, f in enumerate(F):
    q = sm[i].reshape(4, 2).astype(np.float32); c = q.mean(0); q = c + (q - c) * 1.04     # cover the drawn rim
    ext = float(os.environ.get('PLATE_TOP', 0))     # extend the top edge (a missed FLORIDA band)
    q[0] += (q[0] - q[3]) * ext; q[1] += (q[1] - q[2]) * ext
    M = cv2.getPerspectiveTransform(sq, q)
    wr = cv2.warpPerspective(np.clip(art[..., :3] * (tint[i] / paper), 0, 255), M, (W, H), flags=cv2.INTER_AREA)
    a = cv2.GaussianBlur(cv2.warpPerspective(art[..., 3] / 255.0, M, (W, H)), (3, 3), 0)[..., None]
    o = (f * (1 - a) + wr * a).astype(np.uint8)
    if Z != 1.0:
        e = i / max(1, len(F) - 1); e = e * e * (3 - 2 * e); z = 1 + (Z - 1) * e
        o = cv2.warpAffine(o, np.float32([[z, 0, W / 2 * (1 - z)], [0, z, H / 2 * (1 - z)]]), (W, H), flags=cv2.INTER_CUBIC)
    vw.write(o)
    if i in (0, len(F) // 2, len(F) - 1):
        x, y = c.astype(int); shots.append(cv2.resize(o[max(0, y - 70):y + 70, max(0, x - 120):x + 120], (480, 280)))
vw.release()
if dbg: cv2.imwrite(dbg, np.hstack(shots))
