# GATE 2024 MN Q49: percentage of blackdamp in a mine-air sample
O2, CO2, CH4, N2 = 17.15, 3.40, 2.20, 77.25
aO2, aCO2, aN2 = 20.95, 0.03, 79.02
air = O2 / aO2 * 100
exN2 = N2 - air * aN2 / 100
exCO2 = CO2 - air * aCO2 / 100
bd = exN2 + exCO2
print(f"pure air in sample = {air:.4f} %")
print(f"excess N2 = {exN2:.4f} %, excess CO2 = {exCO2:.4f} %")
print(f"blackdamp = {bd:.4f} % -> {bd:.2f}")
print(f"check: 100 - air - CH4 = {100-air-CH4:.4f}")
print(f"variant ignoring CO2 already in air: {exN2+CO2:.4f}")
print(f"mistake: only excess N2 = {exN2:.2f}")
