# GATE 2018 MN Q41: days to extract longwall panel
L_panel, face, web, v = 1800.0, 150.0, 0.6, 1.5
non_op = 2*60 + 20
cycles = L_panel / web
t_cut = face / v
t_cycle = t_cut + non_op
total_h = cycles * t_cycle / 60
print("cycles =", cycles, " cutting min =", t_cut, " cycle min =", t_cycle, " (h =", t_cycle/60, ")")
print("total h =", total_h, " days @24 h =", total_h/24)
print("unidirectional with return run:", round(cycles*(2*t_cut+non_op)/60/24, 3))
print("ignore non-op:", cycles*t_cut/60/24)
print("days @8 h:", total_h/8)
