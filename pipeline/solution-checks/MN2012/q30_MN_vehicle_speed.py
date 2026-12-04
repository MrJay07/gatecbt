# GATE 2012 MN Q30: vehicle speed in first gear
import math
g, t, d = 3.81, 2.72, 4.11
N = 1000          # engine rpm
D = 1.2           # wheel diameter, m
ratio = g * t * d
Nw = N / ratio
v = math.pi * D * Nw * 60 / 1000   # km/h
print(f"overall reduction = {ratio:.4f}")
print(f"wheel speed = {Nw:.4f} rpm")
print(f"vehicle speed = {v:.3f} km/h")
print(f"without transfer case: {math.pi*D*N/(g*d)*60/1000:.3f} km/h; using radius as diameter: {v/2:.3f} km/h")
print(f"forgetting pi (v = D*N): {D*Nw*60/1000:.3f} km/h; diameter used as radius: {2*math.pi*D*Nw*60/1000:.3f} km/h")
