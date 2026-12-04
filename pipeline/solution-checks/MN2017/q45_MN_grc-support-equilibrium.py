# GATE 2017 MN Q45: intersection of GRC p = 10 - 0.75u and support line p = 1.5u - 3 (u >= 2 mm)
u = (10 + 3) / (0.75 + 1.5)
pg = 10 - 0.75*u; ps = 1.5*u - 3
print(f"u = {u:.4f} mm (>= 2, valid), p_g = {pg:.4f} MPa, p_s = {ps:.4f} MPa -> {ps:.2f}")
print(f"mistake: support line taken through origin p = 1.5u -> u = {10/2.25:.4f}, p = {1.5*10/2.25:.4f}")
print(f"mistake: GRC at u = 2 mm -> p = {10 - 0.75*2:.2f}")
