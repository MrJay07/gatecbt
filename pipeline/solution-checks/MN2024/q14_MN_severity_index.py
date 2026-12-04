# GATE 2024 MN Q14: severity index, weighted injuries per lakh (1e5) man-shifts
# weight: 1 fatality = 50, 1 serious bodily injury = 1
F, S = 2, 3
E, days = 1100, 300
manshifts = E * days
weighted = 50 * F + 1 * S
SI = weighted * 1e5 / manshifts
print("man-shifts =", manshifts)
print("weighted injuries =", weighted)
print(f"SI = {SI:.4f} -> {SI:.2f}")
# other rates for reference
print(f"fatality rate per 1000 persons = {F*1000/E:.3f}; serious injury rate per 1000 persons = {S*1000/E:.3f}")
print(f"man-days lost per 1000 man-days (6000 per fatality, fatalities only) = {F*6000*1000/manshifts:.2f}")
print(f"unweighted injuries per lakh man-shifts = {(F+S)*1e5/manshifts:.3f}")
