# GATE 2014 GA Q6: data sufficiency on ages; enumerate all orders consistent with the facts
from itertools import permutations
kids = ["Som", "Riaz", "Shiv", "Ansu"]

def ok(order, extra):
    # order: eldest -> youngest; rank 0 = eldest
    r = {k: i for i, k in enumerate(order)}
    base = r["Som"] > r["Riaz"] and r["Shiv"] < r["Ansu"] and r["Ansu"] == 3
    return base and all(f(r) for f in extra)

s1 = lambda r: r["Shiv"] > r["Riaz"]   # Shiv younger than Riaz
s2 = lambda r: r["Shiv"] < r["Som"]    # Shiv elder than Som
for name, extra in [("facts only", []), ("+ stmt 1", [s1]), ("+ stmt 2", [s2]), ("+ both", [s1, s2])]:
    eldest = sorted({o[0] for o in permutations(kids) if ok(o, extra)})
    print(name, "-> possible eldest:", eldest)
