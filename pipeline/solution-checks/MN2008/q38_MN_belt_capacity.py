# GATE 2008 MN Q38: belt conveyor capacity
A, rho, v = 0.09, 1.5, 2.0
print("volume rate = %.3f m3/s" % (A * v))
print("mass rate   = %.3f t/s" % (A * v * rho))
print("capacity    = %.2f t/h" % (3600 * A * v * rho))
