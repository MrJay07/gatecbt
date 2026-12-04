# Q56: daily electrical energy from 7000 t of 4000 kcal/kg coal
heat = 7000e3 * 4000          # kcal/day
kWh_th = heat / 860
E = kWh_th * 0.40 * 0.85 / 1000   # MWh
print("heat =", heat, "kcal/day =", round(kWh_th / 1000, 3), "MWh thermal")
print("electrical energy =", round(E, 4), "MWh/day ->", f"{E:.1f}")
print("thermal efficiency only:", round(kWh_th * 0.40 / 1000, 1))
