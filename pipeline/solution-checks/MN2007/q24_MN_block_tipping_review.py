# GATE 2007 MN Q24 (review): sliding vs tipping of the 50 kg block pushed at its top rear corner
# P acts down-and-forward along a 3-4-5 slope: horizontal 0.8P, vertical (down) 0.6P; mu_s = 0.5
W, mu = 50.0, 0.5
P_slide = mu * W / (0.8 - mu * 0.6)
print(f"sliding: 0.8P = 0.5(50 + 0.6P) -> P = {P_slide:.2f} kg")
# tipping about the front lower edge: 0.8P h = W b/2 + 0.6P b  ->  P = (W/2) / (0.8 r - 0.6), r = h/b
tip = lambda r: (W / 2) / (0.8 * r - 0.6)
r_crit = (W / 2 / P_slide + 0.6) / 0.8
print(f"tipping occurs before sliding when h/b > {r_crit:.3f}")
# sketch proportions measured on the snapshot: block 167 px wide (x 631-798), 243 px high (y 235-478)
r_sketch = 243 / 167
for r in (1.0, r_crit, r_sketch, 1.476):
    print(f"h/b = {r:.3f}: tipping P = {tip(r):.2f} kg")
