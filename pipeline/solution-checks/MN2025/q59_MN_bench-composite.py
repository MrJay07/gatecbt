# GATE 2025 MN Q59 - bench composite from 585 to 575 mRL (vertical hole, collar 590 mRL)
cores = [(3.0, 40), (3.0, 42), (2.0, 41), (3.0, 43), (2.0, 42), (3.0, 41), (3.0, 44)]
collar = 590.0
top, bot = 580.0 + 5, 580.0 - 5
z = collar; tot_l = 0; tot_lg = 0
for i, (l, gr) in enumerate(cores, 1):
    zt, zb = z, z - l
    ov = max(0.0, min(zt, top) - max(zb, bot))
    if ov > 0:
        print("core %d: %.0f-%.0f mRL, %.1f m inside @ %d%%" % (i, zt, zb, ov, gr))
    tot_l += ov; tot_lg += ov * gr
    z = zb
print("length =", tot_l, " sum(l x g) =", tot_lg, " composite grade (%) =", round(tot_lg / tot_l, 4))
print("mistake: simple mean of cores 2-6:", sum(g for _, g in cores[1:6]) / 5)
print("mistake: length-weighted cores 2-6 in full:", round(sum(l * g for l, g in cores[1:6]) / sum(l for l, _ in cores[1:6]), 4))
