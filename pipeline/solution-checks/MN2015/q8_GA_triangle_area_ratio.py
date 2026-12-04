# GATE 2015 MN GA Q8: right angle at Q; PS:QS = 3:1, RT:QT = 5:2, area QTS = 20 cm^2
from fractions import Fraction as F
qs_frac = F(1, 4)   # QS / PQ
qt_frac = F(2, 7)   # QT / QR
ratio = qs_frac * qt_frac   # area QTS / area PQR (both right triangles at Q)
print("QS/PQ =", qs_frac, "QT/QR =", qt_frac, "area ratio =", ratio)
area_PQR = F(20) / ratio
print("area PQR =", area_PQR, "cm^2")
# coordinate check with PQ = 4a, QR = 7b chosen so that area QTS = 20
a, b = 1.0, 1.0
PQ, QR = 4 * a, 7 * b
QS, QT = PQ / 4, 2 * QR / 7
k = 20 / (0.5 * QS * QT)    # scale factor on area
print("coordinate check:", 0.5 * PQ * QR * k)
# common mistakes
print("using QS/PQ = 1/3 and QT/QR = 2/5:", 20 / (F(1, 3) * F(2, 5)))
print("using QS/PQ = 1/4 and QT/QR = 2/5:", 20 / (F(1, 4) * F(2, 5)))
