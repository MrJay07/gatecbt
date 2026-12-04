# GATE 2008 MN Q66: series -> parallel reliability for two identical pumps
Rs = 0.49
R = Rs ** 0.5
Rp = 1 - (1 - R) ** 2
print(f"single pump R = sqrt(0.49) = {R:.3f}")
print(f"parallel system = 1 - (1-R)^2 = {Rp:.4f}")
print(f"(using 1-(1-0.49)^2 = {1-(1-Rs)**2:.4f})")
print(f"option D 0.95 needs single-pump R = {1 - 0.05**0.5:.3f}")
