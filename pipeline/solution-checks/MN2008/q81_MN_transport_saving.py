# GATE 2008 MN Q81: optimal cost of the given allocation, optimality check, saving over NWC (Q80)
cost = [[2, 2, 8], [1, 5, 7], [6, 4, 3]]
opt = {(0, 1): 15, (1, 0): 10, (1, 1): 10, (1, 2): 20, (2, 2): 20}
z_opt = sum(q * cost[i][j] for (i, j), q in opt.items())
nwc = 10*2 + 5*2 + 20*5 + 20*7 + 20*3
print("optimal cost =", z_opt, "; NWC cost (Q80) =", nwc, "; saving =", nwc - z_opt)
# MODI check
u = {1: 0}; v = {}
for _ in range(5):
    for (i, j) in opt:
        if i in u and j not in v: v[j] = cost[i][j] - u[i]
        if j in v and i not in u: u[i] = cost[i][j] - v[j]
print("u =", u, " v =", v)
for i in range(3):
    for j in range(3):
        if (i, j) not in opt:
            print(f"reduced cost ({i+1},{j+1}) = {cost[i][j] - u[i] - v[j]}")
