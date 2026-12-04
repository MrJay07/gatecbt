# Q53: unit weight by brine displacement
m, mb, Gb = 60.0, 27.0, 1.05
V = mb / Gb                    # cm^3
rho = m / V                    # g/cm^3
gamma = rho * 9.81             # kN/m^3
print("V =", round(V, 4), "cm3; density =", round(rho, 5), "g/cm3; unit weight =", round(gamma, 4), "kN/m3 ->", f"{gamma:.2f}")
print("ignoring brine SG (V = 27 cm3):", round(m / mb * 9.81, 2))
print("with g = 9.80665:", round(rho * 9.80665, 4))
