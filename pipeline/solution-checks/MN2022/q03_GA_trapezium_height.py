# GATE 2022 MN GA Q3: trapezium PQ || SR, PQ=11, QR=4, RS=6, SP=3; distance between PQ and SR
import math
PQ, QR, RS, SP = 11, 4, 6, 3
d = PQ - RS                      # sum of the two horizontal offsets
# drop perpendiculars: a + b = d, SP^2 - a^2 = QR^2 - b^2 = h^2
a = (SP**2 - QR**2 + d**2) / (2 * d)
b = d - a
h = math.sqrt(SP**2 - a**2)
print("offset sum d =", d, " a =", a, " b =", b)
print("height h =", h, " check via QR:", math.sqrt(QR**2 - b**2))
print("3-4-5 triangle: h = 3*4/5 =", 3 * 4 / 5)
print("area = (11+6)/2*h =", (PQ + RS) / 2 * h)
