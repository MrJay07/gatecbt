# GATE 2010 MN Q32: M/M/1, P0 = 0.3, mean service time up 30 %
P0 = 0.3
rho = 1 - P0
rho2 = rho * 1.3
L1 = rho / (1 - rho)
L2 = rho2 / (1 - rho2)
print(f"rho = {rho:.2f}, L before = {L1:.3f}")
print(f"rho new = {rho2:.3f}, L new = {L2:.3f}")
rho3 = rho / 1.3
print(f"wrong (rho/1.3) = {rho3:.4f}, L = {rho3/(1-rho3):.3f}; Lq new = {rho2**2/(1-rho2):.3f}")
