# GATE 2014 MN Q40 - input power of a pump
rho, g = 1000.0, 9.81
Q = 2000 / 1000 / 60  # m3/s
H, eta = 200.0, 0.75
Pw = rho * g * Q * H / 1000
print("Q (m3/s) =", round(Q, 6), " water power (kW) =", round(Pw, 3))
print("input power (kW) =", round(Pw / eta, 3))
print("mistake, multiplying by efficiency:", round(Pw * eta, 3))
