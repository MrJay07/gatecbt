# GATE 2023 MN Q29: net 3-D displacement of a radar-monitored point
import math

p0 = (200.0, 700.0, -60.0)
p1 = (200.05, 700.1, -60.75)
d = [b - a for a, b in zip(p0, p1)]
s = math.sqrt(sum(c * c for c in d))
print(f"dx, dy, dz = {[round(c, 4) for c in d]} m")
print(f"sum of squares = {sum(c * c for c in d):.4f} m^2")
print(f"net displacement = {s:.6f} m = {s * 100:.2f} cm")
print(f"horizontal only = {math.hypot(d[0], d[1]) * 100:.2f} cm; arithmetic sum = {sum(abs(c) for c in d) * 100:.2f} cm")
