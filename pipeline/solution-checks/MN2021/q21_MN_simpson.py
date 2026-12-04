# GATE 2021 MN Q21: Simpson's 1/3 rule, 2 subintervals, integral of sqrt(x) from 0 to 4
import math
a, b, n = 0.0, 4.0, 2
h = (b - a) / n
f = math.sqrt
x = [a + i*h for i in range(n+1)]
y = [f(t) for t in x]
I = h/3 * (y[0] + 4*y[1] + y[2])
print(f"h = {h}, x = {x}, f = {[round(v,6) for v in y]}")
print(f"Simpson 1/3: I = {I:.6f} -> {I:.3f}")
print(f"exact 16/3 = {16/3:.6f}")
T = h/2 * (y[0] + 2*y[1] + y[2])
print(f"trapezoidal (2 strips) = {T:.6f} -> {T:.3f}")
I_h1 = 1/3 * (y[0] + 4*y[1] + y[2])
print(f"using h/3 with h=1 by mistake: {I_h1:.6f}")
