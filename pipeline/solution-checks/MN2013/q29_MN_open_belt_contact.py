# GATE 2013 MN Q29: angle of contact on the smaller pulley of an open belt
import math
D, d, C = 2.4, 1.6, 3.6
alpha = math.degrees(math.asin((D - d) / (2 * C)))
theta = 180 - 2 * alpha
print(f"sin(alpha) = ({D}-{d})/(2x{C}) = {(D-d)/(2*C):.5f}; alpha = {alpha:.4f} deg")
print(f"theta_small = 180 - 2 alpha = {theta:.4f} deg")
print(f"theta_large = {180 + 2*alpha:.4f} deg")
a2 = math.degrees(math.asin((D - d) / C))
print(f"wrong (diameters, not radii): 180 - 2x{a2:.4f} = {180-2*a2:.4f}")
a3 = math.degrees(math.asin((D + d) / (2 * C)))
print(f"crossed-belt formula: 180 + 2x{a3:.4f} = {180+2*a3:.4f}")
