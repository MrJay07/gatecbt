# GATE 2025 MN Q49 - hourly water consumption in hydraulic stowing
void = 100.0 * 2.0 * 1.2      # m3
hours = 3.0
ff = 0.9
r = 0.4                        # sand / slurry (by volume)
print("void volume (m3) =", void, " per hour =", void / hours)
for label, sand in (("sand = ff x void", ff * void), ("sand = void / ff", void / ff)):
    sand_h = sand / hours
    slurry_h = sand_h / r
    water_h = slurry_h - sand_h
    print(label, ": sand/h =", round(sand_h, 4), " slurry/h =", round(slurry_h, 4), " water/h =", round(water_h, 4))
print("mistake sand:water = 0.4 :", round(ff * void / hours / r, 4))
print("mistake no fill factor:", round(void / hours / r - void / hours, 4))
