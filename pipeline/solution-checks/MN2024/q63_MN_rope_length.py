# GATE 2024 MN Q63: minimum length of a new winding rope
import math
D = 1.2
shaft = 215.0; head = 32.0
vertical = shaft + head
wrap = 120 / 360 * math.pi * D
chord = 45.5
dead = 2 * math.pi * D
anchor = 1.0
working = vertical + wrap + chord + dead + anchor
print(f"vertical = {vertical} m, wrap on pulley = {wrap:.4f} m, pulley-drum = {chord} m")
print(f"2 dead turns = {dead:.4f} m, anchorage = {anchor} m")
print(f"length needed at end of life = {working:.4f} m")
for n in (6, 7):
    print(f"with {n} recappings x 2 m = {2*n} m: total = {working + 2*n:.4f} m -> {working + 2*n:.2f}")
print(f"mistake (no recapping allowance) = {working:.2f}")
