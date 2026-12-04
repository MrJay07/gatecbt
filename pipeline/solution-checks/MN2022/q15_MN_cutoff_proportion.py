# GATE 2022 MN Q15: proportion of ore above cut-off = int_xc^30 f dx = int_0^30 f - int_0^xc f
# Example with a triangular density on [0,30] (any valid pdf works)
N = 300000
dx = 30 / N
f = lambda x: x / 450.0            # integrates to 1 on [0,30]
xc = 12.0
total = sum(f((i + 0.5) * dx) for i in range(N)) * dx
below = sum(f((i + 0.5) * dx) for i in range(int(xc / dx))) * dx
above = total - below
print("int_0^30 f =", round(total, 6))
print("int_0^xc f (waste fraction) =", round(below, 6))
print("(A) ore fraction above cut-off =", round(above, 6), " exact 1-(xc^2/900) =", round(1 - xc**2 / 900, 6))
print("(B) 0.5*total - below =", round(0.5 * total - below, 6), " (C) 0.5*total + below =", round(0.5 * total + below, 6))
