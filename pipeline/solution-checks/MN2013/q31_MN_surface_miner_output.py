# GATE 2013 MN Q31: surface miner production in windrowing mode
w, L, v, depth, rho, t_turn = 2.0, 200.0, 10.0, 0.25, 1.4, 5.0
t_cut = L / v
t_cycle = t_cut + t_turn
mass = L * w * depth * rho
rate = mass * 60 / t_cycle
print(f"cutting time = {t_cut:.1f} min, cycle = {t_cycle:.1f} min")
print(f"coal per pass = {mass:.1f} t")
print(f"production = {mass:.1f} x 60 / {t_cycle:.1f} = {rate:.2f} t/h")
print(f"wrong: no turning time -> {mass*60/t_cut:.2f} t/h")
print(f"wrong: idle return run (cut + 20 min return + turn) -> {mass*60/(2*t_cut+t_turn):.2f} t/h")
print(f"wrong: two turns per pass -> {mass*60/(t_cut+2*t_turn):.2f} t/h")
