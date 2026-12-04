# Review of GATE 2017 MN Q32 (floating cone, 2 x 3 block model, 45 deg slope, 1000 t blocks).
# Key 25 to 27; solver 33. Re-derive and test every cone reading that could give about 26.
import itertools

grades = [[54, 52, 53],   # top bench, read from the snapshot (zoomed)
          [56, 60, 54]]   # bottom bench
T = 1000.0


def bv(x):
    return -38500 + 700 * x if x >= 55 else -300


val = {(r, c): bv(grades[r][c]) * T / 1e5 for r in range(2) for c in range(3)}  # lakh Rs
for r in range(2):
    print(f"bench {r + 1}: Rs/t {[bv(x) for x in grades[r]]} -> lakh {[val[(r, c)] for c in range(3)]}")

WASTE = -3.0  # value of a waste block (lakh), used for blocks padded outside the model


def cone(r, c, spread, pad):
    """Blocks above (r, c) inside the cone; spread = extra columns per bench (1 -> 1-3 pattern, 2 -> 1-5).
    pad = True treats ground beyond the model edges as waste blocks that must also be stripped."""
    out = {(r, c)}
    for k in range(1, r + 1):
        for cc in range(c - spread * k, c + spread * k + 1):
            if 0 <= cc < 3 or pad:
                out.add((r - k, cc))
    return out


def value(blocks):
    return sum(val.get(b, WASTE) for b in blocks)


def floating_cone(order, spread=1, pad=False, repeat=True):
    mined, total, log = set(), 0.0, []
    changed = True
    while changed:
        changed = False
        for b in order:
            if b in mined or val[b] <= 0:
                continue
            cb = cone(*b, spread, pad) - mined
            v = value(cb)
            log.append(f"{grades[b[0]][b[1]]}% cone {sorted(cb)} = {v:+.1f}")
            if v > 0:
                mined |= cb
                total += v
                changed = True
        if not repeat:
            break
    return total, log


scan = [(r, c) for r in range(2) for c in range(3)]               # top-down, left to right
by_value = sorted(scan, key=lambda b: -val[b])                     # richest block first
for name, kw in [("1-3 cone, truncated at model edge", dict(spread=1, pad=False)),
                 ("1-3 cone, waste assumed beyond the model", dict(spread=1, pad=True)),
                 ("1-5 cone (not a 45 deg cone), truncated", dict(spread=2, pad=False))]:
    for oname, order in [("scan L-R", scan), ("richest first", by_value)]:
        for rep in (True, False):
            t, log = floating_cone(order, repeat=rep, **kw)
            print(f"{name:42s} | {oname:13s} | {'repeat' if rep else 'one pass':8s} -> {t:5.1f} lakh   {log}")

# exhaustive optimum over all slope-feasible pits (1-3 precedence, truncated at the model edge)
best = None
for bits in itertools.product([0, 1], repeat=6):
    pit = {b for b, on in zip(scan, bits) if on}
    if all(cone(*b, 1, False) <= pit for b in pit):
        v = value(pit)
        if best is None or v > best[0]:
            best = (v, sorted(pit))
print(f"exhaustive optimum (Lerchs-Grossmann equivalent) = {best[0]:.1f} lakh, blocks {best[1]}")

print(f"60% cone alone = 35 - 3 x 3 = {val[(1, 1)] + val[(0, 0)] + val[(0, 1)] + val[(0, 2)]:.1f} lakh (the key's value)")
print(f"56% block's own cone = 7 - 3 - 3 = {val[(1, 0)] + val[(0, 0)] + val[(0, 1)]:+.1f} lakh (positive, so it is mined in any order)")
print(f"cones summed independently (shared waste counted twice) = 1 + 26 = {1 + 26:.0f} lakh")
