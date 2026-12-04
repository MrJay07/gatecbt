# GATE 2015 MN Q58: correlation coefficient from moments
import math
EX, EY, EX2, EY2, EXY = 24, 36, 702, 1524, 1004
vx, vy, cov = EX2 - EX ** 2, EY2 - EY ** 2, EXY - EX * EY
r = cov / math.sqrt(vx * vy)
print("Var X =", vx, " Var Y =", vy, " Cov =", cov)
print("r =", round(r, 5))
print("mistake - EXY/sqrt(EX2 EY2):", round(EXY / math.sqrt(EX2 * EY2), 5))
print("mistake - cov/(vx*vy)^1 :", round(cov / (vx * vy), 6))
