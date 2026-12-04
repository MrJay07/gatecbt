# GATE 2012 MN Q36: Vogel's approximation method, 3 mines x 3 plants
cost = [[8, 10, 12], [12, 13, 12], [14, 10, 11]]
supply = [900, 1000, 1200]
demand = [1200, 1000, 900]
rows, cols = set(range(3)), set(range(3))
alloc = {}
while rows and cols:
    def pen(vals):
        v = sorted(vals)
        return v[1] - v[0] if len(v) > 1 else v[0]
    rp = {i: pen([cost[i][j] for j in cols]) for i in rows}
    cp = {j: pen([cost[i][j] for i in rows]) for j in cols}
    print("row penalties", rp, "col penalties", cp)
    best_r = max(rp.items(), key=lambda t: t[1])
    best_c = max(cp.items(), key=lambda t: t[1])
    if best_r[1] >= best_c[1]:
        i = best_r[0]; j = min(cols, key=lambda j: cost[i][j])
    else:
        j = best_c[0]; i = min(rows, key=lambda i: cost[i][j])
    q = min(supply[i], demand[j])
    alloc[(i, j)] = q
    print(" allocate", q, "to M%d-P%d at cost %d" % (i + 1, j + 1, cost[i][j]))
    supply[i] -= q; demand[j] -= q
    if supply[i] == 0: rows.discard(i)
    if demand[j] == 0: cols.discard(j)
total = sum(q * cost[i][j] for (i, j), q in alloc.items())
print("allocations", alloc)
print("total cost =", total)
# MODI optimality check
u = {0: 0}; v = {}
basic = list(alloc)
for _ in range(6):
    for (i, j) in basic:
        if i in u and j not in v: v[j] = cost[i][j] - u[i]
        if j in v and i not in u: u[i] = cost[i][j] - v[j]
print("u", u, "v", v)
for i in range(3):
    for j in range(3):
        if (i, j) not in alloc:
            print(" reduced cost M%d-P%d =" % (i + 1, j + 1), cost[i][j] - u[i] - v[j])
# north-west corner rule, for comparison with the distractors
s = [900, 1000, 1200]; d = [1200, 1000, 900]; i = j = 0; nw = 0
while i < 3 and j < 3:
    q = min(s[i], d[j]); nw += q * cost[i][j]; s[i] -= q; d[j] -= q
    if s[i] == 0: i += 1
    else: j += 1
print("north-west corner total =", nw)
