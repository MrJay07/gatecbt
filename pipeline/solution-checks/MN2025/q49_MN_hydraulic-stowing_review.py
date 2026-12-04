# GATE 2025 MN Q49 (review) - hourly water consumption in hydraulic stowing
# Key 105.00 to 110.00: fill factor = fraction of the void filled with sand
void = 100.0 * 2.0 * 1.2
hours, ff, r = 3.0, 0.9, 0.4          # r = sand / slurry by volume
sand = ff * void
sand_h = sand / hours
slurry_h = sand_h / r
water_h = slurry_h - sand_h
print(f"void = {void:.1f} m3 ({void / hours:.1f} m3/h); sand = {sand:.1f} m3 = {sand_h:.2f} m3/h")
print(f"slurry = {slurry_h:.2f} m3/h; water = {water_h:.2f} m3/h; water/sand = {water_h / sand_h:.3f}")
alt = void / ff / hours
print(f"other reading (sand = void/0.9): sand = {alt:.4f} m3/h, water = {alt / r - alt:.2f} m3/h")
print(f"mistake sand:water = 0.4 -> water = {sand_h / r:.2f} m3/h")
print(f"mistake no fill factor -> water = {void / hours / r - void / hours:.2f} m3/h")
