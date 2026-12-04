# Q32 (MN2017): floating cone on a 2 x 3 block model, 45 deg slope (1-3 pattern), 1000 t blocks
grades = [[54, 52, 53],   # top bench
          [56, 60, 54]]   # bottom bench
T = 1000.0
def bv(x):
    return -38500 + 700 * x if x >= 55 else -300
val = [[bv(x) * T / 1e5 for x in row] for row in grades]   # lakh Rs
for r, row in enumerate(val):
    print(f"bench {r+1}: per-tonne {[bv(x) for x in grades[r]]}  block value (lakh) {row}")
mined = set()
def cone(r, c):
    blocks = set()
    for k in range(r + 1):        # bench r-k needs columns c-k .. c+k
        rr = r - k
        for cc in range(c - k, c + k + 1):
            if 0 <= cc < 3:
                blocks.add((rr, cc))
    return blocks
total = 0.0
# floating cone: scan positive blocks top-down, left to right; repeat until no change
changed = True
while changed:
    changed = False
    for r in range(2):
        for c in range(3):
            if (r, c) in mined or val[r][c] <= 0:
                continue
            cb = cone(r, c) - mined
            v = sum(val[rr][cc] for rr, cc in cb)
            print(f"cone under block ({r+1},{c+1}): blocks {sorted(cb)} value = {v:.2f} lakh")
            if v > 0:
                mined |= cb
                total += v
                changed = True
print(f"blocks in pit: {sorted(mined)}")
print(f"total pit value = {total:.2f} lakh Rs")
# brute-force check over all feasible pits
best = None
import itertools
for top in itertools.product([0, 1], repeat=3):
    for bot in itertools.product([0, 1], repeat=3):
        ok = all(not bot[c] or all(top[cc] for cc in range(c-1, c+2) if 0 <= cc < 3) for c in range(3))
        if not ok:
            continue
        v = sum(val[0][c] for c in range(3) if top[c]) + sum(val[1][c] for c in range(3) if bot[c])
        if best is None or v > best[0]:
            best = (v, top, bot)
print(f"optimal pit (exhaustive) = {best[0]:.2f} lakh, top {best[1]}, bottom {best[2]}")
