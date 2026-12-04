# GATE 2007 MN Q25: y e^x dx + (4y + e^x) dy = 0, y(0) = -1
# Exactness: dM/dy = e^x, dN/dx = e^x. Potential F = y e^x + 2 y^2.
import math

M = lambda x, y: y * math.exp(x)
N = lambda x, y: 4 * y + math.exp(x)
F = lambda x, y: y * math.exp(x) + 2 * y**2
h = 1e-6
for (x, y) in [(0.3, -0.7), (-1.2, 2.0)]:
    dMdy = (M(x, y + h) - M(x, y - h)) / (2 * h)
    dNdx = (N(x + h, y) - N(x - h, y)) / (2 * h)
    Fx = (F(x + h, y) - F(x - h, y)) / (2 * h)
    Fy = (F(x, y + h) - F(x, y - h)) / (2 * h)
    print(f"at ({x},{y}): dM/dy={dMdy:.6f} dN/dx={dNdx:.6f} | F_x={Fx:.6f} vs M={M(x,y):.6f} | F_y={Fy:.6f} vs N={N(x,y):.6f}")
print("C = F(0,-1) =", F(0, -1))

# integrate the ODE dy/dx = -M/N from (0,-1) with RK4 and check F stays = 1
def f(x, y):
    return -M(x, y) / N(x, y)
x, y, step = 0.0, -1.0, 1e-3
for _ in range(500):
    k1 = f(x, y); k2 = f(x + step/2, y + step*k1/2); k3 = f(x + step/2, y + step*k2/2); k4 = f(x + step, y + step*k3)
    y += step * (k1 + 2*k2 + 2*k3 + k4) / 6; x += step
print(f"RK4 at x={x:.3f}: y={y:.6f}, y e^x + 2y^2 - 1 = {F(x, y) - 1:.2e}")

opts = {"A": lambda x, y: y*math.exp(x) + 2*y**2 - 1, "B": lambda x, y: math.exp(x) + y**2*x - 2,
        "C": lambda x, y: y*math.exp(x) - y**2, "D": lambda x, y: x*math.exp(x) + y**2 - 1}
for k, g in opts.items():
    print(k, "at (0,-1):", g(0, -1), "| along RK4 solution:", round(g(x, y), 6))
