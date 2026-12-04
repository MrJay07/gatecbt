# GATE 2009 MN Q4: lim_{x->2} 2*sqrt(4-x^2)/5
import cmath, math
f = lambda x: 2 * math.sqrt(4 - x * x) / 5
for h in (1e-1, 1e-2, 1e-4, 1e-6):
    print(f"x = 2 - {h:g}: f = {f(2-h):.6f}")
# right side, only if complex values were allowed: 2*sqrt(4-x^2)/5 = 2i*sqrt(x^2-4)/5
g = lambda x: 2 * cmath.sqrt(4 - x * x) / 5
for h in (1e-1, 1e-2, 1e-4, 1e-6):
    print(f"x = 2 + {h:g}: |f| = {abs(g(2+h)):.6f} (imaginary)")
print("f(2) =", f(2))
print("2*sqrt(8)/5 =", round(2 * math.sqrt(8) / 5, 4))
