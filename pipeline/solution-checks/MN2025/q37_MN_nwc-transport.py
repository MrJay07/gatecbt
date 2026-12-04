# GATE 2025 MN Q37 - North-West corner initial solution of a transportation problem
cost = {"S": [10, 15, 50], "O": [5, 2, 100], "I": [30, 40, 20]}
supply = {"S": 2500, "O": 2500, "I": 3000}
demand = [1000, 2000, 5000]
print("total supply", sum(supply.values()), "total demand", sum(demand))
sup = dict(supply); dem = list(demand)
rows = ["S", "O", "I"]; i = 0; j = 0; total = 0; alloc = []
while i < len(rows) and j < len(dem):
    r = rows[i]
    q = min(sup[r], dem[j])
    alloc.append((r, j + 1, q, cost[r][j], q * cost[r][j]))
    total += q * cost[r][j]
    sup[r] -= q; dem[j] -= q
    if sup[r] == 0: i += 1
    if dem[j] == 0: j += 1
for a in alloc:
    print("cell %s-Mine%d: %d t x Rs %d = Rs %d" % a)
print("NWC total cost (Rs) =", total)
# lower bound: optimal cost by enumeration on a 100 t grid (to judge options A and B)
best = None
step = 100
for sm1 in range(0, 1001, step):
    for sm2 in range(0, 2001, step):
        sm3 = 2500 - sm1 - sm2
        if sm3 < 0 or sm3 > 5000: continue
        for om1 in range(0, 1001 - sm1, step):
            for om2 in range(0, 2001 - sm2, step):
                om3 = 2500 - om1 - om2
                if om3 < 0: continue
                im1 = 1000 - sm1 - om1; im2 = 2000 - sm2 - om2; im3 = 5000 - sm3 - om3
                if min(im1, im2, im3) < 0 or im1 + im2 + im3 != 3000: continue
                c = (10*sm1 + 15*sm2 + 50*sm3 + 5*om1 + 2*om2 + 100*om3 + 30*im1 + 40*im2 + 20*im3)
                if best is None or c < best[0]: best = (c, sm1, sm2, sm3, om1, om2, om3, im1, im2, im3)
print("optimal (minimum) cost (Rs) =", best[0], "allocation", best[1:])
