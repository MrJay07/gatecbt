# GATE 2009 MN Q35: regulator in split B to balance parallel splits
import math
RA, RB, QA, QB = 0.5, 0.8, 15.0, 10.0
rho, Cc = 1.2, 0.65
pA, pB = RA * QA**2, RB * QB**2
dp = pA - pB
Rreg = dp / QB**2
Ar = QB / (Cc * math.sqrt(2 * dp / rho))
print("pA = %.2f Pa, pB = %.2f Pa, regulator drop = %.2f Pa" % (pA, pB, dp))
print("regulator resistance = %.4f Ns2/m8" % Rreg)
print("regulator area = Q/(Cc sqrt(2dp/rho)) = %.4f m2" % Ar)
print("check 1.19/sqrt(Rreg) = %.4f m2" % (1 / (Cc * math.sqrt(2 / rho)) / math.sqrt(Rreg)))
k = 1 / (Cc * math.sqrt(2 / rho))
print("mistake: drop = pA = 112.5 Pa -> %.3f m2" % (k * QB / math.sqrt(pA)))
print("mistake: drop = pB = 80 Pa -> %.3f m2" % (k * QB / math.sqrt(pB)))
for Aopt in (2.10, 1.30, 1.20, 1.13):
    print("option %.2f m2 -> drop at 10 m3/s = %.1f Pa" % (Aopt, rho / 2 * (QB / (Cc * Aopt))**2))
