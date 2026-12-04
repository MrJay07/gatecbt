# GATE 2022 MN GA Q10: compose 3D rotations of a square P(TL) Q(TR) R(BR) S(BL), centre T at origin
import numpy as np
P, Q, R, S = np.array([-1, 1, 0]), np.array([1, 1, 0]), np.array([1, -1, 0]), np.array([-1, -1, 0])

def rot(axis, deg):
    a = np.array(axis, float); a /= np.linalg.norm(a); t = np.radians(deg)
    K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]])
    return np.eye(3) + np.sin(t) * K + (1 - np.cos(t)) * K @ K

X = rot(Q - S, 180)            # about S-Q diagonal
Y = rot(P - R, 180)            # about P-R diagonal
Z = rot([0, 0, -1], 90)        # 90 deg clockwise viewed from the front (axis into the screen)

def seq(ops):
    M = np.eye(3)
    for op in ops:           # applied left to right
        M = op @ M
    return np.round(M, 6)

s1 = seq([X, Y, Z, Z]); s2 = seq([X, Y]); s3 = seq([Z, Z, Z, Z])
print("(1) XYZZ =\n", s1); print("(2) XY =\n", s2); print("(3) ZZZZ =\n", s3)
print("(1)==(2):", np.allclose(s1, s2), " (1)==(3):", np.allclose(s1, s3), " (2)==(3):", np.allclose(s2, s3))
print("P after XY goes to", s2 @ P, "(R is at", R, ")")
