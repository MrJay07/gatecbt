# GATE 2015 MN Q45: fan laws - power saving when speed is reduced
Q, p = 150.0, 900.0
eta_f, eta_m = 0.75, 0.90
N1, N2 = 300.0, 250.0
air_kW = Q * p / 1000
P1 = air_kW / (eta_f * eta_m)
P2 = P1 * (N2 / N1) ** 3
print("air power, kW =", air_kW)
print("motor input at 300 rpm, kW =", round(P1, 4))
print("motor input at 250 rpm, kW =", round(P2, 4))
print("saving, kW =", round(P1 - P2, 4))
print("mistake - square law:", round(P1 * (1 - (N2 / N1) ** 2), 4))
print("mistake - air power only (no efficiencies):", round(air_kW * (1 - (N2 / N1) ** 3), 4))
print("mistake - fan efficiency only:", round(air_kW / eta_f * (1 - (N2 / N1) ** 3), 4))
