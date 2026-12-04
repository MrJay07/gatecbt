# GATE 2020 MN Q16: max of f(x) = x^3 - 6x^2 + 9x + 15 on [-3, 3]
import numpy as np
f = lambda x: x**3 - 6*x**2 + 9*x + 15
crit = np.roots([3, -12, 9])
print("critical points (f'=0):", crit)
for x in [-3, 1, 3]:
    print(f"f({x}) = {f(x)}")
xs = np.linspace(-3, 3, 600001)
print(f"grid max = {f(xs).max():.6f} at x = {xs[f(xs).argmax()]:.4f}")
print(f"slip: f''(1) = {6*1-12} (<0, local max), f''(3) = {6*3-12} (>0, local min)")
