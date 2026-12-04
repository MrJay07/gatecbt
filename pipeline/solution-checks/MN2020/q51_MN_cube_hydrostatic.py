# GATE 2020 MN Q51: change in side of a cube under equal pressure on all faces
p, E, nu, a = 200.0, 200e3, 0.25, 50.0   # MPa, MPa, -, mm
eps = p*(1 - 2*nu)/E
da = eps*a
K = E/(3*(1 - 2*nu))
print("linear strain =", eps, "; decrease in side =", round(da, 6), "mm ->", f"{da:.3f}")
print("check: K =", K, "MPa; ev = p/K =", p/K, "= 3*eps =", 3*eps)
print("mistake, uniaxial p/E:", f"{p/E*a:.3f}", "; volumetric strain x a:", f"{3*eps*a:.3f}", "; (1-nu):", f"{p*(1-nu)/E*a:.3f}")
