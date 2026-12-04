# GATE 2008 MN Q80: North-West corner initial solution of the transportation problem
cost = [[2, 2, 8], [1, 5, 7], [6, 4, 3]]
supply = [15, 40, 20]; demand = [10, 25, 40]
s, d = supply[:], demand[:]
i = j = 0; total = 0; alloc = []
while i < 3 and j < 3:
    q = min(s[i], d[j]); alloc.append((i + 1, j + 1, q, cost[i][j])); total += q * cost[i][j]
    s[i] -= q; d[j] -= q
    if s[i] == 0: i += 1
    else: j += 1
for a in alloc: print(f"cell {a[:2]}: {a[2]} x {a[3]} = {a[2]*a[3]}")
print("NWC total cost =", total)
