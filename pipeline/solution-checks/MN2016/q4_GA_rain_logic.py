# GATE 2016 GA Q4: fact R -> W (rain implies wet). Which conditional is impossible?
from itertools import product
worlds = [(r, w) for r, w in product([True, False], repeat=2) if (not r) or w]   # worlds allowed by the fact
print("worlds allowed (rain, wet):", worlds)
stmt = {"i": lambda r, w: r, "ii": lambda r, w: not w, "iii": lambda r, w: w, "iv": lambda r, w: not r}
opts = {"A": ("iii", "iv"), "B": ("i", "iii"), "C": ("i", "ii"), "D": ("ii", "iv")}
for k, (p, q) in opts.items():
    ok = [wd for wd in worlds if stmt[p](*wd)]                 # worlds where the premise holds
    possible = any(stmt[q](*wd) for wd in ok)                  # can the conclusion hold in one of them?
    forced = all(stmt[q](*wd) for wd in ok)                    # does it hold in all of them?
    print(f"{k}: if ({p}) then ({q}) -> possible: {possible}, always true: {forced}")
