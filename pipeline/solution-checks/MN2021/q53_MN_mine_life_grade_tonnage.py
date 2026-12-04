# GATE 2021 MN Q53 - mine life from grade-tonnage, mine/mill capacities
total = 23.0                 # Mt, cumulative below "0.9 and above" = whole pit
below_cutoff = 17.0          # Mt below 0.5 % Cu
ore = total - below_cutoff
waste = below_cutoff
mine_cap, mill_cap = 4.5, 1.0
sr = waste / ore
mining_needed = mill_cap * (1 + sr)
print("ore = %.1f Mt, waste = %.1f Mt, stripping ratio = %.4f" % (ore, waste, sr))
print("mining rate needed with mill full = %.4f Mt/yr (limit %.1f)" % (mining_needed, mine_cap))
print("mill-limited life = %.1f yr ; mine-limited life = %.4f yr" % (ore / mill_cap, total / mine_cap))
print("ore rate if mine ran full = %.4f Mt/yr (> mill %.1f)" % (mine_cap * ore / total, mill_cap))
