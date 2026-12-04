# GATE 2025 MN Q34: swell factor from in-situ and broken densities
bank, loose = 1320.0, 952.0
sf = bank / loose            # = V_loose / V_bank
lf = loose / bank            # load factor (some texts call this the swell factor)
print(f"swell factor = {bank}/{loose} = {sf:.6f} -> {sf:.3f}")
print(f"percent swell = {100 * (sf - 1):.2f}%")
print(f"load factor (loose/bank) = {lf:.6f} -> {lf:.3f}")
