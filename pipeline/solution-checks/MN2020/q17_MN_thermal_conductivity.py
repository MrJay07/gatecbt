# GATE 2020 MN Q17: k = alpha * rho * c
alpha, c, rho = 1.282e-6, 900, 2600
k = alpha * rho * c
print(f"k = {alpha} * {rho} * {c} = {k:.6f} W/(m C) -> {k:.1f}")
print(f"slip alpha*c/rho = {alpha*c/rho:.3e}; slip rho*c/alpha = {rho*c/alpha:.3e}")
print(f"slip k = alpha/(rho*c) = {alpha/(rho*c):.3e}")
