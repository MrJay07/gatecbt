# GATE 2007 MN Q28: principal directions for (sxx, syy, txy) = (5, 15, -3) MPa
import math
import numpy as np
sx, sy, t = 5.0, 15.0, -3.0
c = (sx + sy) / 2; R = math.hypot((sx - sy) / 2, t)
print(f"sigma1 = {c+R:.4f}, sigma2 = {c-R:.4f}, R = {R:.4f}")
sig = lambda th: c + (sx - sy) / 2 * math.cos(2 * math.radians(th)) + t * math.sin(2 * math.radians(th))
th_f = 0.5 * math.degrees(math.atan(2 * t / (sx - sy)))
print(f"formula 0.5*atan(2t/(sx-sy)) = {th_f:.4f} deg")
w, v = np.linalg.eigh(np.array([[sx, t], [t, sy]]))
for val, vec in zip(w, v.T):
    ang = math.degrees(math.atan2(vec[1], vec[0])) % 180
    print(f"eigenvalue {val:.4f} along {ang:.4f} deg (ccw from x)")
for th in (9.52, 15.48, 105.48, 150.48, 164.52, 74.52):
    print(f"sigma_n at {th:7.2f} deg = {sig(th):.4f}  | opposite shear sign: "
          f"{c + (sx - sy) / 2 * math.cos(2 * math.radians(th)) - t * math.sin(2 * math.radians(th)):.4f}")
