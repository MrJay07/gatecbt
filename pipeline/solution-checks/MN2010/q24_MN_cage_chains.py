# GATE 2010 MN Q24: 12000 kg cage on four chains at 30 deg to vertical
import math
m, g, n, a = 12000.0, 9.81, 4, math.radians(30)
W = m * g
T = W / (n * math.cos(a))
print(f"W = {W/1e3:.2f} kN; T = W/(4 cos30) = {T/1e3:.2f} kN")
print(f"W/(4 sin30) = {W/(n*math.sin(a))/1e3:.2f} kN; W/4 = {W/n/1e3:.2f} kN")
