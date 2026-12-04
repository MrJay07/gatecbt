# GATE 2010 MN Q28: balanced winder, 3000 t/day from 500 m, 70 % efficiency
m, g, H, eta = 3000e3, 9.81, 500.0, 0.70
E_useful = m * g * H / 3.6e6
print(f"useful work = {E_useful:.1f} kWh/day")
print(f"energy input = {E_useful/eta:.1f} kWh/day")
print(f"trips/day = 3000/7 = {3000/7:.2f}")
print(f"with g = 9.8: {m*9.8*H/3.6e6/eta:.1f} kWh; times efficiency instead: {E_useful*eta:.1f} kWh")
