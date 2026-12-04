# GATE 2025 GA Q10: shortest road from P to line QR = altitude; PQ=13, QR=14, RP=15
import math
a, b, c = 14, 15, 13   # QR, RP, PQ
s = (a + b + c) / 2
area = math.sqrt(s * (s - a) * (s - b) * (s - c))
h = 2 * area / a
x = (c**2 - b**2 + a**2) / (2 * a)  # foot of perpendicular measured from Q
print(f"s = {s}, area = {area}, altitude h = {h}")
print(f"foot of perpendicular is {x} km from Q (inside 0..14), check 13^2-5^2 = {c**2 - x**2}")
