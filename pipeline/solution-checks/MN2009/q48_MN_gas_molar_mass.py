# GATE 2009 MN Q48: order gases by molar mass (heaviest at bottom)
M = {"S": 32.06, "O": 16.00, "N": 14.01, "C": 12.01}
gases = {"SO2": M["S"] + 2 * M["O"], "O3": 3 * M["O"], "NO2": M["N"] + 2 * M["O"], "CO2": M["C"] + 2 * M["O"]}
for g, m in sorted(gases.items(), key=lambda kv: -kv[1]):
    print("%-4s %.2f g/mol  relative to air (28.96): %.3f" % (g, m, m / 28.96))
