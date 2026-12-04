# GATE 2025 MN Q39 - support reaction line of a shotcrete lining (Hoek-Brown style)
a, t = 3.0, 0.3          # m
sc, Ec, nu = 20.0, 15000.0, 0.25   # MPa, MPa, -
b = a - t
pmax = 0.5 * sc * (1 - b**2 / a**2)
k = Ec * (a**2 - b**2) / ((1 + nu) * ((1 - 2 * nu) * a**2 + b**2))
print("a-t =", b, " (a-t)^2 =", b**2)
print("pmax (MPa) =", round(pmax, 4))
print("k (MPa, per unit radial strain u/a) =", round(k, 2))
slope = k / (a * 1000)    # MPa per mm of radial displacement
print("slope k/a (MPa/mm) =", round(slope, 4))
u0 = 5.0
du = pmax / slope
print("displacement taken up to pmax (mm) =", round(du, 3), " -> line ends at u =", round(u0 + du, 3), "mm")
# wrong use: k treated as MPa/m
print("if k used as MPa/m: slope", round(k / 1000, 3), "MPa/mm, ends at u =", round(u0 + pmax / (k / 1000), 3), "mm")
# lines read from the figure: end points (u, p)
for name, (u, p) in {"P": (6.0, 1.9), "Q": (8.27, 1.9), "R": (10.0, 0.9), "S": (15.0, 0.9)}.items():
    print(name, "end", (u, p), "slope (MPa/mm) =", round(p / (u - u0), 3))
