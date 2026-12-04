# Q57: Vogel's approximation method (initial basic feasible solution)
cost = [[19, 30, 50, 10], [70, 30, 40, 60], [40, 8, 70, 20]]
supply = [700, 900, 1800]
demand = [500, 800, 700, 1400]
print("total supply =", sum(supply), " total demand =", sum(demand))
rows, cols = set(range(3)), set(range(4))
alloc = {}
def pen(vals):
    v = sorted(vals)
    return v[1] - v[0]
step = 0
while rows and cols:
    step += 1
    if len(rows) == 1 or len(cols) == 1:
        # only one line left: allocate the rest directly
        for i in sorted(rows):
            for j in sorted(cols):
                q = min(supply[i], demand[j])
                if q > 0:
                    alloc[(i, j)] = q; supply[i] -= q; demand[j] -= q
                    print(f"step {step}: remaining -> M{i+1}-W{j+1} = {q} @ {cost[i][j]}")
        break
    rp = {i: pen([cost[i][j] for j in cols]) for i in rows}
    cp = {j: pen([cost[i][j] for i in rows]) for j in cols}
    bi = max(rp, key=lambda i: rp[i]); bj = max(cp, key=lambda j: cp[j])
    if rp[bi] > cp[bj]:
        i = bi; j = min(cols, key=lambda j: cost[i][j]); src = f"row M{i+1} (penalty {rp[bi]})"
    else:
        j = bj; i = min(rows, key=lambda i: cost[i][j]); src = f"column W{j+1} (penalty {cp[bj]})"
    q = min(supply[i], demand[j])
    alloc[(i, j)] = q
    supply[i] -= q; demand[j] -= q
    print(f"step {step}: row pens {rp} col pens {cp} -> {src}; M{i+1}-W{j+1} = {q} @ {cost[i][j]}")
    if supply[i] == 0: rows.discard(i)
    elif demand[j] == 0: cols.discard(j)
    if demand[j] == 0: cols.discard(j)
total = sum(q * cost[i][j] for (i, j), q in alloc.items())
print("allocations:", {f"M{i+1}W{j+1}": q for (i, j), q in alloc.items()}, " basic cells =", len(alloc))
print("VAM cost =", total, "->", f"{total:.1f}")
# north-west corner for comparison
s, d = [700, 900, 1800], [500, 800, 700, 1400]; i = j = 0; nw = 0
while i < 3 and j < 4:
    q = min(s[i], d[j]); nw += q * cost[i][j]; s[i] -= q; d[j] -= q
    if s[i] == 0: i += 1
    else: j += 1
print("north-west corner cost =", nw)
# least cost method
s, d = [700, 900, 1800], [500, 800, 700, 1400]; lc = 0
for c, i, j in sorted((cost[i][j], i, j) for i in range(3) for j in range(4)):
    q = min(s[i], d[j]); lc += q * c; s[i] -= q; d[j] -= q
print("least-cost method cost =", lc)
# MODI check of optimality of the VAM solution
basic = list(alloc.keys())
u = {0: 0}; v = {}
for _ in range(10):
    for (i, j) in basic:
        if i in u and j not in v: v[j] = cost[i][j] - u[i]
        if j in v and i not in u: u[i] = cost[i][j] - v[j]
red = {(i, j): cost[i][j] - u[i] - v[j] for i in range(3) for j in range(4) if (i, j) not in alloc}
print("MODI reduced costs:", red, " min =", min(red.values()))
