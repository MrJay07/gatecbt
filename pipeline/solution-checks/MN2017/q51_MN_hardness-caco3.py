# GATE 2017 MN Q51: total hardness as CaCO3 (eq. wt. of CaCO3 = 50 mg/meq)
Ca, Mg = 100.0, 10.0
ewCa, ewMg, ewCaCO3 = 20.0, 12.2, 50.0
meq = Ca/ewCa + Mg/ewMg
H = meq * ewCaCO3
print(f"Ca = {Ca/ewCa:.4f} meq/L, Mg = {Mg/ewMg:.4f} meq/L, total = {meq:.4f} meq/L")
print(f"hardness = {H:.4f} mg/L as CaCO3 -> {H:.2f}")
print(f"mistake: CaCO3 eq. wt. 100 -> {meq*100:.2f}; mistake: Ca only -> {Ca/ewCa*50:.2f}; mistake: plain sum -> {Ca+Mg:.2f}")
