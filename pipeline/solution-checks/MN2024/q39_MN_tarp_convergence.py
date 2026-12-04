# GATE 2024 MN Q39: TARP trigger from convergence rates
days = [0, 5, 10, 16, 22, 30]
conv = [0, 4.7, 11.3, 19.6, 28.8, 34.8]
for i in range(1, len(days)):
    inter = (conv[i] - conv[i-1]) / (days[i] - days[i-1])
    cum = conv[i] / days[i]
    print(f"day {days[i]:2d}: interval rate = {inter:.3f} mm/day (>1.5? {inter>1.5}), "
          f"cumulative rate = {cum:.3f} mm/day (>1.0? {cum>1.0}) -> TARP {inter>1.5 and cum>1.0}")
