# GATE 2012 MN Q14: rim pull of a dump truck
P = 350e3      # W
eta = 0.85
v = 35 / 3.6   # m/s
RP = P * eta / v
print(f"v = {v:.4f} m/s")
print(f"rim pull = {RP:.1f} N = {RP/1000:.2f} kN")
print(f"without efficiency: {P/v/1000:.2f} kN; dividing by efficiency: {P/eta/v/1000:.2f} kN")
for opt_kN in (21, 41, 51):
    print(f"option {opt_kN} kN implies speed {P*eta/(opt_kN*1e3)*3.6:.1f} km/h")
print(f"shortcut 3.6*eta*P/v = {3.6*0.85*350/35:.2f} kN")
