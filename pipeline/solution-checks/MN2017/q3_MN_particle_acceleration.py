# Q3 (MN2017): r(t) = t^3 i + t j + t^2 k. Velocity and acceleration by differentiation.
# Polynomial coefficients: component = sum c_n t^n, stored as {n: c_n}.
def deriv(poly):
    return {n - 1: c * n for n, c in poly.items() if n > 0}

r = {"i": {3: 1}, "j": {1: 1}, "k": {2: 1}}
v = {ax: deriv(p) for ax, p in r.items()}
a = {ax: deriv(p) for ax, p in v.items()}
print("velocity     :", v)   # i: 3t^2, j: 1, k: 2t
print("acceleration :", a)   # i: 6t, j: 0, k: 2
# Tangential component (a.v/|v|) at t=1 for comparison: not among the options
t = 1.0
vv = (3 * t**2, 1.0, 2 * t)
aa = (6 * t, 0.0, 2.0)
dot = sum(x * y for x, y in zip(aa, vv))
mag = sum(x * x for x in vv) ** 0.5
print("tangential acceleration at t=1:", round(dot / mag, 4))
