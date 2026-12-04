# GATE 2017 MN Q52: belt conveyor capacity = 3600 A v rho
w, rho, v = 1.1, 1.35, 1.75
A = w**2/11
C = 3600*A*v*rho
print(f"A = {A:.4f} m2, capacity = {C:.4f} t/h -> {C:.2f}")
print(f"mistake: A = w/11 -> {3600*(w/11)*v*rho:.2f} t/h; mistake: density omitted -> {3600*A*v:.2f} m3/h")
