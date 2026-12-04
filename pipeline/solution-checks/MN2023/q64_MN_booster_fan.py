# Q64: booster fan in district B, main fan pressure fixed
import math
RT, RA, RB, Q = 0.2 + 0.2, 2.0, 4.0, 30.0
Rp = 1 / (1 / math.sqrt(RA) + 1 / math.sqrt(RB)) ** 2
p = (RT + Rp) * Q ** 2
QA = Q * (1 / math.sqrt(RA)) / (1 / math.sqrt(RA) + 1 / math.sqrt(RB)); QB = Q - QA
print("R_parallel =", round(Rp, 5), " main fan p =", round(p, 4), "Pa; QA =", round(QA, 4), " QB =", round(QB, 4))
QB2 = 1.2 * QB
# p = RT (QA2+QB2)^2 + RA QA2^2  -> quadratic in QA2
a = RT + RA; b = 2 * RT * QB2; c = RT * QB2 ** 2 - p
QA2 = (-b + math.sqrt(b * b - 4 * a * c)) / (2 * a)
Qt = QA2 + QB2
pb = RT * Qt ** 2 + RB * QB2 ** 2 - p
print("QB' =", round(QB2, 4), " QA' =", round(QA2, 4), " total =", round(Qt, 4))
print("booster pressure =", round(pb, 4), "Pa ->", f"{pb:.2f}")
print("check RB QB'^2 - RA QA'^2 =", round(RB * QB2 ** 2 - RA * QA2 ** 2, 4))
print("wrong: RB(QB'^2-QB^2) =", round(RB * (QB2 ** 2 - QB ** 2), 2))
QA3 = Q - QB2
print("wrong: total held at 30:", round(RB * QB2 ** 2 - RA * QA3 ** 2, 2))
print("quadratic: a =", a, " b =", round(b, 4), " c =", round(c, 4))
print("RB*QB'^2 =", round(RB * QB2 ** 2, 3), " RA*QA'^2 =", round(RA * QA2 ** 2, 3))
