# GATE 2025 GA Q3: cost of a 40 W lamp, 10 h/night, 180 nights, Rs 7/kWh; then 12 h/night
P_kW = 40 / 1000
rate = 7.0
days = 180
E1 = P_kW * 10 * days
E2 = P_kW * 12 * days
C1, C2 = E1 * rate, E2 * rate
print(f"E1 = {E1:.1f} kWh, cost1 = Rs {C1:.1f}")
print(f"E2 = {E2:.1f} kWh, cost2 = Rs {C2:.1f}")
print(f"increase = Rs {C2 - C1:.1f} = {100 * (C2 - C1) / C1:.1f}%")
