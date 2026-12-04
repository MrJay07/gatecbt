# GATE 2020 MN Q25: M/M/1 probability that the server (shovel) is idle
lam = 8.0            # dumpers per hour
mu = 60.0 / 5.0      # 5 min mean loading time -> 12 per hour
rho = lam / mu
P0 = 1 - rho
print("mu =", mu, "/h, rho =", round(rho, 6))
print("P0 =", round(P0, 6), "->", f"{P0:.2f}")
print("mistake, report rho:", f"{rho:.2f}")
print("mistake, mu = 5 /h -> rho =", round(lam/5, 2), "(>1, no steady state)")
