# Review check, GATE 2015 MN Q44 (key 10.2 to 10.8)
import math
def qb(k):  # regulator A = k Q / sqrt(p)  ->  R_reg = (k/A)^2
    Rreg = (k/2.0)**2
    RA = 0.5 + Rreg
    Rp = 1/(1/math.sqrt(RA) + 1/math.sqrt(0.8))**2
    Q = math.sqrt(1000/(2.2 + Rp))
    ps = Rp*Q*Q
    return Rreg, RA, Rp, Q, ps, math.sqrt(ps/0.8), math.sqrt(ps/RA)
rho = 1.2
for name, k in [("Cc=0.65 (1.19)", math.sqrt(rho/2)/0.65), ("1.2", 1.2), ("1.24", 1.24), ("Cc=0.61", math.sqrt(rho/2)/0.61), ("no contraction", math.sqrt(rho/2))]:
    print(name, round(k, 4), [round(x, 4) for x in qb(k)])
# no regulator
Rp = 1/(1/math.sqrt(0.5) + 1/math.sqrt(0.8))**2
Q = math.sqrt(1000/(2.2+Rp)); print("no regulator QB =", math.sqrt(Rp*Q*Q/0.8))
