# GATE 2014 MN Q32 - burden and spacing from powder factor
import math
rho_e, sg_rock, d = 800.0, 2.5, 0.100
ratio, frac, pf = 1.3, 0.8, 0.48
q = math.pi / 4 * d**2 * rho_e
print("linear charge (kg/m of charged length) =", round(q, 4))
per_m_hole = q * frac
print("charge per m of hole =", round(per_m_hole, 4))
BS = per_m_hole / (sg_rock * pf)   # B*S*H*2.5 t * 0.48 = charge
print("B x S (m2) =", round(BS, 4))
B = math.sqrt(BS / ratio); S = ratio * B
print("burden B =", round(B, 4), " spacing S =", round(S, 4))
for lab, s, b in [("A", 2.0, 2.6), ("B", 2.3, 1.8), ("C", 5.2, 4.0), ("D", 1.3, 1.0)]:
    print(lab, "S/B =", round(s / b, 3), " PF (kg/t) =", round(per_m_hole / (s * b * sg_rock), 3))
