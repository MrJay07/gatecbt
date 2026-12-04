# GATE 2008 MN Q63: heat added to the air by an up-dip conveyor
import math
P = 100.0          # kW, rated power
m = 30.0           # kg/s
L = 300.0          # m along the incline
g = 9.81
h = L * math.sin(math.radians(15))
pe = m * g * h / 1000   # kW stored as potential energy of the coal
print(f"lift h = {h:.3f} m")
print(f"potential energy rate = {pe:.3f} kW")
print(f"heat to air = {P - pe:.3f} kW")
print(f"(using L instead of h: {P - m*g*L/1000:.3f} kW; using cos: {P - m*g*L*math.cos(math.radians(15))/1000:.3f} kW)")
for opt, val in (("A", 56.4), ("B", 65.9), ("D", 82.3)):
    print(f"option {opt} {val} kW implies {P - val:.1f} kW stored as potential energy")
