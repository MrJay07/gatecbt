# GATE 2010 MN Q14: G = E / (2(1+nu))
E, nu = 60e3, 0.3
G = E / (2 * (1 + nu))
print(f"G = {G:.2f} MPa")
print(f"E/(2(1-nu)) = {E/(2*(1-nu)):.2f}; E/(3(1-2nu)) (bulk K) = {E/(3*(1-2*nu)):.2f}")
