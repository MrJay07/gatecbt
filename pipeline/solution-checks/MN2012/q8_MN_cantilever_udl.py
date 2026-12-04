# GATE 2012 MN Q8: tip deflection of a cantilever under UDL
w = 20e3      # N/m
L = 15.0      # m
E = 1.0e9     # Pa
b = h = 2.0   # m
I = b * h**3 / 12
d = w * L**4 / (8 * E * I)
print(f"I = {I:.4f} m^4")
print(f"tip deflection wL^4/(8EI) = {d:.5f} m")
# with I = h^3/12 (b taken as 1 m) -- reproduces the printed options
I1 = h**3 / 12
print(f"I with b = 1 m: {I1:.4f} m^4")
print(f"  cantilever  wL^4/(8EI)   = {w*L**4/(8*E*I1):.4f} m")
print(f"  simply supp 5wL^4/(384EI)= {5*w*L**4/(384*E*I1):.4f} m")
print(f"  fixed-fixed wL^4/(384EI) = {w*L**4/(384*E*I1):.4f} m")
print(f"correct-I versions: SS {5*w*L**4/(384*E*I):.4f}, FF {w*L**4/(384*E*I):.4f}")
print(f"ratio correct/option C = {d/0.071:.3f}, option D/correct = {0.190/d:.3f}")
