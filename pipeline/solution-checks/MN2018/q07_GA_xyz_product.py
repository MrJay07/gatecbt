# GATE 2018 GA Q7: p^-x = 1/q, q^-y = 1/r, r^-z = 1/p  ->  xyz
import math
for p, q, r in ((2.0, 5.0, 7.0), (3.0, 0.4, 11.0)):
    x = math.log(q) / math.log(p)
    y = math.log(r) / math.log(q)
    z = math.log(p) / math.log(r)
    print(f"p={p}, q={q}, r={r}: x={x:.5f}, y={y:.5f}, z={z:.5f}, xyz={x*y*z:.6f}")
    print("   checks:", p**-x, 1/q, q**-y, 1/r, r**-z, 1/p)
