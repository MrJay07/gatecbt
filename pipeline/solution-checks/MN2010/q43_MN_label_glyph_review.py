# GATE 2010 MN Q43 (review): is the middle B-C label a 6 or an 8?
# Compares the scanned glyph with the scanned 6s and 8s of the same paper (Q47 graph labels 600/800, 60/80),
# then prints the crashing cost under both readings.
from pathlib import Path
from PIL import Image
import numpy as np

R = Path(__file__).resolve().parents[3]
bank = R / "public" / "bank" / "MN2010"

def glyph(img, box):
    a = np.array(Image.open(bank / img).convert("L").crop(box)) < 128
    ys, xs = np.where(a)
    a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    return a

def norm(a, size=(16, 20)):
    return np.array(Image.fromarray((a * 255).astype(np.uint8)).resize(size, Image.BILINEAR)) / 255.0

def corr(a, b):
    a = a - a.mean(); b = b - b.mean()
    return float((a * b).sum() / np.sqrt((a * a).sum() * (b * b).sum()))

def counters(a):
    # rows of the upper and lower enclosed counters along the glyph's centre column band
    h, w = a.shape
    band = a[:, w // 2 - 1:w // 2 + 1].any(axis=1)
    runs, cur = [], None
    for i, ink in enumerate(band):
        if not ink and cur is None:
            cur = i
        if ink and cur is not None:
            runs.append((cur, i - 1)); cur = None
    return [(s, e, e - s + 1) for s, e in runs if s > 0]

q43 = glyph("MN2010-MN-Q43-1.webp", (800, 222, 822, 248))
refs = {
    "8 of '800' (Q47)": glyph("MN2010-MN-Q47-1.webp", (436, 286, 456, 316)),
    "6 of '600' (Q47)": glyph("MN2010-MN-Q47-1.webp", (436, 370, 456, 400)),
    "6 of '60' (Q47)": glyph("MN2010-MN-Q47-1.webp", (802, 662, 822, 694)),
    "8 of '80' (Q47)": glyph("MN2010-MN-Q47-1.webp", (910, 662, 930, 694)),
}
# y-axis labels: '800' at rows 288-311, '600' at rows 372-395; x-axis '60' and '80' at rows 665-690
print("Q43 label glyph size (h, w):", q43.shape, "counters (start, end, rows):", counters(q43))
for k, g in refs.items():
    print(f"{k:18s} size {g.shape}, counters {counters(g)}, correlation with Q43 label = {corr(norm(q43), norm(g)):.3f}")

AB, CD, rate = 4, 2, 1000
for mid in (6, 8):
    bc = [10, mid, 2]
    floor = min(bc)
    days = sum(d - floor for d in bc)
    print(f"middle = {mid}: paths {[AB + d + CD for d in bc]}, crash B-C activities to {floor} d -> {days} crash-days, Rs {days * rate}")
# if A-B and C-D may also be crashed (no limits printed) the duration has no floor: the question needs crash limits
