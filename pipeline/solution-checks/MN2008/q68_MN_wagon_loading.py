# GATE 2008 MN Q68: coal loaded per wagon from a chute while the rake moves
v = 0.48 * 1000 / 3600      # m/s
L = 8.0                     # m per wagon
t_wagon = L / v
t_load = t_wagon - 24
rate = 6000 / 3600          # t/s
print(f"rake speed = {v:.4f} m/s; time per wagon = {t_wagon:.1f} s")
print(f"loading time = {t_load:.1f} s; coal per wagon = {rate * t_load:.1f} t")
print(f"(ignoring the 24 s stop: {rate * t_wagon:.1f} t)")
for opt, q in (("A", 52), ("C", 76), ("D", 94)):
    print(f"option {opt} {q} t implies loading time {q/rate:.1f} s")
