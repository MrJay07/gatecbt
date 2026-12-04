# GATE 2008 MN Q78: dissolved oxygen of mine water + river water mixture
Q1, C1, Q2, C2 = 1.5, 2.0, 7.0, 6.0
C = (Q1 * C1 + Q2 * C2) / (Q1 + Q2)
print(f"DO mix = ({Q1}*{C1} + {Q2}*{C2})/({Q1}+{Q2}) = {C:.3f} mg/l")
print(f"(simple average: {(C1+C2)/2:.1f} mg/l)")
