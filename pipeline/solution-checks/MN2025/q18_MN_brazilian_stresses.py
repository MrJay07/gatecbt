# GATE 2025 MN Q18: stresses in a Brazilian disc (radius R = 1, thickness t = 1, P = 1)
import math
R, t, P = 1.0, 1.0, 1.0
D = 2 * R
k = P / (math.pi * D * t)          # 2P/(pi D t) = 2k is the Brazilian tensile stress

def point_load(x, y):
    """Frocht/Jaeger-Cook point-load solution, compression positive."""
    r1 = (x**2 + (R - y)**2) ** 0.5
    r2 = (x**2 + (R + y)**2) ** 0.5
    sx = (2 * P / (math.pi * t)) * (x**2 * (R - y) / r1**4 + x**2 * (R + y) / r2**4) - 2 * P / (math.pi * D * t)
    sy = (2 * P / (math.pi * t)) * ((R - y)**3 / r1**4 + (R + y)**3 / r2**4) - 2 * P / (math.pi * D * t)
    return sx / k, sy / k

for name, (x, y) in {'O (centre)': (0, 0), 'N (r/2 from load)': (0, 0.5), 'near M': (0, 0.95), 'P (side)': (1.0, 0)}.items():
    sx, sy = point_load(x, y)
    print(f"{name:18s} sigma_x = {sx:+.3f} k, sigma_y = {sy:+.3f} k   (k = P/(pi D t), compression +)")

# Hondros solution for load spread over arc 2*alpha, along the loaded diameter (tension +)
def hondros(rho, alpha):
    p = P / (2 * alpha * R * t)
    a = (1 - rho**2) * math.sin(2 * alpha) / (1 - 2 * rho**2 * math.cos(2 * alpha) + rho**4)
    b = math.atan((1 + rho**2) / (1 - rho**2) * math.tan(alpha))
    s_theta = (2 * p / math.pi) * (a - b)     # horizontal stress, tension +
    return s_theta / (2 * k)                   # as a multiple of 2P/(pi D t)

alpha = math.radians(5)
for rho in (0.0, 0.25, 0.5, 0.75, 0.9, 0.98):
    print(f"Hondros 2a=10 deg, rho={rho:.2f}: horizontal stress = {hondros(rho, alpha):+.3f} x 2P/(pi D t)")
