# GATE 2010 MN Q44 (review): which readings of the rope data come near the printed 5.60?
import math
d, sigma, cage, w, depth = 2.5, 1800.0, 60.0, 37.0, 200.0   # mm, MPa, kN, N/m, m
a1 = math.pi / 4 * d ** 2
rope = w * depth / 1000
for wires, label in ((42, "6x7 = 42 wires (fibre core)"), (43, "42 + 1 core wire")):
    bs = wires * a1 * sigma / 1000
    print(f"{label}: area {wires * a1:.1f} mm2, breaking strength {bs:.1f} kN")
    print(f"   FOS cage + 200 m rope: {bs / (cage + rope):.3f};  cage only: {bs / cage:.3f};  (BS - rope)/cage: {(bs - rope) / cage:.3f}")
bs = 42 * a1 * sigma / 1000
for opt in (5.60, 4.50, 4.25, 4.15):
    print(f"option {opt}: implied static load {bs / opt:.1f} kN (data give {cage + rope:.1f} kN)")
