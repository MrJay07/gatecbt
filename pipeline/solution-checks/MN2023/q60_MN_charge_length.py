# Q60: charge length from powder factor
import math
S, B, Ld, d, rho, PF = 4.0, 3.0, 8.8, 0.110, 900.0, 2.5
H = Ld / 1.1                    # subgrade = 10 % of bench height
V = S * B * H
Q = V / PF
q = rho * math.pi * d ** 2 / 4
lc = Q / q
print("H =", round(H, 4), "m; V =", round(V, 3), "m3; Q =", round(Q, 4), "kg; loading density =", round(q, 4), "kg/m")
print("charge length =", round(lc, 4), "m ->", f"{lc:.2f}")
for lab, h in (("subgrade 10% of drill length", Ld * 0.9), ("whole drill length as bench", Ld)):
    print(lab, "H =", round(h, 3), " lc =", round(S * B * h / PF / q, 4))
