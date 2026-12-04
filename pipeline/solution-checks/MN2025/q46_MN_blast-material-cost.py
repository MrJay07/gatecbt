# GATE 2025 MN Q46 - blasting material cost per m3 of blasted rock
B, S, H, J, T = 3.5, 4.5, 10.0, 1.0, 4.0
lc = 16.0          # kg/m
c_det, c_exp = 800.0, 30.0
L = H + J
Lc = L - T
Q = Lc * lc
V = B * S * H
cost = Q * c_exp + c_det
print("hole length =", L, " charge length =", Lc, " charge/hole (kg) =", Q)
print("explosive cost/hole =", Q * c_exp, " + detonator", c_det, "= Rs", cost)
print("rock volume per hole (m3) =", V)
print("cost per m3 (Rs) =", round(cost / V, 4))
print("mistake: volume with hole length", round(cost / (B * S * L), 4))
print("mistake: explosive only", round(Q * c_exp / V, 4))
print("mistake: charge over full hole length", round((L * lc * c_exp + c_det) / V, 4))
