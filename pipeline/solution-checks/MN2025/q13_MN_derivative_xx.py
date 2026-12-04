# GATE 2025 MN Q13: d/dx x^x = x^x (ln x + 1); finite-difference check
import math
for x in (0.5, 2.0, 3.0):
    h = 1e-6
    fd = ((x + h)**(x + h) - (x - h)**(x - h)) / (2 * h)
    A = x**x * (math.log(x) + 1)
    B = x * x**(x - 1)
    D = x * math.log(x)
    print(f"x={x}: numeric {fd:.6f}, (A) {A:.6f}, (B) {B:.6f}, (C) {x*(x-1):.6f}, (D) {D:.6f}")
