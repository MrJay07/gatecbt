# GATE 2023 GA Q10: speeds of points on a rotating globe, v = omega * R * cos(latitude)
import math

omega, R = 1.0, 1.0
for name, lat in [("P (equator)", 0), ("R (45 deg N)", 45), ("Q (north pole)", 90)]:
    v = omega * R * math.cos(math.radians(lat))
    print(f"{name:15s} latitude {lat:2d} deg: v = {v:.4f} omega*R")
