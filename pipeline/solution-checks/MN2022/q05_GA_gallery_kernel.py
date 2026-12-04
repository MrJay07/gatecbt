# GATE 2022 MN GA Q5: which marked points see the whole V-shaped gallery?
# Polygon vertices and guard points read from the snapshot (pixel coordinates, y downwards)
import numpy as np
poly = [(476, 585), (671, 782), (872, 585), (675, 982)]  # left tip, notch, right tip, bottom tip
pts = {"P": (557, 697), "R": (795, 698), "Q": (672, 862), "S": (672, 923)}

def cross2(u, v):
    return u[0] * v[1] - u[1] * v[0]

def seg_intersect(p1, p2, p3, p4):
    d1 = cross2(np.subtract(p4, p3), np.subtract(p1, p3))
    d2 = cross2(np.subtract(p4, p3), np.subtract(p2, p3))
    d3 = cross2(np.subtract(p2, p1), np.subtract(p3, p1))
    d4 = cross2(np.subtract(p2, p1), np.subtract(p4, p1))
    return (d1 * d2 < 0) and (d3 * d4 < 0)

def inside(pt):
    x, y = pt; n = len(poly); c = False
    for i in range(n):
        x1, y1 = poly[i]; x2, y2 = poly[(i + 1) % n]
        if (y1 > y) != (y2 > y):
            xi = x1 + (y - y1) * (x2 - x1) / (y2 - y1)
            if x < xi: c = not c
    return c

# sample points inside the polygon
rng = np.random.default_rng(1)
samples = []
while len(samples) < 4000:
    p = (rng.uniform(470, 880), rng.uniform(580, 985))
    if inside(p): samples.append(p)
edges = [(poly[i], poly[(i + 1) % len(poly)]) for i in range(len(poly))]
for name, g in pts.items():
    blocked = 0
    for s in samples:
        # line of sight is blocked if the segment crosses a wall
        if any(seg_intersect(g, s, e0, e1) for e0, e1 in edges):
            blocked += 1
    print(name, "inside:", inside(g), " hidden sample points:", blocked, "of", len(samples))
# kernel test: inside the half-planes of the two notch edges extended
(x0, y0), (xn, yn), (x2, y2) = poly[0], poly[1], poly[2]
for name, (x, y) in pts.items():
    l1 = y - (y0 + (yn - y0) / (xn - x0) * (x - x0))  # >0 means below line left-tip -> notch
    l2 = y - (y2 + (yn - y2) / (xn - x2) * (x - x2))  # >0 means below line right-tip -> notch
    print(name, "below both notch lines (in kernel):", l1 > 0 and l2 > 0, round(l1, 1), round(l2, 1))
