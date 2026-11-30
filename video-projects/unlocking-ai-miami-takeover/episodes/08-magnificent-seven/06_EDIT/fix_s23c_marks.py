"""S23C: paint out the yellow wheel centre caps (both wheels) and the small fender badge (director-approved, 2026-11-30).
Caps: feathered disc filled with the hub grey sampled from a ring around each cap. Badge: row-by-row linear fill
between the paint just left and right of it (keeps the vertical highlight gradient). R05 -> R06."""
import sys, numpy as np, cv2
from PIL import Image
src, dst = sys.argv[1], sys.argv[2]
a = np.array(Image.open(src).convert('RGB')).astype(np.float32); out = a.copy()
yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]
for cx, cy in ((84.5, 687.5), (281.5, 693.5)):
    d = np.hypot(xx - cx, yy - cy)
    ring = a[(d >= 6.5) & (d <= 8.5)]; hub = np.median(ring[ring.sum(1) < np.percentile(ring.sum(1), 60)], 0)
    w = np.clip((6.0 - d) / 1.5, 0, 1)[..., None]
    out = out * (1 - w) + hub * w
x0, x1, y0, y1 = 146, 163, 645, 657                                   # fender badge box
for y in range(y0, y1 + 1):
    L, R = out[y, x0 - 2:x0].mean(0), out[y, x1 + 1:x1 + 3].mean(0)
    t = np.linspace(0, 1, x1 - x0 + 1)[:, None]
    out[y, x0:x1 + 1] = L * (1 - t) + R * t
Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(dst); print(dst)
