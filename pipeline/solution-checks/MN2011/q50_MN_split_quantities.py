# GATE 2011 MN Q50 - parallel splits with trunk airways
import math
RA, RB, Rt, p = 0.8, 3.2, 0.2, 500.0
Rp = 1 / (1 / math.sqrt(RA) + 1 / math.sqrt(RB))**2
Q = math.sqrt(p / (Rt + Rp))
p_split = Rp * Q**2
QA, QB = math.sqrt(p_split / RA), math.sqrt(p_split / RB)
print("Rp =", round(Rp, 6), " Rtotal =", round(Rt + Rp, 6), " Q =", round(Q, 4))
print("split pressure =", round(p_split, 3), " QA =", round(QA, 4), " QB =", round(QB, 4))
print("if trunk 0.2 each side: Q =", round(math.sqrt(p / (2 * Rt + Rp)), 4))
