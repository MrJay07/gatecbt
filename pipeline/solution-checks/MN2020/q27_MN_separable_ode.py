# GATE 2020 MN Q27: y sqrt(1-x^2) dy + x sqrt(1-y^2) dx = 0
# Check that F = sqrt(1-x^2) + sqrt(1-y^2) is constant along a numerical solution.
import math
def slope(x, y):  # dy/dx = -x sqrt(1-y^2) / (y sqrt(1-x^2))
    return -x * math.sqrt(1 - y*y) / (y * math.sqrt(1 - x*x))
x, y, h = 0.1, 0.8, 1e-4
F = {
    "A": lambda x, y: 1/math.sqrt(1-x*x) + 1/math.sqrt(1-y*y),
    "B": lambda x, y: y*math.sqrt(1-x*x) + x*math.sqrt(1-y*y),
    "C": lambda x, y: math.sqrt(1-x) + math.sqrt(1-y),
    "D": lambda x, y: math.sqrt(1-x*x) + math.sqrt(1-y*y),
}
start = {k: f(x, y) for k, f in F.items()}
while x < 0.5:  # RK4
    k1 = slope(x, y); k2 = slope(x+h/2, y+h*k1/2); k3 = slope(x+h/2, y+h*k2/2); k4 = slope(x+h, y+h*k3)
    y += h*(k1 + 2*k2 + 2*k3 + k4)/6; x += h
end = {k: f(x, y) for k, f in F.items()}
print(f"end point x={x:.4f}, y={y:.6f}")
for k in F:
    print(f"{k}: start {start[k]:.6f}, end {end[k]:.6f}, change {end[k]-start[k]:+.2e}")
