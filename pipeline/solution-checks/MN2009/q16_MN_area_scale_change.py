# GATE 2009 MN Q16: ground area represented by the same plan area at a new R.F.
A1 = 100.0          # m^2 on the ground at R.F. 1/800
s1, s2 = 800, 2000
plan_area = A1 / s1**2           # m^2 on the paper
A2 = plan_area * s2**2
print(f"plan area = {plan_area:.4e} m^2 = {plan_area*1e4:.4f} cm^2")
print(f"ground area at 1/2000 = {A2:.1f} m^2")
print(f"mistakes: inverse ratio {A1*(s1/s2)**2:.1f}, linear ratio {A1*s2/s1:.1f} / {A1*s1/s2:.1f}")
