# GATE 2013 MN Q17: water head equivalent to standard atmospheric pressure
p = 101325.0
for rho, g in ((1000.0, 9.81), (1000.0, 9.80665), (999.84, 9.80665)):
    print(f"rho = {rho}, g = {g}: h = {p/(rho*g):.3f} m")
