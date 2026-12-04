# Q63: cement for cemented paste backfill
V = 20 * 50 * 30
t, cem, w = 1.0, 0.1, 0.2
Gt, Gc = 2.8, 2.4
vol_per_t = t / Gt + cem / Gc + 0.2 * w / 1.0   # m3 per tonne of tailings
T = V / vol_per_t
C = cem * T
print("void =", V, "m3; volume per t tailings =", round(vol_per_t, 6), "m3")
print("tailings =", round(T, 3), "t; cement =", round(C, 3), "t ->", round(C))
vol_all_water = t / Gt + cem / Gc + w
print("if all water retained:", round(cem * V / vol_all_water))
print("if water ignored:", round(cem * V / (t / Gt + cem / Gc)))
