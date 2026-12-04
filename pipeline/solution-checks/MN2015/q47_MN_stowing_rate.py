# GATE 2015 MN Q47: hydraulic sand stowing - slurry flow rate
void, hours = 250.0, 3.0
rho_sand = 2.6          # t/m3
ff = 0.9
water_per_t = 1.1       # m3 per tonne of sand
sand_vol = ff * void
sand_t = sand_vol * rho_sand
water = sand_t * water_per_t
mix = sand_vol + water
print("sand volume, m3 =", sand_vol)
print("sand mass, t =", sand_t)
print("water, m3 =", round(water, 4))
print("mixture volume, m3 =", round(mix, 4))
print("stowing rate, m3/h =", round(mix / hours, 4))
print("mistake - sand only:", round(sand_vol / hours, 4))
print("mistake - water only:", round(water / hours, 4))
sv2 = void / ff
print("mistake - void/0.9 as sand volume:", round((sv2 + sv2 * rho_sand * water_per_t) / hours, 4))
