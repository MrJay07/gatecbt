# GATE 2024 GA Q10: smallest rotation about a body diagonal that maps the cube onto itself
import math, itertools
verts = [v for v in itertools.product((-1, 1), repeat=3)]
axis = [1 / math.sqrt(3)] * 3

def rot(v, ang):
    k = axis
    c, s = math.cos(ang), math.sin(ang)
    kxv = (k[1]*v[2]-k[2]*v[1], k[2]*v[0]-k[0]*v[2], k[0]*v[1]-k[1]*v[0])
    kdv = sum(a*b for a, b in zip(k, v))
    return tuple(v[i]*c + kxv[i]*s + k[i]*kdv*(1-c) for i in range(3))

S = set(verts)
for deg in range(1, 361):
    img = {tuple(round(x, 9) for x in rot(v, math.radians(deg))) for v in verts}
    if img == {tuple(float(x) for x in v) for v in S}:
        print("smallest symmetric rotation =", deg, "deg")
        break
for deg in (60, 90, 120, 180):
    img = {tuple(round(x, 9) for x in rot(v, math.radians(deg))) for v in verts}
    print(deg, "maps cube onto itself:", img == {tuple(float(x) for x in v) for v in S})
