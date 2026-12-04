# GATE 2015 MN Q24: wrench along x; force applied at (x, y) = (200, 30) mm from P;
# 50 N force acts at 30 deg to the y direction, pointing towards -x and -y.
import math
F = 50.0
th = math.radians(30)
Fx, Fy = -F * math.sin(th), -F * math.cos(th)
x, y = 200.0, 30.0
Mz = x * Fy - y * Fx
print(f"Fx = {Fx:.3f} N, Fy = {Fy:.3f} N")
print(f"x*Fy = {x*Fy:.2f}, -y*Fx = {-y*Fx:.2f}, Mz = {Mz:.2f} N-mm, |M| = {abs(Mz):.2f} N-mm")
print("mistake (ignore 30 mm offset):", f"{abs(x*Fy):.2f}")
print("mistake (offset taken on the other side):", f"{abs(x*Fy + y*Fx):.2f}")
print("mistake (sin and cos swapped):", f"{abs(x*(-F*math.sin(th)) - y*(-F*math.cos(th))):.2f}")
