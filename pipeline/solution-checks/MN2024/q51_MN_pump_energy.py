# GATE 2024 MN Q51: annual energy of a mine pump
gamma = 10.20       # kN/m3
Q = 320 / 3600      # m3/s
H = 180.0
eta = 0.70
Ph = gamma * Q * H
Pin = Ph / eta
hours = 270 * 14 + 95 * 20
E = Pin * hours / 1e6   # GWh
print(f"hydraulic power = {Ph:.4f} kW, input power = {Pin:.4f} kW")
print(f"hours = {hours}")
print(f"energy = {Pin*hours:,.1f} kWh = {E:.5f} GWh -> {E:.2f}")
print(f"mistake (no efficiency): {Ph*hours/1e6:.2f} GWh; (x efficiency): {Ph*eta*hours/1e6:.2f} GWh")
