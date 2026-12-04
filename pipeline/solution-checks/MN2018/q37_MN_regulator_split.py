# GATE 2018 MN Q37: two splits, regulator (2.0 m2) in split A
import math
RA, QA, QB, Areg = 0.2, 20.0, 30.0, 2.0
pA = RA * QA**2
# equivalent-orifice formula A = 1.2 Q / sqrt(p)
p_reg = (1.2 * QA / Areg)**2
print("p across split A airway =", pA, "Pa ; regulator drop (A = 1.2Q/sqrt p) =", round(p_reg, 4), "Pa")
pB = pA + p_reg
print("split pressure =", round(pB, 4), "Pa ; R_B =", round(pB / QB**2, 5))
# with exact coefficient: Q = 0.65 A sqrt(2p/rho), rho = 1.2
rho = 1.2
p_reg2 = rho/2 * (QA / (0.65*Areg))**2
print("orifice Cc=0.65, rho=1.2: coefficient =", round(1/(0.65*math.sqrt(2/rho)), 4), " p_reg =", round(p_reg2, 3), " R_B =", round((pA + p_reg2)/QB**2, 5))
# mistakes
print("mistake ignore regulator: R_B =", round(pA/QB**2, 5))
print("mistake no contraction (Cc=1): p_reg =", round(rho/2*(QA/Areg)**2, 3), " R_B =", round((pA + rho/2*(QA/Areg)**2)/QB**2, 5))
