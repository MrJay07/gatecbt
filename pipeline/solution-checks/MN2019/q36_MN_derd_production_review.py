# GATE 2019 MN Q36 (review): DERDS, unidirectional cutting, 3 shifts/day
L, web, h, rho = 200.0, 0.6, 2.5, 1.4
v_cut, v_flit = 1.5, 4.0
shifts, nonop_h = 3, 2.0
shift_h = 24 / shifts                       # three shifts fill the day -> 8 h each
avail = shifts * (shift_h - nonop_h) * 60   # min/day
cycle = L / v_cut + L / v_flit
n = avail / cycle
per_cycle = L * web * h * rho
prod = n * per_cycle
print(f"shift = {shift_h} h; available = {avail} min/day")
print(f"cycle = {L/v_cut:.4f} + {L/v_flit:.4f} = {cycle:.4f} min; cycles/day = {n:.5f}")
print(f"coal per cycle = {per_cycle:.1f} t; production = {prod:.4f} t/day -> {prod:.1f}")
print(f"whole cycles only: {int(n) * per_cycle:.1f}; no non-op time: {shifts*shift_h*60/cycle*per_cycle:.1f}; no flit: {avail/(L/v_cut)*per_cycle:.1f}")
