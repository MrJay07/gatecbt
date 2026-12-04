# GATE 2022 MN Q12: v = x i + y j + p(z) k, div v = 0, p(0)=0 -> p = -2z
import random
def p(z): return -2 * z
h = 1e-6
for _ in range(3):
    x, y, z = (random.uniform(-3, 3) for _ in range(3))
    div = ((x + h) - (x - h)) / (2 * h) + ((y + h) - (y - h)) / (2 * h) + (p(z + h) - p(z - h)) / (2 * h)
    print(f"point ({x:.2f},{y:.2f},{z:.2f}): div v = {div:.6f}")
print("p(0) =", p(0))
for name, f in {"(A) 0": lambda z: 0, "(C) 2": lambda z: 2, "(D) 2z": lambda z: 2 * z}.items():
    print(name, "div =", 2 + (f(1 + h) - f(1 - h)) / (2 * h), " p(0) =", f(0))
