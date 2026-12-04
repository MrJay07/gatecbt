# GATE 2019 MN Q47: Vogel's approximation method (VAM) for a 3 x 4 transportation problem
import itertools
cost = [[30, 0, 40, 20],
        [24, 16, 22, 40],
        [0, 32, 28, 36]]
supply = [500, 700, 800]
demand = [300, 400, 600, 700]
rows, cols = ["M1", "M2", "M3"], ["A", "B", "C", "D"]
s, d = supply[:], demand[:]
alive_r, alive_c = set(range(3)), set(range(4))
alloc = {}
def pen(vals):
    v = sorted(vals)
    return v[1] - v[0] if len(v) > 1 else v[0]
step = 0
while alive_r and alive_c:
    step += 1
    rp = {i: pen([cost[i][j] for j in alive_c]) for i in alive_r}
    cp = {j: pen([cost[i][j] for i in alive_r]) for j in alive_c}
    best = max(list(rp.values()) + list(cp.values()))
    cands = [("r", i) for i in rp if rp[i] == best] + [("c", j) for j in cp if cp[j] == best]
    kind, k = cands[0]
    if kind == "r":
        i = k; j = min(alive_c, key=lambda jj: cost[i][jj])
    else:
        j = k; i = min(alive_r, key=lambda ii: cost[ii][j])
    q = min(s[i], d[j])
    alloc[(i, j)] = alloc.get((i, j), 0) + q
    print(f"step {step}: row pen {{{', '.join(f'{rows[a]}:{rp[a]}' for a in sorted(rp))}}}, "
          f"col pen {{{', '.join(f'{cols[b]}:{cp[b]}' for b in sorted(cp))}}}, max {best} "
          f"(ties: {len(cands)}) -> {rows[i]}-{cols[j]} = {q} @ {cost[i][j]}")
    s[i] -= q; d[j] -= q
    if s[i] == 0 and d[j] == 0:
        # remove only one (degenerate case) unless it is the last
        if len(alive_r) > 1: alive_r.discard(i)
        else: alive_c.discard(j)
    elif s[i] == 0: alive_r.discard(i)
    else: alive_c.discard(j)
    if len(alive_c) == 0 or len(alive_r) == 0: break
total = sum(q * cost[i][j] for (i, j), q in alloc.items())
for (i, j), q in sorted(alloc.items()):
    print(f"  {rows[i]}-{cols[j]}: {q} x {cost[i][j]} = {q*cost[i][j]}")
print("VAM total cost =", total)
# MODI optimality test
u = [None]*3; v = [None]*4; u[0] = 0
basic = list(alloc.keys())
for _ in range(10):
    for (i, j) in basic:
        if u[i] is not None and v[j] is None: v[j] = cost[i][j] - u[i]
        if v[j] is not None and u[i] is None: u[i] = cost[i][j] - v[j]
print("u =", u, "v =", v, "basic cells =", len(basic))
red = {(i, j): cost[i][j] - u[i] - v[j] for i in range(3) for j in range(4) if (i, j) not in alloc}
print("reduced costs of non-basic cells:", {f"{rows[i]}-{cols[j]}": r for (i, j), r in red.items()})
print("VAM solution optimal:", all(r >= 0 for r in red.values()))
# north-west corner for comparison
s, d = supply[:], demand[:]; i = j = 0; nw = 0
while i < 3 and j < 4:
    q = min(s[i], d[j]); nw += q*cost[i][j]; s[i] -= q; d[j] -= q
    if s[i] == 0: i += 1
    else: j += 1
print("mistake: north-west corner rule cost =", nw)
# true optimum by enumeration in units of 100 t (all supplies/demands are multiples of 100)
def comps(n, caps):
    if len(caps) == 1:
        if n <= caps[0]: yield (n,)
        return
    for k in range(min(n, caps[0]) + 1):
        for rest in comps(n - k, caps[1:]):
            yield (k,) + rest
D = [x // 100 for x in demand]; best = None
for r1 in comps(5, D):
    rem = [D[j] - r1[j] for j in range(4)]
    for r2 in comps(7, rem):
        r3 = tuple(rem[j] - r2[j] for j in range(4))
        if sum(r3) != 8 or min(r3) < 0: continue
        c = 100 * sum(cost[0][j]*r1[j] + cost[1][j]*r2[j] + cost[2][j]*r3[j] for j in range(4))
        if best is None or c < best[0]: best = (c, r1, r2, r3)
print("true optimum (not asked) =", best[0], "allocation (x100):", best[1:])
