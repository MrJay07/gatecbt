# GATE 2024 MN Q25: net value line through (58, 4000) and (62, 4500); breakeven SR = NV / 1000
g1, v1, g2, v2 = 58, 4000, 62, 4500
slope = (v2 - v1) / (g2 - g1)
icpt = v1 - slope * g1
print(f"NV = {icpt:.1f} + {slope:.1f} * Fe")
print(f"SR = {icpt/1000:.3f} + {slope/1000:.3f} * Fe")
for g in (58, 62):
    print(g, "SR =", (icpt + slope * g) / 1000)
