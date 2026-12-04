# GATE 2013 MN Q34: homogeneous system has non-trivial solutions iff det = 0
from fractions import Fraction as F

def det3(m):
    return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
            - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))

for p in [1, 0, -1, -7]:
    m = [[F(p), 1, 1], [2, 1, -2], [1, 2, -3]]
    print(f"p={p:>3}: det = {det3(m)}")
# det is linear in p: det = p + 7
d0 = det3([[0, 1, 1], [2, 1, -2], [1, 2, -3]])
d1 = det3([[1, 1, 1], [2, 1, -2], [1, 2, -3]])
print("det(p) =", d1 - d0, "* p +", d0, "-> p =", -d0 / (d1 - d0))
# a non-trivial solution for p = -7: cross product of rows 2 and 3
r2, r3 = (2, 1, -2), (1, 2, -3)
v = (r2[1]*r3[2] - r2[2]*r3[1], r2[2]*r3[0] - r2[0]*r3[2], r2[0]*r3[1] - r2[1]*r3[0])
print("solution direction (x, y, z) =", v)
for row in [(-7, 1, 1), r2, r3]:
    print(row, "->", sum(a*b for a, b in zip(row, v)))
