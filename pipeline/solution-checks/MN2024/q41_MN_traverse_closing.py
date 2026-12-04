# GATE 2024 MN Q41: closing line of a traverse from latitudes and departures
import math
legs = [(100, 90), (120, 150)]
N = sum(L * math.cos(math.radians(b)) for L, b in legs)
E = sum(L * math.sin(math.radians(b)) for L, b in legs)
print(f"sum latitude = {N:.4f}, sum departure = {E:.4f}")
nCA, eCA = -N, -E
L = math.hypot(nCA, eCA)
brg = math.degrees(math.atan2(eCA, nCA)) % 360
print(f"CA: latitude {nCA:.4f}, departure {eCA:.4f}")
print(f"length CA = {L:.4f} m, bearing CA = {brg:.4f} deg")
print(f"bearing AC (reverse) = {(brg+180)%360:.2f}")
