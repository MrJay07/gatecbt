# GATE 2025 MN Q26: shovel loads one dumper in 3 min, 8 dumpers, dumper cycle (incl. loading) 22 min
t_load, n, t_cycle = 3, 8, 22
shovel_round = n * t_load
wait = max(0, shovel_round - t_cycle)
print(f"time for the shovel to load all {n} dumpers = {shovel_round} min")
print(f"dumper returns after {t_cycle} min, so waits {wait} min per cycle")
print(f"dumpers that would match the shovel = {t_cycle / t_load:.2f}")
