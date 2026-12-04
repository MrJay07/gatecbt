# GATE 2025 MN Q63 - reciprocal levelling
aP, aQ = 1.512, 2.100   # instrument at A (near P)
bP, bQ = 0.680, 1.302   # instrument at B (near Q)
d1 = aQ - aP            # apparent fall P->Q from A
d2 = bQ - bP            # apparent fall P->Q from B
d = (d1 + d2) / 2
e = (d1 - d2) / 2
RLP = 115.246
print("apparent fall from A =", round(d1, 4), " from B =", round(d2, 4))
print("true fall P->Q =", round(d, 4), " combined error e =", round(e, 4))
print("RL of Q =", round(RLP - d, 4))
print("mistake: from A only:", round(RLP - d1, 4), "; from B only:", round(RLP - d2, 4), "; sign error:", round(RLP + d, 4))
