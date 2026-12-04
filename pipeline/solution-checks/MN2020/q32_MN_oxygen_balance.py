# GATE 2020 MN Q32: oxygen balance of 80 g AN + 14 g C10H20
M_AN = 2*14.0 + 4*1.0 + 3*16.0       # 80
M_FO = 10*12.0 + 20*1.0              # 140
n_AN = 80 / M_AN; n_FO = 14 / M_FO
# NH4NO3 -> N2 + 2 H2O + 1/2 O2 : 3 O atoms available, 2 used for H2O -> 1 O atom spare
O_AN = n_AN * (3 - 2) * 16.0
# C10H20 + 15 O2 -> 10 CO2 + 10 H2O : needs 30 O atoms
O_FO = -n_FO * (2*10 + 10) * 16.0
print("mol AN =", n_AN, "; mol FO =", n_FO)
print("O surplus from AN =", O_AN, "g; O demand of FO =", O_FO, "g")
print("net oxygen balance =", O_AN + O_FO, "g")
print("as % of mixture:", round(100*(O_AN + O_FO)/94, 3))
