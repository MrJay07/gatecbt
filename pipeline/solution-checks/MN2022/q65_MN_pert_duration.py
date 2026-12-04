# GATE 2022 MN Q65 - PERT expected project duration
acts = {  # name: (from, to, pessimistic, most likely, optimistic)
    "A": (1, 2, 20, 15, 4), "B": (1, 3, 12, 8, 4), "C": (2, 3, 16, 11, 6),
    "D": (3, 4, 20, 13, 12), "E": (2, 4, 13, 8, 3), "F": (1, 4, 45, 35, 25)}
te = {k: (o + 4 * m + p) / 6 for k, (i, j, p, m, o) in acts.items()}
for k in sorted(te): print(k, "te = %.3f" % te[k])
ET = {1: 0.0}
for node in (2, 3, 4):
    ET[node] = max(ET[i] + te[k] for k, (i, j, *_ ) in acts.items() if j == node)
print("event times:", ET)
paths = {"A-C-D": te["A"] + te["C"] + te["D"], "A-E": te["A"] + te["E"], "B-D": te["B"] + te["D"], "F": te["F"]}
print(paths)
print("expected duration = %.0f weeks" % ET[4])
print("mistake: pessimistic times -> %d; optimistic times -> %d; longest single activity F -> %d"
      % (max(20 + 16 + 20, 20 + 13, 12 + 20, 45), max(4 + 6 + 12, 4 + 3, 4 + 12, 25), 35))
