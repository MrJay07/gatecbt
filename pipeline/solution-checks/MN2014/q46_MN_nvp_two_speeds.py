# GATE 2014 MN Q46 - NVP from fan readings at two speeds, p_fan + NVP = R Q^2
p1, Q1 = 655.0, 82.2
p2, Q2 = 730.0, 85.5
R = (p2 - p1) / (Q2**2 - Q1**2)
N = R * Q1**2 - p1
print("Q1^2 =", round(Q1**2, 4), " Q2^2 =", round(Q2**2, 4))
print("R (Ns2/m8) =", round(R, 6))
print("NVP (Pa) =", round(N, 3), " check:", round(R * Q2**2 - p2, 3))
Rl = (p2 - p1) / (Q2 - Q1)
print("mistake, linear p = R Q: NVP =", round(Rl * Q1 - p1, 2))
