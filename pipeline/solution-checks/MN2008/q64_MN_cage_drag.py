# GATE 2008 MN Q64: drag force on a cage in an upcast/downcast shaft
Cd, A, v = 2.5, 5.0, 6.0
for rho in (1.2, 1.15):
    F = Cd * A * rho * v**2 / 2
    print(f"rho = {rho}: F = Cd A rho v^2/2 = {F:.1f} N")
print(f"(forgetting the 1/2: {Cd*A*1.2*v**2:.1f} N)")
for opt, val in (("A", 120), ("B", 170), ("C", 200)):
    print(f"option {opt} {val} N implies rho = {val / (Cd*A*v**2/2):.3f} kg/m^3")
