# GATE 2020 MN Q34: series-parallel system reliability
Rd, Rs, Rdump, Rc = 0.9, 0.8, 0.6, 0.8
Rpar = 1 - (1 - Rdump)**3
R = Rd * Rs * Rpar * Rc
print("parallel dumpers =", Rpar)
print("system reliability =", round(R, 6), "->", f"{R:.3f}")
print("mistake, all in series:", f"{Rd*Rs*Rdump**3*Rc:.3f}")
print("mistake, one dumper only:", f"{Rd*Rs*Rdump*Rc:.3f}")
