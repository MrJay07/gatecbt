# GATE 2015 MN Q44: two parallel splits with a regulator in split A
import math
Rt, RA, RB = 2.2, 0.5, 0.8      # Ns2/m8
Areg, p_fan = 2.0, 1000.0
rho, Cc = 1.2, 0.65

def solve(Rreg):
    RA_tot = RA + Rreg
    Req = 1 / (1 / math.sqrt(RA_tot) + 1 / math.sqrt(RB)) ** 2
    Q = math.sqrt(p_fan / (Rt + Req))
    p_split = Req * Q ** 2
    QA, QB = math.sqrt(p_split / RA_tot), math.sqrt(p_split / RB)
    return RA_tot, Req, Q, p_split, QA, QB

# regulator as a sharp-edged orifice: p = rho/2 * (Q/(Cc A))^2  ->  A = 1.19 Q / sqrt(p)
c = 1 / (Cc * math.sqrt(2 / rho))
Rreg = c ** 2 / Areg ** 2
print("orifice constant (A = c Q / sqrt p): c =", round(c, 4))
print("regulator resistance, Ns2/m8 =", round(Rreg, 5))
RA_tot, Req, Q, p_split, QA, QB = solve(Rreg)
print("split A total R =", round(RA_tot, 5), " Req of splits =", round(Req, 5))
print("total Q =", round(Q, 4), " pressure across splits, Pa =", round(p_split, 4))
print("QA =", round(QA, 4), " QB =", round(QB, 4), " QA+QB =", round(QA + QB, 4))
for cc in (1.19, 1.2, 1.24):
    print(f"sensitivity c = {cc}: QB = {solve(cc**2/Areg**2)[5]:.4f}")
print("mistake - regulator ignored: QB =", round(solve(0.0)[5], 4))
print("mistake - no vena contracta (R = rho/2A^2): QB =", round(solve(rho / 2 / Areg ** 2)[5], 4))
print("1/sqrt(RA_tot) =", round(1 / math.sqrt(RA_tot), 5), " 1/sqrt(RB) =", round(1 / math.sqrt(RB), 5))
print("total R =", round(Rt + Req, 5))
