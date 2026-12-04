# GATE 2016 MN Q10: hydrostatic pressure 6 MPa, each normal strain 2.0 mm/m
p = 6.0                 # MPa
eps = 2.0e-3            # 2.0 mm/m
ev = 3 * eps            # volumetric strain
K = p / ev              # MPa
print(f"volumetric strain = {ev:.4f}")
print(f"K = {K:.1f} MPa = {K/1000:.2f} GPa")
print(f"mistake (one strain only): {p/eps/1000:.2f} GPa")
print(f"mistake (strain read as 2.0e-2): {p/(3*2.0e-2)/1000:.2f} GPa")
