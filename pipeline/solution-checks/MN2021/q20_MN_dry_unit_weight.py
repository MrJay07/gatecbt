# GATE 2021 MN Q20: dry unit weight from bulk unit weight and moisture content (dry-mass basis)
g = 15.6   # kN/m3
w = 0.08
gd = g / (1 + w)
print(f"gamma_d = {g}/(1+{w}) = {gd:.4f} -> {gd:.2f} kN/m3")
print(f"wet-basis slip: {g}*(1-{w}) = {g*(1-w):.4f} -> {g*(1-w):.2f}")
print(f"multiplying instead of dividing: {g}*(1+{w}) = {g*(1+w):.4f} -> {g*(1+w):.2f}")
