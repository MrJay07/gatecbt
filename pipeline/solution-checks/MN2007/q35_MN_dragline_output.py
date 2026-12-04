# Q35: dragline output over 40 days
bucket_yd3, yd3_m3 = 15, 0.765
cycle, fill, eff = 50.0, 0.8, 0.75
hours = 40*3*6
cycles_per_h = 3600/cycle
V_bucket = bucket_yd3*yd3_m3
per_h = V_bucket*fill*eff*cycles_per_h
total = per_h*hours
print(f"bucket = {V_bucket:.3f} m3, cycles/h = {cycles_per_h:.0f}, hours = {hours}")
print(f"output/h = {per_h:.3f} m3/h, total = {total:.1f} m3")
print(f"without efficiency: {total/eff:.1f}; without fill: {total/fill:.1f}")
print(f"divide by eff: {V_bucket*fill/eff*cycles_per_h*hours:.1f}; divide by fill: {V_bucket*eff/fill*cycles_per_h*hours:.1f}; divide by both: {V_bucket/(fill*eff)*cycles_per_h*hours:.1f}")
