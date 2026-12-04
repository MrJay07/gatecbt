# GATE 2007 MN Q22: minimise cost per km C(x) = 25 + x/90 + 10/x
import math
C = lambda x: 25 + x / 90 + 10 / x
x_opt = math.sqrt(10 * 90)
print("x* =", x_opt, "km/h")
for x in (5, 20, 25, 30, 35):
    print(f"C({x}) = {C(x):.4f} Rs/km")
print("second derivative 20/x^3 at x*:", 20 / x_opt**3)
