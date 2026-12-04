# GATE 2025 MN Q47 - overall pit slope angle, 5 benches of 8 m, face angle 70 deg
import math
n, h, alpha = 5, 8.0, 70.0
face = h / math.tan(math.radians(alpha))
print("horizontal projection of one face (m) =", round(face, 4), " x5 =", round(n * face, 4))
H = n * h
def ang(w):
    return math.degrees(math.atan(H / (w + n * face)))
w_all = 24 + 4 * 10
print("all five widths: sum =", w_all, " horizontal =", round(w_all + n * face, 4), " angle =", round(ang(w_all), 4))
w4 = 24 + 3 * 10
print("toe-to-crest, 4 berms incl. 24 m: horizontal =", round(w4 + n * face, 4), " angle =", round(ang(w4), 4))
w4b = 4 * 10
print("toe-to-crest, 4 berms of 10 m:   horizontal =", round(w4b + n * face, 4), " angle =", round(ang(w4b), 4))
print("widths only (faces ignored):", round(math.degrees(math.atan(H / w_all)), 4))
