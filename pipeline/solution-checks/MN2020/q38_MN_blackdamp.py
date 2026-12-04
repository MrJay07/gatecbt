# GATE 2020 MN Q38: blackdamp in a sealed-off sample (16% O2, 3% CO2, 81% N2)
O2, CO2 = 16.0, 3.0
N2 = 100 - O2 - CO2
N2_with_air = O2*79.0/21.0
air = O2 + N2_with_air
bd = 100 - air
print("N2 =", N2, "; N2 belonging to normal air =", round(N2_with_air, 4))
print("normal air =", round(air, 4), "%; blackdamp =", round(bd, 4), "% ->", f"{bd:.2f}")
print("blackdamp = CO2", CO2, "+ excess N2", round(N2 - N2_with_air, 4))
print("mistake, excess N2 only:", f"{N2 - N2_with_air:.2f}", "; O2 deficit:", 21 - O2)
