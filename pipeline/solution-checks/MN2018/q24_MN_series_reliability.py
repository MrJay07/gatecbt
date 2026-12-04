# GATE 2018 MN Q24: two identical components in series, Rs = R^2 = 0.25
import math
Rs = 0.25
R = math.sqrt(Rs)
print("R =", R)
print("mistake Rs/2 =", Rs/2, " parallel-formula 1-sqrt(1-Rs) =", round(1-math.sqrt(1-Rs), 4))
