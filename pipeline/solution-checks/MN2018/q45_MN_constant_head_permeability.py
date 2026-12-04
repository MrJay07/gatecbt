# GATE 2018 MN Q45: constant-head test k = Q L / (A h)
Q = 360.0 / 3600.0      # cm3/s
L, A, h = 20.0, 20.0, 5.0
k = Q * L / (A * h)
print("Q =", Q, "cm3/s ; i =", h/L, " ; k =", k, "cm/s")
print("mistake Q per minute:", 6.0*L/(A*h), " mistake swap L,h:", Q*h/(A*L))
