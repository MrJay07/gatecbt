# GATE 2007 MN Q4: resultant moment about O of the two forces on the bent rod
# O at origin; 100 N downward at (2, 0); 50 N to the right at (2, -0.5)
def mz(r, F):
    return r[0] * F[1] - r[1] * F[0]   # +ve = counter-clockwise

M100 = mz((2.0, 0.0), (0.0, -100.0))
M50 = mz((2.0, -0.5), (50.0, 0.0))
print("M(100 N) =", M100, "N m (negative = clockwise)")
print("M(50 N)  =", M50, "N m")
print("Resultant =", M100 + M50, "-> magnitude", abs(M100 + M50), "N m")
print("Wrong: sum of magnitudes =", abs(M100) + abs(M50), "; 50 N alone =", abs(M50))
