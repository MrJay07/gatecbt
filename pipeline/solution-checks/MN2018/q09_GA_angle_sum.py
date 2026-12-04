# GATE 2018 GA Q9: check angle DEC + angle BFC against the options, using the figure's geometry
# Points read from the figure (pixel coords, y downward); C is recomputed as the intersection of EB and DF.
import numpy as np

def ang(P, Q, R):  # angle PQR in degrees
    a, b = np.array(P) - np.array(Q), np.array(R) - np.array(Q)
    return np.degrees(np.arccos(a @ b / np.linalg.norm(a) / np.linalg.norm(b)))

def intersect(P1, P2, P3, P4):
    P1, P2, P3, P4 = map(np.array, (P1, P2, P3, P4))
    A = np.column_stack((P2 - P1, P3 - P4))
    t, _ = np.linalg.solve(A, P3 - P1)
    return P1 + t * (P2 - P1)

for E, A, F, tD, tB in (((230, -182), (250, -523), (652, -390), 0.53, 0.50),
                       ((0, 10), (1, 0), (9, 2), 0.4, 0.45),
                       ((-1, 8), (0, 0), (7, 3), 0.6, 0.3)):
    E, A, F = map(np.array, (E, A, F))
    D = A + tD * (E - A)          # D on AE
    B = A + tB * (F - A)          # B on AF
    C = intersect(E, B, D, F)
    lhs = ang(D, E, C) + ang(B, F, C)
    opts = {"A: BCD-BAD": ang(B, C, D) - ang(B, A, D), "B: BAD+BCF": ang(B, A, D) + ang(B, C, F),
            "C: BAD+BCD": ang(B, A, D) + ang(B, C, D), "D: CBA+ADC": ang(C, B, A) + ang(A, D, C)}
    print(f"DEC+BFC = {lhs:.4f}", {k: round(v, 4) for k, v in opts.items()})
