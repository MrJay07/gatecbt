# GATE 2007 MN Q1: slopes of the two diagonals of a rectangle
import math

def diag_slopes(a, b, phi_deg):
    """Rectangle with sides a (along direction phi) and b, one corner at the origin."""
    p = math.radians(phi_deg)
    u = (a * math.cos(p), a * math.sin(p))
    v = (-b * math.sin(p), b * math.cos(p))
    d1 = (u[0] + v[0], u[1] + v[1])  # O -> opposite corner
    d2 = (v[0] - u[0], v[1] - u[1])  # corner u -> corner v
    return d1[1] / d1[0], d2[1] / d2[0]

# axis-parallel rectangle 4 x 2
m1, m2 = diag_slopes(4, 2, 0)
print(f"axis-parallel 4x2: m1={m1:.4f}, m2={m2:.4f}, -m1={-m1:.4f}, -1/m1={-1/m1:.4f}")
# rotated rectangle 4 x 2 at 20 deg
m1, m2 = diag_slopes(4, 2, 20)
print(f"rotated 4x2 @20deg: m1={m1:.4f}, m2={m2:.4f}, -1/m1={-1/m1:.4f}, product={m1*m2:.4f}")
# same m1, different rectangle -> different m2 (other diagonal not fixed by m alone)
m1, m2 = diag_slopes(3, 3, 20)
print(f"square 3x3 @20deg: m1={m1:.4f}, m2={m2:.4f}, -1/m1={-1/m1:.4f}, product={m1*m2:.4f}")
