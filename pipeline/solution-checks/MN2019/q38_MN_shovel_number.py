# GATE 2019 MN Q38: minimum number of shovels for 30 Mtpa
import math
days, shifts, hours = 300, 2, 4
bucket, cycle, fill, density = 15.0, 44.0, 0.85, 3.0
target = 30e6
t_per_cycle = bucket * fill * density
cycles_per_h = 3600 / cycle
per_h = t_per_cycle * cycles_per_h
hours_yr = days * shifts * hours
per_yr = per_h * hours_yr
n = target / per_yr
print(f"t per pass = {t_per_cycle:.3f} t ; passes/h = {cycles_per_h:.4f} ; t/h = {per_h:.3f}")
print(f"hours/yr = {hours_yr}; per shovel per yr = {per_yr:.1f} t")
print(f"shovels = {n:.5f} -> {math.ceil(n)}")
print(f"mistake: ignore fill factor: {target/(bucket*density*cycles_per_h*hours_yr):.4f}")
print(f"mistake: 8 h shifts: {target/(per_h*days*shifts*8):.4f}")
