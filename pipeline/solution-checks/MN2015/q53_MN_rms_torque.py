# GATE 2015 MN Q53: rms torque of a hoist motor over one cycle
segs = [(200, 10), (120, 30), (20, 20), (0, 10)]   # (torque kN-m, duration s) from 0 to 70 s
s2 = sum(T * T * t for T, t in segs)
T_cycle = sum(t for _, t in segs)
print("sum T^2 t =", s2, " cycle time, s =", T_cycle)
print("rms torque over full cycle, kN-m =", round((s2 / T_cycle) ** 0.5, 4))
print("rms over working 60 s only =", round((s2 / 60) ** 0.5, 4))
print("including the 70-80 s segment (80 s) =", round(((s2 + 200**2 * 10) / 80) ** 0.5, 4))
print("time-average torque (not rms) =", round(sum(T * t for T, t in segs) / T_cycle, 4))
