# GATE 2018 MN Q5: largest inscribed-circle span at a 4-way and a 3-way (T) junction of galleries of width w
import math
import numpy as np

def inside(x, y, w, kind):
    main = -w <= y <= 0                       # main gallery along x
    branch_up = abs(x) <= w / 2 and y >= 0    # branch going one way (T)
    branch_dn = abs(x) <= w / 2 and y <= -w   # branch going the other way (4-way)
    return main or branch_up or (kind == "4way" and branch_dn)

def max_circle(w, kind):
    best = 0.0
    th = np.linspace(0, 2 * np.pi, 180, endpoint=False)
    for cy in np.linspace(-w, 0.5 * w, 301):
        lo, hi = 0.0, 2 * w
        for _ in range(40):                    # bisection on radius for centre (0, cy)
            r = (lo + hi) / 2
            ok = all(inside(r * math.cos(t), cy + r * math.sin(t), w, kind) for t in th)
            corners = [(-w / 2, 0), (w / 2, 0)] + ([(-w / 2, -w), (w / 2, -w)] if kind == "4way" else [])
            ok = ok and all(math.hypot(cx, cyy - cy) >= r - 1e-9 for cx, cyy in corners)  # reflex corners stay outside
            lo, hi = (r, hi) if ok else (lo, r)
        best = max(best, 2 * lo)
    return best

w = 4.8
for kind in ("4way", "T"):
    d = max_circle(w, kind)
    print(f"{kind:5s}: span = {d:.3f} m = {d/w:.3f} w")
print("theory: 4-way sqrt(2) w =", round(math.sqrt(2) * w, 3), "; T 1.25 w =", 1.25 * w)
