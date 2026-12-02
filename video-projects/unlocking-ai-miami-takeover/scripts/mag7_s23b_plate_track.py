"""MAG7 EP08 S23B orbit take: track the blank rear plate and composite IFALO UP.
Detection: the generated plate is pink-white (HSV ~ H8 S120 V245), like the tyre smoke, so per frame take the
V>215 & 70<S<170 blob that is plate-shaped (area 3500-9000 px, aspect 1.5-2.6, fill > 0.7) nearest the previous centre, fit 4 corners (approxPolyDP, else minAreaRect),
then smooth every corner coordinate over time with a cubic polynomial (per-frame placement jitters).
Tint: plate art is multiplied by the median colour of the detected plate's brightest pixels / art paper colour.
Usage: python3 scripts/mag7_s23b_plate_track.py in.mp4 plate.png out.mp4 [debug_dir]"""
import sys, os, cv2, numpy as np
src, art_p, out = sys.argv[1:4]; dbg = sys.argv[4] if len(sys.argv) > 4 else None
cap = cv2.VideoCapture(src); fps = cap.get(cv2.CAP_PROP_FPS); frames = []
while True:
    ok, f = cap.read()
    if not ok: break
    frames.append(f)
H, W = frames[0].shape[:2]
def order(q):
    q = np.array(q, np.float32).reshape(-1, 2); s = q.sum(1); d = np.diff(q, axis=1)[:, 0]
    return np.array([q[s.argmin()], q[d.argmin()], q[s.argmax()], q[d.argmax()]], np.float32)  # tl tr br bl
cx, cy = 590, 715; quads, tints, ok_idx = [], [], []
for i, f in enumerate(frames):
    hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)
    m = ((hsv[..., 2] > 215) & (hsv[..., 1] > 70) & (hsv[..., 1] < 170)).astype(np.uint8)
    win = np.zeros_like(m); win[max(0, cy - 60):cy + 60, max(0, cx - 120):cx + 120] = 1; m &= win
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    n, lab, st, cen = cv2.connectedComponentsWithStats(m)
    if n < 2: quads.append(None); tints.append(None); continue
    cand = [k for k in range(1, n) if 3500 < st[k, 4] < 9000 and 1.5 < st[k, 2] / st[k, 3] < 2.6
            and st[k, 4] / (st[k, 2] * st[k, 3]) > 0.7]          # plate-shaped; smoke blobs are bigger/irregular
    if not cand: quads.append(None); tints.append(None); continue
    k = min(cand, key=lambda k: (cen[k][0] - cx) ** 2 + (cen[k][1] - cy) ** 2); blob = (lab == k).astype(np.uint8)
    cnt = max(cv2.findContours(blob, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)[0], key=cv2.contourArea)
    hull = cv2.convexHull(cnt); ap = cv2.approxPolyDP(hull, 0.04 * cv2.arcLength(hull, True), True)
    q = order(ap) if len(ap) == 4 else order(cv2.boxPoints(cv2.minAreaRect(cnt)))
    quads.append(q); ok_idx.append(i); cx, cy = map(int, cen[k])
    px = f[blob > 0].astype(np.float32); tints.append(np.median(px[px.sum(1) >= np.percentile(px.sum(1), 60)], 0))
t = np.array(ok_idx, float); Q = np.array([quads[i] for i in ok_idx]).reshape(len(ok_idx), 8)
allt = np.arange(len(frames), dtype=float); sm = np.zeros((len(frames), 8))
for j in range(8):
    c = np.polyfit(t, Q[:, j], 3); sm[:, j] = np.polyval(c, allt)
res = np.abs(Q - sm[ok_idx]).max(1)
print(f'detected {len(ok_idx)}/{len(frames)} frames; corner residual median {np.median(res):.1f}px max {res.max():.1f}px at frame {ok_idx[int(res.argmax())]}')
T = np.array([tints[i] for i in ok_idx]); tint_s = np.stack([np.polyval(np.polyfit(t, T[:, c], 2), allt) for c in range(3)], 1)
art = cv2.imread(art_p, cv2.IMREAD_UNCHANGED).astype(np.float32); ah, aw = art.shape[:2]
paper = np.median(art[..., :3][(art[..., 3] > 250) & (art[..., :3].min(2) > 200)], 0)
src_q = np.float32([(0, 0), (aw, 0), (aw, ah), (0, ah)])
vw = cv2.VideoWriter(out, cv2.VideoWriter_fourcc(*'mp4v'), fps, (W, H))
for i, f in enumerate(frames):
    q = sm[i].reshape(4, 2).astype(np.float32)
    # grow 2px so the generated blank plate's edge is covered
    c = q.mean(0); q = c + (q - c) * (1 + 2.0 / max(8, np.linalg.norm(q[1] - q[0]) / 2))
    M = cv2.getPerspectiveTransform(src_q, q)
    rgb = art[..., :3] * (tint_s[i] / paper)
    warped = cv2.warpPerspective(np.clip(rgb, 0, 255), M, (W, H), flags=cv2.INTER_CUBIC)
    a = cv2.warpPerspective(art[..., 3] / 255.0, M, (W, H), flags=cv2.INTER_LINEAR)
    a = cv2.GaussianBlur(a, (3, 3), 0)[..., None]
    o = (f * (1 - a) + warped * a).astype(np.uint8); vw.write(o)
    if dbg and i % 10 == 0:
        x0, y0 = q.min(0).astype(int) - 30; x1, y1 = q.max(0).astype(int) + 30
        cv2.imwrite(os.path.join(dbg, f'p{i:03d}.png'), cv2.resize(o[max(0, y0):y1, max(0, x0):x1], None, fx=2, fy=2))
vw.release()
