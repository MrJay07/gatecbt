# GATE 2014 MN Q53 - current in a parallel detonator circuit
V, rdet, n, rcable = 15.0, 1.5, 6, 3.0
Rp = rdet / n
Rt = Rp + 2 * rcable
I = V / Rt
print("detonators in parallel =", Rp, " total =", Rt, " I (A) =", I, " per detonator =", I / n)
print("mistake, one cable only:", round(V / (Rp + rcable), 4), "; series detonators:", round(V / (n * rdet + 2 * rcable), 4))
