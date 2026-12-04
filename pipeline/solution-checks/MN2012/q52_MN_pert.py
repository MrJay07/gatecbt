# GATE 2012 MN Q52-53: PERT expected duration and standard deviation
acts = {"1-2": (1, 1, 7), "1-3": (2, 5, 8), "2-4": (1, 1, 7), "3-4": (2, 5, 14), "4-5": (3, 6, 15)}
te = {k: (a + 4 * m + b) / 6 for k, (a, m, b) in acts.items()}
var = {k: ((b - a) / 6) ** 2 for k, (a, m, b) in acts.items()}
for k in acts: print(k, "te =", te[k], "var =", var[k])
paths = [["1-2", "2-4", "4-5"], ["1-3", "3-4", "4-5"]]
for p in paths: print(p, "length =", sum(te[k] for k in p), "variance =", sum(var[k] for k in p))
crit = max(paths, key=lambda p: sum(te[k] for k in p))
V = sum(var[k] for k in crit)
print("critical path", crit, "Te =", sum(te[k] for k in crit), "variance =", V, "sigma =", V ** 0.5)
print("mistake: most-likely times only:", sum(acts[k][1] for k in crit))
