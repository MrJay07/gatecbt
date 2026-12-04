# GATE 2020 MN Q33 (review): strain energy of an axially loaded bar, gradual vs constant (dead) load
# Sample numbers; the comparison is in ratios, so any consistent values will do.
P, L, A, E = 10e3, 1.0, 1e-3, 200e9
k = A*E/L                      # axial stiffness of the bar
d = P/k                        # static extension PL/AE
U_B = P**2*L/(2*A*E)           # option (B)
U_D = P**2*L/(A*E)             # option (D)
U_A = 2*P**2*L/(A*E)           # option (A)
print(f"static extension d = {d:.3e} m")
print(f"(B) P^2L/2AE = {U_B:.4f} J ; area under load-extension line 0.5*P*d = {0.5*P*d:.4f} J ; sigma^2/2E*AL = {(P/A)**2/(2*E)*A*L:.4f} J")
print(f"(D) P^2L/AE  = {U_D:.4f} J = P*d = {P*d:.4f} J (work of a constant force through d)")
print(f"(A) 2P^2L/AE = {U_A:.4f} J")
# Load applied at full value (dead load) on a bar carrying a mass m: energy balance P*x = k*x^2/2 at rest -> x_max = 2d
x_max = 2*P/k
print(f"dead load: x_max = {x_max/d:.1f} d, peak stress = {k*x_max/A/(P/A):.1f} P/A, peak strain energy = {0.5*k*x_max**2:.4f} J (= option A)")
# at x = d during the first swing: strain energy and kinetic energy each take half of P*d
print(f"at x = d: work done P*d = {P*d:.4f} J = strain {0.5*k*d**2:.4f} J + kinetic {P*d-0.5*k*d**2:.4f} J")
# damped simulation: the bar settles at d storing 0.5*P*d; the other 0.5*P*d is dissipated
m, zeta = 1.0, 0.05
c = 2*zeta*(k*m)**0.5
x = v = 0.0; dt = 2*3.141592653589793*(m/k)**0.5/2000; diss = 0.0; xmax = 0.0
for _ in range(400000):
    a = (P - k*x - c*v)/m
    v += a*dt; x += v*dt; diss += c*v*v*dt; xmax = max(xmax, x)
print(f"damped run (5% damping, so the first peak is a little under 2d): peak x = {xmax/d:.3f} d ; final x = {x/d:.4f} d ; stored = {0.5*k*x*x:.4f} J ; dissipated = {diss:.4f} J ; sum = {0.5*k*x*x+diss:.4f} J vs P*d = {P*d:.4f} J")
print(f"option (C) PL/(A^2 E) = {P*L/(A*A*E):.4e} (units 1/m, not energy)")
