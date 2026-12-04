# GATE 2019 MN Q36: DERD shearer, unidirectional cutting, production per day
L, web, H, rho = 200.0, 0.6, 2.5, 1.4
v_cut, v_flit = 1.5, 4.0           # m/min
shifts, shift_h, nonop_h = 3, 8.0, 2.0   # 8 h shift assumed (not stated)
t_cut = L / v_cut
t_flit = L / v_flit
t_cycle = t_cut + t_flit
avail = shifts * (shift_h - nonop_h) * 60
cycles = avail / t_cycle
t_per_cycle = L * web * H * rho
prod = cycles * t_per_cycle
print(f"cut {t_cut:.4f} min + flit {t_flit:.4f} min = cycle {t_cycle:.4f} min")
print(f"available time = {avail:.1f} min/day; cycles/day = {cycles:.5f}")
print(f"coal per cycle = {t_per_cycle:.1f} t; production = {prod:.4f} t/day -> {prod:.1f}")
print(f"mistake: whole cycles only ({int(cycles)}): {int(cycles)*t_per_cycle:.1f} t")
print(f"mistake: ignore flitting (bi-directional style): {avail/t_cut*t_per_cycle:.1f} t")
print(f"mistake: ignore non-operational time: {shifts*shift_h*60/t_cycle*t_per_cycle:.1f} t")
