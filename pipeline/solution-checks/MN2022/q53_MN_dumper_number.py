# GATE 2022 MN Q53 - number of dumpers to keep the shovel busy
import math
t_load, t_unload, d, v_l, v_e = 3.0, 1.0, 4.5, 12.0, 18.0
t_haul = d / v_l * 60
t_ret = d / v_e * 60
T = t_load + t_unload + t_haul + t_ret
N = T / t_load
print("haul = %.2f min, return = %.2f min, cycle = %.2f min" % (t_haul, t_ret, T))
print("N = %.4f -> %d dumpers" % (N, math.ceil(N)))
print("mistakes: one-way only -> %.2f -> %d; 12 km/h both ways -> %.2f -> %d"
      % ((t_load + t_haul + t_unload) / t_load, math.ceil((t_load + t_haul + t_unload) / t_load),
         (t_load + t_unload + 2 * t_haul) / t_load, math.ceil((t_load + t_unload + 2 * t_haul) / t_load)))
