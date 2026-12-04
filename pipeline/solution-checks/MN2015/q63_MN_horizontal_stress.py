# GATE 2015 MN Q63: horizontal in-situ stress at 400 m
gamma, D = 25.0, 400.0          # kN/m3, m
K = 267 / D + 1.25
sv = gamma * D / 1000           # MPa
sh = K * sv
print("K =", K, " sigma_v, MPa =", sv, " sigma_h, MPa =", round(sh, 4))
print("mistake - K = 267/D only:", round(267 / D * sv, 4), "; mistake - reporting sigma_v:", sv)
