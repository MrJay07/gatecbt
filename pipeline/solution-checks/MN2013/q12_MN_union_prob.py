# GATE 2013 MN Q12: P(A u B) for independent events
pA, pB = 0.5, 0.4
pAB = pA * pB
print(f"P(A and B) = {pAB:.2f}")
print(f"P(A or B) = {pA + pB - pAB:.2f}")
print(f"mutually exclusive (wrong) = {pA + pB:.2f}")
