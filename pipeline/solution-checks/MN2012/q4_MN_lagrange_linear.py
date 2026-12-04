# GATE 2012 MN Q4: linear Lagrange interpolation of sin x through x=1 and x=3
x0, y0 = 1, 0.841
x1, y1 = 3, 0.141
slope = (y1 - y0) / (x1 - x0)
icpt = y0 - slope * x0
print(f"slope = {slope:.4f}, intercept = {icpt:.4f}")
# Lagrange form evaluated at end points
P = lambda x: y0 * (x - x1) / (x0 - x1) + y1 * (x - x0) / (x1 - x0)
print("P(1) =", round(P(1), 4), " P(3) =", round(P(3), 4), " P(0) =", round(P(0), 4))
for lab, m, c in (("A", -0.35, 1.19), ("B", -3.05, 11.92), ("C", -35.00, 119.10), ("D", -40.50, 219.19)):
    print(lab, "f(1) =", round(m*1 + c, 3), " f(3) =", round(m*3 + c, 3))
