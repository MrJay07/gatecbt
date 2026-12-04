# GATE 2011 MN Q1: correlation coefficient of the lead-zinc scatter plot.
# The dot centres are located in the question snapshot (pixel coordinates) and r is computed from them.
import os
from PIL import Image
import numpy as np

R = r"C:/Users/krash/OneDrive/Desktop/gate-mn-cbt"
im = np.array(Image.open(os.path.join(R, "public/bank/MN2011/MN2011-MN-Q1-1.webp")).convert("L"))
# plot area only (inside the axes, away from tick labels)
y0, y1, x0, x1 = 150, 440, 540, 960
sub = im[y0:y1, x0:x1] < 100
# simple flood-fill labelling of dark blobs
H, W = sub.shape
seen = np.zeros_like(sub, bool)
blobs = []
for i in range(H):
    for j in range(W):
        if sub[i, j] and not seen[i, j]:
            stack = [(i, j)]; seen[i, j] = True; pts = []
            while stack:
                a, b = stack.pop(); pts.append((a, b))
                for da, db in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    p, q = a + da, b + db
                    if 0 <= p < H and 0 <= q < W and sub[p, q] and not seen[p, q]:
                        seen[p, q] = True; stack.append((p, q))
            if 30 <= len(pts) <= 400:      # dot-sized blobs only (ticks/axes are thin or long)
                pa = np.array(pts)
                blobs.append((pa[:, 1].mean() + x0, pa[:, 0].mean() + y0, len(pts)))
blobs.sort()
for b in blobs:
    print(f"dot at x={b[0]:.1f}px, y={b[1]:.1f}px, area={b[2]}")
x = np.array([b[0] for b in blobs]); y = -np.array([b[1] for b in blobs])  # y up
r = np.corrcoef(x, y)[0, 1]
print("number of dots:", len(blobs))
print(f"Pearson r from pixel positions = {r:.4f}")
