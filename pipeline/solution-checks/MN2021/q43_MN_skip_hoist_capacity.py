# GATE 2021 MN Q43 - single-skip winding, daily capacity
H, a, v = 620.0, 1.0, 10.0
payload, t_load, t_unload, util = 7.0, 120.0, 60.0, 0.70
t_acc = v / a; s_acc = v**2 / (2 * a)
s_const = H - 2 * s_acc
t_wind = 2 * t_acc + s_const / v
cycle = 2 * t_wind + t_load + t_unload     # up, unload, down, load
trips = 86400 * util / cycle
print("accel/decel: %.1f s and %.1f m each; constant-speed run %.1f m in %.1f s" % (t_acc, s_acc, s_const, s_const / v))
print("wind time = %.1f s, cycle = %.1f s" % (t_wind, cycle))
print("trips/day = %.4f, capacity = %.2f t -> %d" % (trips, trips * payload, round(trips * payload)))
print("whole trips only: %d trips -> %d t" % (int(trips), int(trips) * payload))
c1 = t_wind + t_load + t_unload
print("mistake (one wind per cycle, %.0f s): %.2f t" % (c1, 86400 * util / c1 * payload))
print("mistake (no utilisation): %.2f t" % (86400 / cycle * payload))
