# GATE 2011 MN Q36 - breakeven stripping ratio
V, c_mine, c_strip = 6500, 2450, 1150
print("BESR = (6500-2450)/1150 =", round((V - c_mine) / c_strip, 4))
print("wrong: 6500/1150 =", round(V / c_strip, 4), " 2450/1150 =", round(c_mine / c_strip, 4))
for sr in (2.18, 3.52, 3.65, 4.25):
    print(f"SR {sr}: total cost = {c_mine + sr*c_strip:.1f} Rs/t, margin = {V - c_mine - sr*c_strip:.1f}")
