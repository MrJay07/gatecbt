# GATE 2024 MN Q57: acceleration from two 100 N forces (E and 45 deg north of west)
import math
m = 10.0
Fx = 100 - 100 * math.cos(math.radians(45))
Fy = 100 * math.sin(math.radians(45))
F = math.hypot(Fx, Fy)
print(f"Fx = {Fx:.4f} N, Fy = {Fy:.4f} N, |F| = {F:.4f} N")
print(f"a = {F/m:.4f} m/s2 -> {F/m:.2f}")
print(f"mistake: angle between forces taken as 45 deg -> {2*100*math.cos(math.radians(22.5))/m:.2f}")
print(f"mistake: scalar sum -> {200/m:.2f}")
