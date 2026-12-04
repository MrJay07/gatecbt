# GATE 2011 MN Q12: centrifugal ratio v^2/(gR) = 1/4, v = 60 km/h
g = 9.81
v = 60*1000/3600
for cr in (0.25,):
    R = v**2/(g*cr)
    print(f"v = {v:.4f} m/s, v^2 = {v**2:.3f}, R = v^2/(g*CR) = {R:.2f} m")
print(f"mistake: R = v^2/g (CR ignored) = {v**2/g:.2f} m ; R = CR*v^2/g = {0.25*v**2/g:.2f} m")
for Ropt in (113.26, 98.18, 25.46, 15.50):
    print(f"option R = {Ropt}: centrifugal ratio v^2/(gR) = {v**2/(g*Ropt):.3f}")
