# GATE 2011 MN Q8: factor of safety = strength / induced stress
sigma, ucs = 59.66, 89.49
print(f"FoS = {ucs}/{sigma} = {ucs/sigma:.4f}")
print(f"inverse (stress/strength) = {sigma/ucs:.4f}")
