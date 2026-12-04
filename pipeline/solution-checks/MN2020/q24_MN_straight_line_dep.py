# GATE 2020 MN Q24: straight-line depreciation
P, S, n = 50000, 8000, 7
D = (P - S) / n
print("annual depreciation =", round(D, 4), "->", f"{D:.1f}")
print("mistake, ignore salvage:", f"{P/n:.1f}")
print("mistake, add salvage:", f"{(P+S)/n:.1f}")
