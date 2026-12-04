# GATE 2007 MN Q23: d/dx (f/g) at x = 0
f, fp, g, gp = 3, -5, 2, -10
q = (fp * g - f * gp) / g**2
print("(f'g - fg')/g^2 =", q)
print("wrong order (fg' - f'g)/g^2 =", (f * gp - fp * g) / g**2)
print("f'/g' =", fp / gp)
